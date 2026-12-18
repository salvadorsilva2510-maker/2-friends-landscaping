// Only Cloudflare Pages can invoke the bound, non-public email Worker.
export async function onRequest({request, env}) {
  const json = (status, error) => Response.json({ok:false,error}, {status,headers:{'Cache-Control':'no-store'}});
  if (request.method !== 'POST') return json(405,'Please submit the estimate form.');
  const origin = request.headers.get('Origin');
  if (origin !== new URL(request.url).origin) return json(403,'Please submit from our website.');
  if (!env.ESTIMATE_MAILER) return json(503,'The form is temporarily unavailable. Please call or email us.');
  try {
    return await env.ESTIMATE_MAILER.fetch(request);
  } catch {
    return json(503,'We could not send your request. Please try again or contact us directly.');
  }
}
