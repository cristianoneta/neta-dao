// Only this reviewed public application may receive Exodus requests.
export const EXODUS_ORIGIN = 'https://neta-next-chapter-c7k4.cristiano-neta.chatgpt.site';
export const EXODUS_MARKER = 'migration-v1';
const publicOrigin = 'https://cosmoot.com';
const requestLimit = 12000;
const responseLimit = 4 * 1024 * 1024;
const headers = {
  'Cache-Control': 'no-store',
  'X-Content-Type-Options': 'nosniff',
  'X-Robots-Tag': 'noindex, nofollow, noarchive',
  'X-Frame-Options': 'DENY',
  'Referrer-Policy': 'no-referrer',
  'Permissions-Policy': 'camera=(), microphone=(), geolocation=()',
  'Content-Security-Policy':
    "default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; connect-src 'self'; font-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'self'; object-src 'none'"
};
const allowedPath =
  /^\/exodus\/(?:|migration\/?|vision\/?|tokenomics\/?|roadmap\/?|faq\/?|testnet\/?|robots\.txt|assets\/(?:home|migration|vision|tokenomics|roadmap|faq)\.webp|assets\/(?:neta-token\.png|site\.css|client\.js)|api\/(?:status|eligibility|registration|register|testnet\/(?:status|snapshot|observations|eligibility|registration|register)))$/;
const failure = (request, status, message) =>
  new Response(request.method === 'HEAD' ? null : JSON.stringify({ error: message }), {
    status,
    headers: { ...headers, 'Content-Type': 'application/json; charset=utf-8' }
  });
async function boundedBody(body, maximum) {
  const reader = body?.getReader();
  if (!reader) return new Uint8Array();
  const chunks = [];
  let size = 0;
  while (true) {
    const { done, value } = await reader.read();
    if (done) break;
    size += value.length;
    if (size > maximum) {
      await reader.cancel();
      throw Error('Body limit exceeded.');
    }
    chunks.push(value);
  }
  const bytes = new Uint8Array(size);
  let offset = 0;
  for (const chunk of chunks) {
    bytes.set(chunk, offset);
    offset += chunk.length;
  }
  return bytes;
}
export async function exodusProxy(request, fetcher = fetch) {
  const url = new URL(request.url);
  const maximumResponse =
    url.pathname === '/exodus/api/testnet/observations' ? 8 * 1024 * 1024 : responseLimit;
  if (url.pathname !== '/exodus' && !url.pathname.startsWith('/exodus/')) return null;
  if (url.origin !== publicOrigin) return failure(request, 404, 'Not found.');
  const write =
    request.method === 'POST' &&
    ['/exodus/api/register', '/exodus/api/testnet/register'].includes(url.pathname);
  if (!['GET', 'HEAD'].includes(request.method) && !write)
    return failure(request, 405, 'Method not allowed.');
  if (url.search.length > 4096) return failure(request, 400, 'Query is too long.');
  if (url.pathname === '/exodus')
    return new Response(null, {
      status: 308,
      headers: { ...headers, Location: '/exodus/' + url.search }
    });
  if (!allowedPath.test(url.pathname)) return failure(request, 404, 'Not found.');
  const forwardHeaders = { Accept: '*/*' };
  let body;
  if (write) {
    if (request.headers.get('Origin') !== publicOrigin)
      return failure(request, 403, 'Use the registration form on this website.');
    if (request.headers.get('Content-Type')?.split(';')[0].trim() !== 'application/json')
      return failure(request, 415, 'JSON is required.');
    if (Number(request.headers.get('Content-Length')) > requestLimit)
      return failure(request, 413, 'Registration is too large.');
    try {
      body = await boundedBody(request.body, requestLimit);
    } catch {
      return failure(request, 413, 'Registration is too large or could not be read.');
    }
    forwardHeaders.Origin = publicOrigin;
    forwardHeaders['Content-Type'] = 'application/json';
  }
  const target = new URL(EXODUS_ORIGIN);
  target.pathname = url.pathname;
  target.search = url.search;
  try {
    const upstream = await fetcher(target.href, {
      method: request.method,
      headers: forwardHeaders,
      body,
      redirect: 'manual',
      signal: AbortSignal.timeout(18000),
      cf: { cacheEverything: false, cacheTtl: 0 }
    });
    if (
      ![200, 400, 403, 404, 405, 409, 413, 415, 429, 503].includes(upstream.status) ||
      upstream.headers.get('X-Neta-Exodus') !== EXODUS_MARKER ||
      Number(upstream.headers.get('Content-Length')) > maximumResponse
    ) {
      await upstream.body?.cancel();
      throw Error('Unrecognized application response.');
    }
    const contentType = upstream.headers.get('Content-Type') || 'application/octet-stream';
    if (url.pathname.startsWith('/exodus/api/') && !contentType.startsWith('application/json')) {
      await upstream.body?.cancel();
      throw Error('Unexpected API content.');
    }
    const outputHeaders = {
      ...headers,
      'Content-Type': contentType,
      'X-Neta-Exodus': EXODUS_MARKER
    };
    if (request.method === 'HEAD') {
      await upstream.body?.cancel();
      return new Response(null, { status: upstream.status, headers: outputHeaders });
    }
    return new Response(await boundedBody(upstream.body, maximumResponse), {
      status: upstream.status,
      headers: outputHeaders
    });
  } catch {
    return failure(
      request,
      503,
      'Exodus is temporarily unavailable. A submission may still have been saved; check its status before signing again.'
    );
  }
}
