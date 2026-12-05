// Compréhension des phrases dictées (espagnol, avec des mots de français). Aucune donnée ne sort de l'appareil ici.
(function (root) {
  const norm = (s) => String(s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[’']/g, " ").replace(/[^a-z0-9€.,:\s-]/g, " ").replace(/\s+/g, " ").trim();
  const NUM = {
    un: 1, una: 1, uno: 1, une: 1, dos: 2, deux: 2, tres: 3, trois: 3, cuatro: 4, quatre: 4, cinco: 5, cinq: 5, seis: 6, six: 6, siete: 7, sept: 7,
    ocho: 8, huit: 8, nueve: 9, neuf: 9, diez: 10, dix: 10, once: 11, onze: 11, doce: 12, douze: 12, trece: 13, treize: 13, catorce: 14, quatorze: 14,
    quince: 15, quinze: 15, dieciseis: 16, seize: 16, veinte: 20, vingt: 20, veinticinco: 25, treinta: 30, trente: 30, cuarenta: 40, quarante: 40,
    cincuenta: 50, cinquante: 50, sesenta: 60, soixante: 60, cien: 100, cent: 100,
  };
  const STOP = new Set(["villa", "villas", "casa", "maison", "apartamento", "appartement", "apto", "appart", "la", "le", "les", "el", "los", "las", "de", "del", "des", "du", "d", "l"]);
  const DAYS = { domingo: 0, dimanche: 0, lunes: 1, lundi: 1, martes: 2, mardi: 2, miercoles: 3, mercredi: 3, jueves: 4, jeudi: 4, viernes: 5, vendredi: 5, sabado: 6, samedi: 6 };
  const MONTHS = { enero: 1, janvier: 1, febrero: 2, fevrier: 2, marzo: 3, mars: 3, abril: 4, avril: 4, mayo: 5, mai: 5, junio: 6, juin: 6, julio: 7, juillet: 7, agosto: 8, aout: 8, septiembre: 9, setiembre: 9, septembre: 9, octubre: 10, octobre: 10, noviembre: 11, novembre: 11, diciembre: 12, decembre: 12 };

  // Remplace les nombres écrits en lettres par des chiffres ("veinte y cinco" -> 25)
  function words2num(t) {
    t = t.replace(/\b(veinte|treinta|cuarenta|cincuenta|sesenta|vingt|trente|quarante|cinquante|soixante) (?:y|et) (un|una|uno|dos|tres|cuatro|cinco|seis|siete|ocho|nueve|deux|trois|quatre|cinq|six|sept|huit|neuf)\b/g, (m, a, b) => String(NUM[a] + NUM[b]));
    t = t.replace(/\bveinti(un|uno|una|dos|tres|cuatro|cinco|seis|siete|ocho|nueve)\b/g, (m, b) => String(20 + NUM[b]));
    t = t.replace(/\bdieci(siete|ocho|nueve)\b/g, (m, b) => String(10 + NUM[b]));
    return t.replace(/\b[a-z]+\b/g, (w) => (NUM[w] != null && !["un", "una", "une", "uno"].includes(w) ? String(NUM[w]) : w));
  }
  const num = (s) => Number(String(s).replace(",", "."));

  function lev(a, b) {
    if (Math.abs(a.length - b.length) > 2) return 9;
    const d = Array.from({ length: a.length + 1 }, (_, i) => [i]);
    for (let j = 1; j <= b.length; j++) d[0][j] = j;
    for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++) d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
    return d[a.length][b.length];
  }
  // Trouve la villa citée. Renvoie { villa, score } ou null.
  function findVilla(text, villas) {
    const words = norm(text).split(" ");
    let best = null, second = 0;
    for (const v of villas) {
      const names = [v.name, ...String(v.aliases || "").split(/[,;\n]/)].map(norm).filter(Boolean);
      let vs = 0;
      for (const n of names) {
        const toks = n.split(" ").filter((w) => !STOP.has(w));
        if (!toks.length) continue;
        let hit = 0;
        for (const tk of toks) if (words.some((w) => w === tk || (tk.length >= 4 && w.length >= 3 && lev(w, tk) <= (tk.length >= 7 ? 2 : 1)))) hit++;
        const sc = hit / toks.length + (norm(text).includes(n) ? 0.5 : 0);
        if (sc > vs) vs = sc;
      }
      if (vs > (best ? best.score : 0)) { second = best ? best.score : 0; best = { villa: v, score: vs }; } else if (vs > second) second = vs;
    }
    if (!best || best.score < 0.5 || best.score === second) return null;
    return best;
  }
  // Nom d'une villa inconnue : les mots après "villa" / "casa"...
  function newVillaName(text) {
    const m = /\b(villa|casa|maison|apartamento|appartement|apto)\s+([a-z0-9 ]+)/.exec(norm(text));
    if (!m) return "";
    const out = [];
    for (const w of m[2].split(" ")) {
      if (/^\d/.test(w) || ["a", "al", "por", "hoy", "ayer", "cada", "euros", "euro", "la", "el", "de", "en", "y", "et", "pour", "para", "con", "hice", "trabaje", "horas", "hora", "heures"].includes(w)) break;
      out.push(w); if (out.length >= 3) break;
    }
    return out.length ? (m[1] === "casa" || m[1] === "villa" ? "Villa " : m[1][0].toUpperCase() + m[1].slice(1) + " ") + out.map((w) => w[0].toUpperCase() + w.slice(1)).join(" ") : "";
  }

  const iso = (d) => d.toISOString().slice(0, 10);
  function parseDate(t, today) {
    const base = new Date(today + "T12:00:00Z");
    if (/\b(anteayer|antier|avant hier|avant-hier)\b/.test(t)) return iso(new Date(base - 2 * 864e5));
    if (/\b(ayer|hier)\b/.test(t)) return iso(new Date(base - 864e5));
    let m = /\b(?:el|le|del|du)\s+(?:dia\s+)?(\d{1,2})(?:\s+de)?(?:\s+(enero|janvier|febrero|fevrier|marzo|mars|abril|avril|mayo|mai|junio|juin|julio|juillet|agosto|aout|septiembre|setiembre|septembre|octubre|octobre|noviembre|novembre|diciembre|decembre))?\b(?!\s*(?:horas?|heures?|h\b|euros?|€))/.exec(t);
    if (m && Number(m[1]) >= 1 && Number(m[1]) <= 31) {
      let y = base.getUTCFullYear(), mo = m[2] ? MONTHS[m[2]] : base.getUTCMonth() + 1;
      let d = new Date(Date.UTC(y, mo - 1, Number(m[1]), 12));
      if (d > base) d = m[2] ? new Date(Date.UTC(y - 1, mo - 1, Number(m[1]), 12)) : new Date(Date.UTC(y, mo - 2, Number(m[1]), 12));
      return iso(d);
    }
    for (const [w, dow] of Object.entries(DAYS)) {
      if (new RegExp("\\b" + w + "\\b").test(t)) {
        let back = (base.getUTCDay() - dow + 7) % 7;
        if (/\bpasado\b|\bdernier\b/.test(t) && back === 0) back = 7;
        return iso(new Date(base - back * 864e5));
      }
    }
    return today;
  }

  // Plage horaire dite ("de 8 a 12", "de 7 y media a 3 de la tarde", "empecé a las 8 y terminé a la una",
  // "entre las 2 y las 6", "de 8h30 à midi"). Renvoie { start, end, hours } en heures décimales (end peut dépasser 24).
  const TM = "(\\d{1,2})(?:\\s*(?:h|:|\\.)\\s*(\\d{2})?\\b)?(\\s+y\\s+media|\\s+y\\s+cuarto|\\s+y\\s+\\d{1,2}\\b|\\s+menos\\s+cuarto|\\s+menos\\s+\\d{1,2}\\b|\\s+et\\s+demie|\\s+et\\s+quart|\\s+moins\\s+(?:le\\s+)?quart)?(\\s+(?:de la|del|du|de l|en la)\\s+(?:manana|tarde|noche|madrugada|matin|soir|apres.midi)|\\s*(?:am|pm)\\b)?";
  const NOTDUR = "(?!\\s*(?:horas?|heures?|hrs?\\b|horitas?|euros?|€))";
  const ART = "(?:(?:las?|les|a las?|a)\\s+)?";
  function timeVal(h, mm, extra, per) {
    let v = num(h) + (mm ? num(mm) / 60 : 0);
    if (extra) {
      if (/media|demie/.test(extra)) v += 0.5;
      else if (/menos|moins/.test(extra)) v -= /cuarto|quart/.test(extra) ? 0.25 : num(extra.match(/\d+/)[0]) / 60;
      else if (/cuarto|quart/.test(extra)) v += 0.25;
      else v += num(extra.match(/\d+/)[0]) / 60;
    }
    const p = !per ? "" : /tarde|noche|soir|apres|pm/.test(per) ? "pm" : "am";
    return { v, p };
  }
  function parseRange(t) {
    t = " " + t + " ";
    t = t.replace(/\b12\s+(?:del|de l)\s+(?:mediodia|medio dia)\b/g, " 12 ").replace(/\b(?:las|la|les|el)?\s*(?:doce\s+)?(?:del\s+)?(?:mediodia|medio dia|midi)\b/g, " 12 ").replace(/\b(?:la\s+)?(?:medianoche|minuit)\b/g, " 24 ")
      .replace(/\bla una\b/g, "la 1").replace(/\b(?:a|hasta) una\b/g, "a 1");
    const pats = [
      new RegExp("\\b(?:de|desde|entre|depuis|du)\\s+" + ART + TM + "\\s+(?:a|al|hasta|y|et|jusqu a|jusqu au)\\s+" + ART + TM + NOTDUR),
      new RegExp("\\b(?:empece|empiezo|empezamos|comence|comienzo|entre|llegue|inicie|arranque|commence|j ai commence|arrive|je suis arrive|debute)\\b\\D{0,20}?" + TM + "\\b\\D{0,40}?\\b(?:termine|terminamos|sali|acabe|me fui|fini|j ai fini|termine|parti|sorti|je suis parti)\\b\\D{0,20}?" + TM + NOTDUR),
      new RegExp("(?:^|\\s)" + TM + "\\s+(?:a|hasta|jusqu a)\\s+" + ART + TM + NOTDUR),
    ];
    for (const re of pats) {
      const r = re.exec(t);
      if (!r) continue;
      const a = timeVal(r[1], r[2], r[3], r[4]), b = timeVal(r[5], r[6], r[7], r[8]);
      let s0 = a.v, e0 = b.v;
      if (s0 > 24 || e0 > 24 || s0 < 0) continue;
      if (a.p === "pm" && s0 < 12) s0 += 12;
      if (b.p === "pm" && e0 < 12) e0 += 12;
      if (!a.p) {
        if (b.p === "pm" && s0 < 12 && s0 + 12 < e0) s0 += 12;
        else if (s0 < 6 && b.p !== "am") s0 += 12;   // "de 2 a 6" = l'après-midi
      }
      while (e0 <= s0 && e0 + 12 <= s0 + 16) e0 += 12;
      const hrs = Math.round((e0 - s0) * 100) / 100;
      if (hrs > 0 && hrs <= 16) return { start: Math.round(s0 * 100) / 100, end: Math.round(e0 * 100) / 100, hours: hrs };
    }
    return null;
  }
  const hhmm = (x) => { x = ((x % 24) + 24) % 24; const h = Math.floor(x + 1e-9), m = Math.round((x - h) * 60); return String(h + (m === 60 ? 1 : 0)).padStart(2, "0") + ":" + String(m === 60 ? 0 : m).padStart(2, "0"); };

  function parseHours(t) {
    const rg = parseRange(t);
    if (rg) return rg.hours;
    if (/\b(media hora|demi heure|demi-heure)\b/.test(t) && !/\d/.test(t.replace(/\b\d{1,2}\s+de\s+[a-z]+\b/, ""))) return 0.5;
    if (/\b(una hora|une heure|1 hora|1 heure)\s+(y|et)\s+(media|demie)\b|\bhora y media\b/.test(t)) return 1.5;
    let m = /(\d+(?:[.,]\d+)?)\s*(?:h(?:oras?|eures?|rs?)?\b|horitas?)(?:\s*(\d{2})\b)?(\s+y\s+media|\s+et\s+demie|\s+y\s+cuarto|\s+y\s+tres\s+cuartos)?/.exec(t);
    if (m) {
      let h = num(m[1]);
      if (m[2]) h += num(m[2]) / 60;
      if (m[3]) h += /tres cuartos/.test(m[3]) ? 0.75 : /cuarto/.test(m[3]) ? 0.25 : 0.5;
      return Math.round(h * 100) / 100;
    }
    m = /(\d+(?:[.,]\d+)?)\s+(?:y\s+media|et\s+demie)\s+(?:horas?|heures?)/.exec(t);
    if (m) return num(m[1]) + 0.5;
    if (/\b(una hora|une heure)\b/.test(t)) return 1;
    return null;
  }
  function parseMoney(t) {
    const m = /(\d+(?:[.,]\d{1,2})?)\s*(?:€|euros?|eur|e)\b/.exec(t) || /(?:€)\s*(\d+(?:[.,]\d{1,2})?)/.exec(t);
    return m ? num(m[1]) : null;
  }

  // Analyse complète. Renvoie { intent, ... }
  function understand(raw, villas, today) {
    const t = words2num(norm(raw));
    const found = findVilla(t, villas);
    const villa = found ? found.villa : null;
    const unknownName = villa ? "" : newVillaName(t);
    const base = { raw, villa, unknownName };
    if (/\b(aviso|avisos|notificacion|notificaciones|que tengo|qu est ce que j ai)\b/.test(t)) return { ...base, intent: "avisos" };
    if (/\b(cada|toutes les|tous les)\b/.test(t) && /\b(semanas?|semaines?|mes|mois|quincena|15 dias)\b/.test(t)) {
      let period = "month";
      if (/\bquincena|15 dias\b/.test(t)) period = "w2";
      const m = /(\d)\s*(?:semanas?|semaines?)/.exec(t);
      if (m && Number(m[1]) >= 1 && Number(m[1]) <= 4) period = "w" + m[1];
      else if (/\b(semana|semaine)\b/.test(t)) period = "w1";
      return { ...base, intent: "period", period };
    }
    if (/\b(factura|facturas|facture|factures|cobrar|cuenta de)\b/.test(t) && !/\b(gaste|pague|compre)\b/.test(t)) return { ...base, intent: "invoice" };
    if (/\b(gaste|gasto|gastos|compre|pague|depense|achete|j ai paye|ticket|recibo)\b/.test(t)) return { ...base, intent: "expense", amount: parseMoney(t), date: parseDate(t, today) };
    const rate = /(\d+(?:[.,]\d+)?)\s*(?:€|euros?)\s*(?:la|por|par|de|a la|l)?\s*(?:hora|heure)\b/.exec(t);
    const tt = t.replace(/(\d+(?:[.,]\d+)?)\s*(?:€|euros?)\s*(?:la|por|par|de|a la|l)?\s*(?:hora|heure)\b/, " ");
    const range = parseRange(tt);
    const hours = range ? range.hours : parseHours(tt);
    if (rate && !hours) return { ...base, intent: "rate", rate: num(rate[1]) };
    if (/\b(si|oui|vale|ok|okay|correcto|exacto|claro|eso es|d accord)\b/.test(t) && t.split(" ").length <= 3) return { ...base, intent: "yes" };
    if (/^(no|non|nada|cancelar|annuler)\b/.test(t) && t.split(" ").length <= 3) return { ...base, intent: "no" };
    return { ...base, intent: "hours", hours, start: range ? hhmm(range.start) : "", end: range ? hhmm(range.end) : "", date: parseDate(t, today), rate: rate ? num(rate[1]) : null };
  }

  root.Voz = { understand, findVilla, parseHours, parseRange, hhmm, parseDate, parseMoney, norm, words2num, newVillaName };
  if (typeof module !== "undefined") module.exports = root.Voz;
})(typeof window !== "undefined" ? window : globalThis);
