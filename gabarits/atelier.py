# Gabarit « atelier » — pilotes haut de gamme dans la direction artistique d'Encárgalo et de Kapicua
# (08/12/2026, demande de Cédric : « moins de ressemblance à l'IA, travailler les détails »).
# Noir, blanc, ivoire ; Cormorant Garamond + Inter ; filets d'un pixel ; mot-marque en capitales espacées ;
# pas d'icônes décoratives, pas de dégradés, pas de médaillon. Une seule couleur d'accent par commerce.
# Même contenu que gabarits/maison.py (s["maison"]) : rien d'inventé, le reste « sur réservation ».
import html
import json
import re

LANGS = ("fr", "en", "es", "pt")
NOMS = ("Français", "English", "Español", "Português")


def fr_typo(x):
    """Espaces fines insécables avant : ; ? ! en français (pas dans les URL ni les heures)."""
    return re.sub(r" ([:;?!»])", " \\1", x).replace("« ", "« ")


def apos(x):
    """Apostrophe typographique, hors balises."""
    return re.sub(r"'(?![^<]*>)", "\u2019", x)


def t(*v, tag="span"):
    if len(v) == 1:
        v = v[0]
    assert len(v) == 4, v
    v = (fr_typo(apos(v[0])),) + tuple(apos(x) for x in v[1:])
    return "".join(f'<{tag} lang="{l}">{x}</{tag}>' for l, x in zip(LANGS, v))


def page(s):
    m = s["maison"]
    acc = m["accent"]
    tel = s["tel_e164"]
    wa = "https://wa.me/" + tel.lstrip("+")
    langs = "".join(f'<button type="button" data-l="{l}" aria-label="{n}">{l.upper()}</button>' for l, n in zip(LANGS, NOMS))

    faits = "".join(f'<div class="fait"><span class="caps">{t(x)}</span><b>{t(b) if isinstance(b, tuple) else b}</b></div>' for b, x in m["bande"])
    services = "".join(
        f'<li class="ligne" data-rv><h3>{t(h)}</h3><p>{t(x)}</p></li>' for h, x in m["services"])
    romains = ("I", "II", "III", "IV")
    etapes = "".join(f'<li><span class="rom">{romains[i]}</span>{t(e)}</li>' for i, e in enumerate(m["demande"]["etapes"]))
    prest = [list(x) for x in m["demande"]["prestations"]]
    tels = "".join(f'<a href="tel:{e}">{d}</a>' for e, d in s.get("tels", [(tel, s["tel_display"])]))

    pers = ""
    if m["demande"].get("personnes"):
        pers = (f'<label class="champ"><span class="caps">{t(m["demande"]["personnes"])}</span>'
                f'<input name="personnes" inputmode="numeric" pattern="[0-9]*" placeholder="{m["demande"].get("personnes_ex", "")}"></label>')
    lieu = ""
    if m["demande"].get("lieu"):
        lieu = (f'<label class="champ large"><span class="caps">{t(m["demande"]["lieu"])}</span>'
                f'<input name="lieu" placeholder="{html.escape(m["demande"].get("lieu_ex", ""))}"></label>')

    TX = {
        "statut": list(m["statut"]),
        "ok_t": ["Demande envoyée.", "Request sent.", "Solicitud enviada.", "Pedido enviado."],
        "ok_p": list(m["demande"]["ok"]),
        "err": [f"Envoi impossible pour le moment. Appelez le {s['tel_display']}.", f"Couldn't send right now. Please call {s['tel_intl']}.",
                f"No se pudo enviar. Llame al {s['tel_intl']}.", f"Não foi possível enviar. Ligue para {s['tel_intl']}."],
        "choisir": ["Choisir", "Choose", "Elegir", "Escolher"],
    }

    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{html.escape(s['title'])}</title>
<meta name="description" content="{html.escape(s['meta_desc'])}">
<meta name="robots" content="noindex,nofollow">
<meta name="theme-color" content="#ffffff">
<meta name="format-detection" content="telephone=no">
<link rel="icon" href="data:image/svg+xml,{s['favicon']}">
<link rel="preload" href="/fonts-lux/cormorant-garamond-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts-lux/inter-latin-300-normal.woff2" as="font" type="font/woff2" crossorigin>
<style>
@font-face{{font-family:Inter;font-weight:300;font-display:swap;src:url(/fonts-lux/inter-latin-300-normal.woff2) format('woff2')}}
@font-face{{font-family:Inter;font-weight:400;font-display:swap;src:url(/fonts-lux/inter-latin-400-normal.woff2) format('woff2')}}
@font-face{{font-family:Inter;font-weight:500;font-display:swap;src:url(/fonts-lux/inter-latin-500-normal.woff2) format('woff2')}}
@font-face{{font-family:"Cormorant Garamond";font-weight:500;font-display:swap;src:url(/fonts-lux/cormorant-garamond-latin-500-normal.woff2) format('woff2')}}
@font-face{{font-family:"Cormorant Garamond";font-style:italic;font-weight:500;font-display:swap;src:url(/fonts-lux/cormorant-garamond-latin-500-italic.woff2) format('woff2')}}
:root{{--ink:#111;--soft:#555;--mute:#8d8d8d;--line:#e2dfd9;--ivory:#f6f4f0;--paper:#fff;--acc:{acc};
--serif:"Cormorant Garamond",Georgia,serif;--sans:Inter,"Helvetica Neue",Arial,sans-serif;--ease:cubic-bezier(.2,.7,.2,1)}}
*{{box-sizing:border-box;min-width:0}}
html{{scroll-behavior:smooth;scroll-padding-top:96px;-webkit-text-size-adjust:100%}}
{" ".join(f"html[lang={l}] body [lang]:not([lang={l}])" + "{display:none!important}" for l in LANGS)}
body{{margin:0;background:var(--paper);color:var(--ink);font:300 16px/1.75 var(--sans);-webkit-font-smoothing:antialiased;overflow-x:clip;font-feature-settings:"kern","liga"}}
::selection{{background:var(--ink);color:#fff}}
a{{color:inherit;text-decoration:none}}
p,h1,h2,h3,ul,ol{{margin:0;padding:0}}
ul,ol{{list-style:none}}
button{{font:inherit;color:inherit;cursor:pointer}}
:focus-visible{{outline:1px solid currentColor;outline-offset:4px}}
h1,h2,h3{{font-family:var(--serif);font-weight:500;letter-spacing:-.005em;line-height:1.02;text-wrap:balance}}
h1 em,h2 em{{font-style:italic}}
.w{{max-width:1280px;margin:0 auto;padding:0 44px}}
.caps{{font:400 10.5px/1.5 var(--sans);letter-spacing:.22em;text-transform:uppercase}}
.muet{{color:var(--mute)}}
.u{{background:linear-gradient(currentColor,currentColor) 0 100%/100% 1px no-repeat;padding-bottom:2px;transition:background-size .5s var(--ease)}}
.u:hover{{background-size:0 1px;background-position:100% 100%}}

/* Bandeau noir */
.strip{{background:var(--ink);color:#fff}}
.strip .w{{display:flex;justify-content:space-between;align-items:center;min-height:36px;gap:16px}}
.dispo{{display:inline-flex;align-items:center;gap:10px;color:#cfcfcf}}
.dispo i{{width:6px;height:6px;border-radius:50%;background:#7dc49a;box-shadow:0 0 0 3px rgba(125,196,154,.18)}}
.langs{{display:flex;gap:16px}}
.langs button{{background:none;border:0;color:#8f8f8f;font:400 10.5px var(--sans);letter-spacing:.2em;padding:8px 0;border-bottom:1px solid transparent;transition:color .3s}}
.langs button:hover{{color:#fff}}
.langs button[aria-pressed=true]{{color:#fff;border-bottom-color:#fff}}

/* En-tête */
header.tete{{position:sticky;top:0;z-index:30;background:rgba(255,255,255,.96);backdrop-filter:saturate(1.4) blur(10px);-webkit-backdrop-filter:saturate(1.4) blur(10px);border-bottom:1px solid var(--line);transition:box-shadow .4s}}
header.tete.bas{{box-shadow:0 1px 0 var(--line),0 10px 30px -24px rgba(0,0,0,.35)}}
.barre{{display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr);align-items:center;height:84px;transition:height .4s var(--ease)}}
header.tete.bas .barre{{height:68px}}
.nav{{display:flex;gap:30px}}
.nav a,.act a{{padding:6px 0;border-bottom:1px solid transparent;transition:border-color .3s}}
.nav a:hover,.act a:hover{{border-bottom-color:var(--ink)}}
.mark{{display:flex;flex-direction:column;align-items:center;text-align:center;line-height:1}}
.mark b{{font:500 25px/1 var(--serif);letter-spacing:.3em;text-transform:uppercase;padding-left:.3em;white-space:nowrap}}
.mark small{{font:400 9px/1 var(--sans);letter-spacing:.32em;text-transform:uppercase;color:var(--mute);margin-top:9px;padding-left:.32em}}
.act{{display:flex;justify-content:flex-end;align-items:center;gap:26px;white-space:nowrap}}

/* Boutons */
.btn{{display:inline-flex;align-items:center;justify-content:center;gap:12px;height:52px;padding:0 30px;border:1px solid var(--ink);font:400 10.5px/1 var(--sans);letter-spacing:.24em;text-transform:uppercase;transition:background .35s var(--ease),color .35s var(--ease),border-color .35s}}
.btn.noir{{background:var(--ink);color:#fff}}
.btn.noir:hover{{background:#2a2a2a}}
.btn.vide:hover{{background:var(--ink);color:#fff}}
.btn .fl{{display:inline-block;width:18px;height:1px;background:currentColor;position:relative;transition:width .35s var(--ease)}}
.btn .fl::after{{content:"";position:absolute;right:0;top:-3px;width:7px;height:7px;border-top:1px solid currentColor;border-right:1px solid currentColor;transform:rotate(45deg)}}
.btn:hover .fl{{width:26px}}

/* Ouverture */
.ouv{{padding:120px 0 0}}
.ouv .caps{{color:var(--mute)}}
.ouv h1{{font-size:clamp(54px,8.6vw,132px);margin:26px 0 0;max-width:10.5em}}
.ouv h1 em{{color:var(--acc)}}
.sous-ouv{{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:60px;align-items:end;margin-top:54px;padding-bottom:70px}}
.sous-ouv p{{font-size:clamp(17px,1.5vw,19px);line-height:1.6;color:var(--soft);max-width:31em}}
.sous-ouv .actions{{display:flex;gap:12px;flex-wrap:wrap}}
.faits{{display:grid;grid-template-columns:repeat(3,1fr);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}}
.fait{{padding:28px 0 30px}}
.fait+.fait{{padding-left:36px;border-left:1px solid var(--line)}}
.fait .caps{{display:block;color:var(--mute)}}
.fait b{{display:block;font:500 26px/1.2 var(--serif);margin-top:8px;font-variant-numeric:lining-nums}}

/* Sections */
section.s{{padding:140px 0}}
.ivoire{{background:var(--ivory)}}
.deux{{display:grid;grid-template-columns:5fr 7fr;gap:90px;align-items:start}}
.titre .caps{{color:var(--mute)}}
.titre h2{{font-size:clamp(40px,4.8vw,66px);margin-top:20px}}
.titre .trait{{width:40px;height:1px;background:var(--acc);margin-top:30px}}
.maison .lead{{font:italic 500 clamp(25px,2.4vw,33px)/1.38 var(--serif);text-wrap:pretty}}
.maison .txt p+p{{margin-top:22px;color:var(--soft);max-width:34em}}

.liste{{margin-top:80px;border-top:1px solid var(--ink)}}
.ligne{{display:grid;grid-template-columns:5fr 7fr;gap:90px;padding:38px 0 40px;border-bottom:1px solid var(--line);transition:padding .5s var(--ease)}}
.ligne h3{{font-size:clamp(28px,2.6vw,36px)}}
.ligne p{{color:var(--soft);max-width:30em;padding-top:8px}}
.ligne:hover{{padding-left:14px}}
.ligne:hover h3{{font-style:italic}}

/* Demande */
.dem{{display:grid;grid-template-columns:5fr 7fr;gap:90px;align-items:start}}
.dem .txt p{{color:var(--soft);margin-top:26px;max-width:28em}}
.etapes{{margin-top:44px;border-top:1px solid var(--line)}}
.etapes li{{display:grid;grid-template-columns:52px 1fr;padding:16px 0;border-bottom:1px solid var(--line);font-size:15px}}
.rom{{font:italic 500 19px/1.4 var(--serif);color:var(--acc)}}
form.f{{background:#fff;border:1px solid var(--line);padding:50px 54px 54px;display:grid;grid-template-columns:1fr 1fr;gap:30px 36px}}
.champ{{display:flex;flex-direction:column;gap:6px}}
.champ .caps{{color:var(--mute)}}
.large{{grid-column:1/-1}}
.f input,.f select,.f textarea{{font:300 16px/1.5 var(--sans);color:var(--ink);background:transparent;border:0;border-bottom:1px solid #cfcbc4;border-radius:0;padding:10px 0 11px;outline:none;width:100%;transition:border-color .3s;-webkit-appearance:none;appearance:none}}
.f textarea{{resize:vertical;min-height:84px}}
.f select{{background-image:linear-gradient(45deg,transparent 50%,var(--ink) 50%),linear-gradient(135deg,var(--ink) 50%,transparent 50%);background-position:calc(100% - 9px) 55%,calc(100% - 4px) 55%;background-size:5px 5px;background-repeat:no-repeat;padding-right:24px}}
.f input:focus,.f select:focus,.f textarea:focus{{border-bottom-color:var(--ink)}}
.f input::placeholder,.f textarea::placeholder{{color:#b5b1aa}}
.f .pied{{grid-column:1/-1;display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap;padding-top:6px}}
.f .mention{{font-size:12.5px;color:var(--mute);max-width:26em;line-height:1.55}}
.merci{{background:#fff;border:1px solid var(--line);padding:56px}}
.merci h3{{font-size:44px}}
.merci p{{margin-top:14px;color:var(--soft)}}

/* Contact */
.noir{{background:var(--ink);color:#fff}}
.noir .caps{{color:#8f8f8f}}
.noir .titre .trait{{background:#fff}}
.contact p.note{{color:#b9b9b9;margin-top:28px;max-width:28em}}
.coord{{border-top:1px solid #333}}
.coord>div{{display:grid;grid-template-columns:160px 1fr;padding:24px 0;border-bottom:1px solid #333;align-items:baseline;gap:20px}}
.coord address{{font:500 24px/1.35 var(--serif);font-style:normal}}
.coord .tels{{display:flex;flex-direction:column;font:500 24px/1.45 var(--serif);font-variant-numeric:lining-nums}}
.coord .mail{{font:500 22px/1.35 var(--serif);word-break:break-all}}
.contact .actions{{display:flex;gap:12px;margin-top:40px;flex-wrap:wrap}}
.noir .btn{{border-color:#fff}}
.noir .btn.blanc{{background:#fff;color:var(--ink)}}
.noir .btn.blanc:hover{{background:#e9e9e9}}
.noir .btn.vide:hover{{background:#fff;color:var(--ink)}}

footer{{background:var(--ink);color:#8f8f8f;border-top:1px solid #2a2a2a;padding:60px 0 64px;font-size:13px}}
footer .w{{display:flex;justify-content:space-between;align-items:flex-end;gap:30px;flex-wrap:wrap}}
footer .mark{{align-items:flex-start;text-align:left;color:#fff}}
footer .mark b{{font-size:20px;padding-left:0}}
footer .mark small{{padding-left:0}}
footer .liens{{display:flex;gap:28px;flex-wrap:wrap}}
footer a:hover{{color:#fff}}

.annonce{{background:var(--acc);color:#fff;text-align:center;padding:10px 20px;font-size:13.5px;letter-spacing:.02em}}
.annonce.ferme{{background:#7a2323}}
.appel{{display:none}}

/* Apparitions */
.js [data-rv]{{opacity:0;transform:translateY(18px);transition:opacity 1s var(--ease),transform 1s var(--ease)}}
.js [data-rv].in{{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}.js [data-rv]{{opacity:1;transform:none;transition:none}}}}

@media (max-width:1000px){{
 .nav{{display:none}}
 .barre{{grid-template-columns:auto 1fr;height:72px}}
 .mark{{align-items:flex-start;text-align:left}}
 .mark b{{padding-left:0}} .mark small{{padding-left:0}}
 .deux,.dem,.ligne{{grid-template-columns:1fr;gap:28px}}
 .ligne{{gap:10px}}
 .sous-ouv{{grid-template-columns:1fr;gap:34px}}
}}
@media (max-width:700px){{
 body{{font-size:15.5px}}
 .w{{padding:0 22px}}
 .strip .dispo span{{font-size:10px}}
 .langs{{gap:12px}}
 .barre,header.tete.bas .barre{{height:64px}}
 .mark b{{font-size:15px;letter-spacing:.2em;white-space:normal;line-height:1.25}}
 .mark small{{font-size:8.5px;letter-spacing:.24em;margin-top:6px}}
 .act .tel{{display:none}}
 .act{{gap:0;font-size:9.5px;letter-spacing:.16em}}
 .act a[href='#demande'] span{{display:inline-block;max-width:92px;white-space:normal;text-align:right;line-height:1.35}}
 .ouv{{padding-top:64px}}
 .ouv h1{{font-size:clamp(46px,13vw,64px)}}
 .sous-ouv{{margin-top:30px;padding-bottom:48px}}
 .sous-ouv .actions .btn{{flex:1 1 100%}}
 .faits{{grid-template-columns:1fr}}
 .fait,.fait+.fait{{padding:18px 0;border-left:0}}
 .fait+.fait{{border-top:1px solid var(--line)}}
 .fait b{{font-size:22px}}
 section.s{{padding:92px 0}}
 .liste{{margin-top:50px}}
 .ligne{{padding:28px 0}}
 .ligne:hover{{padding-left:0}}
 form.f{{grid-template-columns:1fr;padding:30px 22px 34px;gap:24px}}
 .f .pied .btn{{width:100%}}
 .coord>div{{grid-template-columns:1fr;gap:6px}}
 .coord address,.coord .tels{{font-size:22px}}
 footer{{padding-bottom:110px}}
 .appel{{display:grid;grid-template-columns:1fr 1fr;position:fixed;left:0;right:0;bottom:0;z-index:40;background:#fff;border-top:1px solid var(--line);padding:10px 12px calc(10px + env(safe-area-inset-bottom));gap:10px;transform:translateY(110%);transition:transform .45s var(--ease)}}
 .appel.on{{transform:none}}
 .appel .btn{{height:48px;padding:0 10px}}
}}
</style>
</head>
<body>
<a class="caps" href="#contenu" style="position:absolute;left:-9999px">{t("Aller au contenu", "Skip to content", "Ir al contenido", "Ir para o conteúdo")}</a>
<div class="strip"><div class="w">
 <span class="dispo caps"><i></i><span id="statut">{t(m['statut'])}</span></span>
 <div class="langs" id="langs" role="group" aria-label="Langue / Language">{langs}</div>
</div></div>
<header class="tete" id="tete"><div class="w barre">
 <nav class="nav caps" aria-label="Menu">
  <a href="#services">{t("Services", "Services", "Servicios", "Serviços")}</a>
  <a href="#demande">{t(m['demande']['nav'])}</a>
  <a href="#contact">{t("Contact", "Contact", "Contacto", "Contacto")}</a>
 </nav>
 <a class="mark" href="#contenu" aria-label="{html.escape(m['marque_long'])}"><b>{m['marque']}</b><small>{m['sous']}</small></a>
 <div class="act caps"><a class="tel" href="tel:{tel}">{s['tel_display']}</a><a href="#demande">{t(m['demande']['nav'])}</a></div>
</div></header>

<main id="contenu">
<section class="ouv"><div class="w">
 <p class="caps" data-rv>{t(m['eyebrow'])}</p>
 <h1 data-rv>{t(m['h1'])}</h1>
 <div class="sous-ouv">
  <p data-rv>{t(m['intro'])}</p>
  <div class="actions" data-rv>
   <a class="btn noir" href="#demande">{t(m['cta'])}<span class="fl"></span></a>
   <a class="btn vide" href="tel:{tel}">{s['tel_display']}</a>
  </div>
 </div>
 <div class="faits" data-rv>{faits}</div>
</div></section>

<section class="s maison"><div class="w deux">
 <div class="titre" data-rv><p class="caps">{t(m['maison_eyebrow'])}</p><h2>{t(m['maison_h2'])}</h2><div class="trait"></div></div>
 <div class="txt" data-rv><p class="lead">{t(m['maison_lead'])}</p><p>{t(m['maison_p'])}</p></div>
</div></section>

<section class="s ivoire" id="services"><div class="w">
 <div class="titre" data-rv><p class="caps">{t("Services", "Services", "Servicios", "Serviços")}</p><h2>{t(m['services_h2'])}</h2></div>
 <ul class="liste">{services}</ul>
</div></section>

<section class="s" id="demande"><div class="w dem">
 <div class="txt" data-rv>
  <div class="titre"><p class="caps">{t(m['demande']['eyebrow'])}</p><h2>{t(m['demande']['h2'])}</h2><div class="trait"></div></div>
  <p>{t(m['demande']['p'])}</p>
  <ol class="etapes">{etapes}</ol>
 </div>
 <form class="f" id="resa" data-rv novalidate>
  <label class="champ large"><span class="caps">{t(m['demande']['quoi'])}</span><select name="prestation" required></select></label>
  <label class="champ"><span class="caps">{t("Date souhaitée", "Preferred date", "Fecha deseada", "Data pretendida")}</span><input name="date" type="date" required></label>
  {pers}
  {lieu}
  <label class="champ"><span class="caps">{t("Nom", "Name", "Nombre", "Nome")}</span><input name="nom" autocomplete="name" required></label>
  <label class="champ"><span class="caps">{t("Téléphone ou WhatsApp", "Phone or WhatsApp", "Teléfono o WhatsApp", "Telefone ou WhatsApp")}</span><input name="tel" type="tel" autocomplete="tel" required></label>
  <label class="champ large"><span class="caps">{t("E-mail, facultatif", "Email, optional", "Correo, opcional", "E-mail, opcional")}</span><input name="email" type="email" autocomplete="email"></label>
  <label class="champ large"><span class="caps">{t(m['demande']['note'])}</span><textarea name="note" rows="3"></textarea></label>
  <div class="pied">
   <p class="mention">{t("Aucun paiement en ligne. Vos coordonnées servent uniquement à répondre à votre demande.",
       "No online payment. Your details are only used to reply to your request.",
       "Sin pago en línea. Sus datos solo se usan para responder a su solicitud.",
       "Sem pagamento online. Os seus dados servem apenas para responder ao seu pedido.")}</p>
   <button class="btn noir">{t("Envoyer la demande", "Send request", "Enviar solicitud", "Enviar pedido")}<span class="fl"></span></button>
  </div>
 </form>
</div></section>

<section class="s noir contact" id="contact"><div class="w deux">
 <div data-rv>
  <div class="titre"><p class="caps">{t(m['acces_eyebrow'])}</p><h2>{t(m['acces_h2'])}</h2><div class="trait"></div></div>
  <p class="note">{t(m['sur_demande'])}</p>
 </div>
 <div data-rv>
  <div class="coord">
   <div><span class="caps">{t("Adresse", "Address", "Dirección", "Morada")}</span><address>{m['adresse']}</address></div>
   <div><span class="caps">{t("Téléphone", "Phone", "Teléfono", "Telefone")}</span><span class="tels">{tels}</span></div>
   <div><span class="caps">E-mail</span><a class="mail" href="mailto:{s['email']}">{s['email']}</a></div>
  </div>
  <div class="actions">
   <a class="btn blanc" href="tel:{tel}">{t("Appeler", "Call", "Llamar", "Ligar")}</a>
   <a class="btn vide" href="{wa}" target="_blank" rel="noopener">WhatsApp</a>
  </div>
 </div>
</div></section>
</main>

<footer><div class="w">
 <div><a class="mark" href="#contenu"><b>{m['marque']}</b><small>{m['sous']}</small></a>
  <p style="margin-top:24px">© 2026 {m['marque_long']}</p></div>
 <div class="liens caps">
  <span>{t("Site pilote · Kapicua", "Pilot site · Kapicua", "Sitio piloto · Kapicua", "Site piloto · Kapicua")}</span>
  <a href="gestion/">{t("Espace gestion", "Back office", "Área de gestión", "Área de gestão")}</a>
 </div>
</div></footer>
<div class="appel" id="appel">
 <a class="btn vide" href="tel:{tel}">{t("Appeler", "Call", "Llamar", "Ligar")}</a>
 <a class="btn noir" href="#demande">{t(m['demande']['nav'])}</a>
</div>

<script>document.documentElement.classList.add("js");</script>
<script src="config.js"></script>
<script src="../kp-app/store.js"></script>
<script>
(function () {{
 var H = document.documentElement, LG = ["fr", "en", "es", "pt"], TX = {json.dumps(TX, ensure_ascii=False)}, PREST = {json.dumps(prest, ensure_ascii=False)};
 function $(s) {{ return document.querySelector(s); }}
 function esc(s) {{ return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {{ return {{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}}[c]; }}); }}
 function li() {{ return Math.max(0, LG.indexOf(H.lang)); }}
 function quatre(a) {{ return LG.map(function (l, i) {{ return '<span lang="' + l + '">' + esc(a[i]) + "</span>"; }}).join(""); }}
 var cle = "kp-lang4", f = $("#resa");
 function remplir() {{
  var sel = f.prestation, g = sel.value;
  sel.innerHTML = PREST.map(function (p, i) {{ return '<option value="' + i + '">' + esc(p[li()]) + "</option>"; }}).join("");
  if (g) sel.value = g;
 }}
 function choisir(l) {{
  H.lang = l;
  document.querySelectorAll("#langs button").forEach(function (b) {{ b.setAttribute("aria-pressed", b.dataset.l === l); }});
  try {{ localStorage.setItem(cle, l); }} catch (e) {{}}
  remplir();
 }}
 document.querySelectorAll("#langs button").forEach(function (b) {{ b.onclick = function () {{ choisir(b.dataset.l); }}; }});

 /* Date : à partir d'aujourd'hui, à l'heure de Saint-Barth (UTC-4) */
 var n = new Date(Date.now() + new Date().getTimezoneOffset() * 6e4 - 4 * 36e5);
 f.date.min = n.getFullYear() + "-" + String(n.getMonth() + 1).padStart(2, "0") + "-" + String(n.getDate()).padStart(2, "0");

 f.onsubmit = async function (ev) {{
  ev.preventDefault();
  var manque = [f.date, f.nom, f.tel].filter(function (x) {{ return !x.value.trim(); }});
  if (manque.length) {{ manque[0].focus(); manque.forEach(function (x) {{ x.style.borderBottomColor = "#9b2c2c"; }}); return; }}
  var p = PREST[+f.prestation.value] || PREST[0], ex = [];
  if (f.lieu && f.lieu.value.trim()) ex.push("Lieu : " + f.lieu.value.trim());
  if (f.note.value.trim()) ex.push(f.note.value.trim());
  ex.push("langue du client : " + H.lang.toUpperCase());
  try {{
   await KPStore.demande({{ genre: "rdv", date: f.date.value, heure: "", personnes: f.personnes ? f.personnes.value.trim() : "", prestation: p[0],
     nom: f.nom.value.trim(), tel: f.tel.value.trim(), email: f.email.value.trim(), note: ex.join(" — ") }});
   var box = document.createElement("div"); box.className = "merci";
   box.innerHTML = "<h3>" + quatre(TX.ok_t) + "</h3><p>" + quatre(TX.ok_p) + "</p>";
   f.replaceWith(box);
  }} catch (e) {{ alert(TX.err[li()]); }}
 }};

 /* Annonce ou fermeture exceptionnelle, réglées depuis l'espace de gestion */
 KPStore.publique().then(function (p) {{
  var s = p.site || {{}}, st = $(".strip");
  if (s.ferme) st.insertAdjacentHTML("beforebegin", '<div class="annonce ferme">' + esc(s.ferme_msg || "Fermé exceptionnellement · Exceptionally closed") + "</div>");
  else if (s.annonce) st.insertAdjacentHTML("beforebegin", '<div class="annonce"><span lang="fr">' + esc(s.annonce) + '</span><span lang="en">' + esc(s.annonce_en || s.annonce) + '</span><span lang="es">' + esc(s.annonce_en || s.annonce) + '</span><span lang="pt">' + esc(s.annonce_en || s.annonce) + "</span></div>");
 }}).catch(function () {{}});

 /* En-tête qui s'affine, barre d'appel mobile après l'ouverture */
 var tete = $("#tete"), appel = $("#appel");
 function defile() {{ var y = scrollY; tete.classList.toggle("bas", y > 40); appel.classList.toggle("on", y > 520); }}
 addEventListener("scroll", defile, {{ passive: true }}); defile();

 var cibles = document.querySelectorAll("[data-rv]");
 if ("IntersectionObserver" in window) {{
  var io = new IntersectionObserver(function (es) {{ es.forEach(function (e) {{ if (e.isIntersecting) {{ e.target.classList.add("in"); io.unobserve(e.target); }} }}); }}, {{ rootMargin: "0px 0px -6% 0px" }});
  cibles.forEach(function (c) {{ io.observe(c); }});
 }} else cibles.forEach(function (c) {{ c.classList.add("in"); }});

 var l; try {{ l = localStorage.getItem(cle); }} catch (e) {{}}
 if (LG.indexOf(l) < 0) {{ var nv = (navigator.language || "fr").slice(0, 2); l = LG.indexOf(nv) >= 0 ? nv : "en"; }}
 choisir(l);
}})();
</script>
</body>
</html>
"""
