// Paiements de l'offre de sites Kapicua (kapicua.company/offre/) — PayPal, en euros.
//   POST /offre/api/pay      { plan?, kind: "deposit" | "balance", lang, ref }  → { ok, approve }
//        plan : "pro" (défaut, 145 + 145 €), "essentiel" (95 + 95 €), "tout" (Tout-en-un, 195 + 195 €), "reseaux" (création des comptes, 75 + 75 €), "mesure" (Sur mesure tout compris, 245 + 245 €)
//   GET  /offre/api/paypal/return?token=…                                → capture, e-mails, retour sur /offre/
//   POST /offre/api/care     { plan?, lang, ref }                        → { ok, approve }
//        plan : "care" (défaut, entretien 25 €/mois), "tout" (Tout-en-un 199 €/mois), "reseaux" (réseaux sociaux 190 €/mois), "mesure" (Sur mesure tout compris 200 €/mois)
//   GET  /offre/api/paypal/care-return?subscription_id=…                 → vérification, e-mails, retour sur /offre/
// Mêmes identifiants PayPal que le reste du site (KAP_PAYPAL_CLIENT_ID / KAP_PAYPAL_SECRET s'ils existent, sinon PAYPAL_CLIENT_ID / PAYPAL_SECRET).
// Aucune donnée de carte n'arrive ici : on ne garde que la référence PayPal, le nom et l'e-mail du payeur.
// E-mails par Resend (RESEND_API_KEY), expéditeur NOTIF_FROM, avis à NOTIF_TO.

const PRICES = { deposit: "145.00", balance: "145.00", care: "25.00" };
// Grille du 09/12/2026 : chaque formule se règle en deux fois (acompte à la commande, solde quand c'est prêt)
const PLANS = { pro: "145.00", essentiel: "95.00", tout: "195.00", reseaux: "75.00", mesure: "245.00" };
// Abonnements mensuels PayPal (sans engagement)
const SUBS = {
  care: { price: "25.00", kind: "care", product: "Kapicua · entretien du site", desc: "Hébergement, sécurité, sauvegardes, modifications et assistance", plan: "Entretien du site · mensuel", planDesc: "Entretien du site Kapicua, 25 € par mois, sans engagement" },
  tout: { price: "199.00", kind: "tout-mois", product: "Kapicua · Tout-en-un", desc: "Site, espace de gestion, réseaux sociaux et entretien", plan: "Tout-en-un · mensuel", planDesc: "Formule Tout-en-un Kapicua, 199 € par mois, sans engagement" },
  mesure: { price: "200.00", kind: "mesure-mois", product: "Kapicua · Sur mesure tout compris", desc: "Site sur mesure ajusté à chaque demande, hébergement, entretien et assistance", plan: "Sur mesure tout compris · mensuel", planDesc: "Formule Sur mesure tout compris Kapicua, 200 € par mois, sans engagement" },
  reseaux: { price: "190.00", kind: "reseaux-mois", product: "Kapicua · réseaux sociaux", desc: "Instagram, Facebook et TikTok : publications et vidéos chaque mois", plan: "Réseaux sociaux · mensuel", planDesc: "Gestion des réseaux sociaux Kapicua, 190 € par mois, sans engagement" },
};
const LANGS = ["fr", "en", "es", "pt", "it", "de"];
const LOCALE = { fr: "fr-FR", en: "en-US", es: "es-ES", pt: "pt-PT", it: "it-IT", de: "de-DE" };
const LABEL = {
  deposit: { fr: "Acompte site internet", en: "Website deposit", es: "Anticipo sitio web", pt: "Sinal do site", it: "Acconto sito web", de: "Anzahlung Website" },
  balance: { fr: "Solde site internet", en: "Website balance", es: "Saldo sitio web", pt: "Saldo do site", it: "Saldo sito web", de: "Restbetrag Website" },
  care: { fr: "Entretien du site (25 €/mois)", en: "Website care plan (€25/month)", es: "Mantenimiento del sitio (25 €/mes)", pt: "Manutenção do site (25 €/mês)", it: "Manutenzione del sito (25 €/mese)", de: "Website-Wartung (25 €/Monat)" },
  "tout-mois": { fr: "Formule Tout-en-un (199 €/mois)", en: "All-in-one plan (€199/month)", es: "Fórmula Todo en uno (199 €/mes)", pt: "Fórmula Tudo em um (199 €/mês)", it: "Formula Tutto in uno (199 €/mese)", de: "Paket Alles in einem (199 €/Monat)" },
  "mesure-mois": { fr: "Formule Sur mesure tout compris (200 €/mois)", en: "Tailor-made all-inclusive plan (€200/month)", es: "Fórmula A medida todo incluido (200 €/mes)", pt: "Fórmula À medida tudo incluído (200 €/mês)", it: "Formula Su misura tutto compreso (200 €/mese)", de: "Paket Maßgeschneidert alles inklusive (200 €/Monat)" },
  "reseaux-mois": { fr: "Réseaux sociaux (190 €/mois)", en: "Social media (€190/month)", es: "Redes sociales (190 €/mes)", pt: "Redes sociais (190 €/mês)", it: "Social media (190 €/mese)", de: "Social Media (190 €/Monat)" },
};
const PLAN_NAME = {
  essentiel: { fr: "site Essentiel", en: "Essential website", es: "sitio Esencial", pt: "site Essencial", it: "sito Essenziale", de: "Website Essenziell" },
  tout: { fr: "formule Tout-en-un", en: "All-in-one plan", es: "fórmula Todo en uno", pt: "fórmula Tudo em um", it: "formula Tutto in uno", de: "Paket Alles in einem" },
  mesure: { fr: "formule Sur mesure tout compris", en: "Tailor-made all-inclusive plan", es: "fórmula A medida todo incluido", pt: "fórmula À medida tudo incluído", it: "formula Su misura tutto compreso", de: "Paket Maßgeschneidert alles inklusive" },
  reseaux: { fr: "création des réseaux sociaux", en: "social media setup", es: "creación de redes sociales", pt: "criação das redes sociais", it: "creazione dei social", de: "Einrichtung Social Media" },
};
const WORD = { deposit: { fr: "Acompte", en: "Deposit", es: "Anticipo", pt: "Sinal", it: "Acconto", de: "Anzahlung" }, balance: { fr: "Solde", en: "Balance", es: "Saldo", pt: "Saldo", it: "Saldo", de: "Restbetrag" } };
// Libellé d'un paiement : "deposit"/"balance" (formule Pro, comme avant), "essentiel-deposit", "tout-balance", "care", "tout-mois"…
function labelOf(kind, lang) {
  if (LABEL[kind]) return LABEL[kind][lang] || LABEL[kind].fr;
  const [plan, step] = String(kind).split("-");
  if (PLAN_NAME[plan] && WORD[step]) return WORD[step][lang] + " " + PLAN_NAME[plan][lang];
  return "Kapicua";
}
const THANKS = {
  fr: { sub: "Paiement bien reçu · Kapicua", hi: "Bonjour", body: (l, a) => "Nous avons bien reçu votre paiement : " + l + ", " + a + ". Merci pour votre confiance.", next: "Nous revenons vers vous très vite pour la suite.", sign: "L'équipe Kapicua · contact@kapicua.company" },
  en: { sub: "Payment received · Kapicua", hi: "Hello", body: (l, a) => "We have received your payment: " + l + ", " + a + ". Thank you for your trust.", next: "We will be in touch very soon for the next steps.", sign: "The Kapicua team · contact@kapicua.company" },
  es: { sub: "Pago recibido · Kapicua", hi: "Hola", body: (l, a) => "Hemos recibido su pago: " + l + ", " + a + ". Gracias por su confianza.", next: "Le escribiremos muy pronto para los próximos pasos.", sign: "El equipo Kapicua · contact@kapicua.company" },
  pt: { sub: "Pagamento recebido · Kapicua", hi: "Olá", body: (l, a) => "Recebemos o seu pagamento: " + l + ", " + a + ". Obrigado pela sua confiança.", next: "Voltaremos ao contacto muito em breve para os próximos passos.", sign: "A equipa Kapicua · contact@kapicua.company" },
  it: { sub: "Pagamento ricevuto · Kapicua", hi: "Buongiorno", body: (l, a) => "Abbiamo ricevuto il suo pagamento: " + l + ", " + a + ". Grazie per la fiducia.", next: "La ricontatteremo molto presto per i prossimi passi.", sign: "Il team Kapicua · contact@kapicua.company" },
  de: { sub: "Zahlung erhalten · Kapicua", hi: "Guten Tag", body: (l, a) => "Wir haben Ihre Zahlung erhalten: " + l + ", " + a + ". Vielen Dank für Ihr Vertrauen.", next: "Wir melden uns sehr bald für die nächsten Schritte.", sign: "Das Kapicua-Team · contact@kapicua.company" },
};

const enc = new TextEncoder();
const now = () => new Date().toISOString();
const hex = (b) => [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, "0")).join("");
const sha256 = async (s) => hex(await crypto.subtle.digest("SHA-256", enc.encode(s)));
const json = (d, s = 200) => new Response(JSON.stringify(d), { status: s, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" } });
const fail = (code, s = 400) => json({ ok: false, error: code }, s);
const esc = (v) => String(v == null ? "" : v).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
const cleanRef = (v) => String(v || "").toLowerCase().replace(/[^a-z0-9-]/g, "").slice(0, 60);
const eur = (v) => Number(v).toFixed(2).replace(".", ",").replace(",00", "") + " €";

const ppId = (env) => env.KAP_PAYPAL_CLIENT_ID || env.PAYPAL_CLIENT_ID;
const ppSecret = (env) => env.KAP_PAYPAL_SECRET || env.PAYPAL_SECRET;
const ppBase = (env) => env.PAYPAL_API || (env.PAYPAL_ENV === "live" ? "https://api-m.paypal.com" : "https://api-m.sandbox.paypal.com");
async function ppToken(env) {
  const r = await fetch(ppBase(env) + "/v1/oauth2/token", {
    method: "POST", headers: { authorization: "Basic " + btoa(ppId(env) + ":" + ppSecret(env)), "content-type": "application/x-www-form-urlencoded" },
    body: "grant_type=client_credentials",
  });
  if (!r.ok) throw new Error("paypal_auth " + r.status);
  return (await r.json()).access_token;
}
async function pp(env, token, path, method = "GET", bodyObj, extra = {}) {
  const r = await fetch(ppBase(env) + path, { method, headers: { authorization: "Bearer " + token, "content-type": "application/json", ...extra }, body: bodyObj ? JSON.stringify(bodyObj) : undefined });
  let data = null; try { data = await r.json(); } catch (e) {}
  return { status: r.status, ok: r.ok, data };
}
const approveLink = (d) => ((d && d.links) || []).find((l) => l.rel === "approve" || l.rel === "payer-action");

async function ensure(db) {
  await db.batch([
    db.prepare(`CREATE TABLE IF NOT EXISTS kap_payments (pp_id TEXT PRIMARY KEY, kind TEXT NOT NULL, ref TEXT NOT NULL DEFAULT '', lang TEXT NOT NULL DEFAULT 'fr',
      amount TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'created', capture_id TEXT, payer_name TEXT, payer_email TEXT, created_at TEXT NOT NULL, paid_at TEXT)`),
    db.prepare("CREATE TABLE IF NOT EXISTS kap_settings (k TEXT PRIMARY KEY, v TEXT, updated_at TEXT)"),
    db.prepare("CREATE TABLE IF NOT EXISTS kap_limits (k TEXT PRIMARY KEY, n INTEGER NOT NULL, reset_at INTEGER NOT NULL)"),
  ]);
}
async function limited(db, key, max, windowSec) {
  const t = Date.now();
  const r = await db.prepare("SELECT n, reset_at FROM kap_limits WHERE k = ?").bind(key).first();
  if (!r || r.reset_at < t) { await db.prepare("INSERT INTO kap_limits (k, n, reset_at) VALUES (?, 1, ?) ON CONFLICT(k) DO UPDATE SET n = 1, reset_at = excluded.reset_at").bind(key, t + windowSec * 1000).run(); return false; }
  if (r.n >= max) return true;
  await db.prepare("UPDATE kap_limits SET n = n + 1 WHERE k = ?").bind(key).run();
  return false;
}

async function sendMail(env, to, subject, text, html) {
  if (!env.RESEND_API_KEY || !to) return { ok: false, detail: "pas d'e-mail" };
  const from = env.NOTIF_FROM || "demandes@kapicua.company";
  const r = await fetch((env.RESEND_API || "https://api.resend.com") + "/emails", {
    method: "POST", headers: { authorization: "Bearer " + env.RESEND_API_KEY, "content-type": "application/json" },
    body: JSON.stringify({ from: from.includes("<") ? from : "Kapicua <" + from + ">", to: [to], reply_to: "contact@kapicua.company", subject, text, html }),
  });
  return r.ok ? { ok: true } : { ok: false, detail: "resend " + r.status };
}
async function notify(env, row) {
  const label = labelOf(row.kind, "fr"), amount = eur(row.amount);
  const lines = ["Paiement Kapicua reçu : " + label + " · " + amount, "", "Payeur : " + (row.payer_name || "—") + " · " + (row.payer_email || "—"),
    "Site concerné : " + (row.ref || "non précisé"), "Référence PayPal : " + (row.capture_id || row.pp_id), "Date : " + now()];
  await sendMail(env, env.NOTIF_TO || "cedric.behmann@assistant-rabe.com", "💶 " + label + " · " + amount + (row.ref ? " · " + row.ref : ""), lines.join("\n"),
    '<div style="font-family:Arial,sans-serif;font-size:14px;line-height:1.6">' + lines.map(esc).join("<br>") + "</div>").catch(() => {});
  if (row.payer_email) {
    const T = THANKS[LANGS.includes(row.lang) ? row.lang : "fr"], l = labelOf(row.kind, LANGS.includes(row.lang) ? row.lang : "fr");
    const first = String(row.payer_name || "").split(/\s+/)[0];
    const text = [T.hi + (first ? " " + first : "") + ",", "", T.body(l, amount), T.next, "", T.sign].join("\n");
    const html = '<div style="font-family:Georgia,serif;font-size:24px;letter-spacing:.18em;text-transform:uppercase;margin:0 0 22px">Kapicua</div>' +
      '<div style="font-family:Arial,sans-serif;font-size:15px;line-height:1.6;color:#111;max-width:560px"><p>' + esc(T.hi + (first ? " " + first : "") + ",") + "</p><p>" + esc(T.body(l, amount)) + "</p><p>" + esc(T.next) + '</p><p style="color:#8d8d8d;font-size:12px">' + esc(T.sign) + "</p></div>";
    await sendMail(env, row.payer_email, T.sub, text, html).catch(() => {});
  }
}

// Plan PayPal d'un abonnement mensuel, créé une seule fois (produit + plan mensuel en euros)
async function subPlan(env, db, token, id) {
  const S = SUBS[id];
  const key = id === "care" ? "care_plan_" + S.price : "sub_plan_" + id + "_" + S.price;
  const r = await db.prepare("SELECT v FROM kap_settings WHERE k = ?").bind(key).first();
  if (r && r.v) return r.v;
  const prod = await pp(env, token, "/v1/catalogs/products", "POST", { name: S.product, description: S.desc, type: "SERVICE" }, { "PayPal-Request-Id": id === "care" ? "kap-care-product" : "kap-" + id + "-product" });
  if (!prod.ok || !prod.data || !prod.data.id) throw new Error("paypal_product " + prod.status);
  const plan = await pp(env, token, "/v1/billing/plans", "POST", {
    product_id: prod.data.id, name: S.plan, description: S.planDesc, status: "ACTIVE",
    billing_cycles: [{ frequency: { interval_unit: "MONTH", interval_count: 1 }, tenure_type: "REGULAR", sequence: 1, total_cycles: 0, pricing_scheme: { fixed_price: { value: S.price, currency_code: "EUR" } } }],
    payment_preferences: { auto_bill_outstanding: true, payment_failure_threshold: 2 },
  }, { "PayPal-Request-Id": id === "care" ? "kap-care-plan-" + S.price : "kap-" + id + "-plan-" + S.price });
  if (!plan.ok || !plan.data || !plan.data.id) throw new Error("paypal_plan " + plan.status);
  await db.prepare("INSERT INTO kap_settings (k, v, updated_at) VALUES (?, ?, ?) ON CONFLICT(k) DO UPDATE SET v = excluded.v, updated_at = excluded.updated_at").bind(key, plan.data.id, now()).run();
  return plan.data.id;
}

export async function onRequest(ctx) {
  const { request: req, env, params } = ctx;
  const db = env.DB;
  const url = new URL(req.url);
  const path = (Array.isArray(params.path) ? params.path : [params.path]).filter(Boolean).join("/");
  const method = req.method;
  const back = (q) => Response.redirect(url.origin + "/offre/?" + q + "#tarifs", 302);
  if (!db) return fail("not_configured", 503);
  if (method !== "GET") {
    const origin = req.headers.get("origin");
    if (!origin || new URL(origin).host !== url.host) return fail("bad_origin", 403);
  }
  try {
    await ensure(db);
    const ip = (await sha256("kap:" + (req.headers.get("cf-connecting-ip") || "local"))).slice(0, 24);
    let b = null;
    if (method === "POST") { try { b = await req.json(); } catch (e) { return fail("bad_request"); } if (!b || typeof b !== "object") return fail("bad_request"); }
    const lang = b && LANGS.includes(b.lang) ? b.lang : "fr";
    const ref = cleanRef(b && b.ref);

    if (path === "pay" && method === "POST") {
      const kind = b.kind === "balance" ? "balance" : b.kind === "deposit" ? "deposit" : "";
      if (!kind) return fail("bad_kind");
      const plan = b.plan == null || b.plan === "" ? "pro" : String(b.plan);
      if (!PLANS[plan]) return fail("bad_plan");
      const pk = plan === "pro" ? kind : plan + "-" + kind, value = PLANS[plan];
      if (!ppId(env) || !ppSecret(env)) return fail("paypal_off", 503);
      if (await limited(db, "pay:" + ip, 12, 3600)) return fail("too_many", 429);
      const token = await ppToken(env);
      const r = await pp(env, token, "/v2/checkout/orders", "POST", {
        intent: "CAPTURE",
        purchase_units: [{ reference_id: pk, custom_id: ("KAP-" + pk + (ref ? "-" + ref : "")).slice(0, 120), description: "Kapicua · " + labelOf(pk, lang) + (ref ? " · " + ref : ""),
          soft_descriptor: "KAPICUA", amount: { currency_code: "EUR", value } }],
        application_context: { brand_name: "Kapicua", locale: LOCALE[lang], shipping_preference: "NO_SHIPPING", user_action: "PAY_NOW",
          return_url: url.origin + "/offre/api/paypal/return", cancel_url: url.origin + "/offre/?paiement=annule#tarifs" },
      });
      const link = approveLink(r.data);
      if (!r.ok || !r.data || !r.data.id || !link) return fail("paypal_error", 502);
      await db.prepare("INSERT INTO kap_payments (pp_id, kind, ref, lang, amount, status, created_at) VALUES (?, ?, ?, ?, ?, 'created', ?)").bind(r.data.id, pk, ref, lang, value, now()).run();
      return json({ ok: true, approve: link.href });
    }

    if (path === "paypal/return" && method === "GET") {
      const tok = String(url.searchParams.get("token") || "").slice(0, 64);
      const row = tok ? await db.prepare("SELECT * FROM kap_payments WHERE pp_id = ?").bind(tok).first() : null;
      if (!row) return back("paiement=erreur");
      if (row.status === "paid") return back("paiement=ok&type=" + row.kind);
      const token = await ppToken(env);
      let r = await pp(env, token, "/v2/checkout/orders/" + encodeURIComponent(tok) + "/capture", "POST", {}, { "PayPal-Request-Id": "kapcap-" + tok });
      if (!r.ok) r = await pp(env, token, "/v2/checkout/orders/" + encodeURIComponent(tok));
      const d = r.data || {};
      const cap = ((((d.purchase_units || [])[0] || {}).payments || {}).captures || [])[0];
      if (!cap || cap.status !== "COMPLETED") return back("paiement=attente");
      if ((cap.amount || {}).currency_code !== "EUR" || Number(cap.amount.value) + 0.001 < Number(row.amount)) return back("paiement=erreur");
      const p = d.payer || {}, name = [(p.name || {}).given_name, (p.name || {}).surname].filter(Boolean).join(" ");
      const upd = await db.prepare("UPDATE kap_payments SET status = 'paid', capture_id = ?, payer_name = ?, payer_email = ?, paid_at = ? WHERE pp_id = ? AND status != 'paid'")
        .bind(cap.id, name.slice(0, 120), String(p.email_address || "").slice(0, 200), now(), tok).run();
      if (upd.meta && upd.meta.changes) {
        const fresh = await db.prepare("SELECT * FROM kap_payments WHERE pp_id = ?").bind(tok).first();
        const job = notify(env, fresh);
        if (ctx.waitUntil) ctx.waitUntil(job); else await job;
      }
      return back("paiement=ok&type=" + row.kind);
    }

    if (path === "care" && method === "POST") {
      if (!ppId(env) || !ppSecret(env)) return fail("paypal_off", 503);
      if (await limited(db, "care:" + ip, 8, 3600)) return fail("too_many", 429);
      if (b.plan != null && b.plan !== "" && !SUBS[String(b.plan)]) return fail("bad_plan");
      const token = await ppToken(env);
      const sid = b.plan == null || b.plan === "" ? "care" : String(b.plan);
      if (!SUBS[sid]) return fail("bad_plan");
      const S = SUBS[sid];
      const plan = await subPlan(env, db, token, sid);
      const r = await pp(env, token, "/v1/billing/subscriptions", "POST", {
        plan_id: plan, custom_id: ("KAP-" + S.kind + (ref ? "-" + ref : "")).slice(0, 120),
        application_context: { brand_name: "Kapicua", locale: LOCALE[lang], shipping_preference: "NO_SHIPPING", user_action: "SUBSCRIBE_NOW",
          return_url: url.origin + "/offre/api/paypal/care-return", cancel_url: url.origin + "/offre/?paiement=annule#tarifs" },
      });
      const link = approveLink(r.data);
      if (!r.ok || !r.data || !r.data.id || !link) return fail("paypal_error", 502);
      await db.prepare("INSERT INTO kap_payments (pp_id, kind, ref, lang, amount, status, created_at) VALUES (?, ?, ?, ?, ?, 'created', ?)").bind(r.data.id, S.kind, ref, lang, S.price, now()).run();
      return json({ ok: true, approve: link.href });
    }

    if (path === "paypal/care-return" && method === "GET") {
      const sid = String(url.searchParams.get("subscription_id") || "").slice(0, 64);
      const row = /^I-[A-Z0-9]{6,40}$/.test(sid) ? await db.prepare("SELECT * FROM kap_payments WHERE pp_id = ?").bind(sid).first() : null;
      if (!row) return back("paiement=erreur");
      if (row.status === "paid") return back("paiement=ok&type=" + row.kind);
      const r = await pp(env, await ppToken(env), "/v1/billing/subscriptions/" + encodeURIComponent(sid));
      const s = r.data || {};
      if (!r.ok || !["ACTIVE", "APPROVED"].includes(s.status)) return back("paiement=attente");
      const sub = s.subscriber || {}, name = [(sub.name || {}).given_name, (sub.name || {}).surname].filter(Boolean).join(" ");
      const upd = await db.prepare("UPDATE kap_payments SET status = 'paid', capture_id = ?, payer_name = ?, payer_email = ?, paid_at = ? WHERE pp_id = ? AND status != 'paid'")
        .bind(sid, name.slice(0, 120), String(sub.email_address || "").slice(0, 200), now(), sid).run();
      if (upd.meta && upd.meta.changes) {
        const fresh = await db.prepare("SELECT * FROM kap_payments WHERE pp_id = ?").bind(sid).first();
        const job = notify(env, fresh);
        if (ctx.waitUntil) ctx.waitUntil(job); else await job;
      }
      return back("paiement=ok&type=" + row.kind);
    }

    return fail("not_found", 404);
  } catch (e) {
    if (method === "GET") return back("paiement=erreur");
    return fail("server_error", 500);
  }
}
