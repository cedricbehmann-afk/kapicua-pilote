// Encárgalo — commandes, paiements (PayPal + virement RD), suivi client « Mi pedido » et tableau de bord.
// Base D1 liée sous le nom DB (kapicua-comptes). Les tables enc_* se créent toutes seules (voir schema-encargalo.sql).
//
// Réglages Cloudflare Pages > Settings > Variables and Secrets (à poser en Production ET en Preview) :
//   PAYPAL_CLIENT_ID, PAYPAL_SECRET (secrets), PAYPAL_WEBHOOK_ID, PAYPAL_ENV = "live" (sinon sandbox)
//   ENC_BANK_INFO        coordonnées de virement montrées au client une fois le prix confirmé
//   ENC_PAYPAL_FEE_PCT   optionnel, ex. 0.054 pour répercuter les frais PayPal (défaut 0)
//   SERPER_KEY           secret, active le comparateur en direct (serper.dev, prioritaire). SERPAPI_KEY (serpapi.com) en secours.
//                        Sans aucune clé, chaque recherche devient une « cotización express ».
//   E-mails, par ordre de priorité :
//     1. Gmail (API Gmail, compte Google Workspace) : GMAIL_CLIENT_ID, GMAIL_CLIENT_SECRET, GMAIL_REFRESH_TOKEN (secrets), GMAIL_FROM optionnel
//     2. Resend : RESEND_API_KEY (+ ENC_MAIL_FROM)
//     3. Cloudflare Email Service (CF_EMAIL_TOKEN + CF_ACCOUNT_ID) — sur le forfait gratuit, seulement vers ta propre adresse
// Aucune donnée de carte n'arrive ici : PayPal encaisse chez lui, on ne garde que la référence PayPal.
// La photo d'un reçu de virement est effacée dès qu'elle est validée ou refusée.
import { CATALOG } from "../../../lib/encargalo-catalog.js";

// rate : vente BCRD ~61,65 (03/12/2026) + ~1 % de marge de change. Service : 10 % jusqu'à 300 US$ d'article, 6,5 % au-delà, minimum RD$350.
const CFG = { rate: 62.5, usTax: 0.07, courierRDPerLb: 215, feePct: 0.10, feeHighPct: 0.065, feeHighFromUSD: 300, feeMin: 350, deMinimis: 200, delivery: 250, deliveryOut: 500 };
// Livraison : « home » = Santo Domingo (RD$250), « province » = reste du pays (RD$500), « pickup » = retrait gratuit
// Codes promo : remise en % sur la ligne de frais (envoi + service + livraison), jamais sur l'article. Même liste dans public/encargalo/index.html.
const PROMOS = { ANITA05: 0.05 };
// Puntos Encárgalo (façon Amex) : on gagne des points sur la ligne de frais réellement payée (envoi + service + livraison, jamais l'article),
// 0,1 point par peso (compte ou membre du Club). 1 point = RD$1 à l'échange :
//  - commande dont tous les articles sont au catalogue (packs, « Nuestra selección ») : les points peuvent payer tout le total ;
//  - autre commande : les points ne paient que la ligne de frais.
// Les points expirent après 12 mois sans activité (ni gain ni échange).
// Le Club : abonnement PayPal mensuel (carte ou compte PayPal) → 4 commandes par mois sans frais de service Encárgalo
// (l'envoi à la livre reste payé), et livraison à Santo Domingo offerte quand la commande est payée avec des points.
const PTS = { earn: 0.1, earnClub: 0.1, idleDays: 365 };
const CLUB = { usd: "8.00", rd: 500, name: "Encárgalo Club", freeOrders: 4 };
// Catalogue de récompenses : des objectifs que les clients dominicains aiment par-dessus tout, échangeables 100 % en points.
// Le prix en points = le prix réel tout compris (article + taxe boutique + envoi + service + livraison) : un échange ne coûte jamais rien.
const AZ = (q) => "https://www.amazon.com/s?k=" + encodeURIComponent(q);
const REWARDS = [
  { id: "knicks", url: AZ("Mitchell & Ness New York Knicks team arch snapback"), price: 35, lb: 0.6, img: "/encargalo/packs/casquette-knicks.jpg?v=1", cat: "moda", n: { es: "Gorra Mitchell & Ness New York Knicks", fr: "Casquette Mitchell & Ness New York Knicks", en: "Mitchell & Ness New York Knicks cap" } },
  { id: "laneige", url: AZ("Laneige Lip Sleeping Mask"), price: 20, lb: 0.5, img: "/encargalo/packs/laneige-mask.jpg?v=2", cat: "belleza", n: { es: "Laneige Lip Sleeping Mask", fr: "Laneige Lip Sleeping Mask", en: "Laneige Lip Sleeping Mask" } },
  { id: "marshall", url: AZ("Marshall Kilburn II portable Bluetooth speaker"), price: 230, lb: 7, img: "/encargalo/packs/marshall.jpg?v=1", cat: "tech", n: { es: "Bocina Marshall Kilburn II", fr: "Enceinte Marshall Kilburn II", en: "Marshall Kilburn II speaker" } },
  { id: "missdior", url: AZ("Miss Dior Absolutely Blooming eau de parfum 3.4 oz"), price: 150, lb: 1.2, img: "/encargalo/packs/miss-dior.jpg?v=1", cat: "belleza", n: { es: "Perfume Miss Dior Absolutely Blooming 100 ml", fr: "Parfum Miss Dior Absolutely Blooming 100 ml", en: "Miss Dior Absolutely Blooming perfume 3.4 oz" } },
  { id: "coach", url: "https://www.coach.com/products/mollie-tote-bag-in-signature-canvas/CV967.html", price: 140, lb: 2.5, img: "/encargalo/packs/coach.jpg?v=1", cat: "moda", n: { es: "Cartera Coach Mollie Tote Signature", fr: "Sac Coach Mollie Tote Signature", en: "Coach Mollie Tote in Signature canvas" } },
  { id: "oneblade", url: AZ("Philips Norelco OneBlade face + body QP2834"), price: 35, lb: 1, img: "/encargalo/packs/oneblade.jpg?v=2", cat: "el", n: { es: "Philips OneBlade cara y cuerpo", fr: "Philips OneBlade visage et corps", en: "Philips OneBlade face + body" } },
  { id: "stanley", url: AZ("Stanley Quencher H2.0 40 oz"), price: 43, lb: 2.3, img: "/encargalo/packs/stanley.jpg?v=2", cat: "hogar", n: { es: "Vaso Stanley Quencher 40 oz", fr: "Gobelet Stanley Quencher 40 oz", en: "Stanley Quencher 40 oz" } },
  { id: "levis", url: "https://www.amazon.com/s?k=Levi%27s+501+Original+women%27s+jeans+ecru", price: 60, lb: 1.5, img: "/encargalo/packs/sel-levis.jpg?v=1", cat: "moda", n: { es: "Jeans Levi's 501 Original", fr: "Jean Levi's 501 Original", en: "Levi's 501 Original jeans" } },
  { id: "gshock", url: AZ("Casio G-Shock DW5600"), price: 65, lb: 0.7, img: "/encargalo/packs/gshock.jpg?v=1", cat: "el", n: { es: "Reloj Casio G-Shock", fr: "Montre Casio G-Shock", en: "Casio G-Shock watch" } },
  { id: "airpods", url: AZ("Apple AirPods 4"), price: 99, lb: 1, img: "/encargalo/packs/airpods.jpg?v=1", cat: "tech", n: { es: "Apple AirPods 4", fr: "Apple AirPods 4", en: "Apple AirPods 4" } },
  { id: "af1", url: "https://www.nike.com/t/air-force-1-07-mens-shoes-jBrhbr/CW2288-111", price: 115, lb: 3, img: "/encargalo/packs/sel-af1.jpg?v=1", cat: "moda", n: { es: "Nike Air Force 1 '07", fr: "Nike Air Force 1 '07", en: "Nike Air Force 1 '07" } },
];
// Poids : au moins celui du catalogue quand l'article y figure (même règle que les commandes à prix connu)
const rewardLb = (r) => Math.max(r.lb, (CATALOG[r.url] && CATALOG[r.url].lb) || 0);
const rewardCost = (r, delivery) => quote(r.price, 1, rewardLb(r), delFee(delivery)).total;
const rewardsView = () => REWARDS.map((r) => ({ id: r.id, n: r.n, img: r.img, cat: r.cat, price: r.price, cost: rewardCost(r, "home"), costPickup: rewardCost(r, "pickup"), costProvince: rewardCost(r, "province") }))
  .sort((a, b) => a.cost - b.cost);
const promoCode = (v) => { const k = String(v || "").toUpperCase().replace(/[^A-Z0-9]/g, "").slice(0, 20); return PROMOS[k] ? k : ""; };
const promoNote = (k) => (k ? "Código " + k + " · −" + Math.round(PROMOS[k] * 100) + " % en los gastos" : "");
const delMode = (v) => (v === "pickup" || v === "province" ? v : "home");
const delFee = (m) => (m === "home" ? CFG.delivery : m === "province" ? CFG.deliveryOut : 0);
function serviceFee(goods) {
  const cut = CFG.feeHighFromUSD * (1 + CFG.usTax) * CFG.rate;
  return Math.max(CFG.feeMin, Math.min(goods, cut) * CFG.feePct + Math.max(0, goods - cut) * CFG.feeHighPct);
}
const STEPS = ["received", "paid", "purchased", "miami", "santo_domingo", "ready", "delivered"];
const ALL = [...STEPS, "cancelled"];
const LANGS = ["es", "fr", "en"];
const WA = "18098778484";
const MIAMI = {
  casillero: "EP-194194",
  lines: ["Cedric BEHMANN RAMIREZ (EP-194194)", "2160 NW 135th Ave, EP-194194", "Miami, FL 33182-1930", "USA", "Tel. 786-803-8022"],
  portal: "https://extremepaq.com.do/portal.html",
  sucursal: "Bella Vista (Santo Domingo)",
};

const enc = new TextEncoder();
const hex = (b) => [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, "0")).join("");
const now = () => new Date().toISOString();
const sha256 = async (s) => hex(await crypto.subtle.digest("SHA-256", enc.encode(s)));
const str = (v, max) => (typeof v === "string" ? v.trim().slice(0, max) : "");
const digits = (v) => String(v || "").replace(/\D/g, "");
const json = (d, s = 200, h = {}) => new Response(JSON.stringify(d), { status: s, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store", ...h } });
const fail = (code, s = 400) => json({ ok: false, error: code }, s);
const esc = (v) => String(v == null ? "" : v).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
const validEmail = (e) => /^[^\s@<>"']{1,64}@[^\s@<>"']{1,190}\.[a-zA-Z]{2,}$/.test(e) && e.length <= 254;
const rd = (v) => "RD$" + Math.round(v).toLocaleString("en-US");

/* Total déjà « propre » (entier finissant par 0 ou 5 : 2500, 2005) gardé tel quel ; sinon (2448, 2487,36) centaine inférieure */
  const roundTotal = (x) => { const r = Math.round(x * 100) / 100; return Number.isInteger(r) && r % 5 === 0 ? r : Math.floor(r / 100) * 100; };
  function quote(price, qty, lb, del, off = 0, noFee = false) {
  const sub = price * qty, lbs = Math.max(1, Math.ceil(lb * qty));
  const goods = sub * (1 + CFG.usTax) * CFG.rate, courier = lbs * CFG.courierRDPerLb;
  // noFee : commande d'un membre du Club (4 par mois), sans frais de service Encárgalo
  // off : code promo, −x % sur la ligne de frais affichée (envoi + service + livraison), puis même règle d'arrondi :
  // la remise reste visible même quand l'arrondi aurait absorbé une remise appliquée avant (au profit du client)
  const fee0 = noFee ? 0 : serviceFee(goods), base = roundTotal(goods + courier + fee0 + del);
  const total = off ? roundTotal(base - (base - Math.round(goods)) * off) : base;
  // Total arrondi à la centaine inférieure (au profit du client) ; l'écart est pris sur le service : les lignes tombent juste sur le total
  return { sub, lbs, goods: Math.round(goods), courier: Math.round(courier), fee: total - Math.round(goods) - Math.round(courier) - del, del, total, over: sub > CFG.deMinimis };
}

// ---------- Base ----------
let ready = false;
async function ensure(db) {
  if (ready) return;
  await db.batch([
    db.prepare(`CREATE TABLE IF NOT EXISTS enc_orders (
      seq INTEGER PRIMARY KEY, number TEXT NOT NULL UNIQUE, akey TEXT NOT NULL, lang TEXT NOT NULL DEFAULT 'es',
      name TEXT NOT NULL, whatsapp TEXT NOT NULL, email TEXT NOT NULL DEFAULT '',
      link TEXT NOT NULL DEFAULT '', notes TEXT NOT NULL DEFAULT '', price REAL NOT NULL, qty INTEGER NOT NULL, lb REAL NOT NULL, lbs INTEGER NOT NULL,
      delivery TEXT NOT NULL, address TEXT NOT NULL DEFAULT '',
      goods_rd INTEGER NOT NULL, courier_rd INTEGER NOT NULL, fee_rd INTEGER NOT NULL, delivery_rd INTEGER NOT NULL, total INTEGER NOT NULL, estimate INTEGER NOT NULL, over INTEGER NOT NULL DEFAULT 0,
      status TEXT NOT NULL DEFAULT 'received', confirmed_at TEXT, paid_at TEXT,
      pay_method TEXT NOT NULL DEFAULT '', pay_ref TEXT NOT NULL DEFAULT '', pay_usd TEXT NOT NULL DEFAULT '', receipt_at TEXT,
      tracking TEXT NOT NULL DEFAULT '', admin_note TEXT NOT NULL DEFAULT '', client_msg TEXT NOT NULL DEFAULT '',
      history TEXT NOT NULL DEFAULT '[]', created_at TEXT NOT NULL, updated_at TEXT NOT NULL)`),
    db.prepare("CREATE TABLE IF NOT EXISTS enc_receipts (number TEXT PRIMARY KEY, mime TEXT NOT NULL, b64 TEXT NOT NULL, created_at TEXT NOT NULL)"),
    db.prepare("CREATE TABLE IF NOT EXISTS enc_events (id INTEGER PRIMARY KEY, at TEXT NOT NULL, number TEXT NOT NULL, kind TEXT NOT NULL, detail TEXT NOT NULL DEFAULT '')"),
    db.prepare("CREATE INDEX IF NOT EXISTS enc_ev_at ON enc_events (at)"),
    db.prepare("CREATE INDEX IF NOT EXISTS enc_ord_status ON enc_orders (status, created_at)"),
    db.prepare("CREATE TABLE IF NOT EXISTS attempts (k TEXT PRIMARY KEY, n INTEGER NOT NULL, since INTEGER NOT NULL)"),
    db.prepare("CREATE TABLE IF NOT EXISTS enc_settings (k TEXT PRIMARY KEY, v TEXT NOT NULL, updated_at TEXT NOT NULL)"),
    db.prepare("CREATE TABLE IF NOT EXISTS enc_search_cache (q TEXT PRIMARY KEY, data TEXT NOT NULL, at INTEGER NOT NULL)"),
    db.prepare("CREATE TABLE IF NOT EXISTS enc_searches (id INTEGER PRIMARY KEY, at TEXT NOT NULL, q TEXT NOT NULL, lang TEXT NOT NULL DEFAULT 'es', found INTEGER NOT NULL DEFAULT 0)"),
    db.prepare(`CREATE TABLE IF NOT EXISTS enc_cart (id INTEGER PRIMARY KEY, user_id TEXT NOT NULL, title TEXT NOT NULL, store TEXT NOT NULL DEFAULT '',
      link TEXT NOT NULL DEFAULT '', img TEXT NOT NULL DEFAULT '', notes TEXT NOT NULL DEFAULT '', price REAL NOT NULL, qty INTEGER NOT NULL, lb REAL NOT NULL, added_at TEXT NOT NULL)`),
    db.prepare("CREATE INDEX IF NOT EXISTS enc_cart_user ON enc_cart (user_id)"),
    db.prepare(`CREATE TABLE IF NOT EXISTS enc_cart_state (user_id TEXT PRIMARY KEY, updated_at TEXT NOT NULL, reminded_at TEXT, reminders INTEGER NOT NULL DEFAULT 0,
      optout INTEGER NOT NULL DEFAULT 0, token TEXT NOT NULL DEFAULT '')`),
    db.prepare(`CREATE TABLE IF NOT EXISTS enc_requests (id INTEGER PRIMARY KEY, at TEXT NOT NULL, lang TEXT NOT NULL DEFAULT 'es', q TEXT NOT NULL,
      name TEXT NOT NULL, whatsapp TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'new', answer TEXT NOT NULL DEFAULT '', answered_at TEXT)`),
  ]);
  // Jeton secret d'une cotización express : le client lit sa réponse sur le site (lien « Mi cotización »), sans attendre WhatsApp
  const cols = (await db.prepare("PRAGMA table_info(enc_requests)").all()).results || [];
  if (!cols.some((x) => x.name === "token")) await db.prepare("ALTER TABLE enc_requests ADD COLUMN token TEXT NOT NULL DEFAULT ''").run().catch(() => null);
  // Puntos : commande rattachée à un compte client, points utilisés / gagnés, commande 100 % catalogue (payable en points)
  const oc = ((await db.prepare("PRAGMA table_info(enc_orders)").all()).results || []).map((x) => x.name);
  for (const [k, def] of [["user_id", "TEXT NOT NULL DEFAULT ''"], ["points_used", "INTEGER NOT NULL DEFAULT 0"], ["points_earned", "INTEGER NOT NULL DEFAULT 0"], ["catalog", "INTEGER NOT NULL DEFAULT 0"],
    ["club_free", "INTEGER NOT NULL DEFAULT 0"], ["del_waived", "INTEGER NOT NULL DEFAULT 0"]])
    if (!oc.includes(k)) await db.prepare("ALTER TABLE enc_orders ADD COLUMN " + k + " " + def).run().catch(() => null);
  await db.batch([
    db.prepare(`CREATE TABLE IF NOT EXISTS enc_points (id INTEGER PRIMARY KEY, user_id TEXT NOT NULL, at TEXT NOT NULL, delta INTEGER NOT NULL,
      kind TEXT NOT NULL, number TEXT NOT NULL DEFAULT '', detail TEXT NOT NULL DEFAULT '')`),
    db.prepare("CREATE INDEX IF NOT EXISTS enc_points_user ON enc_points (user_id, at)"),
    db.prepare(`CREATE TABLE IF NOT EXISTS enc_members (user_id TEXT PRIMARY KEY, sub_id TEXT NOT NULL DEFAULT '', status TEXT NOT NULL DEFAULT '',
      since TEXT, paid_until TEXT, checked_at TEXT, updated_at TEXT NOT NULL)`),
  ]);
  ready = true;
}
// Clé du comparateur : variable Cloudflare SERPER_KEY, sinon celle collée dans la page de gestion (table enc_settings)
async function serperKey(db, env) {
  if (env.SERPER_KEY) return String(env.SERPER_KEY);
  const r = await db.prepare("SELECT v FROM enc_settings WHERE k = 'serper'").first().catch(() => null);
  return (r && r.v) || "";
}
// Coordonnées de virement : saisies dans la page de gestion (table enc_settings), sinon variable ENC_BANK_INFO
async function bankInfo(db, env) {
  const r = await db.prepare("SELECT v FROM enc_settings WHERE k = 'bank'").first();
  const v = (r && r.v) || (env.ENC_BANK_INFO ? String(env.ENC_BANK_INFO) : "");
  return v.trim() || null;
}
const event = (db, number, kind, detail = "") => db.prepare("INSERT INTO enc_events (at, number, kind, detail) VALUES (?, ?, ?, ?)").bind(now(), number, kind, String(detail).slice(0, 400)).run();
const getOrder = (db, n) => db.prepare("SELECT * FROM enc_orders WHERE number = ?").bind(n).first();
const normNum = (v) => { const m = /^\s*(?:EN)?[-\s]?(\d{4,7})\s*$/i.exec(String(v || "")); return m ? "EN-" + m[1] : ""; };

async function limited(db, key, max, windowSec) {
  const t = Math.floor(Date.now() / 1000);
  const row = await db.prepare("SELECT n, since FROM attempts WHERE k = ?").bind(key).first();
  if (!row || t - row.since > windowSec) {
    await db.prepare("INSERT INTO attempts (k, n, since) VALUES (?, 1, ?) ON CONFLICT(k) DO UPDATE SET n = 1, since = excluded.since").bind(key, t).run();
    return false;
  }
  if (row.n >= max) return true;
  await db.prepare("UPDATE attempts SET n = n + 1 WHERE k = ?").bind(key).run();
  return false;
}

// ---------- Comparateur « Busca tu producto » ----------
// Prix via SerpApi (Google Shopping) si SERPER_KEY ou SERPAPI_KEY est posée dans Cloudflare ; sinon la recherche devient une
// « cotización express » (table enc_requests) traitée par l'agent ou à la main. Résultats gardés 24 h pour économiser le quota.
const US_STORES = /^(amazon(\.com)?|walmart|best ?buy|target|the home depot|home depot|lowe'?s|macy'?s|nike|adidas|sephora|ulta( beauty)?|apple|samsung|dell|lenovo|hp|gamestop|kohl'?s|nordstrom|old navy|gap|carter'?s|lego|staples|office depot|newegg|b&h( photo.*)?|crocs|skechers|under armour|puma|new balance|bath & body works|victoria'?s secret|walgreens|cvs( pharmacy)?|costco|sam'?s club|bed bath & beyond|wayfair|dick'?s sporting goods|foot locker|jcpenney|marshalls|tj ?maxx|ross|five below|michaels|petsmart|petco|chewy|guitar center|zappos|levi'?s|ralph lauren|tommy hilfiger|calvin klein|coach|michael kors|kate spade|bose|sony|jbl|logitech|anker|microsoft|google store|bh photo video|adorama)$/i;
const USED = /\b(refurbished|renewed|used|pre-?owned|open box|reacondicionad|usad)/i;
const WEIGHTS = [
  [/\b(tv|televisor|monitor|smart tv)\b/i, 25], [/\b(laptop|notebook|macbook|port[aá]til)\b/i, 6], [/\b(ps5|playstation|xbox|nintendo switch|console|consola)\b/i, 9],
  [/\b(tablet|ipad|kindle)\b/i, 2], [/\b(iphone|galaxy|pixel|phone|tel[eé]fono|celular)\b/i, 1.5], [/\b(airpods|earbuds|aud[ií]fonos|headphones|watch|reloj)\b/i, 1],
  [/\b(shoes?|sneakers?|tenis|zapatos?|boots?|botas?)\b/i, 3.5], [/\b(perfume|fragrance|colonia)\b/i, 1.5], [/\b(dress|shirt|t-shirt|camisa|vestido|jeans|pantal[oó]n|hoodie|ropa)\b/i, 1.5],
  [/\b(lego|toy|juguete|doll|mu[nñ]eca)\b/i, 3], [/\b(blender|licuadora|air fryer|freidora|coffee maker|cafetera|microwave)\b/i, 12], [/\b(stanley|tumbler|vaso|termo)\b/i, 2],
];
const estLb = (t) => { for (const [re, lb] of WEIGHTS) if (re.test(t)) return lb; return 2; };
const normQ = (q) => String(q || "").normalize("NFKC").replace(/\s+/g, " ").trim().slice(0, 120);
// Fournisseur de prix : Serper (SERPER_KEY, ~1 US$ les 1 000 recherches, 2 500 offertes) en priorité, sinon SerpApi (SERPAPI_KEY).
// Les deux renvoient Google Shopping ; on ramène tout au même format.
const numPrice = (v) => { if (typeof v === "number") return v; const m = String(v || "").replace(/,/g, "").match(/\d+(\.\d+)?/); return m ? parseFloat(m[0]) : 0; };
async function shop(env, { q, gl, hl, location, num }) {
  const ctl = new AbortController(); const t = setTimeout(() => ctl.abort(), 9000);
  try {
    if (env.SERPER_KEY) {
      const body = { q, gl, hl, num: num || 20 }; if (location) body.location = location;
      const r = await fetch("https://google.serper.dev/shopping", { method: "POST", signal: ctl.signal, headers: { "X-API-KEY": env.SERPER_KEY, "content-type": "application/json" }, body: JSON.stringify(body) });
      if (!r.ok) return { err: "serper " + r.status };
      const d = await r.json();
      return { items: (d.shopping || []).map((x) => ({ title: x.title, source: x.source, price: numPrice(x.price), priceRaw: String(x.price || ""), link: x.link || "", img: x.imageUrl || "", rating: x.rating || null, reviews: x.ratingCount || null, delivery: x.delivery || "" })) };
    }
    const u = new URL("https://serpapi.com/search.json");
    const params = { engine: "google_shopping", api_key: env.SERPAPI_KEY, num: String(num || 40), q, gl, hl }; if (location) params.location = location;
    for (const [k, v] of Object.entries(params)) u.searchParams.set(k, v);
    const r = await fetch(u, { signal: ctl.signal });
    if (!r.ok) return { err: "serpapi " + r.status };
    const d = await r.json();
    return { items: (d.shopping_results || []).filter((x) => !x.second_hand_condition).map((x) => ({ title: x.title, source: x.source, price: x.extracted_price || numPrice(x.price), priceRaw: String(x.price || ""), link: x.link || x.product_link || "", img: x.thumbnail || "", rating: x.rating || null, reviews: x.reviews || null, delivery: x.delivery || "" })) };
  } catch (e) { return { err: String(e && e.message || e) }; } finally { clearTimeout(t); }
}
// « Walmart - Vendeur X », « Amazon.com - Seller », « Target.com » → nom de base du magasin vérifié
const storeName = (s) => String(s || "").trim().replace(/\s+-\s+.*$/, "").replace(/\.com$/i, "").replace(/\s+(store|online)$/i, "").trim();
async function compare(env, db, q) {
  const key = "v2:" + q.toLowerCase();
  const hit = await db.prepare("SELECT data, at FROM enc_search_cache WHERE q = ?").bind(key).first();
  if (hit && Date.now() / 1000 - hit.at < 86400) return { ...JSON.parse(hit.data), cached: true };
  const [us, rdRes] = await Promise.all([shop(env, { q, gl: "us", hl: "en", location: "Miami, Florida, United States", num: 20 }), shop(env, { q, gl: "do", hl: "es", num: 10 })]);
  if (us.err && rdRes.err) return { err: us.err };
  const seen = {};
  const usList = (us.items || []).filter((x) => x && x.price > 0 && US_STORES.test(storeName(x.source)) && !USED.test(x.title || ""))
    .map((x) => {
      const lb = estLb((x.title || "") + " " + q), qt = quote(x.price, 1, lb, CFG.delivery);
      return { title: String(x.title).slice(0, 160), store: storeName(x.source), price: x.price, lb, total: qt.total, over: qt.over,
        link: x.link, img: x.img, rating: x.rating, reviews: x.reviews };
    })
    .sort((a, b) => a.total - b.total)
    .filter((x) => { const k = x.store.toLowerCase(); seen[k] = (seen[k] || 0) + 1; return seen[k] <= 2; })
    .slice(0, 8);
  // Magasins RD : pas de places de marché étrangères, le titre doit contenir les mots du produit cherché,
  // et un prix sous la moitié du meilleur prix US en boutique est écarté (boîte vide, copie, accessoire).
  const words = q.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").split(/[^a-z0-9]+/).filter((w) => w.length >= 2 || /\d/.test(w));
  const STOPW = /^(de|la|el|los|las|del|para|con|en|un|una|the|for|with|and|le|les|des|du|pour|avec)$/;
  const need = words.filter((w) => !STOPW.test(w));
  const hasAll = (t) => { const n = String(t || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, ""); return need.every((w) => new RegExp("(^|[^a-z0-9])" + w + "([^a-z0-9]|$)").test(n)); };
  const FOREIGN = /\b(ebay|aliexpress|alibaba|temu|wish|shein|amazon|walmart|etsy|dhgate|banggood)\b/i;
  const floor = usList.length ? Math.min(...usList.map((x) => x.price)) * CFG.rate * 0.5 : 0;
  const rdList = (rdRes.items || []).filter((x) => x && x.price > 0 && !USED.test(x.title || "") && !FOREIGN.test(String(x.source || "")) && hasAll(x.title))
    .map((x) => {
      const usd = /US\$|USD|U\$S/i.test(x.priceRaw);
      return { title: String(x.title).slice(0, 160), store: String(x.source || "").trim(), total: Math.round(usd ? x.price * CFG.rate : x.price),
        delivery: String(x.delivery || "").slice(0, 80), link: x.link, img: x.img };
    })
    .filter((x) => x.total >= floor)
    .sort((a, b) => a.total - b.total).slice(0, 4);
  const data = { us: usList, rd: rdList, rate: CFG.rate };
  await db.prepare("INSERT INTO enc_search_cache (q, data, at) VALUES (?, ?, ?) ON CONFLICT(q) DO UPDATE SET data = excluded.data, at = excluded.at")
    .bind(key, JSON.stringify(data), Math.floor(Date.now() / 1000)).run();
  return data;
}

// Nouvelle commande EN-xxxx (formulaire « Pedir este artículo » ou chariot)
// Articles à prix connu (packs de Noël, « Notre sélection ») : même lien, même prix, poids au moins celui du catalogue.
// Une commande faite uniquement de ces articles est confirmée tout de suite : le client peut payer sans attendre.
const knownPrice = (items) => items.length > 0 && items.every((x) => { const k = CATALOG[x.link]; return !!k && Number(x.price) === k.price && Number(x.lb) + 0.001 >= k.lb; });
async function autoConfirm(db, row) {
  const at = now();
  await db.prepare("UPDATE enc_orders SET confirmed_at = ?, updated_at = ? WHERE number = ? AND confirmed_at IS NULL").bind(at, at, row.number).run();
  await event(db, row.number, "confirmed", rd(row.total) + " · auto (prix catalogue)");
  return { ...row, confirmed_at: at };
}
async function insertOrder(db, { lang, name, whatsapp, email, link, notes, price, qty, lb, delivery, address, q, userId = "", catalog = false, clubFree = false }) {
  const akey = hex(crypto.getRandomValues(new Uint8Array(12)));
  const t = now();
  const hist = JSON.stringify([{ s: "received", at: t, by: "client" }]);
  let row = null;
  for (let i = 0; i < 3 && !row; i++) {
    try {
      row = await db.prepare(`INSERT INTO enc_orders (seq, number, akey, lang, name, whatsapp, email, link, notes, price, qty, lb, lbs, delivery, address,
        goods_rd, courier_rd, fee_rd, delivery_rd, total, estimate, over, status, history, created_at, updated_at, user_id, catalog, club_free)
        SELECT n, 'EN-' || n, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'received', ?, ?, ?, ?, ?, ? FROM (SELECT COALESCE(MAX(seq), 1000) + 1 AS n FROM enc_orders)
        RETURNING *`).bind(akey, lang, name, whatsapp, email, link, notes, price, qty, lb, q.lbs, delivery, address,
        q.goods, q.courier, q.fee, q.del, q.total, q.total, q.over ? 1 : 0, hist, t, t, userId || "", catalog ? 1 : 0, clubFree ? 1 : 0).first();
    } catch (e) { if (!/UNIQUE|constraint/i.test(String(e && e.message))) throw e; }
  }
  return row;
}

// ---------- Chariot ----------
// Le compte client est celui de « Mi cuenta » (table users, site 'encargalo', cookie __Host-ks_encargalo posé par /compte/api).
async function customer(db, req) {
  const c = req.headers.get("cookie") || ""; let token = "";
  for (const part of c.split(";")) { const [k, ...v] = part.trim().split("="); if (k === "__Host-ks_encargalo") token = v.join("="); }
  if (!/^[0-9a-f]{64}$/.test(token)) return null;
  const s = await db.prepare("SELECT user_id, expires_at FROM sessions WHERE token_hash = ?").bind(await sha256(token)).first();
  if (!s || s.expires_at < now()) return null;
  return db.prepare("SELECT id, email, name, phone, lang FROM users WHERE id = ? AND site = 'encargalo'").bind(s.user_id).first();
}
const cartItems = async (db, uid) => (await db.prepare("SELECT id, title, store, link, img, notes, price, qty, lb FROM enc_cart WHERE user_id = ? ORDER BY id").bind(uid).all()).results || [];
function cartQuote(items, del, off = 0, noFee = false) {
  const price = Math.round(items.reduce((a, x) => a + x.price * x.qty, 0) * 100) / 100;
  const lb = Math.round(items.reduce((a, x) => a + x.lb * x.qty, 0) * 10) / 10;
  return { price, lb, q: quote(price, 1, Math.max(0.1, lb), del, off, noFee) };
}
// Chaque modification du chariot relance le compteur : un rappel 24 h après la dernière modification, un second 3 jours plus tard.
const touchCart = (db, uid) => db.prepare(`INSERT INTO enc_cart_state (user_id, updated_at, reminders, token) VALUES (?, ?, 0, ?)
  ON CONFLICT(user_id) DO UPDATE SET updated_at = excluded.updated_at, reminders = 0, reminded_at = NULL`).bind(uid, now(), hex(crypto.getRandomValues(new Uint8Array(16)))).run();
const CART_MAIL = {
  es: { sub: "Tu carrito está listo · Encárgalo", hi: (n) => "Hola" + (n ? " " + n : "") + ",", body: (k, t) => "Tu carrito tiene " + k + (k > 1 ? " artículos" : " artículo") + ", por " + t + " entregado en toda la República Dominicana (total estimado, te confirmamos el precio final antes de cualquier pago).", ask: "¿Hacemos el pedido o quieres agregar algo más?", order: "Hacer mi pedido", more: "Agregar más artículos", stop: "No quiero más recordatorios", sign: "Encárgalo · República Dominicana" },
  fr: { sub: "Votre panier est prêt · Encárgalo", hi: (n) => "Bonjour" + (n ? " " + n : "") + ",", body: (k, t) => "Votre panier contient " + k + (k > 1 ? " articles" : " article") + ", pour " + t + " livré partout en République dominicaine (total estimé, nous confirmons le prix final avant tout paiement).", ask: "On passe la commande, ou vous ajoutez autre chose ?", order: "Passer ma commande", more: "Ajouter des articles", stop: "Ne plus recevoir de rappels", sign: "Encárgalo · Saint-Domingue" },
  en: { sub: "Your cart is ready · Encárgalo", hi: (n) => "Hi" + (n ? " " + n : "") + ",", body: (k, t) => "Your cart has " + k + (k > 1 ? " items" : " item") + ", for " + t + " delivered anywhere in the Dominican Republic (estimated total, we confirm the final price before any payment).", ask: "Shall we place the order, or would you like to add something else?", order: "Place my order", more: "Add more items", stop: "Stop these reminders", sign: "Encárgalo · República Dominicana" },
};
async function remindCart(env, db, origin, st) {
  const items = await cartItems(db, st.user_id);
  if (!items.length || !st.email) return { ok: false, detail: "vide" };
  const M = CART_MAIL[LANGS.includes(st.lang) ? st.lang : "es"];
  const base = siteOrigin(env, origin), k = items.reduce((a, x) => a + x.qty, 0), t = rd(cartQuote(items, CFG.delivery).q.total);
  const go = base + "/encargalo/?carrito=1#carrito", more = base + "/encargalo/#busca", stop = base + "/encargalo/api/cart/stop?u=" + encodeURIComponent(st.user_id) + "&t=" + st.token;
  const first = String(st.name || "").split(/\s+/)[0] || "";
  const list = items.slice(0, 8).map((x) => x.qty + " × " + x.title);
  const text = [M.hi(first), "", M.body(k, t), ...list.map((l) => "· " + l), "", M.ask, "", M.order + " : " + go, M.more + " : " + more, "", M.sign, "", M.stop + " : " + stop].join("\n");
  const btn = (u, l, dark) => '<a href="' + esc(u) + '" style="display:inline-block;margin:0 8px 10px 0;padding:14px 22px;text-decoration:none;letter-spacing:.15em;text-transform:uppercase;font-size:12px;' + (dark ? "background:#111;color:#fff" : "border:1px solid #111;color:#111") + '">' + esc(l) + "</a>";
  const html = '<div style="font-family:Georgia,serif;font-size:26px;letter-spacing:.2em;text-transform:uppercase;margin:0 0 24px">Encárgalo</div>' +
    '<div style="font-family:Arial,sans-serif;font-size:15px;line-height:1.6;color:#111;max-width:560px"><p>' + esc(M.hi(first)) + "</p><p>" + esc(M.body(k, t)) + "</p>" +
    '<ul style="padding-left:18px;color:#444">' + list.map((l) => "<li>" + esc(l) + "</li>").join("") + "</ul><p><strong>" + esc(M.ask) + '</strong></p><p style="margin:24px 0">' + btn(go, M.order, true) + btn(more, M.more, false) + "</p>" +
    '<p style="color:#8d8d8d;font-size:12px">' + esc(M.sign) + '<br><a href="' + esc(stop) + '" style="color:#8d8d8d">' + esc(M.stop) + "</a></p></div>";
  const r = await sendMail(env, st.email, M.sub, text, html).catch((e) => ({ ok: false, detail: String(e && e.message || e) }));
  await event(db, "-", r.ok ? "cart_reminder" : "mail_fail", "chariot " + st.email + " · " + r.detail);
  if (r.ok) await db.prepare("UPDATE enc_cart_state SET reminders = reminders + 1, reminded_at = ? WHERE user_id = ?").bind(now(), st.user_id).run();
  return r;
}
// Passe des rappels : déclenchée par les visites du site (au plus toutes les 20 minutes), sans tâche planifiée.
async function cartSweep(env, db, origin) {
  const last = await db.prepare("SELECT v FROM enc_settings WHERE k = 'cart_sweep'").first();
  if (last && Date.now() - Number(last.v) < 20 * 60e3) return;
  await db.prepare("INSERT INTO enc_settings (k, v, updated_at) VALUES ('cart_sweep', ?, ?) ON CONFLICT(k) DO UPDATE SET v = excluded.v, updated_at = excluded.updated_at").bind(String(Date.now()), now()).run();
  const d1 = new Date(Date.now() - 24 * 3600e3).toISOString(), d3 = new Date(Date.now() - 72 * 3600e3).toISOString();
  const due = (await db.prepare(`SELECT s.user_id, s.token, u.email, u.name, u.lang FROM enc_cart_state s JOIN users u ON u.id = s.user_id
    WHERE s.optout = 0 AND EXISTS (SELECT 1 FROM enc_cart c WHERE c.user_id = s.user_id)
      AND ((s.reminders = 0 AND s.updated_at < ?) OR (s.reminders = 1 AND s.reminded_at < ?)) LIMIT 15`).bind(d1, d3).all()).results || [];
  for (const st of due) await remindCart(env, db, origin, st);
}

// ---------- Puntos Encárgalo + Club ----------
// Journal enc_points : +gain, −échange, +remboursement (commande annulée ou points retirés), −annulation d'un gain, −expiration, ± ajustement.
async function pointsOf(db, uid) {
  if (!uid) return 0;
  const r = await db.prepare("SELECT COALESCE(SUM(delta), 0) AS b, MAX(at) AS last FROM enc_points WHERE user_id = ?").bind(uid).first();
  const b = Number(r && r.b) || 0;
  // 12 mois sans aucune activité : le solde retombe à zéro (une ligne « expire » le garde visible dans l'historique)
  if (b > 0 && r.last && Date.now() - Date.parse(r.last) > PTS.idleDays * 864e5) {
    await addPoints(db, uid, -b, "expire", "", "12 meses sin actividad");
    return 0;
  }
  return b;
}
const addPoints = (db, uid, delta, kind, number = "", detail = "") =>
  db.prepare("INSERT INTO enc_points (user_id, at, delta, kind, number, detail) VALUES (?, ?, ?, ?, ?, ?)").bind(uid, now(), Math.round(delta), kind, number, String(detail).slice(0, 200)).run();
// Club actif : abonnement PayPal actif, ou résilié mais encore payé jusqu'à la prochaine échéance
const clubActive = (m) => !!m && (m.status === "ACTIVE" || (m.status === "CANCELLED" && !!m.paid_until && m.paid_until > now()));
// Commandes sans frais de service restantes ce mois-ci (mois civil, heure de Saint-Domingue) pour un membre actif
const sdMonthStart = () => { const t = new Date(Date.now() - 4 * 3600e3); return new Date(Date.UTC(t.getUTCFullYear(), t.getUTCMonth(), 1) + 4 * 3600e3).toISOString(); };
async function clubFreeLeft(env, db, uid) {
  if (!uid || !clubActive(await clubOf(env, db, uid))) return 0;
  const r = await db.prepare("SELECT COUNT(*) AS n FROM enc_orders WHERE user_id = ? AND club_free = 1 AND status != 'cancelled' AND created_at >= ?").bind(uid, sdMonthStart()).first();
  return Math.max(0, CLUB.freeOrders - (Number(r && r.n) || 0));
}
const isoOrNull = (v) => { const t = Date.parse(v || ""); return Number.isFinite(t) ? new Date(t).toISOString() : null; };
async function syncSub(db, sub) {
  const uid = String((sub && sub.custom_id) || "");
  if (!uid || !sub.id) return null;
  const user = await db.prepare("SELECT id FROM users WHERE id = ? AND site = 'encargalo'").bind(uid).first();
  if (!user) return null;
  const bi = sub.billing_info || {};
  const paidUntil = isoOrNull(bi.next_billing_time) || isoOrNull(bi.last_payment && bi.last_payment.time && new Date(Date.parse(bi.last_payment.time) + 31 * 864e5).toISOString());
  const t = now();
  await db.prepare(`INSERT INTO enc_members (user_id, sub_id, status, since, paid_until, checked_at, updated_at) VALUES (?, ?, ?, ?, ?, ?, ?)
    ON CONFLICT(user_id) DO UPDATE SET sub_id = excluded.sub_id, status = excluded.status, since = COALESCE(excluded.since, enc_members.since),
      paid_until = COALESCE(excluded.paid_until, enc_members.paid_until), checked_at = excluded.checked_at, updated_at = excluded.updated_at`)
    .bind(uid, String(sub.id), String(sub.status || ""), isoOrNull(sub.start_time), paidUntil, t, t).run();
  return db.prepare("SELECT * FROM enc_members WHERE user_id = ?").bind(uid).first();
}
// Lecture du statut, relu chez PayPal au plus toutes les 12 h (le webhook le met aussi à jour quand il est abonné aux événements BILLING.*)
async function clubOf(env, db, uid, fresh = false) {
  if (!uid) return null;
  const m = await db.prepare("SELECT * FROM enc_members WHERE user_id = ?").bind(uid).first();
  const stale = m && (fresh || !m.checked_at || Date.now() - Date.parse(m.checked_at) > 12 * 3600e3);
  if (m && m.sub_id && stale && env.PAYPAL_CLIENT_ID && env.PAYPAL_SECRET && !(m.status === "EXPIRED" || (m.status === "CANCELLED" && !clubActive(m)))) {
    try {
      const r = await pp(env, await ppToken(env), "/v1/billing/subscriptions/" + encodeURIComponent(m.sub_id));
      if (r.ok && r.data) return (await syncSub(db, r.data)) || m;
    } catch (e) {}
  }
  return m;
}
// Plan PayPal du Club, créé une seule fois (produit + plan mensuel en US$, PayPal n'encaisse pas en pesos)
async function clubPlan(env, db, token) {
  const key = "club_plan_" + CLUB.usd;
  const r = await db.prepare("SELECT v FROM enc_settings WHERE k = ?").bind(key).first();
  if (r && r.v) return r.v;
  const prod = await pp(env, token, "/v1/catalogs/products", "POST", { name: CLUB.name, description: "Membresía mensual Encárgalo: 4 pedidos al mes sin cargo de servicio", type: "SERVICE" }, { "PayPal-Request-Id": "enc-club-product" });
  if (!prod.ok || !prod.data || !prod.data.id) throw new Error("paypal_product " + prod.status);
  const plan = await pp(env, token, "/v1/billing/plans", "POST", {
    product_id: prod.data.id, name: CLUB.name + " · mensual", description: "4 pedidos al mes sin cargo de servicio (RD$" + CLUB.rd + " al mes)", status: "ACTIVE",
    billing_cycles: [{ frequency: { interval_unit: "MONTH", interval_count: 1 }, tenure_type: "REGULAR", sequence: 1, total_cycles: 0, pricing_scheme: { fixed_price: { value: CLUB.usd, currency_code: "USD" } } }],
    payment_preferences: { auto_bill_outstanding: true, payment_failure_threshold: 2 },
  }, { "PayPal-Request-Id": "enc-club-plan-" + CLUB.usd });
  if (!plan.ok || !plan.data || !plan.data.id) throw new Error("paypal_plan " + plan.status);
  await db.prepare("INSERT INTO enc_settings (k, v, updated_at) VALUES (?, ?, ?) ON CONFLICT(k) DO UPDATE SET v = excluded.v, updated_at = excluded.updated_at").bind(key, plan.data.id, now()).run();
  return plan.data.id;
}
// Ligne de frais payée en argent (les points servent d'abord à la ligne de frais, puis à l'article pour une commande catalogue)
const feePaid = (o) => Math.max(0, Number(o.total) - Number(o.goods_rd));
const pointsCap = (o, waive = 0) => Math.max(0, (o.catalog ? Number(o.total) : feePaid(o)) - waive);
// Livraison à Santo Domingo offerte à un membre du Club quand il paie avec ses points
const delWaiver = (o, club) => (club && o.delivery === "home" ? Number(o.delivery_rd) || 0 : 0);
async function earnPoints(env, db, o) {
  if (!o.user_id || Number(o.points_earned) > 0) return 0;
  const club = clubActive(await clubOf(env, db, o.user_id));
  const pts = Math.floor(feePaid(o) * (club ? PTS.earnClub : PTS.earn));
  if (pts <= 0) return 0;
  const r = await db.prepare("UPDATE enc_orders SET points_earned = ? WHERE number = ? AND points_earned = 0").bind(pts, o.number).run();
  if (!r.meta || r.meta.changes !== 1) return 0;
  await addPoints(db, o.user_id, pts, "earn", o.number, club ? "Club ×2" : "");
  await event(db, o.number, "points", "+" + pts + " points" + (club ? " (Club)" : ""));
  return pts;
}
// Commande annulée : on retire les points gagnés et on rend les points utilisés
async function unwindPoints(db, o) {
  if (!o.user_id) return;
  const earned = Number(o.points_earned) || 0, used = Number(o.points_used) || 0;
  if (!earned && !used) return;
  const r = await db.prepare("UPDATE enc_orders SET points_earned = 0, points_used = 0, del_waived = 0, total = total + ? WHERE number = ? AND points_earned = ? AND points_used = ?").bind(used + (Number(o.del_waived) || 0), o.number, earned, used).run();
  if (!r.meta || r.meta.changes !== 1) return;
  if (earned) await addPoints(db, o.user_id, -earned, "reverse", o.number, "pedido cancelado");
  if (used) await addPoints(db, o.user_id, used, "refund", o.number, "pedido cancelado");
  await event(db, o.number, "points", "annulation : −" + earned + " gagnés, +" + used + " rendus");
}
// Le client connecté est-il le titulaire de la commande ? Une commande passée sans être connecté est rattachée si l'e-mail est le même.
async function ownOrder(db, o, u) {
  if (!u) return false;
  if (o.user_id) return o.user_id === u.id;
  if (o.email && u.email && o.email.toLowerCase() === String(u.email).toLowerCase()) {
    const r = await db.prepare("UPDATE enc_orders SET user_id = ? WHERE number = ? AND user_id = ''").bind(u.id, o.number).run();
    if (r.meta && r.meta.changes === 1) { o.user_id = u.id; return true; }
  }
  return false;
}
async function pointsView(env, db, o, u) {
  if (!u) return { login: true };
  if (!(await ownOrder(db, o, u))) return null;
  const balance = await pointsOf(db, u.id);
  const club = clubActive(await clubOf(env, db, u.id));
  const waive = Number(o.points_used) ? 0 : delWaiver(o, club);
  return { balance, used: Number(o.points_used) || 0, cap: pointsCap(o, waive), waive, catalog: !!o.catalog, earned: Number(o.points_earned) || 0,
    earn: Math.floor(feePaid(o) * (club ? PTS.earnClub : PTS.earn)), club };
}

// Session d'administration Encárgalo : séparée de l'administration Kapicua (/admin/).
// Cookie __Host-ks_encadmin, session « encadmin » dans la table sessions ; mot de passe haché (PBKDF2) dans enc_admin.
const ENC_ADMIN_COOKIE = "__Host-ks_encadmin";
const ENC_SESSION_DAYS = 30;
const DEFAULT_RECOVERY = "cedric.behmann@assistant-rabe.com";
function readCookie(req, name) {
  for (const part of (req.headers.get("cookie") || "").split(";")) { const [k, ...v] = part.trim().split("="); if (k === name) return v.join("="); }
  return "";
}
async function pbkdf2(pw, saltHex) {
  const salt = new Uint8Array(saltHex.match(/../g).map((h) => parseInt(h, 16)));
  const key = await crypto.subtle.importKey("raw", enc.encode(pw), "PBKDF2", false, ["deriveBits"]);
  return hex(await crypto.subtle.deriveBits({ name: "PBKDF2", hash: "SHA-256", salt, iterations: 100000 }, key, 256));
}
function sameHex(a, b) { if (a.length !== b.length) return false; let d = 0; for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i); return d === 0; }
async function encAdminRow(db) {
  await db.prepare("CREATE TABLE IF NOT EXISTS enc_admin (id INTEGER PRIMARY KEY, salt TEXT, hash TEXT, email TEXT, updated_at TEXT)").run();
  await db.prepare("CREATE TABLE IF NOT EXISTS enc_admin_reset (token_hash TEXT PRIMARY KEY, expires_at TEXT)").run();
  return await db.prepare("SELECT salt, hash, email FROM enc_admin WHERE id = 1").first();
}
async function setEncPassword(db, pw) {
  const salt = hex(crypto.getRandomValues(new Uint8Array(16)));
  await db.prepare("INSERT INTO enc_admin (id, salt, hash, email, updated_at) VALUES (1, ?, ?, NULL, ?) ON CONFLICT(id) DO UPDATE SET salt = excluded.salt, hash = excluded.hash, updated_at = excluded.updated_at").bind(salt, await pbkdf2(pw, salt), now()).run();
  await db.prepare("DELETE FROM sessions WHERE user_id = 'encadmin'").run();
}
async function newEncSession(db) {
  const token = hex(crypto.getRandomValues(new Uint8Array(32)));
  await db.prepare("INSERT INTO sessions (token_hash, user_id, created_at, expires_at) VALUES (?, 'encadmin', ?, ?)").bind(await sha256(token), now(), new Date(Date.now() + ENC_SESSION_DAYS * 864e5).toISOString()).run();
  return ENC_ADMIN_COOKIE + "=" + token + "; Path=/; Secure; HttpOnly; SameSite=Strict; Max-Age=" + ENC_SESSION_DAYS * 86400;
}
async function isAdmin(db, req) {
  const token = readCookie(req, ENC_ADMIN_COOKIE);
  if (!/^[0-9a-f]{64}$/.test(token)) return false;
  const row = await db.prepare("SELECT user_id, expires_at FROM sessions WHERE token_hash = ?").bind(await sha256(token)).first();
  return !!row && row.user_id === "encadmin" && row.expires_at > now();
}

// ---------- Textes clients (e-mails) ----------
const ST = {
  es: { received: "Recibido", paid: "Pagado", purchased: "Comprado", miami: "En Miami", santo_domingo: "En RD", ready: "Listo", delivered: "Entregado", cancelled: "Cancelado" },
  fr: { received: "Reçue", paid: "Payée", purchased: "Achetée", miami: "À Miami", santo_domingo: "En RD", ready: "Prête", delivered: "Livrée", cancelled: "Annulée" },
  en: { received: "Received", paid: "Paid", purchased: "Purchased", miami: "In Miami", santo_domingo: "In the DR", ready: "Ready", delivered: "Delivered", cancelled: "Cancelled" },
};
const MAIL = {
  es: {
    hi: (n) => "Hola " + n + ",", follow: "Sigue tu pedido aquí:", msg: "Mensaje de Encárgalo:", sign: "Encárgalo · WhatsApp +1 809 877 8484",
    created: (o) => ["Pedido " + o.number + " recibido", "Recibimos tu pedido " + o.number + ". Total estimado: " + rd(o.total) + ".", "Revisamos el artículo y te confirmamos el precio final antes de cualquier pago."],
    confirmed: (o) => ["Precio confirmado: " + rd(o.total) + " · " + o.number, "Tu precio está confirmado: " + rd(o.total) + ", todo incluido.", "Puedes pagar por transferencia en RD o con PayPal desde tu página de pedido."],
    paid: (o) => ["Pago recibido · " + o.number, "Recibimos tu pago de " + rd(o.total) + ". Ahora compramos tu artículo.", o.points_earned ? "Ganaste " + o.points_earned + " puntos Encárgalo con este pedido." : ""],
    purchased: (o) => ["Compramos tu artículo · " + o.number, "Tu artículo ya fue comprado en la tienda. Te avisamos cuando llegue a Miami."],
    miami: (o) => ["Tu pedido llegó a Miami · " + o.number, "Tu pedido llegó a nuestro casillero en Miami y sale hacia República Dominicana."],
    santo_domingo: (o) => ["Tu pedido está en República Dominicana · " + o.number, "Tu pedido llegó a República Dominicana. Te avisamos en cuanto esté listo."],
    ready: (o) => o.delivery === "pickup" ? ["Tu pedido está listo para retirar · " + o.number, "Tu pedido está listo para retirar. Te escribimos por WhatsApp para coordinar el retiro."] : ["Tu pedido sale a entrega · " + o.number, "Tu pedido está listo y sale hacia tu dirección. Te escribimos por WhatsApp para coordinar la entrega."],
    delivered: (o) => ["Pedido entregado · " + o.number, "Tu pedido fue entregado. ¡Gracias por comprar con Encárgalo!"],
    cancelled: (o) => ["Pedido cancelado · " + o.number, "Tu pedido " + o.number + " fue cancelado. Si ya pagaste, te devolvemos el importe completo."],
    receipt_no: (o) => ["Comprobante no validado · " + o.number, "No pudimos validar tu comprobante de transferencia. Envía uno nuevo desde tu página de pedido o escríbenos por WhatsApp."],
  },
  fr: {
    hi: (n) => "Bonjour " + n + ",", follow: "Suivez votre commande ici :", msg: "Message d'Encárgalo :", sign: "Encárgalo · WhatsApp +1 809 877 8484",
    created: (o) => ["Commande " + o.number + " reçue", "Nous avons bien reçu votre commande " + o.number + ". Total estimé : " + rd(o.total) + ".", "Nous vérifions l'article et vous confirmons le prix final avant tout paiement."],
    confirmed: (o) => ["Prix confirmé : " + rd(o.total) + " · " + o.number, "Votre prix est confirmé : " + rd(o.total) + ", tout compris.", "Vous pouvez payer par virement en République dominicaine ou par PayPal depuis la page de votre commande."],
    paid: (o) => ["Paiement reçu · " + o.number, "Nous avons reçu votre paiement de " + rd(o.total) + ". Nous achetons maintenant votre article.", o.points_earned ? "Vous gagnez " + o.points_earned + " points Encárgalo avec cette commande." : ""],
    purchased: (o) => ["Article acheté · " + o.number, "Votre article est acheté. Nous vous prévenons dès son arrivée à Miami."],
    miami: (o) => ["Votre commande est à Miami · " + o.number, "Votre commande est arrivée à notre casier de Miami et part vers la République dominicaine."],
    santo_domingo: (o) => ["Votre commande est en République dominicaine · " + o.number, "Votre commande est arrivée en République dominicaine. Nous vous prévenons dès qu'elle est prête."],
    ready: (o) => o.delivery === "pickup" ? ["Votre commande est prête à retirer · " + o.number, "Votre commande est prête à être retirée. Nous vous écrivons sur WhatsApp pour convenir du retrait."] : ["Votre commande part en livraison · " + o.number, "Votre commande est prête et part vers votre adresse. Nous vous écrivons sur WhatsApp pour convenir de la livraison."],
    delivered: (o) => ["Commande livrée · " + o.number, "Votre commande est livrée. Merci d'avoir commandé avec Encárgalo !"],
    cancelled: (o) => ["Commande annulée · " + o.number, "Votre commande " + o.number + " est annulée. Si vous avez déjà payé, nous vous remboursons intégralement."],
    receipt_no: (o) => ["Reçu non validé · " + o.number, "Nous n'avons pas pu valider votre reçu de virement. Envoyez-en un nouveau depuis la page de votre commande ou écrivez-nous sur WhatsApp."],
  },
  en: {
    hi: (n) => "Hello " + n + ",", follow: "Track your order here:", msg: "Message from Encárgalo:", sign: "Encárgalo · WhatsApp +1 809 877 8484",
    created: (o) => ["Order " + o.number + " received", "We received your order " + o.number + ". Estimated total: " + rd(o.total) + ".", "We check the item and confirm the final price before any payment."],
    confirmed: (o) => ["Price confirmed: " + rd(o.total) + " · " + o.number, "Your price is confirmed: " + rd(o.total) + ", all included.", "You can pay by bank transfer in the Dominican Republic or with PayPal from your order page."],
    paid: (o) => ["Payment received · " + o.number, "We received your payment of " + rd(o.total) + ". We are now buying your item.", o.points_earned ? "You earned " + o.points_earned + " Encárgalo points with this order." : ""],
    purchased: (o) => ["Item purchased · " + o.number, "Your item has been purchased. We will let you know when it reaches Miami."],
    miami: (o) => ["Your order is in Miami · " + o.number, "Your order reached our Miami locker and is leaving for the Dominican Republic."],
    santo_domingo: (o) => ["Your order is in the Dominican Republic · " + o.number, "Your order arrived in the Dominican Republic. We will tell you as soon as it is ready."],
    ready: (o) => o.delivery === "pickup" ? ["Your order is ready for pickup · " + o.number, "Your order is ready for pickup. We will message you on WhatsApp to arrange it."] : ["Your order is out for delivery · " + o.number, "Your order is ready and heading to your address. We will message you on WhatsApp to arrange delivery."],
    delivered: (o) => ["Order delivered · " + o.number, "Your order has been delivered. Thank you for shopping with Encárgalo!"],
    cancelled: (o) => ["Order cancelled · " + o.number, "Your order " + o.number + " has been cancelled. If you already paid, we refund the full amount."],
    receipt_no: (o) => ["Receipt not validated · " + o.number, "We could not validate your transfer receipt. Send a new one from your order page or message us on WhatsApp."],
  },
};

const siteOrigin = (env, origin) => origin || env.ENC_SITE_URL || "https://kapicua.company";
const orderUrl = (origin, o) => origin + "/encargalo/pedido/?n=" + o.number + "&k=" + o.akey;

// ---------- Gmail ----------
const b64u = (bytes) => { let bin = ""; for (let i = 0; i < bytes.length; i += 0x8000) bin += String.fromCharCode(...bytes.subarray(i, i + 0x8000)); return btoa(bin).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, ""); };
const b64 = (s) => { const u = enc.encode(s); let bin = ""; for (let i = 0; i < u.length; i += 0x8000) bin += String.fromCharCode(...u.subarray(i, i + 0x8000)); return btoa(bin); };
const mimeWord = (s) => (/^[\x20-\x7e]*$/.test(s) ? s : "=?UTF-8?B?" + b64(s) + "?=");
let gTok = null;
async function gmailToken(env) {
  if (gTok && gTok.exp > Date.now() + 60000) return gTok.t;
  const r = await fetch(env.GOOGLE_TOKEN_URL || "https://oauth2.googleapis.com/token", {
    method: "POST", headers: { "content-type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({ client_id: env.GMAIL_CLIENT_ID, client_secret: env.GMAIL_CLIENT_SECRET, refresh_token: env.GMAIL_REFRESH_TOKEN, grant_type: "refresh_token" }).toString(),
  });
  const d = await r.json().catch(() => ({}));
  if (!r.ok || !d.access_token) throw new Error("gmail_auth " + r.status + " " + (d.error || ""));
  gTok = { t: d.access_token, exp: Date.now() + (Number(d.expires_in) || 3000) * 1000 };
  return gTok.t;
}
async function sendGmail(env, to, subject, text, html) {
  const from = env.GMAIL_FROM || env.NOTIF_TO || "cedric.behmann@assistant-rabe.com";
  const bd = "enc" + hex(crypto.getRandomValues(new Uint8Array(8)));
  const mime = [
    "From: " + mimeWord("Encárgalo") + " <" + from + ">", "To: " + to, "Subject: " + mimeWord(subject), "MIME-Version: 1.0",
    'Content-Type: multipart/alternative; boundary="' + bd + '"', "",
    "--" + bd, "Content-Type: text/plain; charset=UTF-8", "Content-Transfer-Encoding: base64", "", b64(text).replace(/.{76}/g, "$&\r\n"),
    "--" + bd, "Content-Type: text/html; charset=UTF-8", "Content-Transfer-Encoding: base64", "", b64(html).replace(/.{76}/g, "$&\r\n"),
    "--" + bd + "--", "",
  ].join("\r\n");
  const r = await fetch((env.GMAIL_API || "https://gmail.googleapis.com") + "/gmail/v1/users/me/messages/send", {
    method: "POST", headers: { authorization: "Bearer " + (await gmailToken(env)), "content-type": "application/json" },
    body: JSON.stringify({ raw: b64u(enc.encode(mime)) }),
  });
  if (r.status === 401) gTok = null;
  return r.ok ? { ok: true, detail: "gmail → " + to } : { ok: false, detail: "gmail " + r.status + " " + (await r.text()).slice(0, 200) };
}

async function sendMail(env, to, subject, text, html) {
  if (env.GMAIL_CLIENT_ID && env.GMAIL_CLIENT_SECRET && env.GMAIL_REFRESH_TOKEN) return sendGmail(env, to, subject, text, html);
  const from = env.ENC_MAIL_FROM || env.NOTIF_FROM || "demandes@kapicua.company";
  if (env.RESEND_API_KEY) {
    const r = await fetch((env.RESEND_API || "https://api.resend.com") + "/emails", {
      method: "POST", headers: { authorization: "Bearer " + env.RESEND_API_KEY, "content-type": "application/json" },
      body: JSON.stringify({ from: from.includes("<") ? from : "Encargalo <" + from + ">", to: [to], subject, text, html }),
    });
    return r.ok ? { ok: true, detail: "resend → " + to } : { ok: false, detail: "resend " + r.status + " " + (await r.text()).slice(0, 200) };
  }
  if (env.CF_EMAIL_TOKEN && env.CF_ACCOUNT_ID) {
    const r = await fetch((env.CF_API || "https://api.cloudflare.com") + "/client/v4/accounts/" + env.CF_ACCOUNT_ID + "/email/sending/send", {
      method: "POST", headers: { authorization: "Bearer " + env.CF_EMAIL_TOKEN, "content-type": "application/json" },
      body: JSON.stringify({ to, from: { address: (/<([^>]+)>/.exec(from) || [0, from])[1], name: "Encárgalo" }, subject, text, html }),
    });
    const t = await r.text();
    return r.ok ? { ok: true, detail: "cloudflare → " + to } : { ok: false, detail: "cloudflare " + r.status + " " + t.slice(0, 200) };
  }
  return { ok: false, detail: "aucun service d'e-mail configuré" };
}

async function mailClient(env, db, o, kind, origin) {
  if (!o.email) return;
  const M = MAIL[LANGS.includes(o.lang) ? o.lang : "es"];
  const [subject, ...body0] = M[kind](o);
  const body = body0.filter(Boolean);
  const url = orderUrl(siteOrigin(env, origin), o);
  const first = String(o.name || "").split(/\s+/)[0] || "";
  const extra = o.client_msg && kind !== "created" ? [M.msg + " " + o.client_msg] : [];
  const text = [M.hi(first), "", ...body, ...extra, "", M.follow, url, "", M.sign].join("\n");
  const html = '<div style="font-family:Georgia,serif;font-size:26px;letter-spacing:.2em;text-transform:uppercase;margin:0 0 24px">Encárgalo</div>' +
    '<div style="font-family:Arial,sans-serif;font-size:15px;line-height:1.6;color:#111;max-width:560px">' +
    "<p>" + esc(M.hi(first)) + "</p>" + body.map((l) => "<p>" + esc(l) + "</p>").join("") + extra.map((l) => '<p style="border-left:2px solid #111;padding-left:12px">' + esc(l) + "</p>").join("") +
    '<p style="margin:28px 0"><a href="' + esc(url) + '" style="background:#111;color:#fff;padding:14px 22px;text-decoration:none;letter-spacing:.15em;text-transform:uppercase;font-size:12px">' + esc(o.number) + " · " + esc(ST[o.lang] ? ST[o.lang][o.status] : o.status) + "</a></p>" +
    '<p style="color:#8d8d8d;font-size:12px">' + esc(M.sign) + "</p></div>";
  const r = await sendMail(env, o.email, subject, text, html).catch((e) => ({ ok: false, detail: String(e && e.message || e) }));
  await event(db, o.number, r.ok ? "mail" : "mail_fail", kind + " · " + r.detail);
}
async function mailAdmin(env, db, o, title, origin) {
  const to = env.NOTIF_TO || "cedric.behmann@assistant-rabe.com";
  const dash = siteOrigin(env, origin) + "/encargalo/gestion/#" + o.number;
  const lines = [title, "", "Client : " + o.name + " · WhatsApp " + o.whatsapp + (o.email ? " · " + o.email : ""), "Article : " + (o.link || "—"), "Détails : " + (o.notes || "—"),
    "Prix boutique : US$" + o.price + " × " + o.qty + " · " + o.lbs + " lb", "Total : " + rd(o.total) + " · " + (o.delivery === "pickup" ? "retrait" : (o.delivery === "province" ? "livraison hors Santo Domingo : " : "livraison : ") + o.address), "", "Tableau de bord : " + dash];
  const html = '<div style="font-family:Arial,sans-serif;font-size:14px;line-height:1.6">' + lines.map((l) => esc(l)).join("<br>") + "</div>";
  const r = await sendMail(env, to, title + " · " + o.number, lines.join("\n"), html).catch((e) => ({ ok: false, detail: String(e && e.message || e) }));
  await event(db, o.number, r.ok ? "mail" : "mail_fail", "admin · " + r.detail);
}

// ---------- Statuts ----------
async function setStatus(ctx, o, to, extra = {}, by = "admin") {
  const { env } = ctx; const db = env.DB;
  const hist = JSON.parse(o.history || "[]");
  hist.push({ s: to, at: now(), by });
  const fields = { status: to, history: JSON.stringify(hist), updated_at: now(), ...extra };
  const keys = Object.keys(fields);
  await db.prepare("UPDATE enc_orders SET " + keys.map((k) => k + " = ?").join(", ") + " WHERE number = ?").bind(...keys.map((k) => fields[k]), o.number).run();
  await event(db, o.number, "status", to + (extra.pay_method ? " · " + extra.pay_method : "") + " · " + by);
  let fresh = { ...o, ...fields };
  // Puntos : gagnés au paiement, retirés (et points utilisés rendus) à l'annulation
  if (to === "paid") { const pts = await earnPoints(env, db, fresh).catch(() => 0); if (pts) fresh = { ...fresh, points_earned: pts }; }
  if (to === "cancelled") await unwindPoints(db, fresh).catch(() => {});
  const jobs = mailClient(env, db, fresh, to, ctx.origin).then(() => (to === "paid" && by !== "admin" ? mailAdmin(env, db, fresh, "Paiement reçu (" + (extra.pay_method || "") + ") — à acheter", ctx.origin) : null));
  if (ctx.waitUntil) ctx.waitUntil(jobs.catch(() => {})); else await jobs.catch(() => {});
  return fresh;
}

function publicView(o, env, bank = null) {
  const hist = JSON.parse(o.history || "[]");
  const fee = Number(env.ENC_PAYPAL_FEE_PCT) || 0;
  const confirmed = !!o.confirmed_at;
  const payable = confirmed && o.status === "received";
  return {
    number: o.number, status: o.status, steps: STEPS, history: hist, created_at: o.created_at, lang: o.lang,
    name: String(o.name).split(/\s+/)[0], link: o.link, notes: o.notes, price: o.price, qty: o.qty, lbs: o.lbs, delivery: o.delivery,
    address: o.address, lines: { goods: o.goods_rd, courier: o.courier_rd, fee: o.fee_rd, delivery: o.delivery_rd }, estimate: o.estimate, total: o.total, over: !!o.over,
    adjusted: confirmed && o.total + (Number(o.points_used) || 0) + (Number(o.del_waived) || 0) !== o.estimate, club_free: !!o.club_free, del_waived: Number(o.del_waived) || 0, confirmed, payable, client_msg: o.client_msg, paid_method: o.pay_method, paid_at: o.paid_at,
    pay: payable ? {
      paypal: !!(env.PAYPAL_CLIENT_ID && env.PAYPAL_SECRET), usd: (Math.ceil((o.total / CFG.rate) * (1 + fee) * 100) / 100).toFixed(2),
      bank, receipt: o.receipt_at ? "pending" : null,
    } : null,
  };
}

// ---------- PayPal ----------
const ppBase = (env) => env.PAYPAL_API || (env.PAYPAL_ENV === "live" ? "https://api-m.paypal.com" : "https://api-m.sandbox.paypal.com");
async function ppToken(env) {
  const r = await fetch(ppBase(env) + "/v1/oauth2/token", {
    method: "POST", headers: { authorization: "Basic " + btoa(env.PAYPAL_CLIENT_ID + ":" + env.PAYPAL_SECRET), "content-type": "application/x-www-form-urlencoded" },
    body: "grant_type=client_credentials",
  });
  if (!r.ok) throw new Error("paypal_auth " + r.status);
  return (await r.json()).access_token;
}
async function pp(env, token, path, method = "GET", bodyObj, extraHeaders = {}) {
  const r = await fetch(ppBase(env) + path, { method, headers: { authorization: "Bearer " + token, "content-type": "application/json", ...extraHeaders }, body: bodyObj ? JSON.stringify(bodyObj) : undefined });
  let data = null; try { data = await r.json(); } catch (e) {}
  return { status: r.status, ok: r.ok, data };
}
// Capture (idempotente) puis passage en « payée » si tout concorde.
async function ppSettle(ctx, ppOrderId) {
  const { env } = ctx; const db = env.DB;
  const token = await ppToken(env);
  let r = await pp(env, token, "/v2/checkout/orders/" + encodeURIComponent(ppOrderId) + "/capture", "POST", {}, { "PayPal-Request-Id": "cap-" + ppOrderId });
  if (!r.ok) r = await pp(env, token, "/v2/checkout/orders/" + encodeURIComponent(ppOrderId));
  const d = r.data || {};
  const unit = (d.purchase_units || [])[0] || {};
  const cap = ((unit.payments || {}).captures || [])[0];
  const number = unit.custom_id || unit.reference_id || (cap && cap.custom_id);
  if (!number) return { ok: false, why: "no_reference" };
  const o = await getOrder(db, number);
  if (!o) return { ok: false, why: "unknown_order" };
  if (!cap || cap.status !== "COMPLETED") { await event(db, number, "paypal_pending", (cap && cap.status) || d.status || r.status); return { ok: false, why: "not_completed", o }; }
  const amount = cap.amount || {};
  if (amount.currency_code !== "USD" || Number(amount.value) + 0.001 < Number(o.pay_usd || 0)) { await event(db, number, "paypal_mismatch", amount.currency_code + " " + amount.value + " vs " + o.pay_usd); return { ok: false, why: "amount", o }; }
  if (o.status !== "received") return { ok: true, o, already: true };
  const fresh = await setStatus(ctx, o, "paid", { paid_at: now(), pay_method: "paypal", pay_ref: cap.id, receipt_at: null }, "paypal");
  await db.prepare("DELETE FROM enc_receipts WHERE number = ?").bind(number).run();
  return { ok: true, o: fresh };
}

// ---------- Utilitaires ----------
function sniff(b) {
  if (b[0] === 0xff && b[1] === 0xd8 && b[2] === 0xff) return "image/jpeg";
  if (b[0] === 0x89 && b[1] === 0x50 && b[2] === 0x4e && b[3] === 0x47) return "image/png";
  if (b[0] === 0x52 && b[1] === 0x49 && b[2] === 0x46 && b[3] === 0x46 && b[8] === 0x57 && b[9] === 0x45 && b[10] === 0x42 && b[11] === 0x50) return "image/webp";
  if (b[0] === 0x25 && b[1] === 0x50 && b[2] === 0x44 && b[3] === 0x46) return "application/pdf";
  return null;
}
function b64bytes(s) { const bin = atob(s); const out = new Uint8Array(bin.length); for (let i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i); return out; }
async function body(req) { try { const b = await req.json(); return b && typeof b === "object" ? b : null; } catch (e) { return null; } }
const csvCell = (v) => { const s = String(v == null ? "" : v); return /[",;\n\r]/.test(s) || /^[=+\-@]/.test(s) ? '"' + (/^[=+\-@]/.test(s) ? "'" : "") + s.replace(/"/g, '""') + '"' : s; };
// Jour en cours à Saint-Domingue (UTC-4, sans heure d'été).
const sdDayStart = (daysAgo = 0) => { const t = new Date(Date.now() - 4 * 3600e3); t.setUTCHours(0, 0, 0, 0); return new Date(t.getTime() + 4 * 3600e3 - daysAgo * 864e5).toISOString(); };

async function summary(db, since) {
  const ev = (await db.prepare("SELECT kind, number, detail, at FROM enc_events WHERE at >= ? AND kind IN ('created','status','receipt') ORDER BY at").bind(since).all()).results;
  const created = ev.filter((e) => e.kind === "created").map((e) => e.number);
  const paid = ev.filter((e) => e.kind === "status" && e.detail.startsWith("paid")).map((e) => e.number);
  const arrived = ev.filter((e) => e.kind === "status" && /^(miami|santo_domingo)/.test(e.detail)).map((e) => e.number + " " + e.detail.split(" ")[0]);
  const receipts = ev.filter((e) => e.kind === "receipt").map((e) => e.number);
  const open = (await db.prepare("SELECT status, COUNT(*) n FROM enc_orders WHERE status NOT IN ('delivered','cancelled') GROUP BY status").all()).results;
  const toConfirm = (await db.prepare("SELECT COUNT(*) n FROM enc_orders WHERE status = 'received' AND confirmed_at IS NULL").first()).n;
  return { since, created, paid, arrived, receipts, open, toConfirm };
}

// ---------- Routeur ----------
export async function onRequest(ctx) {
  const { request: req, env, params } = ctx;
  const db = env.DB;
  if (!db) return fail("not_configured", 503);
  const url = new URL(req.url);
  const path = (Array.isArray(params.path) ? params.path : [params.path]).filter(Boolean).join("/");
  const method = req.method;
  const c = { env, waitUntil: ctx.waitUntil ? ctx.waitUntil.bind(ctx) : null, origin: url.origin };
  const ip = (await sha256("enc:" + (req.headers.get("cf-connecting-ip") || "local"))).slice(0, 24);

  // Le webhook PayPal arrive sans en-tête Origin ; tout le reste en POST doit venir du site.
  if (method !== "GET" && path !== "paypal/webhook") {
    const origin = req.headers.get("origin");
    if (!origin || new URL(origin).host !== url.host) return fail("bad_origin", 403);
  }

  try {
    await ensure(db);

    // ---------- Comparateur ----------
    if (path === "buscar" && method === "POST") {
      const b = await body(req); if (!b) return fail("bad_request");
      const q = normQ(b.q), lang = LANGS.includes(b.lang) ? b.lang : "es";
      if (q.length < 2) return fail("short");
      if (await limited(db, "enc-busca:" + ip, 30, 3600)) return fail("too_many", 429);
      let res = { us: [], rd: [] };
      const sk = await serperKey(db, env), senv = sk ? { ...env, SERPER_KEY: sk } : env;
      if (sk || env.SERPAPI_KEY) res = await compare(senv, db, q).catch((e) => ({ err: String(e && e.message || e) }));
      const found = (res.us || []).length;
      await db.prepare("INSERT INTO enc_searches (at, q, lang, found) VALUES (?, ?, ?, ?)").bind(now(), q, lang, found).run();
      if (res.err) await event(db, "-", "search_fail", q + " · " + res.err);
      return json({ ok: true, q, mode: found ? "live" : "manual", us: res.us || [], rd: res.rd || [] });
    }
    if (path === "solicitud" && method === "POST") {
      const b = await body(req); if (!b) return fail("bad_request");
      const q = normQ(b.q), lang = LANGS.includes(b.lang) ? b.lang : "es", name = str(b.name, 100), whatsapp = str(b.whatsapp, 40);
      const errs = [];
      if (q.length < 2) errs.push("q");
      if (name.replace(/[^A-Za-zÀ-ÿ]/g, "").length < 2) errs.push("name");
      if (digits(whatsapp).length < 7) errs.push("whatsapp");
      if (errs.length) return json({ ok: false, error: "fields", fields: errs }, 400);
      if (await limited(db, "enc-sol:" + ip, 8, 3600)) return fail("too_many", 429);
      const token = hex(crypto.getRandomValues(new Uint8Array(16)));
      const r = await db.prepare("INSERT INTO enc_requests (at, lang, q, name, whatsapp, token) VALUES (?, ?, ?, ?, ?, ?) RETURNING id").bind(now(), lang, q, name, whatsapp, token).first();
      const to = env.NOTIF_TO || "cedric.behmann@assistant-rabe.com";
      const lines = ["Nouvelle cotización express n° " + r.id, "", "Produit : " + q, "Client : " + name + " · WhatsApp " + whatsapp + " · langue " + lang, "",
        "Répondre : https://wa.me/" + digits(whatsapp)];
      const send = sendMail(env, to, "Encárgalo · cotización express : " + q.slice(0, 60), lines.join("\n"), '<div style="font-family:Arial,sans-serif;font-size:14px;line-height:1.6">' + lines.map(esc).join("<br>") + "</div>").catch(() => null);
      if (c.waitUntil) c.waitUntil(send); else await send;
      return json({ ok: true, id: r.id, token, url: "/encargalo/?cotizacion=" + r.id + "-" + token + "#busca" });
    }
    // Le client relit sa cotización : seulement la partie publique de la réponse (avant « \n---\n », la ligne interne de l'agent)
    if (/^solicitud\/\d{1,9}$/.test(path) && method === "GET") {
      if (await limited(db, "enc-solget:" + ip, 120, 3600)) return fail("too_many", 429);
      const t = String(url.searchParams.get("t") || "");
      if (!/^[0-9a-f]{32}$/.test(t)) return fail("not_found", 404);
      const row = await db.prepare("SELECT id, at, lang, q, status, answer, answered_at, token FROM enc_requests WHERE id = ?").bind(Number(path.split("/")[1])).first();
      if (!row || row.token !== t) return fail("not_found", 404);
      const answered = row.status === "answered" && !!row.answer;
      return json({ ok: true, id: row.id, q: row.q, lang: row.lang, at: row.at, status: answered ? "answered" : "pending",
        answer: answered ? String(row.answer).split("\n---\n")[0].trim() : "", answered_at: answered ? row.answered_at : null });
    }
    if (path === "admin/requests" && method === "GET" && (await isAdmin(db, req))) {
      const rows = (await db.prepare("SELECT * FROM enc_requests ORDER BY id DESC LIMIT 300").all()).results;
      const top = (await db.prepare("SELECT lower(q) AS q, COUNT(*) AS n, SUM(found = 0) AS miss FROM enc_searches WHERE at > ? GROUP BY lower(q) ORDER BY n DESC LIMIT 30").bind(new Date(Date.now() - 30 * 864e5).toISOString()).all()).results;
      return json({ ok: true, requests: rows, top, live: !!env.SERPAPI_KEY });
    }

    // ---------- Nouvelle commande ----------
    if (path === "order" && method === "POST") {
      const b = await body(req); if (!b) return fail("bad_request");
      const lang = LANGS.includes(b.lang) ? b.lang : "es";
      const name = str(b.name, 100), whatsapp = str(b.whatsapp, 40), email = str(b.email, 254).toLowerCase();
      let link = str(b.link, 800);
      if (link && !/^https?:\/\/[^\s<>"']+\.[^\s<>"']+$/i.test(link)) return fail("bad_link");
      const promo = promoCode(b.promo);
      const notes = [str(b.notes, 400), promoNote(promo)].filter(Boolean).join(" · ");
      const price = Math.round(Math.min(100000, Math.max(0, Number(b.price) || 0)) * 100) / 100;
      const qty = Math.min(20, Math.max(1, Math.round(Number(b.qty) || 1)));
      const lb = Math.round(Math.min(500, Math.max(0.1, Number(b.lb) || 1)) * 10) / 10;
      const delivery = delMode(b.delivery);
      const address = delivery !== "pickup" ? str(b.address, 300) : "";
      const errs = [];
      if (name.replace(/[^A-Za-zÀ-ÿ]/g, "").length < 2) errs.push("name");
      if (digits(whatsapp).length < 7) errs.push("whatsapp");
      if (email && !validEmail(email)) errs.push("email");
      if (!link) errs.push("link");
      if (!(price > 0)) errs.push("price");
      if (delivery !== "pickup" && address.length < 5) errs.push("address");
      if (errs.length) return json({ ok: false, error: "invalid", fields: errs }, 400);
      if (await limited(db, "enc-order:" + ip, 12, 3600)) return fail("too_many", 429);
      const auto = knownPrice([{ link, price, lb }]);
      const me = await customer(db, req).catch(() => null);
      const clubFree = me ? (await clubFreeLeft(env, db, me.id)) > 0 : false;
      const q = quote(price, qty, lb, delFee(delivery), promo ? PROMOS[promo] : 0, clubFree);
      let row = await insertOrder(db, { lang, name, whatsapp, email: email || (me ? String(me.email).toLowerCase() : ""), link, notes: [notes, clubFree ? "Club · sin cargo de servicio" : ""].filter(Boolean).join(" · "), price, qty, lb, delivery, address, q, userId: me ? me.id : "", catalog: auto, clubFree });
      if (!row) return fail("server_busy", 503);
      await event(db, row.number, "created", rd(row.total) + " · " + name + (promo ? " · code " + promo : ""));
      if (auto) row = await autoConfirm(db, row);
      const jobs = mailClient(env, db, row, auto ? "confirmed" : "created", url.origin).then(() => mailAdmin(env, db, row, auto ? "Nouvelle commande Encárgalo — prix catalogue, paiement ouvert" : "Nouvelle commande Encárgalo", url.origin));
      if (c.waitUntil) c.waitUntil(jobs.catch(() => {})); else await jobs.catch(() => {});
      return json({ ok: true, number: row.number, key: row.akey, total: row.total, url: "/encargalo/pedido/?n=" + row.number + "&k=" + row.akey }, 201);
    }

    // ---------- Chariot du client connecté ----------
    if (path === "cart/stop" && method === "GET") {
      const u = str(url.searchParams.get("u") || "", 64), t = str(url.searchParams.get("t") || "", 64);
      const ok = /^[0-9a-f]{32}$/.test(t) && (await db.prepare("UPDATE enc_cart_state SET optout = 1 WHERE user_id = ? AND token = ?").bind(u, t).run()).meta.changes > 0;
      const msg = ok ? "Listo: no recibirás más recordatorios de tu carrito. · C'est noté : plus de rappels de panier. · Done: no more cart reminders." : "Enlace no válido. · Lien non valide. · Invalid link.";
      return new Response('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Encárgalo</title><body style="font:16px/1.6 Arial,sans-serif;max-width:560px;margin:60px auto;padding:0 20px"><p style="font:26px Georgia,serif;letter-spacing:.2em;text-transform:uppercase">Encárgalo</p><p>' + esc(msg) + '</p><p><a href="/encargalo/">kapicua.company/encargalo</a></p>',
        { headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-store", "content-security-policy": "default-src 'none'; style-src 'unsafe-inline'" } });
    }
    if (path === "cart" || path.startsWith("cart/")) {
      if (c.waitUntil) c.waitUntil(cartSweep(env, db, url.origin).catch(() => {}));
      const u = await customer(db, req);
      if (path === "cart" && method === "GET") {
        if (!u) return json({ ok: true, user: null, items: [] });
        const items = await cartItems(db, u.id);
        const club = clubActive(await clubOf(env, db, u.id).catch(() => null));
        return json({ ok: true, user: { name: u.name || "", email: u.email, phone: u.phone || "", points: await pointsOf(db, u.id), club, clubLeft: club ? await clubFreeLeft(env, db, u.id) : 0 }, items });
      }
      if (!u) return fail("login_required", 401);
      const b = method === "POST" ? await body(req) : null; if (!b) return fail("bad_request");
      if (path === "cart/add") {
        if (await limited(db, "enc-cart:" + ip, 120, 3600)) return fail("too_many", 429);
        const title = str(b.title, 200), store = str(b.store, 80), notes = str(b.notes, 200);
        let link = str(b.link, 800); if (link && !/^https?:\/\/[^\s<>"']+\.[^\s<>"']+$/i.test(link)) link = "";
        const img = /^https:\/\/[^\s<>"']+$/i.test(str(b.img, 800)) ? str(b.img, 800) : "";
        const price = Math.round(Math.min(100000, Math.max(0, Number(b.price) || 0)) * 100) / 100;
        const qty = Math.min(20, Math.max(1, Math.round(Number(b.qty) || 1)));
        const lb = Math.round(Math.min(500, Math.max(0.1, Number(b.lb) || 1)) * 10) / 10;
        if (title.length < 2 && !link) return fail("invalid");
        if (!(price > 0)) return fail("price");
        const same = await db.prepare("SELECT id, qty FROM enc_cart WHERE user_id = ? AND link = ? AND title = ? AND notes = ?").bind(u.id, link, title || link, notes).first();
        if (same) await db.prepare("UPDATE enc_cart SET qty = ? WHERE id = ?").bind(Math.min(20, same.qty + qty), same.id).run();
        else {
          const n = (await db.prepare("SELECT COUNT(*) n FROM enc_cart WHERE user_id = ?").bind(u.id).first()).n;
          if (n >= 30) return fail("cart_full");
          await db.prepare("INSERT INTO enc_cart (user_id, title, store, link, img, notes, price, qty, lb, added_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)").bind(u.id, title || link, store, link, img, notes, price, qty, lb, now()).run();
        }
        await touchCart(db, u.id);
        return json({ ok: true, items: await cartItems(db, u.id) });
      }
      if (path === "cart/update") {
        const id = Math.round(Number(b.id) || 0), qty = Math.min(20, Math.max(0, Math.round(Number(b.qty) || 0)));
        if (qty === 0) await db.prepare("DELETE FROM enc_cart WHERE id = ? AND user_id = ?").bind(id, u.id).run();
        else await db.prepare("UPDATE enc_cart SET qty = ? WHERE id = ? AND user_id = ?").bind(qty, id, u.id).run();
        await touchCart(db, u.id);
        return json({ ok: true, items: await cartItems(db, u.id) });
      }
      if (path === "cart/checkout") {
        const items = await cartItems(db, u.id);
        if (!items.length) return fail("empty");
        const lang = LANGS.includes(b.lang) ? b.lang : "es";
        const name = str(b.name, 100), whatsapp = str(b.whatsapp, 40);
        const delivery = delMode(b.delivery);
        const address = delivery !== "pickup" ? str(b.address, 300) : "";
        const errs = [];
        if (name.replace(/[^A-Za-zÀ-ÿ]/g, "").length < 2) errs.push("name");
        if (digits(whatsapp).length < 7) errs.push("whatsapp");
        if (delivery !== "pickup" && address.length < 5) errs.push("address");
        if (errs.length) return json({ ok: false, error: "invalid", fields: errs }, 400);
        if (await limited(db, "enc-order:" + ip, 12, 3600)) return fail("too_many", 429);
        const promo = promoCode(b.promo);
        const clubFree = (await clubFreeLeft(env, db, u.id)) > 0;
        const { price, lb, q } = cartQuote(items, delFee(delivery), promo ? PROMOS[promo] : 0, clubFree);
        const shop = (x) => x.link || "https://www.google.com/search?tbm=shop&q=" + encodeURIComponent(x.title);
        const notes = ((promo ? promoNote(promo) + "\n" : "") + (clubFree ? "Club · sin cargo de servicio\n" : "") + "Chariot (" + items.length + " articles) :\n" + items.map((x) => x.qty + " × " + x.title + (x.store ? " (" + x.store + ")" : "") + " · US$" + x.price + (x.notes ? " · " + x.notes : "") + " · " + shop(x)).join("\n")).slice(0, 3000);
        const auto = knownPrice(items);
        let row = await insertOrder(db, { lang, name, whatsapp, email: u.email, link: shop(items[0]), notes, price, qty: 1, lb: Math.max(0.1, lb), delivery, address, q, userId: u.id, catalog: auto, clubFree });
        if (!row) return fail("server_busy", 503);
        await db.batch([db.prepare("DELETE FROM enc_cart WHERE user_id = ?").bind(u.id), db.prepare("DELETE FROM enc_cart_state WHERE user_id = ?").bind(u.id)]);
        if (!u.phone) await db.prepare("UPDATE users SET phone = ? WHERE id = ?").bind(whatsapp, u.id).run().catch(() => null);
        await event(db, row.number, "created", rd(row.total) + " · " + name + " · chariot" + (promo ? " · code " + promo : ""));
        if (auto) row = await autoConfirm(db, row);
        const jobs = mailClient(env, db, row, auto ? "confirmed" : "created", url.origin).then(() => mailAdmin(env, db, row, auto ? "Nouvelle commande Encárgalo (chariot) — prix catalogue, paiement ouvert" : "Nouvelle commande Encárgalo (chariot)", url.origin));
        if (c.waitUntil) c.waitUntil(jobs.catch(() => {})); else await jobs.catch(() => {});
        return json({ ok: true, number: row.number, total: row.total, url: "/encargalo/pedido/?n=" + row.number + "&k=" + row.akey }, 201);
      }
      return fail("not_found", 404);
    }

    // ---------- Puntos + Encárgalo Club (compte client connecté) ----------
    if (path === "club/return" && method === "GET") {
      // Retour de PayPal après l'abonnement : le cookie du compte n'est pas renvoyé depuis paypal.com, on lit l'abonnement chez PayPal
      const sid = str(url.searchParams.get("subscription_id") || "", 64);
      let ok = false;
      if (/^I-[A-Z0-9]{6,40}$/.test(sid) && env.PAYPAL_CLIENT_ID && env.PAYPAL_SECRET) {
        const r = await pp(env, await ppToken(env), "/v1/billing/subscriptions/" + encodeURIComponent(sid)).catch(() => null);
        const m = r && r.ok && r.data ? await syncSub(db, r.data) : null;
        ok = !!m && (m.status === "ACTIVE" || m.status === "APPROVED");
        await event(db, "-", "club", "retour " + sid + " · " + (m ? m.status : "inconnu"));
      }
      return Response.redirect(url.origin + "/encargalo/?club=" + (ok ? "ok" : "pendiente") + "#club", 302);
    }
    if (path === "club" || path.startsWith("club/")) {
      const u = await customer(db, req);
      if (!u) return path === "club" && method === "GET" ? json({ ok: true, user: null, price: CLUB, rates: PTS, rewards: rewardsView() }) : fail("login_required", 401);
      if (path === "club" && method === "GET") {
        const m = await clubOf(env, db, u.id, url.searchParams.get("fresh") === "1");
        const points = await pointsOf(db, u.id); // avant l'historique : une expiration y apparaît tout de suite
        const hist =(await db.prepare("SELECT at, delta, kind, number, detail FROM enc_points WHERE user_id = ? ORDER BY id DESC LIMIT 30").bind(u.id).all()).results || [];
        return json({ ok: true, user: { name: u.name || "", email: u.email, phone: u.phone || "" }, points, history: hist, price: CLUB, rates: PTS, rewards: rewardsView(),
          club: { active: clubActive(m), status: m ? m.status : "", paid_until: m ? m.paid_until : null, since: m ? m.since : null, free_left: clubActive(m) ? await clubFreeLeft(env, db, u.id) : 0 }, paypal: !!(env.PAYPAL_CLIENT_ID && env.PAYPAL_SECRET) });
      }
      if (path === "club/subscribe" && method === "POST") {
        if (!env.PAYPAL_CLIENT_ID || !env.PAYPAL_SECRET) return fail("paypal_off", 503);
        if (await limited(db, "enc-club:" + u.id, 10, 86400)) return fail("too_many", 429);
        if (clubActive(await clubOf(env, db, u.id, true))) return fail("already_member", 409);
        const b = await body(req) || {};
        const lang = LANGS.includes(b.lang) ? b.lang : (LANGS.includes(u.lang) ? u.lang : "es");
        const token = await ppToken(env);
        const plan = await clubPlan(env, db, token);
        const r = await pp(env, token, "/v1/billing/subscriptions", "POST", {
          plan_id: plan, custom_id: u.id, subscriber: { email_address: u.email },
          application_context: { brand_name: "Encárgalo", locale: { es: "es-DO", fr: "fr-FR", en: "en-US" }[lang], shipping_preference: "NO_SHIPPING", user_action: "SUBSCRIBE_NOW",
            return_url: url.origin + "/encargalo/api/club/return", cancel_url: url.origin + "/encargalo/?club=cancelado#club" },
        });
        if (!r.ok || !r.data || !r.data.id) { await event(db, "-", "paypal_error", "club " + r.status + " " + JSON.stringify(r.data || {}).slice(0, 200)); return fail("paypal_error", 502); }
        const link = ((r.data.links || []).find((l) => l.rel === "approve") || {}).href;
        if (!link || (!/^https:\/\/[a-z0-9.-]*paypal\.com\//i.test(link) && !env.PAYPAL_API)) return fail("paypal_error", 502);
        await syncSub(db, r.data);
        await event(db, "-", "club", "abonnement lancé " + r.data.id + " · " + u.email);
        return json({ ok: true, approve: link });
      }
      // Échange d'une récompense : commande catalogue créée, payée entièrement en points (livraison offerte au Club à Santo Domingo)
      if (path === "club/redeem" && method === "POST") {
        const b = await body(req); if (!b) return fail("bad_request");
        const r = REWARDS.find((x) => x.id === b.id); if (!r) return fail("not_found", 404);
        if (await limited(db, "enc-redeem:" + u.id, 10, 86400)) return fail("too_many", 429);
        const lang = LANGS.includes(b.lang) ? b.lang : "es";
        const name = str(b.name, 100) || u.name || "", whatsapp = str(b.whatsapp, 40) || u.phone || "";
        const delivery = delMode(b.delivery), address = delivery !== "pickup" ? str(b.address, 300) : "";
        const errs = [];
        if (name.replace(/[^A-Za-zÀ-ÿ]/g, "").length < 2) errs.push("name");
        if (digits(whatsapp).length < 7) errs.push("whatsapp");
        if (delivery !== "pickup" && address.length < 5) errs.push("address");
        if (errs.length) return json({ ok: false, error: "invalid", fields: errs }, 400);
        const club = clubActive(await clubOf(env, db, u.id));
        const lb = rewardLb(r), q = quote(r.price, 1, lb, delFee(delivery));
        const waive = club && delivery === "home" ? q.del : 0;
        const cost = q.total - waive;
        const bal = await pointsOf(db, u.id);
        if (bal < cost) return json({ ok: false, error: "not_enough", need: cost - bal }, 409);
        let row = await insertOrder(db, { lang, name, whatsapp, email: String(u.email).toLowerCase(), link: r.url, notes: "Canje de puntos · " + r.n.es, price: r.price, qty: 1, lb, delivery, address, q, userId: u.id, catalog: true });
        if (!row) return fail("server_busy", 503);
        await event(db, row.number, "created", rd(row.total) + " · " + name + " · canje de puntos (" + r.id + ")");
        row = await autoConfirm(db, row);
        const upd = await db.prepare("UPDATE enc_orders SET points_used = ?, del_waived = ?, total = 0, updated_at = ? WHERE number = ? AND points_used = 0").bind(cost, waive, now(), row.number).run();
        if (!upd.meta || upd.meta.changes !== 1) return fail("server_busy", 503);
        await addPoints(db, u.id, -cost, "redeem", row.number, r.n.es);
        await event(db, row.number, "points", "−" + cost + " points · récompense " + r.id + (waive ? " · livraison offerte Club" : ""));
        if (!u.phone) await db.prepare("UPDATE users SET phone = ? WHERE id = ?").bind(whatsapp, u.id).run().catch(() => null);
        await setStatus(c, await getOrder(db, row.number), "paid", { paid_at: now(), pay_method: "puntos" }, "client");
        return json({ ok: true, number: row.number, url: "/encargalo/pedido/?n=" + row.number + "&k=" + row.akey, points: await pointsOf(db, u.id) }, 201);
      }
      if (path === "club/cancel" && method === "POST") {
        const m = await db.prepare("SELECT * FROM enc_members WHERE user_id = ?").bind(u.id).first();
        if (!m || !m.sub_id || m.status !== "ACTIVE") return fail("not_member", 409);
        const r = await pp(env, await ppToken(env), "/v1/billing/subscriptions/" + encodeURIComponent(m.sub_id) + "/cancel", "POST", { reason: "Cancelado por el cliente desde Encárgalo" });
        if (!r.ok && r.status !== 422) return fail("paypal_error", 502);
        await clubOf(env, db, u.id, true);
        await event(db, "-", "club", "résiliation " + m.sub_id + " · " + u.email);
        return json({ ok: true });
      }
      return fail("not_found", 404);
    }

    // ---------- Retrouver sa commande (numéro + e-mail ou WhatsApp) ----------
    if (path === "lookup" && method === "POST") {
      const b = await body(req); if (!b) return fail("bad_request");
      if (await limited(db, "enc-look:" + ip, 20, 900)) return fail("too_many", 429);
      const n = normNum(b.number), contact = str(b.contact, 254).toLowerCase();
      const o = n ? await getOrder(db, n) : null;
      const d = digits(contact), w = o ? digits(o.whatsapp) : "";
      const ok = o && contact && ((o.email && contact === o.email) || (d.length >= 7 && w.length >= 7 && d.slice(-7) === w.slice(-7)));
      if (!ok) return fail("not_found", 404);
      return json({ ok: true, number: o.number, key: o.akey });
    }

    // ---------- Page « Mi pedido » ----------
    const pub = /^order\/(EN-\d{4,7})(?:\/(receipt|paypal|points))?$/.exec(path);
    if (pub) {
      const o = await getOrder(db, pub[1]);
      let key = url.searchParams.get("k") || "";
      let b = null;
      if (method === "POST") { b = await body(req); key = b && b.k; }
      if (!o || typeof key !== "string" || key.length !== o.akey.length || key !== o.akey) return fail("not_found", 404);
      if (!pub[2] && method === "GET") {
        const view = publicView(o, env, await bankInfo(db, env));
        view.points = await pointsView(env, db, o, await customer(db, req).catch(() => null)).catch(() => null);
        return json({ ok: true, order: view });
      }

      // Puntos Encárgalo : le titulaire connecté applique ses points (ou les retire) avant de payer
      if (pub[2] === "points" && method === "POST") {
        if (!o.confirmed_at || o.status !== "received") return fail("not_payable", 409);
        if (o.receipt_at) return fail("receipt_pending", 409);
        const u = await customer(db, req);
        if (!u) return fail("login_required", 401);
        if (!(await ownOrder(db, o, u))) return fail("not_owner", 403);
        if (await limited(db, "enc-pts:" + o.number, 30, 86400)) return fail("too_many", 429);
        const used = Number(o.points_used) || 0;
        if (b.use && !used) {
          const waive = delWaiver(o, clubActive(await clubOf(env, db, u.id)));
          const take = Math.min(await pointsOf(db, u.id), pointsCap(o, waive));
          if (take <= 0) return fail("no_points", 409);
          const r = await db.prepare("UPDATE enc_orders SET points_used = ?, del_waived = ?, total = total - ?, pay_ref = '', pay_usd = '', updated_at = ? WHERE number = ? AND points_used = 0 AND status = 'received'").bind(take, waive, take + waive, now(), o.number).run();
          if (r.meta && r.meta.changes === 1) {
            await addPoints(db, u.id, -take, "redeem", o.number);
            await event(db, o.number, "points", "−" + take + " points utilisés (" + rd(take) + ")" + (waive ? " + livraison offerte Club (" + rd(waive) + ")" : ""));
            // Tout payé en points (commande catalogue) : la commande passe en « payée »
            if (o.total - take - waive <= 0) await setStatus(c, { ...(await getOrder(db, o.number)) }, "paid", { paid_at: now(), pay_method: "puntos" }, "client");
          }
        } else if (!b.use && used) {
          const back = used + (Number(o.del_waived) || 0);
          const r = await db.prepare("UPDATE enc_orders SET points_used = 0, del_waived = 0, total = total + ?, pay_ref = '', pay_usd = '', updated_at = ? WHERE number = ? AND points_used = ? AND status = 'received'").bind(back, now(), o.number, used).run();
          if (r.meta && r.meta.changes === 1) {
            await addPoints(db, u.id, used, "refund", o.number, "retirados del pedido");
            await event(db, o.number, "points", "+" + used + " points rendus (retirés de la commande)");
          }
        }
        const fresh = await getOrder(db, o.number);
        const view = publicView(fresh, env, await bankInfo(db, env));
        view.points = await pointsView(env, db, fresh, u);
        return json({ ok: true, order: view });
      }

      if (pub[2] === "receipt" && method === "POST") {
        if (!o.confirmed_at || o.status !== "received") return fail("not_payable", 409);
        if (await limited(db, "enc-rcpt:" + o.number, 8, 86400)) return fail("too_many", 429);
        const m = /^data:(image\/(?:jpeg|png|webp)|application\/pdf);base64,([A-Za-z0-9+/=]+)$/.exec(typeof b.data === "string" ? b.data : "");
        if (!m) return fail("bad_file");
        if (m[2].length > 1400000) return fail("file_too_big", 413);
        let bytes; try { bytes = b64bytes(m[2]); } catch (e) { return fail("bad_file"); }
        const mime = sniff(bytes); if (!mime) return fail("bad_file");
        await db.batch([
          db.prepare("INSERT INTO enc_receipts (number, mime, b64, created_at) VALUES (?, ?, ?, ?) ON CONFLICT(number) DO UPDATE SET mime = excluded.mime, b64 = excluded.b64, created_at = excluded.created_at").bind(o.number, mime, m[2], now()),
          db.prepare("UPDATE enc_orders SET receipt_at = ?, updated_at = ? WHERE number = ?").bind(now(), now(), o.number),
        ]);
        await event(db, o.number, "receipt", mime);
        const job = mailAdmin(env, db, o, "Reçu de virement à valider", url.origin);
        if (c.waitUntil) c.waitUntil(job.catch(() => {})); else await job.catch(() => {});
        return json({ ok: true });
      }

      if (pub[2] === "paypal" && method === "POST") {
        if (!o.confirmed_at || o.status !== "received") return fail("not_payable", 409);
        if (!env.PAYPAL_CLIENT_ID || !env.PAYPAL_SECRET) return fail("paypal_off", 503);
        if (await limited(db, "enc-pp:" + o.number, 20, 86400)) return fail("too_many", 429);
        const usd = publicView(o, env).pay.usd;
        const token = await ppToken(env);
        const back = url.origin + "/encargalo/api/paypal/return?n=" + o.number + "&k=" + o.akey;
        const locale = { es: "es-DO", fr: "fr-FR", en: "en-US" }[o.lang] || "es-DO";
        const r = await pp(env, token, "/v2/checkout/orders", "POST", {
          intent: "CAPTURE",
          purchase_units: [{ reference_id: o.number, custom_id: o.number, description: ("Encárgalo " + o.number).slice(0, 127), amount: { currency_code: "USD", value: usd } }],
          payment_source: { paypal: { experience_context: { brand_name: "Encárgalo", user_action: "PAY_NOW", shipping_preference: "NO_SHIPPING", locale, landing_page: b && b.mode === "card" ? "GUEST_CHECKOUT" : b && b.mode === "paypal" ? "LOGIN" : "NO_PREFERENCE", return_url: back, cancel_url: url.origin + "/encargalo/pedido/?n=" + o.number + "&k=" + o.akey + "&pago=cancelado" } } },
        }, { "PayPal-Request-Id": "ord-" + o.number + "-" + usd + "-" + (b && b.mode === "card" ? "c" : "p") + "-" + Math.floor(Date.now() / 600000) });
        if (!r.ok) { await event(db, o.number, "paypal_error", r.status + " " + JSON.stringify(r.data || {}).slice(0, 200)); return fail("paypal_error", 502); }
        const link = ((r.data.links || []).find((l) => l.rel === "payer-action" || l.rel === "approve") || {}).href;
        if (!link || !/^https:\/\/[a-z0-9.-]*paypal\.com\//i.test(link) && !env.PAYPAL_API) return fail("paypal_error", 502);
        await db.prepare("UPDATE enc_orders SET pay_ref = ?, pay_usd = ?, updated_at = ? WHERE number = ?").bind(r.data.id, usd, now(), o.number).run();
        await event(db, o.number, "paypal_start", "US$" + usd + " · " + r.data.id);
        return json({ ok: true, approve: link });
      }
      return fail("not_found", 404);
    }

    // ---------- Retour de PayPal après validation par le client ----------
    if (path === "paypal/return" && method === "GET") {
      const n = normNum(url.searchParams.get("n")), k = url.searchParams.get("k") || "", tok = str(url.searchParams.get("token") || "", 64);
      const o = n ? await getOrder(db, n) : null;
      const page = (q) => Response.redirect(url.origin + "/encargalo/pedido/?n=" + n + "&k=" + encodeURIComponent(k) + q, 302);
      if (!o || k !== o.akey) return Response.redirect(url.origin + "/encargalo/pedido/", 302);
      if (!tok || tok !== o.pay_ref) return page("&pago=error");
      const r = await ppSettle(c, tok).catch((e) => ({ ok: false, why: String(e && e.message || e) }));
      if (!r.ok) await event(db, n, "paypal_return_fail", r.why);
      return page(r.ok ? "&pago=ok" : "&pago=pendiente");
    }

    // ---------- Webhook PayPal (signature vérifiée par PayPal) ----------
    if (path === "paypal/webhook" && method === "POST") {
      if (!env.PAYPAL_CLIENT_ID || !env.PAYPAL_SECRET || !env.PAYPAL_WEBHOOK_ID) return fail("paypal_off", 503);
      const raw = await req.text();
      if (raw.length > 100000) return fail("too_big", 413);
      let evt; try { evt = JSON.parse(raw); } catch (e) { return fail("bad_request"); }
      const h = (n) => req.headers.get(n) || "";
      const token = await ppToken(env);
      const v = await pp(env, token, "/v1/notifications/verify-webhook-signature", "POST", {
        auth_algo: h("paypal-auth-algo"), cert_url: h("paypal-cert-url"), transmission_id: h("paypal-transmission-id"),
        transmission_sig: h("paypal-transmission-sig"), transmission_time: h("paypal-transmission-time"), webhook_id: env.PAYPAL_WEBHOOK_ID, webhook_event: evt,
      });
      if (!v.ok || !v.data || v.data.verification_status !== "SUCCESS") return fail("bad_signature", 400);
      const res = evt.resource || {};
      let ppOrderId = null;
      if (evt.event_type === "CHECKOUT.ORDER.APPROVED") ppOrderId = res.id;
      if (evt.event_type === "PAYMENT.CAPTURE.COMPLETED") ppOrderId = ((res.supplementary_data || {}).related_ids || {}).order_id;
      if (ppOrderId) {
        const r = await ppSettle(c, ppOrderId).catch((e) => ({ ok: false, why: String(e && e.message || e) }));
        if (!r.ok && r.o) await event(db, r.o.number, "paypal_webhook_fail", r.why);
      }
      // Encárgalo Club : activation, résiliation, suspension, renouvellement payé → on relit l'abonnement chez PayPal
      const subId = /^BILLING\.SUBSCRIPTION\./.test(evt.event_type || "") ? res.id : evt.event_type === "PAYMENT.SALE.COMPLETED" ? res.billing_agreement_id : null;
      if (subId && /^I-[A-Z0-9]{6,40}$/.test(String(subId))) {
        const r = await pp(env, token, "/v1/billing/subscriptions/" + encodeURIComponent(subId)).catch(() => null);
        const m = r && r.ok && r.data ? await syncSub(db, r.data) : null;
        await event(db, "-", "club", (evt.event_type || "") + " · " + subId + " · " + (m ? m.status : "inconnu"));
      }
      return json({ ok: true });
    }

    // ---------- Connexion à la gestion Encárgalo (indépendante de Kapicua) ----------
    if (path === "admin/login" && method === "POST") {
      const b = await body(req); if (!b) return fail("bad_request");
      if (await limited(db, "encadm:" + ip, 6, 900)) return fail("too_many", 429);
      const row = await encAdminRow(db);
      if (!row) return fail("not_set", 401);
      if (!sameHex(await pbkdf2(typeof b.password === "string" ? b.password : "", row.salt), row.hash)) return fail("bad_credentials", 401);
      return json({ ok: true }, 200, { "set-cookie": await newEncSession(db) });
    }
    if (path === "admin/forgot" && method === "POST") {
      if (await limited(db, "encforgot:" + ip, 3, 900)) return fail("too_many", 429);
      const row = await encAdminRow(db);
      const to = (row && row.email) || env.ENC_ADMIN_EMAIL || DEFAULT_RECOVERY;
      const token = hex(crypto.getRandomValues(new Uint8Array(32)));
      await db.prepare("DELETE FROM enc_admin_reset WHERE expires_at < ?").bind(now()).run();
      await db.prepare("INSERT INTO enc_admin_reset (token_hash, expires_at) VALUES (?, ?)").bind(await sha256(token), new Date(Date.now() + 30 * 60e3).toISOString()).run();
      const link = url.origin + "/encargalo/gestion/?reset=" + token;
      const r = await sendMail(env, to, "Encárgalo · nouveau mot de passe de la gestion",
        "Pour choisir un nouveau mot de passe de la gestion Encárgalo, ouvrez ce lien (valable 30 minutes) :\n\n" + link + "\n\nSi vous n'avez rien demandé, ignorez cet e-mail.",
        "<p style=\"font-family:Arial,sans-serif;line-height:1.6\">Pour choisir un nouveau mot de passe de la gestion Encárgalo, ouvrez ce lien (valable 30 minutes) :</p><p><a href=\"" + link + "\">Choisir un nouveau mot de passe</a></p><p style=\"font-family:Arial,sans-serif;color:#777\">Si vous n'avez rien demandé, ignorez cet e-mail.</p>");
      await event(db, "-", r.ok ? "mail" : "mail_fail", "reset gestion · " + r.detail);
      const masked = to.replace(/^(.).*(@.*)$/, "$1•••$2");
      return r.ok ? json({ ok: true, to: masked }) : fail("mail_failed", 502);
    }
    if (path === "admin/reset" && method === "POST") {
      const b = await body(req); if (!b) return fail("bad_request");
      if (await limited(db, "encreset:" + ip, 6, 900)) return fail("too_many", 429);
      const token = typeof b.token === "string" ? b.token : "", nxt = typeof b.next === "string" ? b.next : "";
      if (!/^[0-9a-f]{64}$/.test(token)) return fail("bad_token");
      if (nxt.length < 10 || nxt.length > 200) return fail("weak_password");
      await encAdminRow(db);
      const th = await sha256(token);
      const t = await db.prepare("SELECT expires_at FROM enc_admin_reset WHERE token_hash = ?").bind(th).first();
      if (!t || t.expires_at < now()) return fail("bad_token");
      await db.prepare("DELETE FROM enc_admin_reset").run();
      await setEncPassword(db, nxt);
      return json({ ok: true }, 200, { "set-cookie": await newEncSession(db) });
    }
    if (path === "admin/logout" && method === "POST") {
      const token = readCookie(req, ENC_ADMIN_COOKIE);
      if (/^[0-9a-f]{64}$/.test(token)) await db.prepare("DELETE FROM sessions WHERE token_hash = ?").bind(await sha256(token)).run();
      return json({ ok: true }, 200, { "set-cookie": ENC_ADMIN_COOKIE + "=; Path=/; Secure; HttpOnly; SameSite=Strict; Max-Age=0" });
    }

    // ---------- Tableau de bord (session admin) ----------
    if (path.startsWith("admin/")) {
      if (!(await isAdmin(db, req))) return fail("login_required", 401);

      if (path === "admin/account" && method === "GET") {
        const row = await encAdminRow(db);
        return json({ ok: true, email: (row && row.email) || env.ENC_ADMIN_EMAIL || DEFAULT_RECOVERY });
      }
      if (path === "admin/account" && method === "POST") {
        const b = await body(req); if (!b) return fail("bad_request");
        if (await limited(db, "encacct:" + ip, 6, 900)) return fail("too_many", 429);
        const row = await encAdminRow(db);
        if (!row || !sameHex(await pbkdf2(typeof b.current === "string" ? b.current : "", row.salt), row.hash)) return fail("bad_credentials", 401);
        if (typeof b.email === "string" && b.email.trim()) {
          const e = b.email.trim().toLowerCase(); if (!validEmail(e)) return fail("bad_email");
          await db.prepare("UPDATE enc_admin SET email = ?, updated_at = ? WHERE id = 1").bind(e, now()).run();
        }
        if (typeof b.next === "string" && b.next) {
          if (b.next.length < 10 || b.next.length > 200) return fail("weak_password");
          const email = row.email;
          await setEncPassword(db, b.next);
          if (email) await db.prepare("UPDATE enc_admin SET email = ? WHERE id = 1").bind(email).run();
          return json({ ok: true }, 200, { "set-cookie": await newEncSession(db) });
        }
        return json({ ok: true });
      }

      if (path === "admin/settings" && method === "POST") {
        const b = await body(req); if (!b || (typeof b.bank !== "string" && typeof b.serper !== "string")) return fail("bad_request");
        if (typeof b.bank === "string") {
          const v = b.bank.replace(/\r/g, "").trim().slice(0, 800);
          if (v) await db.prepare("INSERT INTO enc_settings (k, v, updated_at) VALUES ('bank', ?, ?) ON CONFLICT(k) DO UPDATE SET v = excluded.v, updated_at = excluded.updated_at").bind(v, now()).run();
          else await db.prepare("DELETE FROM enc_settings WHERE k = 'bank'").run();
        }
        // Clé Serper collée depuis la page de gestion (jamais renvoyée en clair, seulement ses 4 derniers caractères)
        if (typeof b.serper === "string") {
          const k = b.serper.trim();
          if (k && !/^[A-Za-z0-9_-]{20,100}$/.test(k)) return fail("bad_key");
          if (k) await db.prepare("INSERT INTO enc_settings (k, v, updated_at) VALUES ('serper', ?, ?) ON CONFLICT(k) DO UPDATE SET v = excluded.v, updated_at = excluded.updated_at").bind(k, now()).run();
          else await db.prepare("DELETE FROM enc_settings WHERE k = 'serper'").run();
        }
        return json({ ok: true });
      }
      if (path === "admin/carts" && method === "GET") {
        if (c.waitUntil) c.waitUntil(cartSweep(env, db, url.origin).catch(() => {}));
        const rows = (await db.prepare(`SELECT s.user_id, s.updated_at, s.reminded_at, s.reminders, s.optout, u.email, u.name, u.phone, u.lang,
          (SELECT COUNT(*) FROM enc_cart c WHERE c.user_id = s.user_id) AS n FROM enc_cart_state s JOIN users u ON u.id = s.user_id ORDER BY s.updated_at DESC LIMIT 100`).all()).results || [];
        const out = [];
        for (const r of rows.filter((x) => x.n > 0)) { const items = await cartItems(db, r.user_id); out.push({ ...r, items, total: cartQuote(items, CFG.delivery).q.total }); }
        return json({ ok: true, carts: out });
      }
      if (path === "admin/cart-remind" && method === "POST") {
        const b = await body(req); if (!b) return fail("bad_request");
        const st = await db.prepare("SELECT s.user_id, s.token, u.email, u.name, u.lang FROM enc_cart_state s JOIN users u ON u.id = s.user_id WHERE s.user_id = ?").bind(str(b.user_id, 64)).first();
        if (!st) return fail("not_found", 404);
        const r = await remindCart(env, db, url.origin, st);
        return r.ok ? json({ ok: true }) : fail("mail_failed", 502);
      }
      if (path === "admin/orders" && method === "GET") {
        const bank = await bankInfo(db, env);
        const rows = (await db.prepare("SELECT o.*, (SELECT COUNT(*) FROM enc_receipts r WHERE r.number = o.number) AS has_receipt FROM enc_orders o ORDER BY o.seq DESC LIMIT 1000").all()).results;
        const mails = (await db.prepare("SELECT number, kind, detail, at FROM enc_events WHERE kind IN ('mail_fail','paypal_error','paypal_mismatch','paypal_webhook_fail','paypal_return_fail') AND at > ? ORDER BY at DESC LIMIT 10").bind(new Date(Date.now() - 48 * 3600e3).toISOString()).all()).results;
        return json({
          ok: true, orders: rows.map((o) => ({ ...o, history: JSON.parse(o.history || "[]") })), steps: STEPS, miami: MIAMI, cfg: CFG,
          today: await summary(db, sdDayStart(0)), problems: mails,
          setup: { paypal: !!(env.PAYPAL_CLIENT_ID && env.PAYPAL_SECRET), webhook: !!env.PAYPAL_WEBHOOK_ID, paypalEnv: env.PAYPAL_ENV === "live" ? "live" : "sandbox", bank: !!bank, bankText: bank || "", search: !!(await serperKey(db, env)) || !!env.SERPAPI_KEY, searchEnd: (await serperKey(db, env)).slice(-4),
            mail: env.GMAIL_REFRESH_TOKEN ? "gmail" : env.RESEND_API_KEY ? "resend" : (env.CF_EMAIL_TOKEN && env.CF_ACCOUNT_ID ? "cloudflare" : "") },
        });
      }
      if (path === "admin/club" && method === "GET") {
        const rows = (await db.prepare(`SELECT u.id, u.email, u.name, u.phone, m.status, m.since, m.paid_until, m.sub_id,
          (SELECT COALESCE(SUM(delta), 0) FROM enc_points p WHERE p.user_id = u.id) AS points,
          (SELECT COALESCE(SUM(delta), 0) FROM enc_points p WHERE p.user_id = u.id AND p.kind = 'earn') AS earned
          FROM users u LEFT JOIN enc_members m ON m.user_id = u.id
          WHERE u.site = 'encargalo' AND (m.user_id IS NOT NULL OR EXISTS (SELECT 1 FROM enc_points p WHERE p.user_id = u.id))
          ORDER BY points DESC LIMIT 300`).all()).results || [];
        const out = rows.map((r) => ({ ...r, active: clubActive(r) }));
        return json({ ok: true, members: out, price: CLUB, rates: PTS, liability: out.reduce((a, r) => a + Math.max(0, r.points), 0) });
      }
      if (path === "admin/points" && method === "POST") {
        const b = await body(req); if (!b) return fail("bad_request");
        const uid = str(b.user_id, 64), delta = Math.round(Number(b.delta) || 0);
        if (!uid || !delta || Math.abs(delta) > 100000) return fail("bad_request");
        const user = await db.prepare("SELECT id FROM users WHERE id = ? AND site = 'encargalo'").bind(uid).first();
        if (!user) return fail("not_found", 404);
        await addPoints(db, uid, delta, "adjust", "", str(b.detail, 200) || "ajuste manual");
        return json({ ok: true, points: await pointsOf(db, uid) });
      }
      if (path === "admin/summary" && method === "GET") return json({ ok: true, ...(await summary(db, url.searchParams.get("since") || sdDayStart(1))) });

      if (path === "admin/receipt" && method === "GET") {
        const r = await db.prepare("SELECT mime, b64 FROM enc_receipts WHERE number = ?").bind(normNum(url.searchParams.get("n"))).first();
        if (!r) return fail("not_found", 404);
        return new Response(b64bytes(r.b64), { headers: { "content-type": r.mime, "cache-control": "no-store", "x-content-type-options": "nosniff", "content-security-policy": "default-src 'none'; img-src 'self'; style-src 'unsafe-inline'", "content-disposition": "inline" } });
      }

      if (path === "admin/export.csv" && method === "GET") {
        const rows = (await db.prepare("SELECT * FROM enc_orders ORDER BY seq").all()).results;
        const cols = ["number", "created_at", "status", "name", "whatsapp", "email", "link", "notes", "price", "qty", "lbs", "delivery", "address", "goods_rd", "courier_rd", "fee_rd", "delivery_rd", "estimate", "total", "confirmed_at", "paid_at", "pay_method", "pay_ref", "pay_usd", "tracking", "client_msg", "admin_note"];
        const csv = "﻿" + [cols.join(";"), ...rows.map((r) => cols.map((k) => csvCell(r[k])).join(";"))].join("\r\n");
        return new Response(csv, { headers: { "content-type": "text/csv; charset=utf-8", "cache-control": "no-store", "content-disposition": 'attachment; filename="encargalo-commandes-' + now().slice(0, 10) + '.csv"' } });
      }

      if (path === "admin/action" && method === "POST") {
        const b = await body(req); if (!b) return fail("bad_request");
        const o = await getOrder(db, normNum(b.number));
        if (!o) return fail("not_found", 404);
        const a = b.action;
        if (a === "confirm") {
          if (o.status !== "received") return fail("bad_state", 409);
          // Sans nouveau prix : on repart du prix avant points et livraison offerte (les points sont rendus juste après)
          const total = b.total == null || b.total === "" ? o.total + (Number(o.points_used) || 0) + (Number(o.del_waived) || 0) : Math.round(Number(b.total));
          if (!(total > 0) || total > 10000000) return fail("bad_total");
          const msg = b.client_msg !== undefined ? str(b.client_msg, 600) : o.client_msg;
          // Points déjà appliqués : rendus au client (il les réapplique sur le nouveau prix)
          if (Number(o.points_used) > 0 && o.user_id) { await addPoints(db, o.user_id, Number(o.points_used), "refund", o.number, "nuevo precio confirmado"); await event(db, o.number, "points", "+" + o.points_used + " points rendus (prix reconfirmé)"); }
          await db.prepare("UPDATE enc_orders SET total = ?, client_msg = ?, confirmed_at = ?, pay_ref = '', pay_usd = '', points_used = 0, del_waived = 0, updated_at = ? WHERE number = ?").bind(total, msg, now(), now(), o.number).run();
          await event(db, o.number, "confirmed", rd(total));
          const fresh = { ...o, total, client_msg: msg, confirmed_at: now() };
          const job = mailClient(env, db, fresh, "confirmed", url.origin);
          if (c.waitUntil) c.waitUntil(job.catch(() => {})); else await job.catch(() => {});
          return json({ ok: true });
        }
        if (a === "status") {
          if (!ALL.includes(b.to) || b.to === o.status) return fail("bad_status");
          const extra = {};
          if (b.to === "paid" && !o.paid_at) { extra.paid_at = now(); extra.pay_method = o.pay_method || "manuel"; }
          await setStatus(c, o, b.to, extra, "admin");
          return json({ ok: true });
        }
        if (a === "receipt_ok" || a === "receipt_no") {
          if (!o.receipt_at) return fail("no_receipt", 409);
          await db.prepare("DELETE FROM enc_receipts WHERE number = ?").bind(o.number).run();
          if (a === "receipt_ok") {
            if (o.status !== "received") return fail("bad_state", 409);
            await setStatus(c, o, "paid", { paid_at: now(), pay_method: "virement", receipt_at: null }, "admin");
          } else {
            await db.prepare("UPDATE enc_orders SET receipt_at = NULL, updated_at = ? WHERE number = ?").bind(now(), o.number).run();
            await event(db, o.number, "receipt_rejected");
            const job = mailClient(env, db, o, "receipt_no", url.origin);
            if (c.waitUntil) c.waitUntil(job.catch(() => {})); else await job.catch(() => {});
          }
          return json({ ok: true });
        }
        if (a === "save") {
          await db.prepare("UPDATE enc_orders SET tracking = ?, admin_note = ?, client_msg = ?, updated_at = ? WHERE number = ?")
            .bind(b.tracking !== undefined ? str(b.tracking, 120) : o.tracking, b.admin_note !== undefined ? str(b.admin_note, 1000) : o.admin_note, b.client_msg !== undefined ? str(b.client_msg, 600) : o.client_msg, now(), o.number).run();
          return json({ ok: true });
        }
        if (a === "delete") {
          if (o.status !== "cancelled") return fail("cancel_first", 409);
          await db.batch([db.prepare("DELETE FROM enc_receipts WHERE number = ?").bind(o.number), db.prepare("DELETE FROM enc_orders WHERE number = ?").bind(o.number), db.prepare("DELETE FROM enc_events WHERE number = ?").bind(o.number)]);
          return json({ ok: true });
        }
        return fail("bad_action");
      }
    }
    return fail("not_found", 404);
  } catch (e) {
    try { await event(db, "-", "error", path + " · " + String(e && e.message || e)); } catch (x) {}
    return fail("server_error", 500);
  }
}
