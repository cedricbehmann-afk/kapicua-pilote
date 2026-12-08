# Page sur mesure, haut de gamme, en 4 langues (FR / EN / ES / PT) — Change Caraïbes.
# Informations confirmées par le commerce (e-mail du 08/12/2026). Rien d'inventé : pas de taux, pas de prix.
# La page lit config.js (window.KP) et le stockage commun (kp-app/store.js) :
# annonce / fermeture et devises proposées se règlent depuis l'espace de gestion.
import html
import json
import math

LANGS = ("fr", "en", "es", "pt")


def t(*v):
    """Texte en 4 langues : t(fr, en, es, pt)."""
    assert len(v) == 4, v
    return "".join(f'<span lang="{l}">{x}</span>' for l, x in zip(LANGS, v))


def rosace(cx, cy, R, couches=10, pas=540):
    """Rosace guillochée (courbes de type spirographe), comme sur un billet de banque."""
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
    # torsades croisées
    for s in (1, -1):
        pts = []
        for i in range(pas * 2 + 1):
            th = 2 * math.pi * i / (pas * 2)
            rr = R * 0.36 + R * 0.12 * math.sin(11 * th * s)
            x = cx + rr * math.cos(th * 1) + R * 0.05 * math.cos(23 * th)
            y = cy + rr * math.sin(th * 1) + R * 0.05 * math.sin(23 * th)
            pts.append(f"{x:.1f} {y:.1f}")
        paths.append(f'<path class="fin" d="M{" L".join(pts)}Z"/>')
    return "".join(paths)


def page(s):
    tel = s["tel_e164"]
    maps = s["maps"]
    medaillon = f"""<svg class="medaillon" viewBox="0 0 520 520" aria-hidden="true">
 <defs><radialGradient id="mg" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#E9D29A" stop-opacity=".16"/><stop offset=".55" stop-color="#E9D29A" stop-opacity=".06"/><stop offset="1" stop-color="#E9D29A" stop-opacity="0"/></radialGradient></defs>
 <circle cx="260" cy="260" r="250" fill="url(#mg)"/>
 <g class="guil">{rosace(260, 260, 236)}</g>
 <circle cx="260" cy="260" r="92" class="sceau"/>
 <circle cx="260" cy="260" r="82" class="sceau2"/>
 <text x="260" y="282" text-anchor="middle" class="mono">CC</text>
 <path id="arc" d="M 175 260 A 85 85 0 0 1 345 260" fill="none"/>
</svg>"""

    services = [
        ("01", t("Change de devises", "Currency exchange", "Cambio de divisas", "Câmbio de moedas"),
         t("Achat et vente de devises au guichet : dollars américains, livres sterling et autres devises.",
           "Buy and sell currency at the counter: US dollars, pounds sterling and other currencies.",
           "Compra y venta de divisas en ventanilla: dólares estadounidenses, libras esterlinas y otras divisas.",
           "Compra e venda de moedas no balcão: dólares americanos, libras esterlinas e outras moedas.")),
        ("02", t("Réservation de devises", "Currency reservation", "Reserva de divisas", "Reserva de moedas"),
         t("Réservez le montant dont vous avez besoin à l'avance, retirez-le au guichet.",
           "Reserve the amount you need ahead of time and collect it at the counter.",
           "Reserve con antelación el importe que necesita y retírelo en ventanilla.",
           "Reserve com antecedência o valor de que precisa e levante-o no balcão.")),
        ("03", t("Transferts d'argent", "Money transfers", "Envíos de dinero", "Transferências de dinheiro"),
         t("Envoi et réception d'argent avec Western Union, MoneyGram et Global Transfert.",
           "Send and receive money with Western Union, MoneyGram and Global Transfert.",
           "Envío y recepción de dinero con Western Union, MoneyGram y Global Transfert.",
           "Envio e receção de dinheiro com Western Union, MoneyGram e Global Transfert.")),
        ("04", t("Or & métaux précieux", "Gold & precious metals", "Oro y metales preciosos", "Ouro e metais preciosos"),
         t("Achat et vente d'or et de métaux précieux, en toute discrétion.",
           "Buying and selling gold and precious metals, with full discretion.",
           "Compra y venta de oro y metales preciosos, con total discreción.",
           "Compra e venda de ouro e metais preciosos, com toda a discrição.")),
    ]
    serv_html = "".join(
        f'<article class="serv" data-rv style="--d:{i * .08:.2f}s"><span class="num">{n}</span><h3>{h}</h3><p>{p}</p></article>'
        for i, (n, h, p) in enumerate(services))

    jours = [
        (t("Lundi", "Monday", "Lunes", "Segunda-feira"), 1, "8h00 – 13h00 · 15h00 – 17h00"),
        (t("Mardi", "Tuesday", "Martes", "Terça-feira"), 2, "8h00 – 13h00 · 15h00 – 17h00"),
        (t("Mercredi", "Wednesday", "Miércoles", "Quarta-feira"), 3, "8h00 – 13h00"),
        (t("Jeudi", "Thursday", "Jueves", "Quinta-feira"), 4, "8h00 – 13h00 · 15h00 – 17h00"),
        (t("Vendredi", "Friday", "Viernes", "Sexta-feira"), 5, "8h00 – 13h00 · 15h00 – 17h00"),
        (t("Samedi", "Saturday", "Sábado", "Sábado"), 6, "8h00 – 12h00"),
        (t("Dimanche", "Sunday", "Domingo", "Domingo"), 0, None),
    ]
    ferme = t("Fermé", "Closed", "Cerrado", "Fechado")
    heures = "".join(f'<tr data-j="{j}"><th>{nom}</th><td>{h if h else ferme}</td></tr>' for nom, j, h in jours)

    # Horaires d'ouverture réels, en minutes (sert au statut « ouvert / fermé » et aux heures de retrait).
    planning = {1: [[480, 780], [900, 1020]], 2: [[480, 780], [900, 1020]], 3: [[480, 780]],
                4: [[480, 780], [900, 1020]], 5: [[480, 780], [900, 1020]], 6: [[480, 720]], 0: []}

    # Textes utilisés par le script (4 langues).
    TX = {
        "ouvert": ["Ouvert", "Open", "Abierto", "Aberto"],
        "ferme_now": ["Fermé", "Closed", "Cerrado", "Fechado"],
        "jusqua": ["jusqu'à", "until", "hasta las", "até às"],
        "reouv": ["réouverture", "reopens", "reabre", "reabre"],
        "auj": ["aujourd'hui", "today", "hoy", "hoje"],
        "dem": ["demain", "tomorrow", "mañana", "amanhã"],
        "jours": [["dimanche", "lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi"],
                  ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
                  ["domingo", "lunes", "martes", "miércoles", "jueves", "viernes", "sábado"],
                  ["domingo", "segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado"]],
        "a": ["à", "at", "a las", "às"],
        "aucun": ["Fermé ce jour-là", "Closed that day", "Cerrado ese día", "Fechado nesse dia"],
        "ok_t": ["Demande envoyée, merci.", "Request sent, thank you.", "Solicitud enviada, gracias.", "Pedido enviado, obrigado."],
        "ok_p": ["Nous vous confirmons le taux et l'heure de retrait par téléphone ou WhatsApp.",
                 "We'll confirm the rate and collection time by phone or WhatsApp.",
                 "Le confirmaremos el tipo de cambio y la hora de retiro por teléfono o WhatsApp.",
                 "Confirmamos a taxa de câmbio e a hora de levantamento por telefone ou WhatsApp."],
        "err": ["Envoi impossible pour le moment. Appelez-nous au 05 90 27 57 57.",
                "Couldn't send right now. Please call us on +590 590 27 57 57.",
                "No se pudo enviar. Llámenos al +590 590 27 57 57.",
                "Não foi possível enviar. Ligue-nos para +590 590 27 57 57."],
    }
    # Noms des devises proposées (réglables dans l'espace de gestion, rubrique Produits).
    DEV = {
        "Dollars US (USD)": ["Dollars américains (USD)", "US dollars (USD)", "Dólares estadounidenses (USD)", "Dólares americanos (USD)"],
        "Livres sterling (GBP)": ["Livres sterling (GBP)", "Pounds sterling (GBP)", "Libras esterlinas (GBP)", "Libras esterlinas (GBP)"],
        "Autres devises": ["Autre devise (à préciser)", "Other currency (please specify)", "Otra divisa (especifique)", "Outra moeda (especifique)"],
    }

    lang_btns = "".join(f'<button type="button" data-l="{l}" aria-label="{n}">{l.upper()}</button>'
                        for l, n in zip(LANGS, ("Français", "English", "Español", "Português")))

    return f"""<!DOCTYPE html>
<html lang="fr" data-lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{html.escape(s['title'])}</title>
<meta name="description" content="{html.escape(s['meta_desc'])}">
<meta name="robots" content="noindex,nofollow">
<meta name="theme-color" content="#0B1B2E">
<link rel="icon" href="data:image/svg+xml,{s['favicon']}">
<link rel="preload" href="/fonts-lux/cormorant-garamond-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts-lux/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<style>
@font-face{{font-family:'Cormorant Garamond';src:url(/fonts-lux/cormorant-garamond-latin-500-normal.woff2) format('woff2');font-weight:500;font-style:normal;font-display:swap}}
@font-face{{font-family:'Cormorant Garamond';src:url(/fonts-lux/cormorant-garamond-latin-500-italic.woff2) format('woff2');font-weight:500;font-style:italic;font-display:swap}}
@font-face{{font-family:'Inter';src:url(/fonts-lux/inter-latin-300-normal.woff2) format('woff2');font-weight:300;font-display:swap}}
@font-face{{font-family:'Inter';src:url(/fonts-lux/inter-latin-400-normal.woff2) format('woff2');font-weight:400;font-display:swap}}
@font-face{{font-family:'Inter';src:url(/fonts-lux/inter-latin-500-normal.woff2) format('woff2');font-weight:500;font-display:swap}}
:root{{--nuit:#0B1B2E;--nuit2:#10253D;--ivoire:#F6F2EA;--sable:#EDE6D8;--or:#C6A15B;--or2:#E3C98F;--encre:#14202E;--gris:#5E6773;--trait:rgba(20,32,46,.12);--serif:'Cormorant Garamond',Georgia,serif;--sans:'Inter',system-ui,-apple-system,sans-serif;--ease:cubic-bezier(.2,.65,.2,1)}}
*{{box-sizing:border-box;margin:0;padding:0}}
html{{scroll-behavior:smooth;-webkit-text-size-adjust:100%}}
{" ".join(f"html[data-lang={l}] [lang]:not([lang={l}]):not(html){{display:none!important}}" for l in LANGS)}
body{{font:300 17px/1.7 var(--sans);color:var(--encre);background:var(--ivoire);-webkit-font-smoothing:antialiased}}
a{{color:inherit;text-decoration:none}}
img,svg{{display:block;max-width:100%}}
.wrap{{max-width:1200px;margin:0 auto;padding:0 28px}}
.eyebrow{{font:500 11px/1 var(--sans);letter-spacing:.28em;text-transform:uppercase;color:var(--or)}}
h1,h2,h3{{font-family:var(--serif);font-weight:500;line-height:1.05;letter-spacing:-.005em}}
h2{{font-size:clamp(40px,5.4vw,68px)}}
h2 em,h1 em{{font-style:italic;color:var(--or)}}
.rule{{width:56px;height:1px;background:var(--or);margin:26px 0}}
.btn{{white-space:nowrap;display:inline-flex;align-items:center;justify-content:center;gap:10px;height:54px;padding:0 30px;font:500 12px/1 var(--sans);letter-spacing:.22em;text-transform:uppercase;border:1px solid var(--or);transition:background .4s var(--ease),color .4s var(--ease);cursor:pointer}}
.btn.plein{{background:var(--or);color:var(--nuit)}}
.btn.plein:hover{{background:var(--or2)}}
.btn.ligne{{color:var(--ivoire)}}
.btn.ligne:hover{{background:rgba(198,161,91,.12)}}
.btn svg{{width:15px;height:15px}}

/* Bandeau d'infos + entête */
.bandeau{{background:#07131F;color:rgba(246,242,234,.72);font-size:12.5px;letter-spacing:.04em}}
.bandeau .wrap{{display:flex;justify-content:space-between;align-items:center;height:38px;gap:16px}}
.statut{{display:inline-flex;align-items:center;gap:9px}}
.statut i{{width:7px;height:7px;border-radius:50%;background:#7C8794}}
.statut.on i{{background:#5FBF8F;box-shadow:0 0 0 4px rgba(95,191,143,.16)}}
.bandeau .adr{{opacity:.85}}
header.nav{{position:sticky;top:0;z-index:40;background:rgba(11,27,46,.9);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);color:var(--ivoire);border-bottom:1px solid rgba(198,161,91,.18)}}
header.nav .wrap{{display:flex;align-items:center;justify-content:space-between;height:78px;gap:20px}}
.marque{{display:flex;flex-direction:column;line-height:1}}
.marque b{{font:500 21px/1 var(--serif);letter-spacing:.32em;text-transform:uppercase}}
.marque small{{font:400 9.5px/1 var(--sans);letter-spacing:.34em;text-transform:uppercase;color:var(--or);margin-top:7px}}
nav.liens{{display:flex;gap:34px;font-size:12px;letter-spacing:.2em;text-transform:uppercase}}
nav.liens a{{opacity:.78;transition:opacity .3s}}
nav.liens a:hover{{opacity:1}}
.langues{{display:flex;border:1px solid rgba(198,161,91,.35)}}
.langues button{{background:none;border:0;color:rgba(246,242,234,.7);font:500 11px/1 var(--sans);letter-spacing:.14em;width:40px;height:34px;cursor:pointer;transition:background .3s,color .3s}}
.langues button+button{{border-left:1px solid rgba(198,161,91,.25)}}
.langues button.on{{background:var(--or);color:var(--nuit)}}

/* Héros */
.heros{{position:relative;background:radial-gradient(ellipse at 75% 40%,#16314F 0%,var(--nuit) 60%);color:var(--ivoire);overflow:hidden}}
.heros::before{{content:"";position:absolute;inset:0;background:repeating-linear-gradient(115deg,rgba(198,161,91,.035) 0 1px,transparent 1px 9px);pointer-events:none}}
.heros .wrap{{position:relative;display:grid;grid-template-columns:1.1fr .9fr;align-items:center;gap:40px;min-height:min(86vh,780px);padding-top:70px;padding-bottom:90px}}
.heros h1{{font-size:clamp(52px,7.4vw,104px);margin:26px 0 0}}
.heros p.intro{{font-size:18px;max-width:500px;color:rgba(246,242,234,.78);margin-top:26px}}
.heros .actions{{display:flex;flex-wrap:wrap;gap:14px;margin-top:40px}}
.medaillon{{width:100%;max-width:520px;margin-left:auto}}
.guil path{{fill:none;stroke:var(--or);stroke-width:.55;opacity:.55;stroke-dasharray:3200;stroke-dashoffset:3200;animation:trace 3.2s var(--ease) forwards;animation-delay:calc(var(--i,0) * .14s + .2s)}}
.guil path.fin{{stroke-width:.4;opacity:.35;animation-delay:1.1s}}
@keyframes trace{{to{{stroke-dashoffset:0}}}}
.sceau{{fill:var(--nuit);stroke:var(--or);stroke-width:1.2}}
.sceau2{{fill:none;stroke:var(--or);stroke-width:.6;stroke-dasharray:2 4}}
.mono{{font:italic 500 64px var(--serif);fill:var(--or2);letter-spacing:.04em}}
.reseaux{{border-top:1px solid rgba(198,161,91,.22);position:relative}}
.reseaux .wrap{{display:grid;grid-template-columns:repeat(3,1fr);min-height:0;padding:0}}
.reseaux div{{padding:26px 28px;font-size:13px;letter-spacing:.06em;color:rgba(246,242,234,.72)}}
.reseaux div+div{{border-left:1px solid rgba(198,161,91,.22)}}
.reseaux b{{display:block;font:500 20px/1.2 var(--serif);letter-spacing:.02em;color:var(--ivoire);margin-bottom:4px}}

/* Sections */
section.bloc{{padding:130px 0}}
.maison .wrap{{display:grid;grid-template-columns:.9fr 1.1fr;gap:80px;align-items:start}}
.maison p.lead{{font:400 italic clamp(24px,2.6vw,32px)/1.45 var(--serif);color:var(--encre)}}
.maison .txt p{{color:var(--gris);margin-top:22px;max-width:560px}}
.services{{background:var(--sable)}}
.grille{{display:grid;grid-template-columns:repeat(2,1fr);margin-top:70px;border-top:1px solid var(--trait)}}
.serv{{padding:46px 46px 50px 0;border-bottom:1px solid var(--trait)}}
.serv:nth-child(2n){{padding-left:46px;padding-right:0;border-left:1px solid var(--trait)}}
.serv .num{{font:italic 500 20px var(--serif);color:var(--or)}}
.serv h3{{font-size:clamp(30px,3vw,40px);margin:14px 0 12px}}
.serv p{{color:var(--gris);max-width:440px}}

/* Réservation */
.resa{{background:var(--nuit);color:var(--ivoire);position:relative;overflow:hidden}}
.resa::after{{content:"";position:absolute;right:-180px;top:-180px;width:520px;height:520px;border-radius:50%;border:1px solid rgba(198,161,91,.16);box-shadow:0 0 0 40px rgba(198,161,91,.03),0 0 0 80px rgba(198,161,91,.025)}}
.resa .wrap{{display:grid;grid-template-columns:.85fr 1.15fr;gap:80px;position:relative;z-index:1}}
.resa .txt p{{color:rgba(246,242,234,.72);margin-top:22px;max-width:420px}}
.etapes{{list-style:none;margin-top:40px;display:grid;gap:18px;counter-reset:e}}
.etapes li{{counter-increment:e;display:flex;gap:18px;align-items:baseline;color:rgba(246,242,234,.82);font-size:15px}}
.etapes li::before{{content:counter(e,decimal-leading-zero);font:italic 500 18px var(--serif);color:var(--or);min-width:26px}}
form.f{{display:grid;grid-template-columns:1fr 1fr;gap:26px 28px;background:rgba(255,255,255,.035);border:1px solid rgba(198,161,91,.25);padding:44px}}
.f label{{display:flex;flex-direction:column;gap:10px;font:500 10.5px/1 var(--sans);letter-spacing:.22em;text-transform:uppercase;color:var(--or2)}}
.f .large{{grid-column:1/-1}}
.f input,.f select,.f textarea{{font:300 16px/1.4 var(--sans);color:var(--ivoire);background:transparent;border:0;border-bottom:1px solid rgba(246,242,234,.28);padding:10px 0;border-radius:0;outline:none;transition:border-color .3s;-webkit-appearance:none;appearance:none}}
.f select{{background-image:linear-gradient(45deg,transparent 50%,var(--or) 50%),linear-gradient(135deg,var(--or) 50%,transparent 50%);background-position:calc(100% - 10px) 55%,calc(100% - 5px) 55%;background-size:5px 5px;background-repeat:no-repeat;padding-right:24px}}
.f select option{{color:#111}}
.f input:focus,.f select:focus,.f textarea:focus{{border-color:var(--or)}}
.f input::placeholder,.f textarea::placeholder{{color:rgba(246,242,234,.35)}}
.f .mention{{grid-column:1/-1;font-size:12.5px;color:rgba(246,242,234,.5)}}
.f .btn{{justify-self:start}}
.merci{{border:1px solid var(--or);padding:44px;align-self:start}}
.merci h3{{font-size:38px;color:var(--or2)}}
.merci p{{margin-top:14px;color:rgba(246,242,234,.78)}}

/* Horaires & accès */
.acces .wrap{{display:grid;grid-template-columns:1fr 1fr;gap:80px}}
table.h{{width:100%;border-collapse:collapse;margin-top:40px}}
table.h th,table.h td{{padding:17px 0;border-bottom:1px solid var(--trait);font-weight:300;text-align:left}}
table.h td{{text-align:right;font-variant-numeric:tabular-nums}}
table.h tr.auj th,table.h tr.auj td{{color:var(--encre);font-weight:500}}
table.h tr.auj th::after{{content:"";display:inline-block;width:6px;height:6px;border-radius:50%;background:var(--or);margin-left:12px;vertical-align:middle}}
.carte{{background:var(--nuit);color:var(--ivoire);padding:54px;position:relative;overflow:hidden}}
.carte h3{{font-size:40px}}
.carte address{{font-style:normal;margin-top:22px;font-size:17px;color:rgba(246,242,234,.82)}}
.carte ul{{list-style:none;margin-top:30px;display:grid;gap:14px}}
.carte li a{{border-bottom:1px solid rgba(198,161,91,.5);padding-bottom:2px}}
.carte .actions{{display:flex;flex-wrap:wrap;gap:12px;margin-top:40px}}
.carte svg.port{{position:absolute;right:-30px;bottom:-30px;width:260px;opacity:.12}}
.annonce{{background:var(--or);color:var(--nuit);text-align:center;padding:11px 20px;font-size:14px;font-weight:500}}
.annonce.ferme{{background:#8E2B2B;color:#fff}}

footer{{background:#07131F;color:rgba(246,242,234,.6);padding:70px 0 110px;font-size:13px}}
footer .wrap{{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:30px}}
footer .marque b{{color:var(--ivoire)}}
footer .bas{{display:flex;gap:28px;flex-wrap:wrap}}
footer a:hover{{color:var(--ivoire)}}
.appel{{display:none}}

/* Apparitions au défilement */
.js [data-rv]{{opacity:0;transform:translateY(28px);transition:opacity 1.1s var(--ease),transform 1.1s var(--ease);transition-delay:var(--d,0s)}}
.js [data-rv].in{{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){{.js [data-rv]{{opacity:1;transform:none;transition:none}}.guil path{{animation:none;stroke-dashoffset:0}}}}

@media (max-width:980px){{
 nav.liens{{display:none}}
 .heros .wrap,.maison .wrap,.resa .wrap,.acces .wrap{{grid-template-columns:1fr;gap:50px}}
 .medaillon{{max-width:340px;margin:0 auto;order:-1}}
 .heros .wrap{{min-height:0;padding-top:40px;padding-bottom:60px}}
}}
@media (max-width:700px){{
 body{{font-size:16px}}
 .wrap{{padding:0 22px}}
 .bandeau .adr{{display:none}}
 header.nav .wrap{{height:66px}}
 .marque b{{font-size:14px;letter-spacing:.16em;white-space:nowrap}}
 .marque small{{display:none}}
 .medaillon{{max-width:230px}}
 .langues button{{width:34px;height:30px;font-size:10.5px}}
 section.bloc{{padding:90px 0}}
 .reseaux .wrap{{grid-template-columns:1fr}}
 .reseaux div+div{{border-left:0;border-top:1px solid rgba(198,161,91,.22)}}
 .reseaux div{{padding:18px 22px}}
 .grille{{grid-template-columns:1fr}}
 .serv,.serv:nth-child(2n){{padding:36px 0;border-left:0}}
 form.f{{grid-template-columns:1fr;padding:30px 24px}}
 .carte{{padding:40px 28px}}
 .heros .actions .btn{{flex:1 1 100%}}
 .appel{{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:50;background:var(--nuit);border-top:1px solid rgba(198,161,91,.3);padding:10px 12px calc(10px + env(safe-area-inset-bottom));gap:10px}}
 .appel .btn{{flex:1;height:48px;padding:0 10px}}
}}
</style>
</head>
<body>
<div class="bandeau"><div class="wrap">
 <span class="statut" id="statut"><i></i><span id="statut-t">&nbsp;</span></span>
 <span class="adr">10, rue de la République · Gustavia · <a href="tel:{tel}">05 90 27 57 57</a></span>
</div></div>
<header class="nav"><div class="wrap">
 <a class="marque" href="#top"><b>Change Caraïbes</b><small>Gustavia · Saint-Barthélemy</small></a>
 <nav class="liens">
  <a href="#services">{t("Services", "Services", "Servicios", "Serviços")}</a>
  <a href="#reserver">{t("Réserver", "Reserve", "Reservar", "Reservar")}</a>
  <a href="#acces">{t("Horaires & accès", "Hours & directions", "Horario y acceso", "Horário e acesso")}</a>
 </nav>
 <div class="langues" id="langues" role="group" aria-label="Langue / Language">{lang_btns}</div>
</div></header>

<main id="top">
<section class="heros">
 <div class="wrap">
  <div>
   <p class="eyebrow" data-rv>{t("Bureau de change · Gustavia", "Currency exchange · Gustavia", "Casa de cambio · Gustavia", "Casa de câmbio · Gustavia")}</p>
   <h1 data-rv style="--d:.1s">{t("Devises, transferts <em>&amp; or.</em>", "Currency, transfers <em>&amp; gold.</em>", "Divisas, envíos <em>y oro.</em>", "Moedas, transferências <em>e ouro.</em>")}</h1>
   <p class="intro" data-rv style="--d:.2s">{t(
       "Au cœur de Gustavia, une agence indépendante pour changer vos devises, envoyer ou recevoir de l'argent, acheter ou vendre de l'or.",
       "In the heart of Gustavia, an independent office to exchange currency, send or receive money, and buy or sell gold.",
       "En el corazón de Gustavia, una agencia independiente para cambiar divisas, enviar o recibir dinero y comprar o vender oro.",
       "No coração de Gustavia, uma agência independente para trocar moeda, enviar ou receber dinheiro e comprar ou vender ouro.")}</p>
   <div class="actions" data-rv style="--d:.3s">
    <a class="btn plein" href="#reserver">{t("Réserver mes devises", "Reserve my currency", "Reservar mis divisas", "Reservar as minhas moedas")}</a>
    <a class="btn ligne" href="tel:{tel}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>05 90 27 57 57</a>
   </div>
  </div>
  {medaillon}
 </div>
 <div class="reseaux"><div class="wrap">
  <div><b>Western Union</b>{t("Envoi & réception", "Send & receive", "Envío y recepción", "Envio e receção")}</div>
  <div><b>MoneyGram</b>{t("Envoi & réception", "Send & receive", "Envío y recepción", "Envio e receção")}</div>
  <div><b>Global Transfert</b>{t("Envoi & réception", "Send & receive", "Envío y recepción", "Envio e receção")}</div>
 </div></div>
</section>

<section class="bloc maison"><div class="wrap">
 <div data-rv>
  <p class="eyebrow">{t("La maison", "The house", "La casa", "A casa")}</p>
  <div class="rule"></div>
  <h2>{t("Une agence <em>locale</em> et indépendante", "A <em>local</em>, independent office", "Una agencia <em>local</em> e independiente", "Uma agência <em>local</em> e independente")}</h2>
 </div>
 <div class="txt" data-rv style="--d:.12s">
  <p class="lead">{t(
      "Résidents comme visiteurs trouvent ici, au même guichet, le change, les transferts d'argent et l'or.",
      "Residents and visitors alike find currency exchange, money transfers and gold here, all at the same counter.",
      "Residentes y visitantes encuentran aquí, en la misma ventanilla, el cambio de divisas, los envíos de dinero y el oro.",
      "Residentes e visitantes encontram aqui, no mesmo balcão, o câmbio, as transferências de dinheiro e o ouro.")}</p>
  <p>{t(
      "Change Caraïbes est une agence autonome installée au 10, rue de la République, à Gustavia. Un seul interlocuteur, sur place, pour toutes vos opérations.",
      "Change Caraïbes is an independent office at 10 rue de la République in Gustavia. One point of contact, on site, for all your transactions.",
      "Change Caraïbes es una agencia independiente situada en el 10 de la rue de la République, en Gustavia. Un único interlocutor, en persona, para todas sus operaciones.",
      "A Change Caraïbes é uma agência independente situada no n.º 10 da rue de la République, em Gustavia. Um único interlocutor, no local, para todas as suas operações.")}</p>
 </div>
</div></section>

<section class="bloc services" id="services"><div class="wrap">
 <div data-rv>
  <p class="eyebrow">{t("Nos services", "Our services", "Nuestros servicios", "Os nossos serviços")}</p>
  <div class="rule"></div>
  <h2>{t("Tout au <em>même guichet</em>", "All at <em>one counter</em>", "Todo en la <em>misma ventanilla</em>", "Tudo no <em>mesmo balcão</em>")}</h2>
 </div>
 <div class="grille">{serv_html}</div>
</div></section>

<section class="bloc resa" id="reserver"><div class="wrap">
 <div class="txt" data-rv>
  <p class="eyebrow">{t("Réservation de devises", "Currency reservation", "Reserva de divisas", "Reserva de moedas")}</p>
  <div class="rule"></div>
  <h2>{t("Vos devises, <em>prêtes</em> à votre arrivée", "Your currency, <em>ready</em> when you arrive", "Sus divisas, <em>listas</em> a su llegada", "As suas moedas, <em>prontas</em> à sua chegada")}</h2>
  <p>{t("Indiquez la devise et le montant : nous préparons votre commande et vous la remettons au guichet.",
        "Tell us the currency and amount: we prepare your order and hand it over at the counter.",
        "Indíquenos la divisa y el importe: preparamos su pedido y se lo entregamos en ventanilla.",
        "Indique a moeda e o valor: preparamos o seu pedido e entregamo-lo no balcão.")}</p>
  <ol class="etapes">
   <li>{t("Vous envoyez votre demande", "You send your request", "Envía su solicitud", "Envia o seu pedido")}</li>
   <li>{t("Nous vous confirmons le taux et l'heure", "We confirm the rate and time", "Le confirmamos el tipo de cambio y la hora", "Confirmamos a taxa e a hora")}</li>
   <li>{t("Vous retirez et réglez au guichet", "You collect and pay at the counter", "Retira y paga en ventanilla", "Levanta e paga no balcão")}</li>
  </ol>
 </div>
 <form class="f" id="resa" data-rv style="--d:.12s">
  <label>{t("Devise", "Currency", "Divisa", "Moeda")}<select name="devise" required></select></label>
  <label>{t("Montant souhaité", "Amount wanted", "Importe deseado", "Valor pretendido")}<input name="montant" inputmode="decimal" placeholder="500" required></label>
  <label>{t("Jour de retrait", "Collection day", "Día de retiro", "Dia de levantamento")}<select name="jour"></select></label>
  <label>{t("Heure", "Time", "Hora", "Hora")}<select name="heure"></select></label>
  <label>{t("Nom", "Name", "Nombre", "Nome")}<input name="nom" autocomplete="name" required></label>
  <label>{t("Téléphone", "Phone", "Teléfono", "Telefone")}<input name="tel" type="tel" autocomplete="tel" required></label>
  <label class="large">{t("Précisions (facultatif)", "Notes (optional)", "Observaciones (opcional)", "Observações (opcional)")}<textarea name="note" rows="2"></textarea></label>
  <p class="mention">{t("Aucun paiement en ligne. Vos coordonnées servent uniquement à préparer votre commande.",
      "No online payment. Your details are only used to prepare your order.",
      "Sin pago en línea. Sus datos solo se usan para preparar su pedido.",
      "Sem pagamento online. Os seus dados servem apenas para preparar o seu pedido.")}</p>
  <button class="btn plein">{t("Envoyer ma demande", "Send my request", "Enviar mi solicitud", "Enviar o meu pedido")}</button>
 </form>
</div></section>

<section class="bloc acces" id="acces"><div class="wrap">
 <div data-rv>
  <p class="eyebrow">{t("Horaires", "Opening hours", "Horario", "Horário")}</p>
  <div class="rule"></div>
  <h2>{t("Nous <em>rendre visite</em>", "Visit <em>us</em>", "<em>Visítenos</em>", "<em>Visite-nos</em>")}</h2>
  <table class="h"><tbody>{heures}</tbody></table>
 </div>
 <div class="carte" data-rv style="--d:.12s">
  <p class="eyebrow">{t("Nous trouver", "Find us", "Dónde estamos", "Onde estamos")}</p>
  <h3 style="margin-top:18px">Change Caraïbes</h3>
  <address>10, rue de la République<br>97133 Gustavia, Saint-Barthélemy</address>
  <ul>
   <li><a href="tel:{tel}">05 90 27 57 57</a></li>
   <li><a href="mailto:{s['email']}">{s['email']}</a></li>
  </ul>
  <div class="actions">
   <a class="btn plein" href="tel:{tel}">{t("Appeler", "Call", "Llamar", "Ligar")}</a>
   <a class="btn ligne" href="{maps}" target="_blank" rel="noopener">{t("Itinéraire", "Directions", "Cómo llegar", "Direções")}</a>
  </div>
  <svg class="port" viewBox="0 0 200 200" aria-hidden="true"><g fill="none" stroke="#C6A15B" stroke-width="1.2"><path d="M100 20v120M60 60h80M100 140c-30 0-52-18-60-40l14 6M100 140c30 0 52-18 60-40l-14 6"/><circle cx="100" cy="16" r="8"/></g></svg>
 </div>
</div></section>
</main>

<footer><div class="wrap">
 <div><a class="marque" href="#top"><b>Change Caraïbes</b><small>Gustavia · Saint-Barthélemy</small></a>
  <p style="margin-top:22px">© 2026 Change Caraïbes · 10, rue de la République, Gustavia</p></div>
 <div class="bas">
  <span>{t("Site pilote réalisé par Kapicua", "Pilot website by Kapicua", "Sitio piloto realizado por Kapicua", "Site piloto criado pela Kapicua")}</span>
  <a href="gestion/">{t("Espace gestion", "Staff area", "Área de gestión", "Área de gestão")}</a>
 </div>
</div></footer>
<div class="appel">
 <a class="btn plein" href="tel:{tel}">{t("Appeler", "Call", "Llamar", "Ligar")}</a>
 <a class="btn ligne" href="#reserver">{t("Réserver", "Reserve", "Reservar", "Reservar")}</a>
</div>

<script>document.documentElement.classList.add("js");</script>
<script src="config.js"></script>
<script src="../kp-app/store.js"></script>
<script>
(function () {{
 var H = document.documentElement, LG = ["fr", "en", "es", "pt"], TX = {json.dumps(TX, ensure_ascii=False)}, DEV = {json.dumps(DEV, ensure_ascii=False)};
 var PLAN = {json.dumps(planning)};
 function $(s, r) {{ return (r || document).querySelector(s); }}
 function esc(s) {{ return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {{ return {{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}}[c]; }}); }}
 function li() {{ return LG.indexOf(H.getAttribute("data-lang")); }}
 function tx(k) {{ return TX[k][li()]; }}
 function quatre(a) {{ return LG.map(function (l, i) {{ return '<span lang="' + l + '">' + esc(a[i]) + "</span>"; }}).join(""); }}

 /* Langue : FR / EN / ES / PT, mémorisée sur l'appareil */
 var cle = "kp-lang4";
 function choisir(l) {{
  H.setAttribute("data-lang", l); H.lang = l;
  document.querySelectorAll("#langues button").forEach(function (b) {{ var on = b.dataset.l === l; b.classList.toggle("on", on); b.setAttribute("aria-pressed", on); }});
  try {{ localStorage.setItem(cle, l); }} catch (e) {{}}
  statut(); remplirJours(); remplirDevises();
 }}
 document.querySelectorAll("#langues button").forEach(function (b) {{ b.onclick = function () {{ choisir(b.dataset.l); }}; }});

 /* Heure de Saint-Barthélemy (UTC-4, sans heure d'été) */
 function sbh() {{ var d = new Date(); return new Date(d.getTime() + d.getTimezoneOffset() * 6e4 - 4 * 36e5); }}
 function hm(m) {{ var h = Math.floor(m / 60), mm = m % 60; return li() === 1 ? (h % 12 || 12) + (mm ? ":" + String(mm).padStart(2, "0") : "") + (h < 12 ? " am" : " pm") : h + "h" + (mm ? String(mm).padStart(2, "0") : ""); }}
 function iso(d) {{ return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); }}

 /* Statut « ouvert / fermé » en direct + jour du jour dans les horaires */
 function statut() {{
  var n = sbh(), j = n.getDay(), m = n.getHours() * 60 + n.getMinutes(), p = PLAN[j] || [], el = $("#statut"), txt = $("#statut-t");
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

 /* Formulaire de réservation */
 var f = $("#resa"), produits = [];
 function creneaux(dateIso) {{
  var d = new Date(dateIso + "T12:00"), p = PLAN[d.getDay()] || [], out = [], n = sbh(), auj = iso(n) === dateIso, min = n.getHours() * 60 + n.getMinutes() + 30;
  p.forEach(function (pl) {{ for (var m = pl[0]; m <= pl[1] - 30; m += 30) if (!auj || m >= min) out.push(m); }});
  return out;
 }}
 function remplirJours() {{
  var n = sbh(), sel = f.jour, garde = sel.value, html = "";
  for (var k = 0, c = 0; k < 10 && c < 6; k++) {{
   var d = new Date(n); d.setDate(n.getDate() + k);
   if (!creneaux(iso(d)).length) continue;
   var nom = k === 0 ? tx("auj") : k === 1 ? tx("dem") : TX.jours[li()][d.getDay()] + " " + d.getDate();
   html += '<option value="' + iso(d) + '">' + esc(nom.charAt(0).toUpperCase() + nom.slice(1)) + "</option>"; c++;
  }}
  sel.innerHTML = html; if (garde && sel.querySelector('option[value="' + garde + '"]')) sel.value = garde;
  remplirHeures();
 }}
 function remplirHeures() {{
  var sel = f.heure, garde = sel.value, c = f.jour.value ? creneaux(f.jour.value) : [];
  sel.innerHTML = c.length ? c.map(function (m) {{ var v = String(Math.floor(m / 60)).padStart(2, "0") + ":" + String(m % 60).padStart(2, "0"); return '<option value="' + v + '">' + hm(m) + "</option>"; }}).join("") : '<option value="">' + esc(tx("aucun")) + "</option>";
  if (garde && sel.querySelector('option[value="' + garde + '"]')) sel.value = garde;
 }}
 function remplirDevises() {{
  var sel = f.devise, garde = sel.value;
  sel.innerHTML = produits.map(function (p) {{ var n = DEV[p.nom] ? DEV[p.nom][li()] : p.nom; return '<option value="' + esc(p.id) + '">' + esc(n) + "</option>"; }}).join("");
  if (garde) sel.value = garde;
 }}
 f.jour.onchange = remplirHeures;
 f.onsubmit = async function (ev) {{
  ev.preventDefault();
  if (!f.heure.value) return;
  var p = produits.filter(function (x) {{ return x.id === f.devise.value; }})[0];
  var d = {{ genre: "commande", retrait: f.jour.value + " " + f.heure.value, nom: f.nom.value.trim(), tel: f.tel.value.trim(),
   note: "Montant souhaité : " + f.montant.value.trim() + (f.note.value.trim() ? " — " + f.note.value.trim() : "") + " · langue du client : " + H.getAttribute("data-lang").toUpperCase(),
   lignes: [{{ pid: p ? p.id : "", nom: p ? p.nom : "Devises", qte: 1, prix: null }}] }};
  try {{
   await KPStore.demande(d);
   var box = document.createElement("div"); box.className = "merci";
   box.innerHTML = "<h3>" + quatre(TX.ok_t) + "</h3><p>" + quatre(TX.ok_p) + "</p>";
   f.replaceWith(box);
  }} catch (e) {{ alert(tx("err")); }}
 }};

 /* Annonce / fermeture exceptionnelle, devises proposées : réglées depuis l'espace de gestion */
 KPStore.publique().then(function (p) {{
  var s = p.site || {{}}, hd = $(".bandeau");
  if (s.ferme) hd.insertAdjacentHTML("beforebegin", '<div class="annonce ferme">' + esc(s.ferme_msg || "Fermé exceptionnellement · Exceptionally closed") + "</div>");
  else if (s.annonce) hd.insertAdjacentHTML("beforebegin", '<div class="annonce"><span lang="fr">' + esc(s.annonce) + '</span><span lang="en">' + esc(s.annonce_en || s.annonce) + '</span><span lang="es">' + esc(s.annonce_en || s.annonce) + '</span><span lang="pt">' + esc(s.annonce_en || s.annonce) + "</span></div>");
  produits = (p.produits || []).filter(function (x) {{ return x.dispo; }});
  if (!produits.length) produits = [{{ id: "", nom: "Autres devises" }}];
  remplirDevises();
 }}).catch(function () {{ produits = [{{ id: "", nom: "Autres devises" }}]; remplirDevises(); }});

 /* Apparitions au défilement */
 var cibles = document.querySelectorAll("[data-rv]");
 if ("IntersectionObserver" in window) {{
  var io = new IntersectionObserver(function (es) {{ es.forEach(function (e) {{ if (e.isIntersecting) {{ e.target.classList.add("in"); io.unobserve(e.target); }} }}); }}, {{ rootMargin: "0px 0px -8% 0px" }});
  cibles.forEach(function (c) {{ io.observe(c); }});
 }} else cibles.forEach(function (c) {{ c.classList.add("in"); }});

 var l; try {{ l = localStorage.getItem(cle); }} catch (e) {{}}
 if (LG.indexOf(l) < 0) {{ var nav = (navigator.language || "fr").slice(0, 2); l = LG.indexOf(nav) >= 0 ? nav : "en"; }}
 choisir(l);
 setInterval(statut, 60000);
}})();
</script>
</body>
</html>
"""
