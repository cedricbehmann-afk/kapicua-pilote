# Page sur mesure, haut de gamme, en 4 langues (FR / EN / ES / PT) — gabarit commun « maison ».
# Même esprit et même dessin que gabarits/change_caraibes.py (08/12/2026), réglé par le contenu :
# couleurs, monogramme, services, formulaire de demande. Rien d'inventé : les textes ne disent que
# ce que le commerce a publié ou confirmé ; ce qui reste à confirmer passe par « sur demande ».
# La page lit config.js (window.KP) et le stockage commun (kp-app/store.js) : annonce / fermeture
# se règlent depuis l'espace de gestion, et chaque demande arrive dans « Réservations / RDV ».
import html
import json
import math
import os

LANGS = ("fr", "en", "es", "pt")
ICI = os.path.dirname(os.path.abspath(__file__))


def t(*v):
    """Texte en 4 langues : t(fr, en, es, pt), ou t((fr, en, es, pt))."""
    if len(v) == 1:
        v = v[0]
    assert len(v) == 4, v
    return "".join(f'<span lang="{l}">{x}</span>' for l, x in zip(LANGS, v))


def rosace(cx, cy, R, couches=10, pas=540):
    paths = []
    for c in range(couches):
        r = R * (1 - c * 0.058)
        k = 24 + c * 3
        a = r * (0.045 + 0.008 * c)
        rot = c * math.pi / k
        pts = []
        for i in range(pas + 1):
            th = 2 * math.pi * i / pas
            rr = r - a + a * math.cos(k * th + rot)
            pts.append(f"{cx + rr * math.cos(th):.1f} {cy + rr * math.sin(th):.1f}")
        paths.append(f'<path d="M{" L".join(pts)}Z" style="--i:{c}"/>')
    for s in (1, -1):
        pts = []
        for i in range(pas * 2 + 1):
            th = 2 * math.pi * i / (pas * 2)
            rr = R * 0.36 + R * 0.12 * math.sin(11 * th * s)
            x = cx + rr * math.cos(th) + R * 0.05 * math.cos(23 * th)
            y = cy + rr * math.sin(th) + R * 0.05 * math.sin(23 * th)
            pts.append(f"{x:.1f} {y:.1f}")
        paths.append(f'<path class="fin" d="M{" L".join(pts)}Z"/>')
    return "".join(paths)


def rgb(h):
    h = h.lstrip("#")
    return ",".join(str(int(h[i:i + 2], 16)) for i in (0, 2, 4))


def feuille(p):
    """La feuille de style de change_caraibes, recolorée selon la palette p."""
    css = open(os.path.join(ICI, "maison.css"), encoding="utf-8").read()
    root = (f":root{{--nuit:{p['nuit']};--nuit2:{p['nuit2']};--ivoire:{p['ivoire']};--sable:{p['sable']};--or:{p['or']};"
            f"--or2:{p['or2']};--encre:{p['encre']};--gris:#5E6773;--trait:rgba({rgb(p['encre'])},.12);"
            "--serif:'Cormorant Garamond',Georgia,serif;--sans:'Inter',system-ui,-apple-system,sans-serif;--ease:cubic-bezier(.2,.65,.2,1)}")
    css = css.replace("@@ROOT@@", root)
    css = css.replace("198,161,91", rgb(p["or"])).replace("#07131F", p["fonce"]).replace("#16314F", p["nuit2"])
    css = css.replace("rgba(11,27,46,.9)", f"rgba({rgb(p['nuit'])},.92)").replace("246,242,234", rgb(p["ivoire"]))
    return css


def page(s):
    m = s["maison"]
    p = m["palette"]
    tel = s["tel_e164"]
    lang_btns = "".join(f'<button type="button" data-l="{l}" aria-label="{n}">{l.upper()}</button>'
                        for l, n in zip(LANGS, ("Français", "English", "Español", "Português")))
    medaillon = f"""<svg class="medaillon" viewBox="0 0 520 520" aria-hidden="true">
 <defs><radialGradient id="mg" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{p['or2']}" stop-opacity=".16"/><stop offset=".55" stop-color="{p['or2']}" stop-opacity=".06"/><stop offset="1" stop-color="{p['or2']}" stop-opacity="0"/></radialGradient></defs>
 <circle cx="260" cy="260" r="250" fill="url(#mg)"/>
 <g class="guil">{rosace(260, 260, 236)}</g>
 <circle cx="260" cy="260" r="92" class="sceau"/>
 <circle cx="260" cy="260" r="82" class="sceau2"/>
 <text x="260" y="282" text-anchor="middle" class="mono">{html.escape(m['mono'])}</text>
</svg>"""

    bande = "".join(f"<div><b>{b}</b>{t(x)}</div>" for b, x in m["bande"])
    serv_html = "".join(
        f'<article class="serv" data-rv style="--d:{i * .08:.2f}s"><span class="num">{i + 1:02d}</span><h3>{t(h)}</h3><p>{t(x)}</p></article>'
        for i, (h, x) in enumerate(m["services"]))
    etapes = "".join(f"<li>{t(e)}</li>" for e in m["demande"]["etapes"])
    PREST = [list(x) for x in m["demande"]["prestations"]]

    if m.get("horaires"):
        heures = "".join(f'<tr data-j="{j}"><th>{t(nom)}</th><td>{h if h else t("Fermé", "Closed", "Cerrado", "Fechado")}</td></tr>'
                         for nom, j, h in m["horaires"])
        bloc_h = f'<table class="h"><tbody>{heures}</tbody></table>'
    else:
        bloc_h = f'<p class="horaires-txt" style="margin-top:34px;color:var(--gris);max-width:460px">{t(m["sur_demande"])}</p>'
    planning = m.get("planning")

    champs_pers = ""
    if m["demande"].get("personnes"):
        champs_pers = f'<label>{t(m["demande"]["personnes"])}<input name="personnes" inputmode="numeric" placeholder="{m["demande"].get("personnes_ex", "4")}"></label>'
    champ_lieu = ""
    if m["demande"].get("lieu"):
        champ_lieu = f'<label>{t(m["demande"]["lieu"])}<input name="lieu" placeholder="{html.escape(m["demande"].get("lieu_ex", ""))}"></label>'

    tels = "".join(f'<li><a href="tel:{e}">{d}</a></li>' for e, d in s.get("tels", [(tel, s["tel_display"])]))
    TX = {
        "auj": ["aujourd'hui", "today", "hoy", "hoje"], "dem": ["demain", "tomorrow", "mañana", "amanhã"],
        "ouvert": ["Ouvert", "Open", "Abierto", "Aberto"], "ferme_now": ["Fermé", "Closed", "Cerrado", "Fechado"],
        "jusqua": ["jusqu'à", "until", "hasta las", "até às"], "reouv": ["réouverture", "reopens", "reabre", "reabre"],
        "a": ["à", "at", "a las", "às"],
        "jours": [["dimanche", "lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi"],
                  ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
                  ["domingo", "lunes", "martes", "miércoles", "jueves", "viernes", "sábado"],
                  ["domingo", "segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado"]],
        "statut": list(m["statut"]),
        "ok_t": ["Demande envoyée, merci.", "Request sent, thank you.", "Solicitud enviada, gracias.", "Pedido enviado, obrigado."],
        "ok_p": list(m["demande"]["ok"]),
        "err": [f"Envoi impossible pour le moment. Appelez le {s['tel_display']}.", f"Couldn't send right now. Please call {s['tel_intl']}.",
                f"No se pudo enviar. Llame al {s['tel_intl']}.", f"Não foi possível enviar. Ligue para {s['tel_intl']}."],
    }

    return f"""<!DOCTYPE html>
<html lang="fr" data-lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{html.escape(s['title'])}</title>
<meta name="description" content="{html.escape(s['meta_desc'])}">
<meta name="robots" content="noindex,nofollow">
<meta name="theme-color" content="{p['nuit']}">
<link rel="icon" href="data:image/svg+xml,{s['favicon']}">
<link rel="preload" href="/fonts-lux/cormorant-garamond-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts-lux/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<style>
{feuille(p)}
input[type=date]{{color-scheme:dark}}
@media (max-width:700px){{header.nav .marque b{{white-space:normal;font-size:12.5px;letter-spacing:.12em;line-height:1.3;max-width:170px}}}}
</style>
</head>
<body>
<div class="bandeau"><div class="wrap">
 <span class="statut" id="statut"><i></i><span id="statut-t">&nbsp;</span></span>
 <span class="adr">{m['adr_courte']} · <a href="tel:{tel}">{s['tel_display']}</a></span>
</div></div>
<header class="nav"><div class="wrap">
 <a class="marque" href="#top"><b>{m['marque']}</b><small>{m['sous']}</small></a>
 <nav class="liens">
  <a href="#services">{t("Services", "Services", "Servicios", "Serviços")}</a>
  <a href="#demande">{t(m['demande']['nav'])}</a>
  <a href="#acces">{t("Contact", "Contact", "Contacto", "Contacto")}</a>
 </nav>
 <div class="langues" id="langues" role="group" aria-label="Langue / Language">{lang_btns}</div>
</div></header>

<main id="top">
<section class="heros">
 <div class="wrap">
  <div>
   <p class="eyebrow" data-rv>{t(m['eyebrow'])}</p>
   <h1 data-rv style="--d:.1s">{t(m['h1'])}</h1>
   <p class="intro" data-rv style="--d:.2s">{t(m['intro'])}</p>
   <div class="actions" data-rv style="--d:.3s">
    <a class="btn plein" href="#demande">{t(m['cta'])}</a>
    <a class="btn ligne" href="tel:{tel}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>{s['tel_display']}</a>
   </div>
  </div>
  {medaillon}
 </div>
 <div class="reseaux"><div class="wrap">{bande}</div></div>
</section>

<section class="bloc maison"><div class="wrap">
 <div data-rv>
  <p class="eyebrow">{t(m['maison_eyebrow'])}</p>
  <div class="rule"></div>
  <h2>{t(m['maison_h2'])}</h2>
 </div>
 <div class="txt" data-rv style="--d:.12s">
  <p class="lead">{t(m['maison_lead'])}</p>
  <p>{t(m['maison_p'])}</p>
 </div>
</div></section>

<section class="bloc services" id="services"><div class="wrap">
 <div data-rv>
  <p class="eyebrow">{t("Nos services", "Our services", "Nuestros servicios", "Os nossos serviços")}</p>
  <div class="rule"></div>
  <h2>{t(m['services_h2'])}</h2>
 </div>
 <div class="grille">{serv_html}</div>
</div></section>

<section class="bloc resa" id="demande"><div class="wrap">
 <div class="txt" data-rv>
  <p class="eyebrow">{t(m['demande']['eyebrow'])}</p>
  <div class="rule"></div>
  <h2>{t(m['demande']['h2'])}</h2>
  <p>{t(m['demande']['p'])}</p>
  <ol class="etapes">{etapes}</ol>
 </div>
 <form class="f" id="resa" data-rv style="--d:.12s">
  <label class="large">{t(m['demande']['quoi'])}<select name="prestation" required></select></label>
  <label>{t("Date souhaitée", "Preferred date", "Fecha deseada", "Data pretendida")}<input name="date" type="date" required></label>
  {champs_pers}
  {champ_lieu}
  <label>{t("Nom", "Name", "Nombre", "Nome")}<input name="nom" autocomplete="name" required></label>
  <label>{t("Téléphone / WhatsApp", "Phone / WhatsApp", "Teléfono / WhatsApp", "Telefone / WhatsApp")}<input name="tel" type="tel" autocomplete="tel" required></label>
  <label>{t("E-mail (facultatif)", "Email (optional)", "Correo (opcional)", "E-mail (opcional)")}<input name="email" type="email" autocomplete="email"></label>
  <label class="large">{t(m['demande']['note'])}<textarea name="note" rows="3"></textarea></label>
  <p class="mention">{t("Aucun paiement en ligne. Vos coordonnées servent uniquement à répondre à votre demande.",
      "No online payment. Your details are only used to answer your request.",
      "Sin pago en línea. Sus datos solo se usan para responder a su solicitud.",
      "Sem pagamento online. Os seus dados servem apenas para responder ao seu pedido.")}</p>
  <button class="btn plein">{t("Envoyer ma demande", "Send my request", "Enviar mi solicitud", "Enviar o meu pedido")}</button>
 </form>
</div></section>

<section class="bloc acces" id="acces"><div class="wrap">
 <div data-rv>
  <p class="eyebrow">{t(m['acces_eyebrow'])}</p>
  <div class="rule"></div>
  <h2>{t(m['acces_h2'])}</h2>
  {bloc_h}
 </div>
 <div class="carte" data-rv style="--d:.12s">
  <p class="eyebrow">{t("Nous joindre", "Get in touch", "Contacto", "Contacto")}</p>
  <h3 style="margin-top:18px">{m['marque_long']}</h3>
  <address>{m['adresse']}</address>
  <ul>
   {tels}
   <li><a href="mailto:{s['email']}">{s['email']}</a></li>
  </ul>
  <div class="actions">
   <a class="btn plein" href="tel:{tel}">{t("Appeler", "Call", "Llamar", "Ligar")}</a>
   <a class="btn ligne" href="https://wa.me/{tel.lstrip('+')}" target="_blank" rel="noopener">WhatsApp</a>
  </div>
 </div>
</div></section>
</main>

<footer><div class="wrap">
 <div><a class="marque" href="#top"><b>{m['marque']}</b><small>{m['sous']}</small></a>
  <p style="margin-top:22px">© 2026 {m['marque_long']} · {m['adr_courte']}</p></div>
 <div class="bas">
  <span>{t("Site pilote réalisé par Kapicua", "Pilot website by Kapicua", "Sitio piloto realizado por Kapicua", "Site piloto criado pela Kapicua")}</span>
  <a href="gestion/">{t("Espace gestion", "Staff area", "Área de gestión", "Área de gestão")}</a>
 </div>
</div></footer>
<div class="appel">
 <a class="btn plein" href="tel:{tel}">{t("Appeler", "Call", "Llamar", "Ligar")}</a>
 <a class="btn ligne" href="#demande">{t(m['demande']['nav'])}</a>
</div>

<script>document.documentElement.classList.add("js");</script>
<script src="config.js"></script>
<script src="../kp-app/store.js"></script>
<script>
(function () {{
 var H = document.documentElement, LG = ["fr", "en", "es", "pt"], TX = {json.dumps(TX, ensure_ascii=False)}, PREST = {json.dumps(PREST, ensure_ascii=False)};
 var PLAN = {json.dumps(planning)};
 function $(s, r) {{ return (r || document).querySelector(s); }}
 function esc(s) {{ return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {{ return {{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}}[c]; }}); }}
 function li() {{ return LG.indexOf(H.getAttribute("data-lang")); }}
 function tx(k) {{ return TX[k][li()]; }}
 function quatre(a) {{ return LG.map(function (l, i) {{ return '<span lang="' + l + '">' + esc(a[i]) + "</span>"; }}).join(""); }}

 var cle = "kp-lang4";
 function choisir(l) {{
  H.setAttribute("data-lang", l); H.lang = l;
  document.querySelectorAll("#langues button").forEach(function (b) {{ var on = b.dataset.l === l; b.classList.toggle("on", on); b.setAttribute("aria-pressed", on); }});
  try {{ localStorage.setItem(cle, l); }} catch (e) {{}}
  statut(); remplirPrest();
 }}
 document.querySelectorAll("#langues button").forEach(function (b) {{ b.onclick = function () {{ choisir(b.dataset.l); }}; }});

 function sbh() {{ var d = new Date(); return new Date(d.getTime() + d.getTimezoneOffset() * 6e4 - 4 * 36e5); }}
 function hm(m) {{ var h = Math.floor(m / 60), mm = m % 60; return li() === 1 ? (h % 12 || 12) + (mm ? ":" + String(mm).padStart(2, "0") : "") + (h < 12 ? " am" : " pm") : h + "h" + (mm ? String(mm).padStart(2, "0") : ""); }}
 function iso(d) {{ return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); }}

 /* Bandeau : ouvert / fermé en direct si les horaires sont connus, sinon la mention du commerce */
 function statut() {{
  var el = $("#statut"), txt = $("#statut-t");
  if (!PLAN) {{ el.classList.add("on"); txt.textContent = tx("statut"); return; }}
  var n = sbh(), j = n.getDay(), m = n.getHours() * 60 + n.getMinutes(), p = PLAN[j] || [];
  document.querySelectorAll("table.h tr").forEach(function (tr) {{ tr.classList.toggle("auj", +tr.dataset.j === j); }});
  for (var i = 0; i < p.length; i++) if (m >= p[i][0] && m < p[i][1]) {{ el.classList.add("on"); txt.textContent = tx("ouvert") + " · " + tx("jusqua") + " " + hm(p[i][1]); return; }}
  el.classList.remove("on");
  for (var k = 0; k < 8; k++) {{
   var jj = (j + k) % 7, pp = PLAN[jj] || [];
   for (var q = 0; q < pp.length; q++) if (k > 0 || pp[q][0] > m) {{
    var quand = k === 0 ? tx("auj") : k === 1 ? tx("dem") : TX.jours[li()][jj];
    txt.textContent = tx("ferme_now") + " · " + tx("reouv") + " " + quand + " " + tx("a") + " " + hm(pp[q][0]); return;
   }}
  }}
  txt.textContent = tx("ferme_now");
 }}

 var f = $("#resa");
 f.date.min = iso(sbh());
 function remplirPrest() {{
  var sel = f.prestation, garde = sel.value;
  sel.innerHTML = PREST.map(function (p, i) {{ return '<option value="' + i + '">' + esc(p[li()]) + "</option>"; }}).join("");
  if (garde) sel.value = garde;
 }}
 f.onsubmit = async function (ev) {{
  ev.preventDefault();
  var p = PREST[+f.prestation.value] || PREST[0];
  var extra = [];
  if (f.lieu && f.lieu.value.trim()) extra.push("Lieu : " + f.lieu.value.trim());
  if (f.note.value.trim()) extra.push(f.note.value.trim());
  extra.push("langue du client : " + H.getAttribute("data-lang").toUpperCase());
  var d = {{ genre: "rdv", date: f.date.value, heure: "", personnes: f.personnes ? f.personnes.value.trim() : "", prestation: p[0],
   nom: f.nom.value.trim(), tel: f.tel.value.trim(), email: f.email.value.trim(), note: extra.join(" — ") }};
  try {{
   await KPStore.demande(d);
   var box = document.createElement("div"); box.className = "merci";
   box.innerHTML = "<h3>" + quatre(TX.ok_t) + "</h3><p>" + quatre(TX.ok_p) + "</p>";
   f.replaceWith(box);
  }} catch (e) {{ alert(tx("err")); }}
 }};

 KPStore.publique().then(function (p) {{
  var s = p.site || {{}}, hd = $(".bandeau");
  if (s.ferme) hd.insertAdjacentHTML("beforebegin", '<div class="annonce ferme">' + esc(s.ferme_msg || "Fermé exceptionnellement · Exceptionally closed") + "</div>");
  else if (s.annonce) hd.insertAdjacentHTML("beforebegin", '<div class="annonce"><span lang="fr">' + esc(s.annonce) + '</span><span lang="en">' + esc(s.annonce_en || s.annonce) + '</span><span lang="es">' + esc(s.annonce_en || s.annonce) + '</span><span lang="pt">' + esc(s.annonce_en || s.annonce) + "</span></div>");
 }}).catch(function () {{}});

 var cibles = document.querySelectorAll("[data-rv]");
 if ("IntersectionObserver" in window) {{
  var io = new IntersectionObserver(function (es) {{ es.forEach(function (e) {{ if (e.isIntersecting) {{ e.target.classList.add("in"); io.unobserve(e.target); }} }}); }}, {{ rootMargin: "0px 0px -8% 0px" }});
  cibles.forEach(function (c) {{ io.observe(c); }});
 }} else cibles.forEach(function (c) {{ c.classList.add("in"); }});

 var l; try {{ l = localStorage.getItem(cle); }} catch (e) {{}}
 if (LG.indexOf(l) < 0) {{ var nav = (navigator.language || "fr").slice(0, 2); l = LG.indexOf(nav) >= 0 ? nav : "en"; }}
 choisir(l);
 if (PLAN) setInterval(statut, 60000);
}})();
</script>
</body>
</html>
"""
