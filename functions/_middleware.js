import { adresseLangue, traduireEntete } from "../lib/seo-langues.js";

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
    // Preuve de propriété Google Search Console : servie sans redirection, à la racine du domaine. Ne pas supprimer.
    if (hote === "changecaraibes-sbh.com" && url.pathname === "/googlefe5bec1a66687c77.html") {
      return new Response("google-site-verification: googlefe5bec1a66687c77.html", { headers: { "content-type": "text/html; charset=utf-8" } });
    }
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
  // L'accueil est la page de présentation : l'adresse reste kapicua.company, sans /offre/.
  // Ne pas rediriger /offre/ vers / : les navigateurs ont gardé l'ancienne redirection inverse (boucle).
  if (nav && url.pathname === "/") {
    url.pathname = "/offre/";
    return ctx.env.ASSETS.fetch(new Request(url.toString(), { method: ctx.request.method, headers: ctx.request.headers }));
  }
  // Une adresse par langue (/offre/en/, /encargalo/fr/…) : même page, en-tête traduit.
  const l = nav && adresseLangue(url.pathname);
  if (l) {
    if (!l.complet) { url.pathname += "/"; return Response.redirect(url.toString(), 301); }
    url.pathname = l.page;
    const rep = await ctx.env.ASSETS.fetch(new Request(url.toString(), { method: ctx.request.method, headers: ctx.request.headers }));
    return rep.status === 200 && ctx.request.method === "GET" ? traduireEntete(rep, l.page, l.langue) : rep;
  }
  return ctx.next();
}
