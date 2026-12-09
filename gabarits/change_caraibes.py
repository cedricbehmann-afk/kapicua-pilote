# Page sur mesure, haut de gamme, en 4 langues (FR / EN / ES / PT) — Change Caraïbes.
# Informations confirmées par le commerce (e-mail du 08/12/2026). Rien d'inventé : pas de taux, pas de prix.
# Pas de réservation de devises (demande du commerce, 08/12/2026) : les clients appellent.
# Version allégée (09/12/2026, offre Instagram + site une page) : une seule page, sans espace de gestion ni option.
# Photos prises sur place le 09/12/2026 (photos/change-caraibes/, plaques et passants floutés).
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
        ("02", t("Montants importants", "Large amounts", "Importes elevados", "Montantes elevados"),
         t("Pour les montants importants, un meilleur cours. Appelez-nous et expliquez-nous votre opération.",
           "Get more money for large amounts. Call us and tell us what you need.",
           "Para importes elevados, un mejor tipo de cambio. Llámenos y explíquenos su operación.",
           "Para montantes elevados, uma taxa melhor. Ligue-nos e explique-nos a sua operação.")),
        ("03", t("Transferts d'argent", "Money transfers", "Envíos de dinero", "Transferências de dinheiro"),
         t("Transfert d'argent immédiat dans le monde, vers des personnes physiques et des comptes bancaires, avec Western Union, MoneyGram et Global Transfert.",
           "Instant money transfers worldwide, to individuals and to bank accounts, with Western Union, MoneyGram and Global Transfert.",
           "Envíos de dinero inmediatos a todo el mundo, a personas físicas y a cuentas bancarias, con Western Union, MoneyGram y Global Transfert.",
           "Transferências de dinheiro imediatas para todo o mundo, para pessoas singulares e contas bancárias, com Western Union, MoneyGram e Global Transfert.")),
        ("04", t("Or & métaux précieux", "Gold & precious metals", "Oro y metales preciosos", "Ouro e metais preciosos"),
         t("Achat et vente d'or et de métaux précieux : lingots et pièces d'investissement.",
           "Buying and selling gold and precious metals: investment bars and coins.",
           "Compra y venta de oro y metales preciosos: lingotes y monedas de inversión.",
           "Compra e venda de ouro e metais preciosos: lingotes e moedas de investimento.")),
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
.devise{{font:italic 500 clamp(22px,2.3vw,28px)/1.3 var(--serif);color:var(--or2);margin-top:30px;padding-left:18px;border-left:1px solid var(--or)}}
.devise small{{display:block;font:300 13px/1.5 var(--sans);font-style:normal;letter-spacing:.04em;color:rgba(246,242,234,.6);margin-top:6px}}
html[data-lang=en] .devise small{{display:none}}
.medaillon{{width:100%;max-width:520px;margin-left:auto}}
.photo-heros{{width:100%;max-width:460px;margin-left:auto;border:1px solid rgba(198,161,91,.5);padding:10px;background:rgba(255,255,255,.03)}}
.photo-heros img{{width:100%;height:auto;aspect-ratio:4/5;object-fit:cover}}
.photo-heros figcaption{{font-size:12.5px;letter-spacing:.04em;color:rgba(246,242,234,.65);padding:10px 4px 2px}}
.galerie{{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:60px}}
.galerie figure:first-child{{grid-column:1/-1}}
.galerie figure:first-child img{{height:440px}}
.galerie figure{{margin:0}}
.galerie img{{width:100%;height:340px;object-fit:cover}}
.galerie figcaption{{font-size:13px;color:var(--gris);padding-top:10px}}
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

/* Gros montants */
.resa{{background:var(--nuit);color:var(--ivoire);position:relative;overflow:hidden}}
.resa::after{{content:"";position:absolute;right:-180px;top:-180px;width:520px;height:520px;border-radius:50%;border:1px solid rgba(198,161,91,.16);box-shadow:0 0 0 40px rgba(198,161,91,.03),0 0 0 80px rgba(198,161,91,.025)}}
.resa .wrap{{display:grid;grid-template-columns:.85fr 1.15fr;gap:80px;position:relative;z-index:1}}
.resa .txt p{{color:rgba(246,242,234,.72);margin-top:22px;max-width:420px}}
.appeler{{border:1px solid rgba(198,161,91,.35);background:rgba(255,255,255,.035);padding:54px;align-self:center}}
.appeler h3{{font-size:clamp(32px,3.4vw,44px);color:var(--or2)}}
.appeler p{{margin-top:18px;color:rgba(246,242,234,.78);max-width:520px}}
.appeler .actions{{display:flex;flex-wrap:wrap;gap:12px;margin-top:34px}}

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
 .photo-heros{{max-width:420px;margin:0 auto}}
 .galerie{{grid-template-columns:1fr}}
 .galerie img,.galerie figure:first-child img{{height:auto;aspect-ratio:16/10}}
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
 .appeler{{padding:36px 26px}}
 .appeler .btn{{flex:1 1 100%}}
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
  <a href="#montants">{t("Gros montants", "Large amounts", "Grandes importes", "Grandes montantes")}</a>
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
   <p class="devise" data-rv style="--d:.25s">« Get more money for large amounts »<small>{t("Un meilleur cours pour les montants importants", "", "Un mejor tipo de cambio para importes elevados", "Uma taxa melhor para montantes elevados")}</small></p>
   <div class="actions" data-rv style="--d:.3s">
    <a class="btn plein" href="#acces">{t("Horaires & accès", "Hours & directions", "Horario y acceso", "Horário e acesso")}</a>
    <a class="btn ligne" href="tel:{tel}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>05 90 27 57 57</a>
   </div>
  </div>
  <figure class="photo-heros" data-rv style="--d:.2s"><img src="photos/porte.jpg" width="1080" height="1350" alt="{html.escape("L'entrée de Change Caraïbes, au 10 rue de la République à Gustavia")}"><figcaption>{t("10, rue de la République · Gustavia", "10 rue de la République · Gustavia", "10, rue de la République · Gustavia", "10, rue de la République · Gustavia")}</figcaption></figure>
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
 <div class="galerie">
  <figure data-rv><img src="photos/rue.jpg" width="1800" height="720" loading="lazy" alt="{html.escape("La façade de Change Caraïbes, rue de la République")}"><figcaption>{t("Rue de la République, au cœur de Gustavia", "Rue de la République, in the heart of Gustavia", "Rue de la République, en el corazón de Gustavia", "Rue de la République, no coração de Gustavia")}</figcaption></figure>
  <figure data-rv style="--d:.08s"><img src="photos/or.jpg" width="1309" height="850" loading="lazy" alt="{html.escape("Panneau : or, lingots et pièces d'investissement, achat et vente")}"><figcaption>{t("Lingots & pièces", "Bars & coins", "Lingotes y monedas", "Lingotes e moedas")}</figcaption></figure>
  <figure data-rv style="--d:.16s"><img src="photos/panneau.jpg" width="1400" height="803" loading="lazy" alt="{html.escape("Panneau Change Caraïbes et Western Union")}"><figcaption>Western Union</figcaption></figure>
 </div>
</div></section>

<section class="bloc resa" id="montants"><div class="wrap">
 <div class="txt" data-rv>
  <p class="eyebrow">{t("Montants importants", "Large amounts", "Importes elevados", "Montantes elevados")}</p>
  <div class="rule"></div>
  <h2><em>Get more money</em> for large amounts</h2>
  <p>{t("Plus le montant est important, meilleur est le cours.",
        "The larger the amount, the better the rate.",
        "Cuanto mayor es el importe, mejor es el tipo de cambio.",
        "Quanto maior o montante, melhor a taxa.")}</p>
 </div>
 <div class="appeler" data-rv style="--d:.12s">
  <h3>{t("Une opération à préparer ?", "Planning a transaction?", "¿Una operación que preparar?", "Uma operação a preparar?")}</h3>
  <p>{t("Le cours varie en permanence : appelez-nous et expliquez-nous exactement ce que vous voulez faire. Nous vous répondons de vive voix.",
        "Exchange rates change all the time: call us and tell us exactly what you want to do. We'll answer you in person.",
        "El tipo de cambio varía constantemente: llámenos y explíquenos exactamente lo que desea hacer. Le respondemos de viva voz.",
        "A taxa de câmbio varia constantemente: ligue-nos e explique-nos exatamente o que pretende fazer. Respondemos-lhe de viva voz.")}</p>
  <div class="actions">
   <a class="btn plein" href="tel:{tel}">05 90 27 57 57</a>
   <a class="btn ligne" href="mailto:{s['email']}">{t("Écrire", "Email us", "Escribir", "Escrever")}</a>
  </div>
 </div>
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
  <p style="margin-top:14px;color:rgba(246,242,234,.82)">{t("La porte bleue « Change Caraïbes », à côté de Creed.", "The blue “Change Caraïbes” door, next to Creed.", "La puerta azul «Change Caraïbes», al lado de Creed.", "A porta azul «Change Caraïbes», ao lado da Creed.")}</p>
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
  <span>{t("Site réalisé par Kapicua", "Website by Kapicua", "Sitio realizado por Kapicua", "Site criado pela Kapicua")}</span>
 </div>
</div></footer>
<div class="appel">
 <a class="btn plein" href="tel:{tel}">{t("Appeler", "Call", "Llamar", "Ligar")}</a>
 <a class="btn ligne" href="{maps}" target="_blank" rel="noopener">{t("Itinéraire", "Directions", "Cómo llegar", "Direções")}</a>
</div>

<script>document.documentElement.classList.add("js");</script>
<script>
(function () {{
 var H = document.documentElement, LG = ["fr", "en", "es", "pt"], TX = {json.dumps(TX, ensure_ascii=False)};
 var PLAN = {json.dumps(planning)};
 function $(s, r) {{ return (r || document).querySelector(s); }}
 function esc(s) {{ return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {{ return {{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}}[c]; }}); }}
 function li() {{ return LG.indexOf(H.getAttribute("data-lang")); }}
 function tx(k) {{ return TX[k][li()]; }}

 /* Langue : FR / EN / ES / PT, mémorisée sur l'appareil */
 var cle = "kp-lang4";
 function choisir(l) {{
  H.setAttribute("data-lang", l); H.lang = l;
  document.querySelectorAll("#langues button").forEach(function (b) {{ var on = b.dataset.l === l; b.classList.toggle("on", on); b.setAttribute("aria-pressed", on); }});
  try {{ localStorage.setItem(cle, l); }} catch (e) {{}}
  statut();
 }}
 document.querySelectorAll("#langues button").forEach(function (b) {{ b.onclick = function () {{ choisir(b.dataset.l); }}; }});

 /* Heure de Saint-Barthélemy (UTC-4, sans heure d'été) */
 function sbh() {{ var d = new Date(); return new Date(d.getTime() + d.getTimezoneOffset() * 6e4 - 4 * 36e5); }}
 function hm(m) {{ var h = Math.floor(m / 60), mm = m % 60; return li() === 1 ? (h % 12 || 12) + (mm ? ":" + String(mm).padStart(2, "0") : "") + (h < 12 ? " am" : " pm") : h + "h" + (mm ? String(mm).padStart(2, "0") : ""); }}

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
