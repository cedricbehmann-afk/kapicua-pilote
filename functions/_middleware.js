// Toutes les pages servies sur l'adresse technique kapicua-pilote.pages.dev passent
// sur le domaine kapicua.company (sites pilotes compris). Les aperçus de branche
// (apercu.kapicua-pilote.pages.dev, etc.) ne sont pas touchés.
export async function onRequest(ctx) {
  const url = new URL(ctx.request.url);
  // Seulement la navigation (GET/HEAD) : les appels d'API et webhooks (POST…) restent servis tels quels.
  const nav = ctx.request.method === "GET" || ctx.request.method === "HEAD";
  if (url.hostname === "kapicua-pilote.pages.dev" && nav && !url.pathname.includes("/api/")) {
    url.hostname = "kapicua.company";
    return Response.redirect(url.toString(), 301);
  }
  return ctx.next();
}
