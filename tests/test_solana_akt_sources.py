import base64, copy, json, sys, tempfile, time, unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from solana_akt_sources import AKT, decode_accounts, observation
from market_direct_sources import DirectSources
from collect_cosmos_markets import validate, valid_supply, record, publish
from collect_neta_market import database
F=json.loads((Path(__file__).parent/'fixtures/akt-solana-finalized.json').read_text())
S=json.loads((Path(__file__).resolve().parents[1]/'scripts/cosmos_market_sources.json').read_text())
NOW=__import__('datetime').datetime.fromisoformat(F['observedAt'].replace('Z','+00:00')).timestamp()
class HTTP:
 def rpc(self,url,method,params):
  if method=='getGenesisHash':return AKT['genesis']
  if method=='getMultipleAccounts':
   assert params[1]['commitment']=='finalized'
   assert params[0]==[AKT[k]for k in ('pool','mint','quote','vaultA','vaultB')]
   return F['accounts']
  if method=='getBlockTime':return F['blockTime']
  raise AssertionError(method)
def raw():
 d=DirectSources(S,http=HTTP());d.quote=lambda _: F['usd']
 with patch('market_direct_sources.time.time',return_value=NOW):return observation(d,S['akt'])
class Tests(unittest.TestCase):
 def test_valid_same_slot_accounts(self):
  c=validate(raw(),S['akt'],NOW);self.assertEqual(c['slot'],F['accounts']['context']['slot']);self.assertIsNone(c['height']);self.assertGreater(c['price_usd'],0)
 def test_wrong_pool_mint_program_vault_decimals_and_state_rejected(self):
  for i,offset in [(0,0),(0,101),(0,181),(0,133),(0,213),(1,44),(2,44),(3,0),(3,32),(4,108)]:
   bad=copy.deepcopy(F['accounts']);b=bytearray(base64.b64decode(bad['value'][i]['data'][0]));b[offset]^=1;bad['value'][i]['data'][0]=base64.b64encode(b).decode()
   with self.assertRaises(ValueError):decode_accounts(bad)
  bad=copy.deepcopy(F['accounts']);bad['value'][0]['owner']=AKT['tokenProgram']
  with self.assertRaises(ValueError):decode_accounts(bad)
 def test_stale_future_wrong_usd_and_wrong_token_rejected(self):
  for field,value in [('state_hash','wrong'),('slot',0),('slot',True),('genesis_hash','wrong'),('height',1),('price_usd',0),('price_usd',float('nan')),('price_usd',999),('block_time','2099-01-01T00:00:00Z')]:
   bad=raw();bad['current'][field]=value
   with self.assertRaises((ValueError,TypeError)):validate(bad,S['akt'],NOW)
  with self.assertRaises(ValueError):validate(raw(),S['akt'],NOW+181)
  bad=raw();bad['token']='fake'
  with self.assertRaises(ValueError):validate(bad,S['akt'],NOW)
 def test_slot_history_is_append_only_and_exports_all_six_ranges(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);db=database(root/'akt.sqlite3');c=raw()['current'];self.assertTrue(record(db,c));self.assertFalse(record(db,c))
   for bad in [dict(c,slot=c['slot']-1,time=c['time']+60),dict(c,state_hash='wrong',time=c['time']+60)]:
    with self.assertRaises(ValueError):record(db,bad)
   current=publish(db,S['akt'],root/'public',root/'archive',int(NOW));self.assertIsNone(current['change_24h_pct'])
   self.assertEqual(len(list((root/'public').glob('*.json'))),6);self.assertEqual(current['current']['observed_at'],c['observed_at']);db.close()
 def test_native_supply_requires_correct_chain_block_and_daily_age(self):
  for slug in ['akt','dydx']:
   c={'denom':S[slug]['supplyDenom'],'total_supply':'100','height':100,'chain_id':S[slug]['supplyChain'],'block_hash':'A'*64,'block_time':F['observedAt'],'observed_at':F['observedAt']}
   self.assertTrue(valid_supply(c,S[slug],NOW));self.assertFalse(valid_supply(dict(c,chain_id='wrong'),S[slug],NOW));self.assertFalse(valid_supply(c,S[slug],NOW+86401))
 def test_dydx_identity_is_native_only(self):
  self.assertEqual(S['dydx']['priceId'],'dydx-chain');self.assertEqual(S['dydx']['denom'],'adydx');self.assertEqual(S['dydx']['decimals'],18)
  d=DirectSources(S);d.quote=lambda _: {'price':'0.1','observed_at':F['observedAt'],'url':'test'}
  with patch('market_direct_sources.time.time',return_value=NOW):value=d.observation('dydx')
  self.assertGreater(float(validate(value,S['dydx'],NOW)['price_usd']),0)
  value['current']['price_source']['asset_id']='dydx'
  with self.assertRaises(ValueError):validate(value,S['dydx'],NOW)
if __name__=='__main__':unittest.main()
