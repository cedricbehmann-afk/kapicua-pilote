// Toutes les pages servies sur l'adresse technique kapicua-pilote.pages.dev passent
// sur le domaine kapicua.company (sites pilotes compris). Les aperçus de branche
// (apercu.kapicua-pilote.pages.dev, etc.) ne sont pas touchés.
// Domaines propres des clients : le domaine sert directement le dossier du client.
const DOMAINES_CLIENTS = {
  "changecaraibes-sbh.com": "/change-caraibes",
};

export async function onRequest(ctx) {
  const url = new URL(ctx.request.url);
  const hote = url.hostname.replace(/^www\./, "");
  const dossier = DOMAINES_CLIENTS[hote];
  if (dossier) {
    if (url.hostname !== hote) { url.hostname = hote; return Response.redirect(url.toString(), 301); }
    // Polices partagées : servies telles quelles.
    if (!/^\/fonts-/.test(url.pathname) && !url.pathname.startsWith(dossier + "/")) {
      url.pathname = dossier + url.pathname;
      return ctx.env.ASSETS.fetch(new Request(url.toString(), ctx.request));
    }
  }
  // Seulement la navigation (GET/HEAD) : les appels d'API et webhooks (POST…) restent servis tels quels.
  const nav = ctx.request.method === "GET" || ctx.request.method === "HEAD";
  if (url.hostname === "kapicua-pilote.pages.dev" && nav && !url.pathname.includes("/api/")) {
    url.hostname = "kapicua.company";
    return Response.redirect(url.toString(), 301);
  }
  return ctx.next();
}
