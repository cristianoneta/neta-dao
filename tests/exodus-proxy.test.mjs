import test from 'node:test';
import assert from 'node:assert/strict';
import { exodusProxy, EXODUS_ORIGIN, EXODUS_MARKER } from '../deploy/cosmoot/exodus-proxy.mjs';
const request = (path, options = {}) => new Request('https://cosmoot.com' + path, options);
const response = (body = '{}', status = 200, extra = {}) =>
  new Response(body, {
    status,
    headers: {
      'X-Neta-Exodus': EXODUS_MARKER,
      'Content-Type': 'application/json',
      ...extra
    }
  });
test('Exodus has a fixed target, exact routes and no visitor credential forwarding', async () => {
  let calls = 0;
  const fetcher = async (url, options) => {
    calls++;
    assert.equal(new URL(url).origin, EXODUS_ORIGIN);
    assert.equal(new URL(url).pathname, '/exodus/api/status');
    assert.deepEqual(options.headers, { Accept: '*/*' });
    assert.equal(options.redirect, 'manual');
    return response('{}', 200, { 'Set-Cookie': 'secret=1', Location: 'https://elsewhere.invalid' });
  };
  const r = await exodusProxy(
    request('/exodus/api/status?url=https://evil.invalid', {
      headers: { Cookie: 'private=1', Authorization: 'Bearer private' }
    }),
    fetcher
  );
  assert.equal(r.status, 200);
  assert.equal(r.headers.get('Set-Cookie'), null);
  assert.equal(r.headers.get('Location'), null);
  assert.equal(r.headers.get('Cache-Control'), 'no-store');
  for (const path of ['/', '/demo/', '/exodus-other'])
    assert.equal(await exodusProxy(request(path), fetcher), null);
  for (const path of ['/exodus//elsewhere', '/exodus/%61ssets/client.js', '/exodus/api/unknown'])
    assert.equal((await exodusProxy(request(path), fetcher)).status, 404);
  assert.equal(
    (await exodusProxy(new Request('https://dao.netareborn.com/exodus/'), fetcher)).status,
    404
  );
  assert.equal(calls, 1);
});
test('only same-origin bounded JSON registrations reach the API unchanged', async () => {
  let calls = 0;
  const payload = JSON.stringify({ signed: 'synthetic fixture' });
  const fetcher = async (url, options) => {
    calls++;
    assert.equal(url, EXODUS_ORIGIN + '/exodus/api/register');
    assert.equal(new TextDecoder().decode(options.body), payload);
    assert.deepEqual(options.headers, {
      Accept: '*/*',
      Origin: 'https://cosmoot.com',
      'Content-Type': 'application/json'
    });
    return response('{"error":"fixture rejected"}', 409);
  };
  const options = {
    method: 'POST',
    headers: {
      Origin: 'https://cosmoot.com',
      'Content-Type': 'application/json',
      Cookie: 'private=1'
    },
    body: payload
  };
  assert.equal((await exodusProxy(request('/exodus/api/register', options), fetcher)).status, 409);
  for (const origin of ['https://evil.invalid', 'null', 'https://dao.netareborn.com'])
    assert.equal(
      (
        await exodusProxy(
          request('/exodus/api/register', {
            ...options,
            headers: { ...options.headers, Origin: origin }
          }),
          fetcher
        )
      ).status,
      403
    );
  assert.equal(
    (
      await exodusProxy(
        request('/exodus/api/register', { ...options, body: 'x'.repeat(12001) }),
        fetcher
      )
    ).status,
    413
  );
  assert.equal(
    (
      await exodusProxy(
        request('/exodus/api/register', {
          ...options,
          headers: { Origin: 'https://cosmoot.com', 'Content-Type': 'text/plain' }
        }),
        fetcher
      )
    ).status,
    415
  );
  for (const method of ['POST', 'DELETE', 'OPTIONS'])
    assert.equal(
      (await exodusProxy(request('/exodus/api/status', { method }), fetcher)).status,
      405
    );
  assert.equal(calls, 1);
});
test('upstream failures, login pages, redirects and excessive streams fail closed', async () => {
  for (const fixture of [
    new Response('login'),
    response('{}', 302),
    response('<html>login</html>', 200, { 'Content-Type': 'text/html' }),
    response('x'.repeat(4 * 1024 * 1024 + 1))
  ]) {
    const r = await exodusProxy(request('/exodus/api/status'), async () => fixture);
    assert.equal(r.status, 503);
    assert.match((await r.json()).error, /check its status/);
  }
});
test('canonical redirect and HEAD do not return a response body', async () => {
  const redirect = await exodusProxy(request('/exodus?from=bookmark'));
  assert.equal(redirect.status, 308);
  assert.equal(redirect.headers.get('Location'), '/exodus/?from=bookmark');
  const head = await exodusProxy(request('/exodus/', { method: 'HEAD' }), async () =>
    response(null)
  );
  assert.equal(head.status, 200);
  assert.equal(await head.text(), '');
});

test('testnet page and APIs retain exact routing and origin protection', async () => {
  const fetcher = async () => response();
  for (const path of [
    'testnet',
    'testnet/',
    ...['status', 'snapshot', 'observations', 'eligibility', 'registration'].map(
      (p) => 'api/testnet/' + p
    )
  ]) {
    assert.equal((await exodusProxy(request('/exodus/' + path), fetcher)).status, 200);
  }
  assert.equal((await exodusProxy(request('/exodus/api/testnet/unknown'), fetcher)).status, 404);
  for (const origin of ['https://cosmoot.com', 'https://foreign.invalid']) {
    const result = await exodusProxy(
      request('/exodus/api/testnet/register', {
        method: 'POST',
        headers: { Origin: origin, 'Content-Type': 'application/json' },
        body: '{}'
      }),
      fetcher
    );
    assert.equal(result.status, origin === 'https://cosmoot.com' ? 200 : 403);
  }
});

test('only the snapshot download has the bounded eight MiB response allowance', async () => {
  const result = await exodusProxy(request('/exodus/api/testnet/observations'), async () =>
    response('x'.repeat(4 * 1024 * 1024 + 1))
  );
  assert.equal(result.status, 200);
  const oversized = await exodusProxy(request('/exodus/api/testnet/observations'), async () =>
    response('x'.repeat(8 * 1024 * 1024 + 1))
  );
  assert.equal(oversized.status, 503);
});
