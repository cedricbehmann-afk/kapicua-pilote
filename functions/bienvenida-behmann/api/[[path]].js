// Gestion de Bienvenida Behmann (ménage, entretien de villas) — heures dictées, villas, clients, factures.
// Base D1 liée sous le nom DB (kapicua-comptes). Tables bb_* créées automatiquement.
// Accès : code PIN (haché PBKDF2 dans bb_settings), session par cookie __Host-bb_s (180 jours).
// Dimanches et jours fériés (France + 9 octobre à Saint-Barthélemy + dates ajoutées) : heures × facteur (2 par défaut).
// Facturation par villa : au mois par défaut (factures du mois précédent créées toutes seules dès le 1er),
// ou toutes les N semaines (period = "w1".."w4"), ou tout de suite à la demande.

const enc = new TextEncoder();
const hex = (b) => [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, "0")).join("");
const now = () => new Date().toISOString();
const sha256 = async (s) => hex(await crypto.subtle.digest("SHA-256", enc.encode(s)));
const str = (v, max) => (typeof v === "string" ? v.trim().slice(0, max) : "");
const json = (d, s = 200, h = {}) => new Response(JSON.stringify(d), { status: s, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store", ...h } });
const fail = (code, s = 400) => json({ ok: false, error: code }, s);
const isDate = (d) => typeof d === "string" && /^\d{4}-\d{2}-\d{2}$/.test(d) && !isNaN(Date.parse(d + "T12:00:00Z"));
const round2 = (x) => Math.round(x * 100) / 100;
const COOKIE = "__Host-bb_s";
const PERIODS = ["month", "w1", "w2", "w3", "w4"];

// Jour courant à Saint-Barthélemy (UTC-4, sans heure d'été)
const today = () => new Date(Date.now() - 4 * 3600e3).toISOString().slice(0, 10);
const addDays = (d, n) => new Date(Date.parse(d + "T12:00:00Z") + n * 864e5).toISOString().slice(0, 10);

// ---------- Jours fériés ----------
function easter(y) {
  const a = y % 19, b = Math.floor(y / 100), c = y % 100, d = Math.floor(b / 4), e = b % 4, f = Math.floor((b + 8) / 25), g = Math.floor((b - f + 1) / 3);
  const h = (19 * a + b - d - g + 15) % 30, i = Math.floor(c / 4), k = c % 4, l = (32 + 2 * e + 2 * i - h - k) % 7, m = Math.floor((a + 11 * h + 22 * l) / 451);
  const month = Math.floor((h + l - 7 * m + 114) / 31), day = ((h + l - 7 * m + 114) % 31) + 1;
  return y + "-" + String(month).padStart(2, "0") + "-" + String(day).padStart(2, "0");
}
function holidays(y) {
  const e = easter(y);
  return {
    [y + "-01-01"]: "Jour de l'an", [addDays(e, 1)]: "Lundi de Pâques", [y + "-05-01"]: "Fête du Travail", [y + "-05-08"]: "Victoire 1945",
    [addDays(e, 39)]: "Ascension", [addDays(e, 50)]: "Lundi de Pentecôte", [y + "-07-14"]: "Fête nationale", [y + "-08-15"]: "Assomption",
    [y + "-10-09"]: "Abolition de l'esclavage (Saint-Barthélemy)", [y + "-11-01"]: "Toussaint", [y + "-11-11"]: "Armistice 1918", [y + "-12-25"]: "Noël",
  };
}
function dayKind(d, extra, removed) {
  const y = Number(d.slice(0, 4));
  const h = holidays(y);
  if (extra[d]) return { double: true, why: extra[d] };
  if (h[d] && !removed.includes(d)) return { double: true, why: h[d] };
  if (new Date(d + "T12:00:00Z").getUTCDay() === 0) return { double: true, why: "Dimanche" };
  return { double: false, why: "" };
}

// ---------- Base ----------
let ready = false;
async function ensure(db) {
  if (ready) return;
  await db.batch([
    db.prepare("CREATE TABLE IF NOT EXISTS bb_settings (k TEXT PRIMARY KEY, v TEXT NOT NULL)"),
    db.prepare("CREATE TABLE IF NOT EXISTS bb_sessions (token_hash TEXT PRIMARY KEY, expires_at TEXT NOT NULL)"),
    db.prepare("CREATE TABLE IF NOT EXISTS bb_clients (id INTEGER PRIMARY KEY, name TEXT NOT NULL, address TEXT NOT NULL DEFAULT '', phone TEXT NOT NULL DEFAULT '', email TEXT NOT NULL DEFAULT '', lang TEXT NOT NULL DEFAULT 'fr', role TEXT NOT NULL DEFAULT '', created_at TEXT NOT NULL)"),
    db.prepare("CREATE TABLE IF NOT EXISTS bb_villas (id INTEGER PRIMARY KEY, name TEXT NOT NULL, aliases TEXT NOT NULL DEFAULT '', client_id INTEGER, rate REAL NOT NULL DEFAULT 0, period TEXT NOT NULL DEFAULT 'month', active INTEGER NOT NULL DEFAULT 1, created_at TEXT NOT NULL)"),
    db.prepare("CREATE TABLE IF NOT EXISTS bb_hours (id INTEGER PRIMARY KEY, date TEXT NOT NULL, villa_id INTEGER NOT NULL, hours REAL NOT NULL, rate REAL NOT NULL, factor REAL NOT NULL DEFAULT 1, why TEXT NOT NULL DEFAULT '', amount REAL NOT NULL, note TEXT NOT NULL DEFAULT '', invoice_id INTEGER, hold INTEGER NOT NULL DEFAULT 0, created_at TEXT NOT NULL)"),
    db.prepare("CREATE INDEX IF NOT EXISTS bb_hours_date ON bb_hours (date)"),
    db.prepare("CREATE TABLE IF NOT EXISTS bb_invoices (id INTEGER PRIMARY KEY, number TEXT NOT NULL UNIQUE, akey TEXT NOT NULL, villa_id INTEGER, client_id INTEGER, date TEXT NOT NULL, period_from TEXT NOT NULL, period_to TEXT NOT NULL, data TEXT NOT NULL, total REAL NOT NULL, status TEXT NOT NULL DEFAULT 'open', paid_at TEXT, sent_at TEXT, reminded_at TEXT, auto INTEGER NOT NULL DEFAULT 0, seen INTEGER NOT NULL DEFAULT 0, created_at TEXT NOT NULL)"),
    db.prepare("CREATE TABLE IF NOT EXISTS attempts (k TEXT PRIMARY KEY, n INTEGER NOT NULL, since INTEGER NOT NULL)"),
    db.prepare("CREATE TABLE IF NOT EXISTS bb_expenses (id INTEGER PRIMARY KEY, date TEXT NOT NULL, amount REAL NOT NULL DEFAULT 0, villa_id INTEGER, note TEXT NOT NULL DEFAULT '', has_photo INTEGER NOT NULL DEFAULT 0, created_at TEXT NOT NULL)"),
    db.prepare("CREATE TABLE IF NOT EXISTS bb_photos (expense_id INTEGER PRIMARY KEY, mime TEXT NOT NULL, b64 TEXT NOT NULL)"),
    db.prepare("CREATE TABLE IF NOT EXISTS bb_reminders (id INTEGER PRIMARY KEY, name TEXT NOT NULL, amount REAL NOT NULL DEFAULT 0, every TEXT NOT NULL DEFAULT 'month', due TEXT NOT NULL, note TEXT NOT NULL DEFAULT '', active INTEGER NOT NULL DEFAULT 1, last_paid TEXT, created_at TEXT NOT NULL)"),
  ]);
  // Heure de début et de fin dites par Bienvenida ("de 8 a 12") ; vides pour les anciennes saisies en durée.
  for (const c of ["start_time", "end_time"]) { try { await db.prepare(`ALTER TABLE bb_hours ADD COLUMN ${c} TEXT NOT NULL DEFAULT ''`).run(); } catch (e) { /* déjà là */ } }
  ready = true;
}
async function getSettings(db) {
  const rows = (await db.prepare("SELECT k, v FROM bb_settings").all()).results;
  const s = {};
  for (const r of rows) s[r.k] = r.v;
  return s;
}
const SET_KEYS = { biz_name: 200, biz_owner: 120, biz_siret: 40, biz_address: 300, biz_phone: 40, biz_email: 120, biz_iban: 80, pay_terms: 300, mentions: 800, factor: 5, extra_holidays: 4000, removed_holidays: 2000, voice: 5 };
function publicSettings(s) {
  const o = {};
  for (const k of Object.keys(SET_KEYS)) o[k] = s[k] || "";
  if (!o.factor) o.factor = "2";
  if (!o.pay_terms) o.pay_terms = "Paiement à réception de la facture.";
  if (!o.mentions) o.mentions = "TVA non applicable (Saint-Barthélemy). En cas de retard de paiement : pénalités au taux d'intérêt légal et, pour les clients professionnels, indemnité forfaitaire de 40 € pour frais de recouvrement.";
  if (!o.voice) o.voice = "1";
  return o;
}
function parseExtra(s) {
  const extra = {};
  for (const line of String(s.extra_holidays || "").split(/\n/)) { const m = /^(\d{4}-\d{2}-\d{2})\s*(.*)$/.exec(line.trim()); if (m) extra[m[1]] = m[2] || "Jour férié"; }
  const removed = String(s.removed_holidays || "").match(/\d{4}-\d{2}-\d{2}/g) || [];
  return { extra, removed };
}

async function limited(db, key, max, windowSec) {
  const t = Math.floor(Date.now() / 1000);
  const row = await db.prepare("SELECT n, since FROM attempts WHERE k = ?").bind(key).first();
  if (!row || t - row.since > windowSec) { await db.prepare("INSERT INTO attempts (k, n, since) VALUES (?, 1, ?) ON CONFLICT(k) DO UPDATE SET n = 1, since = excluded.since").bind(key, t).run(); return false; }
  if (row.n >= max) return true;
  await db.prepare("UPDATE attempts SET n = n + 1 WHERE k = ?").bind(key).run();
  return false;
}
async function pinHash(pin, saltHex) {
  const salt = new Uint8Array(saltHex.match(/../g).map((h) => parseInt(h, 16)));
  const key = await crypto.subtle.importKey("raw", enc.encode(pin), "PBKDF2", false, ["deriveBits"]);
  return hex(await crypto.subtle.deriveBits({ name: "PBKDF2", hash: "SHA-256", salt, iterations: 100000 }, key, 256));
}
async function authed(db, req) {
  const c = req.headers.get("cookie") || "";
  let token = "";
  for (const part of c.split(";")) { const [k, ...v] = part.trim().split("="); if (k === COOKIE) token = v.join("="); }
  if (!/^[0-9a-f]{64}$/.test(token)) return false;
  const row = await db.prepare("SELECT expires_at FROM bb_sessions WHERE token_hash = ?").bind(await sha256(token)).first();
  return !!row && row.expires_at > now();
}

// ---------- Factures ----------
async function nextNumber(db, date) {
  const y = date.slice(0, 4);
  const r = await db.prepare("SELECT number FROM bb_invoices WHERE number LIKE ? ORDER BY id DESC LIMIT 1").bind("F-" + y + "-%").first();
  const n = r ? Number(r.number.split("-")[2]) + 1 : 1;
  return "F-" + y + "-" + String(n).padStart(3, "0");
}
// Crée une facture pour une villa avec les heures non facturées de [from, to] (to inclus). Renvoie null s'il n'y a rien.
async function makeInvoice(db, villa, from, to, auto) {
  // Les heures d'une facture annulée (hold = 1) ne repartent pas toutes seules : seulement sur demande.
  const rows = (await db.prepare("SELECT * FROM bb_hours WHERE villa_id = ? AND invoice_id IS NULL AND date >= ? AND date <= ?" + (auto ? " AND hold = 0" : "") + " ORDER BY date, id").bind(villa.id, from, to).all()).results;
  if (!rows.length) return null;
  const client = villa.client_id ? await db.prepare("SELECT * FROM bb_clients WHERE id = ?").bind(villa.client_id).first() : null;
  const s = publicSettings(await getSettings(db));
  const total = round2(rows.reduce((a, r) => a + r.amount, 0));
  const date = today();
  const data = {
    biz: { name: s.biz_name, owner: s.biz_owner, siret: s.biz_siret, address: s.biz_address, phone: s.biz_phone, email: s.biz_email, iban: s.biz_iban },
    client: client ? { name: client.name, address: client.address, phone: client.phone, email: client.email, lang: client.lang } : { name: villa.name, address: "", phone: "", email: "" },
    villa: villa.name, pay_terms: s.pay_terms, mentions: s.mentions,
    lines: rows.map((r) => ({ date: r.date, start: r.start_time || "", end: r.end_time || "", hours: r.hours, rate: r.rate, factor: r.factor, why: r.why, amount: r.amount, note: r.note })),
  };
  const akey = hex(crypto.getRandomValues(new Uint8Array(12)));
  const realFrom = rows[0].date, realTo = rows[rows.length - 1].date;
  for (let i = 0; i < 3; i++) {
    const number = await nextNumber(db, date);
    try {
      const inv = await db.prepare("INSERT INTO bb_invoices (number, akey, villa_id, client_id, date, period_from, period_to, data, total, auto, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?) RETURNING *")
        .bind(number, akey, villa.id, villa.client_id || null, date, realFrom, realTo, JSON.stringify(data), total, auto ? 1 : 0, now()).first();
      await db.prepare("UPDATE bb_hours SET invoice_id = ?, hold = 0 WHERE id IN (" + rows.map(() => "?").join(",") + ")").bind(inv.id, ...rows.map((r) => r.id)).run();
      return inv;
    } catch (e) { if (!/UNIQUE|constraint/i.test(String(e && e.message))) throw e; }
  }
  throw new Error("numérotation occupée");
}
// Facturation automatique : au mois (tout ce qui est d'un mois passé) ou toutes les N semaines.
async function autoInvoice(db) {
  const t = today(), monthStart = t.slice(0, 8) + "01";
  const villas = (await db.prepare("SELECT * FROM bb_villas").all()).results;
  const made = [];
  for (const v of villas) {
    for (let guard = 0; guard < 24; guard++) {
      const oldest = await db.prepare("SELECT MIN(date) d FROM bb_hours WHERE villa_id = ? AND invoice_id IS NULL AND hold = 0").bind(v.id).first();
      if (!oldest || !oldest.d) break;
      let from, to;
      if (v.period === "month" || !PERIODS.includes(v.period)) {
        if (oldest.d >= monthStart) break;
        from = oldest.d.slice(0, 8) + "01";
        const nm = new Date(Date.parse(from + "T12:00:00Z")); nm.setUTCMonth(nm.getUTCMonth() + 1);
        to = addDays(nm.toISOString().slice(0, 10), -1);
      } else {
        const weeks = Number(v.period.slice(1));
        from = oldest.d; to = addDays(from, weeks * 7 - 1);
        if (to >= t) break;
      }
      const inv = await makeInvoice(db, v, from, to, true);
      if (!inv) break;
      made.push(inv.id);
    }
  }
  return made;
}


// Prévient Cédric par e-mail (Cloudflare Email Service, mêmes réglages que /compte/).
async function tellCedric(env, db, subject, lines) {
  let r = { ok: false, detail: "non configuré" };
  try {
    if (env.CF_EMAIL_TOKEN && env.CF_ACCOUNT_ID) {
      const to = env.NOTIF_TO || "cedric.behmann@assistant-rabe.com";
      const text = lines.join("\n") + "\n\nEspace de gestion : https://kapicua.company/bienvenida-behmann/";
      const html = '<div style="font-family:Arial,sans-serif;font-size:15px;line-height:1.6">' + lines.map((l) => String(l).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c])).join("<br>") + '<br><br><a href="https://kapicua.company/bienvenida-behmann/">Ouvrir l\'espace de gestion</a></div>';
      const res = await fetch("https://api.cloudflare.com/client/v4/accounts/" + env.CF_ACCOUNT_ID + "/email/sending/send", {
        method: "POST", headers: { authorization: "Bearer " + env.CF_EMAIL_TOKEN, "content-type": "application/json" },
        body: JSON.stringify({ to, from: { address: env.NOTIF_FROM || "demandes@kapicua.company", name: "Behmann Services" }, subject: "Maman · " + subject, text, html }),
      });
      r = res.ok ? { ok: true, detail: "e-mail → " + to } : { ok: false, detail: "cloudflare " + res.status };
    }
  } catch (e) { r = { ok: false, detail: String(e && e.message || e) }; }
  try { await db.prepare("INSERT INTO bb_settings (k, v) VALUES ('last_mail', ?) ON CONFLICT(k) DO UPDATE SET v = excluded.v").bind(new Date().toISOString() + " " + (r.ok ? "ok" : "échec") + " · " + subject + " · " + r.detail).run(); } catch (e) {}
  return r;
}

function cookie(token, maxAge) {
  return COOKIE + "=" + token + "; Path=/; HttpOnly; Secure; SameSite=Strict; Max-Age=" + maxAge;
}
async function body(req) { try { const b = await req.json(); return b && typeof b === "object" ? b : null; } catch (e) { return null; } }

// ---------- Routeur ----------
export async function onRequest(ctx) {
  const { request: req, env, params } = ctx;
  const db = env.DB;
  if (!db) return fail("not_configured", 503);
  const url = new URL(req.url);
  const path = (Array.isArray(params.path) ? params.path : [params.path]).filter(Boolean).join("/");
  const method = req.method;
  if (method !== "GET") {
    const origin = req.headers.get("origin");
    if (!origin || new URL(origin).host !== url.host) return fail("bad_origin", 403);
  }
  const ip = (await sha256("bb:" + (req.headers.get("cf-connecting-ip") || "local"))).slice(0, 24);

  try {
    await ensure(db);

    // Facture publique (lien envoyé au client par WhatsApp)
    if (path === "invoice/public" && method === "GET") {
      const inv = await db.prepare("SELECT * FROM bb_invoices WHERE number = ?").bind(str(url.searchParams.get("n") || "", 20)).first();
      const k = url.searchParams.get("k") || "";
      if (!inv || k.length !== inv.akey.length || k !== inv.akey) return fail("not_found", 404);
      return json({ ok: true, invoice: { number: inv.number, date: inv.date, period_from: inv.period_from, period_to: inv.period_to, total: inv.total, status: inv.status, paid_at: inv.paid_at, ...JSON.parse(inv.data) } });
    }

    if (path === "login" && method === "POST") {
      const b = await body(req); if (!b) return fail("bad_request");
      if (await limited(db, "bb-pin:" + ip, 6, 900) || await limited(db, "bb-pin:all", 60, 3600)) return fail("too_many", 429);
      const s = await getSettings(db);
      if (!s.pin_hash || !s.pin_salt) return fail("no_pin", 503);
      const pin = String(b.pin || "");
      if (!/^\d{4,8}$/.test(pin) || (await pinHash(pin, s.pin_salt)) !== s.pin_hash) return fail("bad_pin", 401);
      const token = hex(crypto.getRandomValues(new Uint8Array(32)));
      await db.prepare("INSERT INTO bb_sessions (token_hash, expires_at) VALUES (?, ?)").bind(await sha256(token), new Date(Date.now() + 180 * 864e5).toISOString()).run();
      await db.prepare("DELETE FROM bb_sessions WHERE expires_at < ?").bind(now()).run();
      return json({ ok: true }, 200, { "set-cookie": cookie(token, 180 * 86400) });
    }
    if (path === "logout" && method === "POST") return json({ ok: true }, 200, { "set-cookie": cookie("x", 0) });

    if (!(await authed(db, req))) return fail("login_required", 401);

    if (path === "data" && method === "GET") {
      const made = await autoInvoice(db);
      const s = await getSettings(db);
      const { extra, removed } = parseExtra(s);
      const t = today();
      const since = addDays(t, -400);
      const [clients, villas, hours, invoices, expenses, reminders] = await Promise.all([
        db.prepare("SELECT * FROM bb_clients ORDER BY name").all(),
        db.prepare("SELECT * FROM bb_villas ORDER BY active DESC, name").all(),
        db.prepare("SELECT * FROM bb_hours WHERE date >= ? OR invoice_id IS NULL ORDER BY date DESC, id DESC").bind(since).all(),
        db.prepare("SELECT id, number, akey, villa_id, client_id, date, period_from, period_to, total, status, paid_at, sent_at, reminded_at, auto, seen, created_at FROM bb_invoices ORDER BY id DESC LIMIT 300").all(),
        db.prepare("SELECT * FROM bb_expenses WHERE date >= ? ORDER BY date DESC, id DESC").bind(since).all(),
        db.prepare("SELECT * FROM bb_reminders WHERE active = 1 ORDER BY due").all(),
      ]);
      const y = Number(t.slice(0, 4));
      const hol = { ...holidays(y - 1), ...holidays(y), ...holidays(y + 1) };
      for (const d of removed) delete hol[d];
      Object.assign(hol, extra);
      return json({ ok: true, today: t, settings: publicSettings(s), clients: clients.results, villas: villas.results, hours: hours.results, invoices: invoices.results, expenses: expenses.results, reminders: reminders.results, holidays: hol, auto_made: made, mail_ready: !!(env.CF_EMAIL_TOKEN && env.CF_ACCOUNT_ID) });
    }

    if (path === "photo" && method === "GET") {
      const r = await db.prepare("SELECT mime, b64 FROM bb_photos WHERE expense_id = ?").bind(Number(url.searchParams.get("id")) || 0).first();
      if (!r) return fail("not_found", 404);
      const bin = atob(r.b64); const out = new Uint8Array(bin.length); for (let i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i);
      return new Response(out, { headers: { "content-type": r.mime, "cache-control": "private, max-age=86400", "x-content-type-options": "nosniff", "content-security-policy": "default-src 'none'" } });
    }

    const b = method === "POST" ? await body(req) : null;
    if (method === "POST" && !b) return fail("bad_request");

    if (path === "hour" && method === "POST") {
      const villa = await db.prepare("SELECT * FROM bb_villas WHERE id = ?").bind(Number(b.villa_id) || 0).first();
      if (!villa) return fail("no_villa");
      const date = isDate(b.date) ? b.date : today();
      if (date > addDays(today(), 1)) return fail("future_date");
      const HM = /^([01]\d|2[0-3]):([0-5]\d)$/;
      let st = "", en = "", hours;
      if (b.start || b.end) {
        const a = HM.exec(String(b.start || "")), z = HM.exec(String(b.end || ""));
        if (!a || !z) return fail("bad_time");
        let m = (Number(z[1]) * 60 + Number(z[2])) - (Number(a[1]) * 60 + Number(a[2]));
        if (m <= 0) m += 24 * 60; // fin après minuit
        hours = round2(m / 60);
        if (!(hours > 0 && hours <= 16)) return fail("bad_hours");
        st = a[0]; en = z[0];
      } else {
        hours = round2(Number(b.hours));
        if (!(hours > 0 && hours <= 24)) return fail("bad_hours");
      }
      const s = await getSettings(db);
      const { extra, removed } = parseExtra(s);
      const k = dayKind(date, extra, removed);
      const factor = k.double ? (Number(publicSettings(s).factor) || 2) : 1;
      const rate = b.rate != null && b.rate !== "" && Number(b.rate) >= 0 ? round2(Number(b.rate)) : villa.rate;
      const amount = round2(hours * rate * factor);
      if (b.id) {
        const old = await db.prepare("SELECT * FROM bb_hours WHERE id = ?").bind(Number(b.id)).first();
        if (!old) return fail("not_found", 404);
        if (old.invoice_id) return fail("invoiced", 409);
        await db.prepare("UPDATE bb_hours SET date = ?, villa_id = ?, hours = ?, start_time = ?, end_time = ?, rate = ?, factor = ?, why = ?, amount = ?, note = ? WHERE id = ?").bind(date, villa.id, hours, st, en, rate, factor, k.why, amount, str(b.note, 300), old.id).run();
        return json({ ok: true, hour: await db.prepare("SELECT * FROM bb_hours WHERE id = ?").bind(old.id).first() });
      }
      const row = await db.prepare("INSERT INTO bb_hours (date, villa_id, hours, start_time, end_time, rate, factor, why, amount, note, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?) RETURNING *").bind(date, villa.id, hours, st, en, rate, factor, k.why, amount, str(b.note, 300), now()).first();
      return json({ ok: true, hour: row });
    }
    if (path === "hour/delete" && method === "POST") {
      const old = await db.prepare("SELECT * FROM bb_hours WHERE id = ?").bind(Number(b.id) || 0).first();
      if (!old) return fail("not_found", 404);
      if (old.invoice_id) return fail("invoiced", 409);
      await db.prepare("DELETE FROM bb_hours WHERE id = ?").bind(old.id).run();
      return json({ ok: true });
    }

    if (path === "villa" && method === "POST") {
      const name = str(b.name, 80);
      if (name.length < 2) return fail("bad_name");
      const rate = Math.max(0, Math.min(1000, round2(Number(b.rate) || 0)));
      const period = PERIODS.includes(b.period) ? b.period : "month";
      const client_id = Number(b.client_id) || null;
      const aliases = str(b.aliases, 300), active = b.active === false ? 0 : 1;
      if (b.id) {
        await db.prepare("UPDATE bb_villas SET name = ?, aliases = ?, client_id = ?, rate = ?, period = ?, active = ? WHERE id = ?").bind(name, aliases, client_id, rate, period, active, Number(b.id)).run();
        // Le nouveau tarif s'applique aussi aux heures pas encore facturées
        if (b.apply_rate) {
          await db.prepare("UPDATE bb_hours SET rate = ?, amount = ROUND(hours * ? * factor, 2) WHERE villa_id = ? AND invoice_id IS NULL").bind(rate, rate, Number(b.id)).run();
        }
        return json({ ok: true, villa: await db.prepare("SELECT * FROM bb_villas WHERE id = ?").bind(Number(b.id)).first() });
      }
      const row = await db.prepare("INSERT INTO bb_villas (name, aliases, client_id, rate, period, active, created_at) VALUES (?, ?, ?, ?, ?, 1, ?) RETURNING *").bind(name, aliases, client_id, rate, period, now()).first();
      return json({ ok: true, villa: row });
    }
    if (path === "client" && method === "POST") {
      const name = str(b.name, 120);
      if (name.length < 2) return fail("bad_name");
      const f = [name, str(b.address, 300), str(b.phone, 40), str(b.email, 120), ["fr", "en", "es"].includes(b.lang) ? b.lang : "fr", str(b.role, 60)];
      if (b.id) {
        await db.prepare("UPDATE bb_clients SET name = ?, address = ?, phone = ?, email = ?, lang = ?, role = ? WHERE id = ?").bind(...f, Number(b.id)).run();
        return json({ ok: true, client: await db.prepare("SELECT * FROM bb_clients WHERE id = ?").bind(Number(b.id)).first() });
      }
      const row = await db.prepare("INSERT INTO bb_clients (name, address, phone, email, lang, role, created_at) VALUES (?, ?, ?, ?, ?, ?, ?) RETURNING *").bind(...f, now()).first();
      return json({ ok: true, client: row });
    }

    if (path === "invoice" && method === "POST") {
      const villa = await db.prepare("SELECT * FROM bb_villas WHERE id = ?").bind(Number(b.villa_id) || 0).first();
      if (!villa) return fail("no_villa");
      const inv = await makeInvoice(db, villa, "0000-01-01", today(), false);
      if (!inv) return fail("nothing_to_invoice", 409);
      await db.prepare("UPDATE bb_invoices SET seen = 1 WHERE id = ?").bind(inv.id).run();
      return json({ ok: true, invoice: inv });
    }
    if (path === "invoice/status" && method === "POST") {
      const inv = await db.prepare("SELECT * FROM bb_invoices WHERE id = ?").bind(Number(b.id) || 0).first();
      if (!inv) return fail("not_found", 404);
      if (b.action === "paid") {
        await db.prepare("UPDATE bb_invoices SET status = 'paid', paid_at = ? WHERE id = ?").bind(now(), inv.id).run();
        const d = JSON.parse(inv.data);
        const job = tellCedric(env, db, "facture " + inv.number + " payée", ["Bienvenida a été payée.", "Facture " + inv.number + " · " + d.villa + " · " + (d.client && d.client.name || ""), "Montant : " + inv.total.toFixed(2).replace(".", ",") + " €"]);
        if (ctx.waitUntil) ctx.waitUntil(job); else await job;
      }
      else if (b.action === "unpaid") await db.prepare("UPDATE bb_invoices SET status = 'open', paid_at = NULL WHERE id = ?").bind(inv.id).run();
      else if (b.action === "sent") await db.prepare("UPDATE bb_invoices SET sent_at = COALESCE(sent_at, ?), seen = 1 WHERE id = ?").bind(now(), inv.id).run();
      else if (b.action === "reminded") await db.prepare("UPDATE bb_invoices SET reminded_at = ? WHERE id = ?").bind(now(), inv.id).run();
      else if (b.action === "seen") await db.prepare("UPDATE bb_invoices SET seen = 1 WHERE id = ?").bind(inv.id).run();
      else if (b.action === "cancel") {
        if (inv.status === "paid") return fail("paid", 409);
        // Le numéro reste (suite continue) ; les heures redeviennent facturables.
        await db.batch([
          db.prepare("UPDATE bb_invoices SET status = 'cancelled' WHERE id = ?").bind(inv.id),
          db.prepare("UPDATE bb_hours SET invoice_id = NULL, hold = 1 WHERE invoice_id = ?").bind(inv.id),
        ]);
      } else return fail("bad_action");
      return json({ ok: true });
    }

    // ---------- Dépenses (photo du ticket + montant + villa) ----------
    if (path === "expense" && method === "POST") {
      const date = isDate(b.date) ? b.date : today();
      const amount = Math.max(0, Math.min(100000, round2(Number(b.amount) || 0)));
      const villa_id = Number(b.villa_id) || null, note = str(b.note, 400);
      let photo = null;
      if (typeof b.photo === "string" && b.photo) {
        const m = /^data:(image\/(?:jpeg|png|webp));base64,([A-Za-z0-9+/=]+)$/.exec(b.photo);
        if (!m) return fail("bad_photo");
        if (m[2].length > 1400000) return fail("photo_too_big", 413);
        photo = { mime: m[1], b64: m[2] };
      }
      if (b.id) {
        const old = await db.prepare("SELECT * FROM bb_expenses WHERE id = ?").bind(Number(b.id)).first();
        if (!old) return fail("not_found", 404);
        await db.prepare("UPDATE bb_expenses SET date = ?, amount = ?, villa_id = ?, note = ?, has_photo = ? WHERE id = ?").bind(date, amount, villa_id, note, photo || old.has_photo ? 1 : 0, old.id).run();
        if (photo) await db.prepare("INSERT INTO bb_photos (expense_id, mime, b64) VALUES (?, ?, ?) ON CONFLICT(expense_id) DO UPDATE SET mime = excluded.mime, b64 = excluded.b64").bind(old.id, photo.mime, photo.b64).run();
        return json({ ok: true, expense: await db.prepare("SELECT * FROM bb_expenses WHERE id = ?").bind(old.id).first() });
      }
      if (!photo && !(amount > 0) && !note) return fail("empty");
      const row = await db.prepare("INSERT INTO bb_expenses (date, amount, villa_id, note, has_photo, created_at) VALUES (?, ?, ?, ?, ?, ?) RETURNING *").bind(date, amount, villa_id, note, photo ? 1 : 0, now()).first();
      if (photo) await db.prepare("INSERT INTO bb_photos (expense_id, mime, b64) VALUES (?, ?, ?)").bind(row.id, photo.mime, photo.b64).run();
      return json({ ok: true, expense: row });
    }
    if (path === "expense/delete" && method === "POST") {
      const id = Number(b.id) || 0;
      await db.batch([db.prepare("DELETE FROM bb_photos WHERE expense_id = ?").bind(id), db.prepare("DELETE FROM bb_expenses WHERE id = ?").bind(id)]);
      return json({ ok: true });
    }

    // ---------- Rappels (cotisations, assurances, frais) ----------
    if (path === "reminder" && method === "POST") {
      const name = str(b.name, 120);
      if (name.length < 2) return fail("bad_name");
      const every = ["month", "quarter", "year", "once"].includes(b.every) ? b.every : "month";
      const due = isDate(b.due) ? b.due : today();
      const f = [name, Math.max(0, round2(Number(b.amount) || 0)), every, due, str(b.note, 300)];
      if (b.id) {
        await db.prepare("UPDATE bb_reminders SET name = ?, amount = ?, every = ?, due = ?, note = ? WHERE id = ?").bind(...f, Number(b.id)).run();
        return json({ ok: true });
      }
      await db.prepare("INSERT INTO bb_reminders (name, amount, every, due, note, created_at) VALUES (?, ?, ?, ?, ?, ?)").bind(...f, now()).run();
      return json({ ok: true });
    }
    if (path === "reminder/action" && method === "POST") {
      const r = await db.prepare("SELECT * FROM bb_reminders WHERE id = ?").bind(Number(b.id) || 0).first();
      if (!r) return fail("not_found", 404);
      if (b.action === "paid") {
        const job = tellCedric(env, db, r.name + " payé", ["Bienvenida a payé : " + r.name + (r.amount ? " · " + r.amount.toFixed(2).replace(".", ",") + " €" : ""), "Échéance du " + r.due.split("-").reverse().join("/")]);
        if (ctx.waitUntil) ctx.waitUntil(job); else await job;
        if (r.every === "once") await db.prepare("UPDATE bb_reminders SET active = 0, last_paid = ? WHERE id = ?").bind(today(), r.id).run();
        else {
          const d = new Date(Date.parse(r.due + "T12:00:00Z"));
          d.setUTCMonth(d.getUTCMonth() + ({ month: 1, quarter: 3, year: 12 })[r.every]);
          await db.prepare("UPDATE bb_reminders SET due = ?, last_paid = ? WHERE id = ?").bind(d.toISOString().slice(0, 10), today(), r.id).run();
        }
      } else if (b.action === "delete") await db.prepare("UPDATE bb_reminders SET active = 0 WHERE id = ?").bind(r.id).run();
      else return fail("bad_action");
      return json({ ok: true });
    }

    if (path === "settings" && method === "POST") {
      const stmts = [];
      for (const [k, max] of Object.entries(SET_KEYS)) if (typeof b[k] === "string") stmts.push(db.prepare("INSERT INTO bb_settings (k, v) VALUES (?, ?) ON CONFLICT(k) DO UPDATE SET v = excluded.v").bind(k, b[k].replace(/\r/g, "").trim().slice(0, max)));
      if (stmts.length) await db.batch(stmts);
      return json({ ok: true });
    }
    if (path === "pin" && method === "POST") {
      const s = await getSettings(db);
      if ((await pinHash(String(b.old || ""), s.pin_salt)) !== s.pin_hash) return fail("bad_pin", 401);
      const pin = String(b.pin || "");
      if (!/^\d{4}$/.test(pin)) return fail("bad_new_pin");
      const salt = hex(crypto.getRandomValues(new Uint8Array(16)));
      await db.batch([
        db.prepare("INSERT INTO bb_settings (k, v) VALUES ('pin_salt', ?) ON CONFLICT(k) DO UPDATE SET v = excluded.v").bind(salt),
        db.prepare("INSERT INTO bb_settings (k, v) VALUES ('pin_hash', ?) ON CONFLICT(k) DO UPDATE SET v = excluded.v").bind(await pinHash(pin, salt)),
      ]);
      return json({ ok: true });
    }
    return fail("not_found", 404);
  } catch (e) {
    return json({ ok: false, error: "server_error", detail: String(e && e.message || e).slice(0, 200) }, 500);
  }
}
