// Kapicua — GET /api/<slug>/disponibilites : dates déjà prises de chaque logement, lues dans ses calendriers iCal (Airbnb, Booking…).
// Les liens iCal sont privés (le dépôt est public) : ils sont dans D1, table kap_settings, clé « ical:<slug> » :
//   [[liens du logement 1], [liens du logement 2], …], dans l'ordre des logements du site. Ajouter un lien suffit, sans toucher au code.
// Réponse : { logements: [ [["2027-01-01","2027-01-04"], …] | null, … ] } (arrivée, départ). null = calendrier jamais lu.
// Seules les dates sortent d'ici : jamais les liens, les noms ni les détails de réservation.

const FRAIS = 10 * 60 * 1000;   // on relit les calendriers au plus toutes les 10 minutes
const j = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" } });

const jour = (v) => v.slice(0, 4) + "-" + v.slice(4, 6) + "-" + v.slice(6, 8);

export function lire(ics) {
  if (!/BEGIN:VCALENDAR/.test(ics) || !/END:VCALENDAR/.test(ics)) throw new Error("pas un calendrier");
  const dates = [];
  for (const bloc of ics.replace(/\r?\n[ \t]/g, "").split("BEGIN:VEVENT").slice(1)) {
    const v = (n) => (bloc.match(new RegExp("^" + n + "[^:\\r\\n]*:(\\d{8})", "m")) || [])[1];
    const a = v("DTSTART"), d = v("DTEND");
    if (!a || /^STATUS:CANCELLED/m.test(bloc)) continue;
    let fin = d ? jour(d) : "";
    if (fin <= jour(a)) { const x = new Date(jour(a) + "T12:00Z"); x.setUTCDate(x.getUTCDate() + 1); fin = x.toISOString().slice(0, 10); }
    dates.push([jour(a), fin]);
  }
  return dates;
}

async function calendrier(lien) {
  const r = await fetch(lien, { headers: { "user-agent": "Mozilla/5.0 (compatible; Kapicua calendrier)" }, signal: AbortSignal.timeout(8000) });
  if (!r.ok) throw new Error("HTTP " + r.status);
  return lire(await r.text());
}

export async function onRequestGet({ env, params }) {
  const slug = String(params.slug || "").replace(/[^a-z0-9-]/g, "");
  const cle = "ical:" + slug, memo = "ical-lu:" + slug;
  const { results } = await env.DB.prepare("SELECT k, v FROM kap_settings WHERE k IN (?1, ?2)").bind(cle, memo).all();
  const lit = (k) => { const l = results.find((x) => x.k === k); return l ? JSON.parse(l.v) : null; };
  const liens = lit(cle);
  if (!liens) return j({ erreur: "inconnu" }, 404);
  const avant = lit(memo) || { le: 0, cal: {} };
  const memes = liens.flat().every((u) => u in avant.cal);
  if (!memes || Date.now() - avant.le > FRAIS) {
    const cal = {};
    await Promise.all(liens.flat().map(async (u) => {
      try { cal[u] = await calendrier(u); } catch (e) { console.log(slug, "calendrier illisible", String(e)); cal[u] = avant.cal[u] || null; }
    }));
    avant.cal = cal;
    await env.DB.prepare("INSERT INTO kap_settings (k, v, updated_at) VALUES (?1, ?2, ?3) ON CONFLICT(k) DO UPDATE SET v=excluded.v, updated_at=excluded.updated_at")
      .bind(memo, JSON.stringify({ le: Date.now(), cal }), new Date().toISOString()).run();
  }
  const hier = new Date(Date.now() - 864e5).toISOString().slice(0, 10);
  return j({ logements: liens.map((l) => {
    const lus = l.map((u) => avant.cal[u]).filter(Boolean);
    return lus.length ? lus.flat().filter((x) => x[1] > hier).sort((a, b) => (a[0] < b[0] ? -1 : 1)) : null;
  }) });
}
