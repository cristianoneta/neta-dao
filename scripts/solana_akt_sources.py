"""Read the fixed AKT/USDC Orca pool at one finalized Solana context."""
import base64
import hashlib
import math
import re
from decimal import Decimal
from market_direct_sources import iso, stamp, fresh, decimal, fallback

AKT = {
    'mint': '5d3fjPDdkYbtYcAMR9PC2TANaEyhzuyP8JxTEwqjVgBZ',
    'quote': 'EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v',
    'pool': 'FuC4yg1UkA4PMqnxp3pjptBnRpbLfCRrJ3jwbwtp77V5',
    'vaultA': 'CH2mM9ntggADKBfxhbvfWSm47Xm7PBjpBeQL8AGxNEP7',
    'vaultB': 'GiLKFsB5RF8ie5e4cKWiUqisCXn5n8wBFBavCEHtGdMb',
    'program': 'whirLbMiicVdio4qvUfM5KAg6Ct8VwpYzGff3uctyCc',
    'tokenProgram': 'TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA',
    'genesis': '5eykt4UsFv8P8NJdTREpY1vzqKqZKvdpKuc147dw2N9d',
}
PROVIDERS = ('https://api.mainnet-beta.solana.com', 'https://solana-rpc.publicnode.com')


def base58(raw):
    alphabet = '123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz'
    n, result = int.from_bytes(raw, 'big'), ''
    while n:
        n, remainder = divmod(n, 58)
        result = alphabet[remainder] + result
    return '1' * (len(raw) - len(raw.lstrip(b'\0'))) + result


def account_bytes(account, owner, size):
    if (not isinstance(account, dict) or account.get('owner') != owner
            or account.get('executable') is not False or len(account.get('data', [])) != 2
            or account['data'][1] != 'base64'):
        raise ValueError('Wrong Solana account identity')
    raw = base64.b64decode(account['data'][0], validate=True)
    if len(raw) != size:
        raise ValueError('Unexpected Solana account layout')
    return raw


def decode_accounts(result):
    slot, values = result.get('context', {}).get('slot'), result.get('value')
    if type(slot) is not int or not 0 < slot < 2**53 or not isinstance(values, list) or len(values) != 5:
        raise ValueError('Missing finalized account context')
    p = account_bytes(values[0], AKT['program'], 653)
    a, q = (account_bytes(v, AKT['tokenProgram'], 82) for v in values[1:3])
    uint = lambda b, start, size: int.from_bytes(b[start:start+size], 'little')
    if (p[:8] != bytes([63,149,209,12,225,128,99,9])
            or base58(p[101:133]) != AKT['mint'] or base58(p[181:213]) != AKT['quote']
            or base58(p[133:165]) != AKT['vaultA'] or base58(p[213:245]) != AKT['vaultB']
            or (a[44], q[44], a[45], q[45]) != (6,6,1,1) or uint(p,49,16) <= 0):
        raise ValueError('Wrong AKT/USDC pool or mint')
    balances, raw_accounts = [], [p,a,q]
    for i, v in enumerate(values[3:]):
        b = account_bytes(v, AKT['tokenProgram'], 165)
        if base58(b[:32]) != AKT['quote' if i else 'mint'] or base58(b[32:64]) != AKT['pool'] or b[108] != 1:
            raise ValueError('Wrong pool vault')
        balances.append(uint(b,64,8)); raw_accounts.append(b)
    ratio = (Decimal(uint(p,65,16)) / Decimal(2)**64)**2
    if ratio <= 0 or any(n <= 0 for n in balances):
        raise ValueError('Empty AKT pool')
    return {'slot':slot, 'price_quote':float(ratio), 'reserve_token':balances[0]/1e6,
            'reserve_usdc':balances[1]/1e6, 'solana_issued_supply':uint(a,36,8)/1e6,
            'fee_pct':uint(p,45,2)/10000,
            'state_hash':hashlib.sha256(b''.join(raw_accounts)).hexdigest()}


def validate_current(c, now):
    if (c.get('reference_kind') != 'solana-pool' or c.get('genesis_hash') != AKT['genesis']
            or not isinstance(c.get('state_hash'),str) or not re.fullmatch('[a-f0-9]{64}',c['state_hash'])
            or type(c.get('slot')) is not int or not 0 < c['slot'] < 2**53
            or c.get('height') is not None or c.get('block_hash') is not None
            or not fresh(c['block_time'],180,now) or not fresh(c['observed_at'],180,now)
            or c.get('time') != int(stamp(c['observed_at'])) or c.get('quote_symbol') != 'USDC'):
        raise ValueError('Invalid finalized Solana evidence')
    # Match the browser contract: numeric JSON prices, never a fixed USD assumption.
    for key in ('price_quote','price_usd','reserve_token','reserve_usdc','liquidity_usd'):
        if type(c.get(key)) not in (int,float) or not math.isfinite(c[key]) or c[key] <= 0:
            raise ValueError('Invalid Solana amount')
    anchor = c.get('usd_anchor') or {}
    if not fresh(anchor['observed_at'],1800,now):
        raise ValueError('Stale USDC reference')
    expected = decimal(c['price_quote']) * decimal(anchor['price'])
    if abs(decimal(c['price_usd']) / expected - 1) > Decimal('0.000000001'):
        raise ValueError('USD conversion mismatch')
    return dict(c)


def observation(direct, spec):
    if (spec.get('chain'),spec.get('denom'),spec.get('pool')) != ('solana-mainnet-beta',AKT['mint'],AKT['pool']):
        raise ValueError('Wrong AKT configuration')
    usd = direct.quote('usd-coin')
    def read(provider):
        rpc = lambda method, params=[]: direct.http.rpc(provider, method, params)
        genesis = rpc('getGenesisHash')
        if genesis != AKT['genesis']:
            raise ValueError('Wrong Solana genesis')
        decoded = decode_accounts(rpc('getMultipleAccounts',[[AKT[k] for k in ('pool','mint','quote','vaultA','vaultB')],{'encoding':'base64','commitment':'finalized'}]))
        block_time = rpc('getBlockTime',[decoded['slot']])
        if type(block_time) is not int or block_time <= 0:
            raise ValueError('Missing finalized slot time')
        at = iso(); anchor = {**usd,'price':float(decimal(usd['price']))}
        c = {**decoded,'reference_kind':'solana-pool','genesis_hash':genesis,'block_time':iso(block_time),
             'observed_at':at,'time':int(stamp(at)),'height':None,'block_hash':None,'provider':provider,
             'quote_symbol':'USDC','price_usd':decoded['price_quote']*anchor['price'],
             'liquidity_usd':(decoded['reserve_token']*decoded['price_quote']+decoded['reserve_usdc'])*anchor['price'],
             'price_juno':None,'total_supply':None,'usd_anchor':anchor}
        validate_current(c,stamp(at))
        return direct.envelope(spec,c,'Orca AKT / USDC · finalized Solana')
    return fallback(PROVIDERS,read)
