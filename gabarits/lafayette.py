# La Fayette Wine Shop (Gustavia) — caviste : catalogue, panier, click & collect, livraison sur l'île,
# paiement sur place ou PayPal (lien envoyé après confirmation de la cave). Demande de Cédric du 10/12/2026.
# Direction artistique Kapicua / Encárgalo (Cormorant + Inter, filets fins, capitales espacées) aux couleurs
# de la carte de visite : rose poudré, bordeaux, pêche, bleu pâle ; mot-marque en Jost comme sur la carte.
# Rien d'inventé : prix repris des étiquettes visibles sur les photos (les autres « sur demande »),
# pas d'horaires (non communiqués), frais de livraison confirmés par la cave.
# Le catalogue vient du stockage commun (kp-app/store.js) : Franck le modifie dans /gestion/.
import html
import json
import re


def apos(x):
    return re.sub(r"'(?![^<]*>)", "’", x)


def fr_typo(x):
    return re.sub(r" ([:;?!»])", " \\1", x).replace("« ", "« ")


def t(fr, en):
    return f'<span lang="fr">{fr_typo(apos(fr))}</span><span lang="en">{apos(en)}</span>'


FLECHE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15M14 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.4"/></svg>'
SAC = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 8h14l-1 13H6z" fill="none" stroke="currentColor" stroke-width="1.4"/><path d="M9 8a3 3 0 0 1 6 0" fill="none" stroke="currentColor" stroke-width="1.4"/></svg>'

# Dessin au trait dans l'esprit de la carte de visite (bouteille, verre, carafe, taches pêche).
DESSIN = """<svg class="dessin" viewBox="0 0 220 300" aria-hidden="true">
 <ellipse cx="70" cy="272" rx="58" ry="12" fill="#F3B596" opacity=".7"/>
 <ellipse cx="170" cy="160" rx="38" ry="9" fill="#F3B596" opacity=".6"/>
 <path d="M58 40h22v46c0 12 18 22 18 48v124c0 8-5 12-12 12H52c-7 0-12-4-12-12V134c0-26 18-36 18-48z" fill="none" stroke="#fff" stroke-width="2.2" stroke-linejoin="round"/>
 <path d="M44 214c14-12 30-22 50-20v58c0 6-4 9-9 9H53c-6 0-9-3-9-9z" fill="#8E1C2C"/>
 <path d="M150 70h40c0 30-4 46-20 50-16-4-20-20-20-50z" fill="none" stroke="#fff" stroke-width="2.2" stroke-linejoin="round"/>
 <path d="M153 92c6 4 26 4 34 0-2 14-6 22-17 25-11-3-15-11-17-25z" fill="#8E1C2C"/>
 <path d="M170 120v38M156 160h28" stroke="#fff" stroke-width="2.2" stroke-linecap="round"/>
</svg>"""


def page(s):
    a = lambda x: html.escape(x, quote=True)
    tel, tel_aff, tel_int, mail, maps = s["tel_e164"], s["tel_display"], s["tel_int"], s["email"], s["maps"]
    marque = '<span class="mm"><b>La Fayette</b><i>Wine Shop</i></span>'

    etapes = [
        (t("Choisissez", "Choose"), t("Parcourez la cave et ajoutez vos bouteilles au panier.", "Browse the cellar and add your bottles to the basket.")),
        (t("Retrait ou livraison", "Pick-up or delivery"), t("En boutique, ou livrées à votre villa, votre bateau, votre bureau.", "In store, or delivered to your villa, your boat, your office.")),
        (t("Franck confirme", "Franck confirms"), t("Disponibilité, créneau et total : la cave vous répond par téléphone ou WhatsApp.", "Availability, time slot and total: the shop gets back to you by phone or WhatsApp.")),
    ]
    etapes_html = "".join(f'<li data-rv style="--d:{i*.08:.2f}s"><span class="num">0{i+1}</span><h3>{h}</h3><p>{p}</p></li>' for i, (h, p) in enumerate(etapes))

    pros = [
        t("Restaurants &amp; bars", "Restaurants &amp; bars"),
        t("Villas &amp; conciergeries", "Villas &amp; concierge services"),
        t("Yachts &amp; charters", "Yachts &amp; charters"),
        t("Événements &amp; réceptions", "Events &amp; receptions"),
    ]
    pros_html = "".join(f"<li>{x}</li>" for x in pros)

    return f"""<!DOCTYPE html>
<html lang="fr" data-lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{a(s['title'])}</title>
<meta name="description" content="{a(s['meta_desc'])}">
<meta name="robots" content="noindex,nofollow">
<meta name="theme-color" content="#5E1521">
<link rel="icon" href="data:image/svg+xml,{s['favicon']}">
<link rel="preload" href="/fonts-lux/cormorant-garamond-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts-lux/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="photos/hero.jpg" as="image">
<style>
@font-face{{font-family:'Cormorant Garamond';src:url(/fonts-lux/cormorant-garamond-latin-500-normal.woff2) format('woff2');font-weight:500;font-display:swap}}
@font-face{{font-family:'Cormorant Garamond';src:url(/fonts-lux/cormorant-garamond-latin-500-italic.woff2) format('woff2');font-weight:500;font-style:italic;font-display:swap}}
@font-face{{font-family:'Inter';src:url(/fonts-lux/inter-latin-300-normal.woff2) format('woff2');font-weight:300;font-display:swap}}
@font-face{{font-family:'Inter';src:url(/fonts-lux/inter-latin-400-normal.woff2) format('woff2');font-weight:400;font-display:swap}}
@font-face{{font-family:'Inter';src:url(/fonts-lux/inter-latin-500-normal.woff2) format('woff2');font-weight:500;font-display:swap}}
@font-face{{font-family:'Jost';src:url(f/jost-latin-400-normal.woff2) format('woff2');font-weight:400;font-display:swap}}
@font-face{{font-family:'Jost';src:url(f/jost-latin-500-normal.woff2) format('woff2');font-weight:500;font-display:swap}}
:root{{--poudre:#FBF1EB;--rose:#F5DDD1;--peche:#F3B596;--peche2:#EE9C78;--bdx:#7A1D2B;--bdx2:#5E1521;--bdx3:#3E0E16;--ciel:#DCE8F1;--encre:#2B1419;--gris:#7A6266;--trait:rgba(62,14,22,.14);--serif:'Cormorant Garamond',Georgia,serif;--sans:'Inter',system-ui,sans-serif;--marque:'Jost','Inter',sans-serif;--ease:cubic-bezier(.2,.7,.2,1)}}
*{{box-sizing:border-box;margin:0;padding:0}}
html{{scroll-behavior:smooth;-webkit-text-size-adjust:100%}}
html[data-lang=fr] [lang=en]{{display:none!important}}
html[data-lang=en] [lang=fr]{{display:none!important}}
body{{font:300 17px/1.7 var(--sans);color:var(--encre);background:var(--poudre);-webkit-font-smoothing:antialiased}}
body.bloque{{overflow:hidden}}
a{{color:inherit;text-decoration:none}}
img,svg{{display:block;max-width:100%}}
button{{font:inherit;color:inherit}}
.wrap{{max-width:1240px;margin:0 auto;padding:0 40px}}
.caps{{font:500 10.5px/1.4 var(--sans);letter-spacing:.26em;text-transform:uppercase}}
h1,h2,h3{{font-family:var(--serif);font-weight:500;line-height:1.04;letter-spacing:-.01em}}
h1 em,h2 em{{font-style:italic;color:var(--bdx)}}
h2{{font-size:clamp(40px,5vw,64px)}}
.filet{{width:44px;height:1px;background:var(--peche2);margin:24px 0 0}}
.btn{{display:inline-flex;align-items:center;justify-content:center;gap:14px;height:52px;padding:0 28px;font:500 11px/1 var(--sans);letter-spacing:.22em;text-transform:uppercase;border:1px solid currentColor;background:none;cursor:pointer;transition:background .35s var(--ease),color .35s var(--ease),border-color .35s var(--ease)}}
.btn svg{{width:16px;height:16px;transition:transform .35s var(--ease)}}
.btn:hover svg{{transform:translateX(4px)}}
.btn.plein{{background:var(--bdx);border-color:var(--bdx);color:#fff}}
.btn.plein:hover{{background:var(--bdx2);border-color:var(--bdx2)}}
.btn.clair{{background:#fff;border-color:#fff;color:var(--bdx2)}}
.btn.clair:hover{{background:var(--poudre)}}
.btn.ligne-c{{color:#fff;border-color:rgba(255,255,255,.55)}}
.btn.ligne-c:hover{{background:rgba(255,255,255,.1)}}
.btn[disabled]{{opacity:.5;cursor:wait}}

/* Mot-marque (comme la carte) */
.mm{{display:inline-flex;flex-direction:column;line-height:.92;font-family:var(--marque)}}
.mm b{{font-weight:500;color:var(--bdx);font-size:25px;letter-spacing:.01em}}
.mm i{{font-style:normal;font-weight:400;font-size:21px;color:var(--ciel);-webkit-text-stroke:.7px #9DB6CA;letter-spacing:.02em}}

/* Bandeau, entête */
.bandeau{{background:var(--bdx2);color:rgba(255,255,255,.82)}}
.bandeau .wrap{{display:flex;justify-content:space-between;align-items:center;height:36px;gap:20px}}
.langues{{display:flex;gap:16px}}
.langues button{{background:none;border:0;color:rgba(255,255,255,.6);font:500 10.5px/1 var(--sans);letter-spacing:.2em;cursor:pointer;padding:6px 0;border-bottom:1px solid transparent}}
.langues button.on{{color:#fff;border-bottom-color:var(--peche)}}
header.nav{{position:sticky;top:0;z-index:40;background:rgba(251,241,235,.94);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border-bottom:1px solid var(--trait)}}
header.nav .wrap{{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;height:84px}}
nav.liens{{display:flex;gap:30px}}
nav.liens a{{opacity:.8;transition:opacity .3s}}
nav.liens a:hover{{opacity:1}}
.marque{{text-align:center}}
.droite{{display:flex;justify-content:flex-end;align-items:center;gap:26px}}
.droite a{{opacity:.8}}
.panier-b{{display:inline-flex;align-items:center;gap:10px;background:none;border:1px solid var(--trait);height:42px;padding:0 16px;cursor:pointer;transition:border-color .3s}}
.panier-b:hover{{border-color:var(--bdx)}}
.panier-b svg{{width:17px;height:17px}}
.panier-b .n{{min-width:20px;height:20px;border-radius:10px;background:var(--bdx);color:#fff;font:500 11px/20px var(--sans);letter-spacing:0;text-align:center;padding:0 6px}}
.panier-b .n[data-v="0"]{{background:var(--rose);color:var(--bdx)}}

/* Héros */
.heros{{position:relative;overflow:hidden}}
.heros .wrap{{display:grid;grid-template-columns:1.05fr .95fr;gap:70px;align-items:center;padding-top:80px;padding-bottom:90px}}
.heros .caps{{color:var(--bdx)}}
.heros h1{{font-size:clamp(52px,6.6vw,96px);margin-top:22px}}
.heros .intro{{max-width:500px;margin-top:26px;font-size:18px;color:var(--gris)}}
.actions{{display:flex;flex-wrap:wrap;gap:12px;margin-top:36px}}
.cadre{{position:relative}}
.cadre::before{{content:"";position:absolute;width:78%;aspect-ratio:1.5;left:-12%;bottom:-7%;background:var(--peche);border-radius:50%;opacity:.55;filter:blur(1px)}}
.cadre img.ph{{position:relative;width:100%;aspect-ratio:4/5;height:auto;object-fit:cover;border-radius:220px 220px 0 0}}
.cadre .dessin{{position:absolute;right:-30px;bottom:-24px;width:150px;filter:drop-shadow(0 6px 18px rgba(62,14,22,.25))}}
.cadre .etiq{{position:absolute;left:-22px;top:46px;background:#fff;padding:16px 20px;box-shadow:0 18px 40px rgba(62,14,22,.12)}}
.cadre .etiq b{{display:block;font:italic 500 22px/1.1 var(--serif);color:var(--bdx);margin-top:6px}}

/* Faits */
.faits{{background:#fff;border-top:1px solid var(--trait);border-bottom:1px solid var(--trait)}}
.faits .wrap{{display:grid;grid-template-columns:repeat(3,1fr)}}
.fait{{padding:28px 30px 30px 0}}
.fait+.fait{{padding-left:30px;border-left:1px solid var(--trait)}}
.fait .caps{{color:var(--gris)}}
.fait b{{display:block;margin-top:10px;font:500 22px/1.25 var(--serif)}}

section.bloc{{padding:120px 0}}
.tete{{display:flex;justify-content:space-between;align-items:flex-end;gap:40px;flex-wrap:wrap}}
.tete p.txt{{max-width:420px;color:var(--gris)}}

/* La cave (catalogue) */
.filtres{{display:flex;flex-wrap:wrap;gap:8px;margin-top:50px;padding-bottom:26px;border-bottom:1px solid var(--encre)}}
.filtres button{{background:none;border:1px solid var(--trait);height:38px;padding:0 16px;font:500 10.5px/1 var(--sans);letter-spacing:.18em;text-transform:uppercase;cursor:pointer;transition:all .3s var(--ease)}}
.filtres button:hover{{border-color:var(--bdx)}}
.filtres button.on{{background:var(--bdx);border-color:var(--bdx);color:#fff}}
.vins{{display:grid;grid-template-columns:repeat(3,1fr);gap:0;margin-top:0}}
.vin{{position:relative;padding:34px 30px 30px;border-bottom:1px solid var(--trait);display:flex;flex-direction:column;min-height:250px;background:transparent;transition:background .4s var(--ease)}}
.vin:hover{{background:#fff}}
.vin:not(:nth-child(3n+1)){{border-left:1px solid var(--trait)}}
.vin .cat{{display:flex;align-items:center;gap:10px;color:var(--gris)}}
.vin .cat i{{width:9px;height:9px;border-radius:50%;background:var(--c,var(--bdx))}}
.vin h3{{font-size:30px;margin-top:18px}}
.vin p{{color:var(--gris);font-size:15px;margin-top:8px;flex:1}}
.vin img{{width:100%;aspect-ratio:4/3;object-fit:cover;margin-top:16px}}
.vin .pied{{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-top:22px}}
.vin .prix{{font:500 24px/1 var(--serif)}}
.vin .prix.sd{{font:500 10.5px/1.4 var(--sans);letter-spacing:.18em;text-transform:uppercase;color:var(--gris)}}
.ajout{{display:inline-flex;align-items:center;gap:10px;height:40px;padding:0 16px;background:none;border:1px solid var(--bdx);color:var(--bdx);font:500 10.5px/1 var(--sans);letter-spacing:.18em;text-transform:uppercase;cursor:pointer;transition:all .3s var(--ease)}}
.ajout:hover{{background:var(--bdx);color:#fff}}
.qte{{display:inline-flex;align-items:center;border:1px solid var(--bdx);height:40px}}
.qte button{{width:38px;height:38px;background:none;border:0;cursor:pointer;font-size:18px;color:var(--bdx)}}
.qte b{{min-width:28px;text-align:center;font-weight:500}}
.cave-note{{margin-top:26px;font-size:14px;color:var(--gris);max-width:760px}}

/* Comment ça marche */
.etapes-s{{background:var(--rose)}}
ol.etapes{{list-style:none;display:grid;grid-template-columns:repeat(3,1fr);gap:0;margin-top:64px;border-top:1px solid var(--encre)}}
ol.etapes li{{padding:34px 34px 10px 0}}
ol.etapes li+li{{padding-left:34px;border-left:1px solid var(--trait)}}
ol.etapes .num{{font:italic 500 46px/1 var(--serif);color:var(--peche2)}}
ol.etapes h3{{font-size:30px;margin-top:16px}}
ol.etapes p{{color:var(--gris);margin-top:10px}}
.paiements{{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:60px}}
.paiements div{{background:var(--poudre);padding:28px 30px;border:1px solid var(--trait)}}
.paiements b{{display:block;font:500 26px/1.15 var(--serif);margin-top:10px}}
.paiements p{{color:var(--gris);font-size:15px;margin-top:8px}}

/* La boutique */
.boutique .wrap{{display:grid;grid-template-columns:1fr 1fr;gap:90px;align-items:center}}
.boutique .lead{{font:italic 500 clamp(24px,2.4vw,30px)/1.4 var(--serif);margin-top:30px}}
.boutique p.txt{{color:var(--gris);margin-top:20px;max-width:520px}}
.duo{{display:grid;grid-template-columns:1fr 1fr;gap:16px}}
.duo img{{width:100%;aspect-ratio:3/4;height:auto;object-fit:cover}}
.duo figure:nth-child(2){{margin-top:70px}}
.legende{{margin-top:12px;color:var(--gris)}}

/* Pros */
.pros{{background:var(--bdx2);color:#fff;position:relative;overflow:hidden}}
.pros::after{{content:"";position:absolute;right:-120px;top:-120px;width:420px;height:420px;border-radius:50%;background:var(--bdx);opacity:.6}}
.pros .wrap{{position:relative;z-index:1;display:grid;grid-template-columns:1.1fr .9fr;gap:80px;align-items:start}}
.pros .caps{{color:var(--peche)}}
.pros h2 em{{color:var(--peche)}}
.pros p.txt{{color:rgba(255,255,255,.78);margin-top:24px;max-width:540px}}
.pros ul{{list-style:none;margin-top:34px;border-top:1px solid rgba(255,255,255,.25)}}
.pros li{{padding:15px 0;border-bottom:1px solid rgba(255,255,255,.14);font:500 22px/1.2 var(--serif)}}
.pros form{{background:var(--poudre);color:var(--encre);padding:40px}}
.pros form h3{{font-size:32px}}

/* Formulaires */
.champs{{display:grid;grid-template-columns:1fr 1fr;gap:14px 16px;margin-top:22px}}
.champs label{{display:flex;flex-direction:column;gap:7px;font:500 10px/1.3 var(--sans);letter-spacing:.18em;text-transform:uppercase;color:var(--gris)}}
.champs .l2{{grid-column:1/-1}}
.champs input,.champs select,.champs textarea{{font:300 16px/1.4 var(--sans);letter-spacing:0;text-transform:none;color:var(--encre);background:#fff;border:1px solid var(--trait);padding:12px 14px;border-radius:0;outline:none;width:100%}}
.champs input:focus,.champs select:focus,.champs textarea:focus{{border-color:var(--bdx)}}
.champs .coche{{flex-direction:row;align-items:flex-start;gap:10px;text-transform:none;letter-spacing:0;font:300 14px/1.45 var(--sans);color:var(--encre)}}
.champs .coche input{{width:18px;height:18px;margin-top:2px;flex:none;accent-color:var(--bdx)}}
.legal{{font-size:12.5px;color:var(--gris);margin-top:14px}}

/* Accès */
.acces .wrap{{display:grid;grid-template-columns:1.1fr .9fr;gap:90px}}
.acces figure img{{width:100%;aspect-ratio:4/5;height:auto;object-fit:cover;margin-top:44px}}
.carte{{border:1px solid var(--trait);background:#fff;padding:48px;align-self:start}}
.carte h3{{font-size:38px;margin-top:16px}}
.carte address{{font-style:normal;margin-top:20px}}
.carte .repere{{margin-top:14px;color:var(--gris)}}
.carte dl{{margin-top:28px;border-top:1px solid var(--trait)}}
.carte dl div{{display:flex;justify-content:space-between;gap:20px;padding:14px 0;border-bottom:1px solid var(--trait)}}
.carte dt{{color:var(--gris)}}
.carte dd a{{border-bottom:1px solid var(--peche2)}}
.carte .actions{{margin-top:32px}}

footer{{background:var(--bdx3);color:rgba(255,255,255,.62);padding:80px 0 110px;font-size:13px}}
footer .wrap{{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:30px}}
footer .mm b{{color:#fff}}
footer .mm i{{-webkit-text-stroke:0;color:var(--ciel)}}
footer .evin{{margin-top:22px;color:rgba(255,255,255,.75)}}
footer .kp{{opacity:.75}}

/* Tiroir panier */
.voile{{position:fixed;inset:0;background:rgba(43,20,25,.45);z-index:80;opacity:0;pointer-events:none;transition:opacity .4s var(--ease)}}
.voile.on{{opacity:1;pointer-events:auto}}
aside.tiroir{{position:fixed;top:0;right:0;bottom:0;width:min(520px,100%);background:var(--poudre);z-index:90;transform:translateX(102%);visibility:hidden;transition:transform .5s var(--ease),visibility 0s .5s;display:flex;flex-direction:column;box-shadow:-20px 0 60px rgba(43,20,25,.2)}}
aside.tiroir.on{{transform:none;visibility:visible;transition:transform .5s var(--ease),visibility 0s}}
.ti-tete{{display:flex;justify-content:space-between;align-items:center;padding:24px 30px;border-bottom:1px solid var(--trait)}}
.ti-tete h2{{font-size:34px}}
.fermer{{background:none;border:1px solid var(--trait);width:40px;height:40px;cursor:pointer;font-size:20px;line-height:1}}
.ti-corps{{flex:1;overflow:auto;padding:10px 30px 40px;-webkit-overflow-scrolling:touch}}
.ligne{{display:grid;grid-template-columns:1fr auto;gap:6px 14px;padding:18px 0;border-bottom:1px solid var(--trait);align-items:center}}
.ligne h4{{font:500 21px/1.15 var(--serif)}}
.ligne small{{color:var(--gris);font-size:13px}}
.ligne .qte{{grid-row:span 2}}
.total{{display:flex;justify-content:space-between;align-items:baseline;padding:20px 0 6px;font:500 26px/1 var(--serif)}}
.total .sd{{font:300 14px/1.4 var(--sans);color:var(--gris);text-align:right;max-width:220px}}
.mode{{display:grid;grid-template-columns:1fr 1fr;margin-top:26px;border:1px solid var(--bdx)}}
.mode button{{height:48px;background:none;border:0;cursor:pointer;font:500 10.5px/1 var(--sans);letter-spacing:.18em;text-transform:uppercase;color:var(--bdx)}}
.mode button.on{{background:var(--bdx);color:#fff}}
.pay{{display:grid;gap:10px;margin-top:6px}}
.champs .lab{{font:500 10px/1.3 var(--sans);letter-spacing:.18em;text-transform:uppercase;color:var(--gris)}}
.champs .grp{{display:flex;flex-direction:column;gap:7px}}
.champs .pay label{{flex-direction:row;display:flex;gap:12px;align-items:flex-start;padding:14px 16px;border:1px solid var(--trait);background:#fff;cursor:pointer;text-transform:none;letter-spacing:0;font:300 14px/1.45 var(--sans);color:var(--encre)}}
.pay label b{{display:block;font-weight:500}}
.champs .pay input{{accent-color:var(--bdx);margin-top:3px;width:auto;flex:none;padding:0}}
.vide{{padding:40px 0;color:var(--gris)}}
.ok{{padding:30px 0}}
.ok h3{{font-size:36px}}
.ok p{{color:var(--gris);margin-top:14px}}
.flottant{{display:none}}
.toast{{position:fixed;left:50%;bottom:28px;transform:translate(-50%,20px);background:var(--bdx3);color:#fff;padding:12px 20px;font-size:14px;z-index:95;opacity:0;pointer-events:none;transition:all .4s var(--ease)}}
.toast.on{{opacity:1;transform:translate(-50%,0)}}

.js [data-rv]{{opacity:0;transform:translateY(24px);transition:opacity 1.1s var(--ease),transform 1.1s var(--ease);transition-delay:var(--d,0s)}}
.js [data-rv].in{{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){{.js [data-rv]{{opacity:1;transform:none;transition:none}}}}

@media (max-width:980px){{
 nav.liens{{display:none}}
 header.nav .wrap{{grid-template-columns:auto 1fr;height:72px}}
 .marque{{text-align:left}}
 .heros .wrap,.boutique .wrap,.pros .wrap,.acces .wrap{{grid-template-columns:1fr;gap:60px}}
 .vins{{grid-template-columns:1fr 1fr}}
 .vin:not(:nth-child(3n+1)){{border-left:0}}
 .vin:nth-child(2n){{border-left:1px solid var(--trait)}}
}}
@media (max-width:700px){{
 body{{font-size:16px}}
 .wrap{{padding:0 22px}}
 .bandeau .info{{display:none}}
 .mm b{{font-size:21px}}.mm i{{font-size:17px}}
 .droite .num{{display:none}}
 .heros .wrap{{padding-top:44px;padding-bottom:70px;gap:50px}}
 .heros .actions .btn{{flex:1 1 100%}}
 .cadre{{margin:0 8px}}
 .cadre .etiq{{left:-8px;top:24px;padding:12px 14px}}
 .cadre .dessin{{right:-10px;width:110px}}
 .faits .wrap{{grid-template-columns:1fr}}
 .fait,.fait+.fait{{padding:22px 0;border-left:0}}
 .fait+.fait{{border-top:1px solid var(--trait)}}
 section.bloc{{padding:84px 0}}
 .vins{{grid-template-columns:1fr}}
 .vin,.vin:nth-child(2n){{border-left:0;padding:28px 0 26px;min-height:0}}
 .vin:hover{{background:transparent}}
 ol.etapes{{grid-template-columns:1fr}}
 ol.etapes li,ol.etapes li+li{{padding:28px 0 8px;border-left:0}}
 ol.etapes li+li{{border-top:1px solid var(--trait)}}
 .paiements{{grid-template-columns:1fr}}
 .duo figure:nth-child(2){{margin-top:40px}}
 .pros form{{padding:30px 22px}}
 .champs{{grid-template-columns:1fr}}
 .carte{{padding:34px 24px}}
 .carte .actions .btn{{flex:1 1 100%}}
 .ti-tete,.ti-corps{{padding-left:22px;padding-right:22px}}
 .flottant{{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:50;background:var(--bdx2);padding:10px 12px calc(10px + env(safe-area-inset-bottom));gap:10px}}
 .flottant .btn{{flex:1;height:48px;padding:0 10px}}
 .toast{{bottom:86px}}
}}
</style>
</head>
<body>
<div class="bandeau"><div class="wrap">
 <span class="caps info">{t("Click &amp; collect · Livraison sur l'île", "Click &amp; collect · Island-wide delivery")}</span>
 <span class="caps">Gustavia · Saint-Barthélemy</span>
 <div class="langues" id="langues" role="group" aria-label="Langue / Language"><button type="button" data-l="fr">FR</button><button type="button" data-l="en">EN</button></div>
</div></div>
<header class="nav"><div class="wrap">
 <nav class="liens caps">
  <a href="#cave">{t("La cave", "The cellar")}</a>
  <a href="#commander">{t("Commander", "How to order")}</a>
  <a href="#pros">{t("Professionnels", "Trade")}</a>
  <a href="#acces">{t("Nous trouver", "Find us")}</a>
 </nav>
 <a class="marque" href="#top" aria-label="La Fayette Wine Shop">{marque}</a>
 <div class="droite caps"><a class="num" href="tel:{tel}">{tel_aff}</a>
  <button class="panier-b caps" type="button" data-panier>{SAC}<span>{t("Panier", "Basket")}</span><span class="n" data-n data-v="0">0</span></button></div>
</div></header>

<main id="top">
<section class="heros"><div class="wrap">
 <div>
  <p class="caps" data-rv>{t("Caviste · Rue La Fayette, Gustavia", "Wine merchant · Rue La Fayette, Gustavia")}</p>
  <h1 data-rv style="--d:.1s">{t("La cave de Gustavia,<br><em>chez vous en un clic.</em>", "Gustavia's wine shop,<br><em>one click away.</em>")}</h1>
  <p class="intro" data-rv style="--d:.2s">{t(
      "Champagnes de vignerons, grands bordeaux, bourgognes, belles bouteilles d'Italie et spiritueux. Commandez en ligne : retrait en boutique ou livraison à votre villa, votre bateau, votre bureau.",
      "Grower champagnes, fine Bordeaux, Burgundy, beautiful Italian bottles and spirits. Order online: pick up in store, or have it delivered to your villa, your boat, your office.")}</p>
  <div class="actions" data-rv style="--d:.3s">
   <a class="btn plein" href="#cave">{t("Découvrir la cave", "Browse the cellar")} {FLECHE}</a>
   <a class="btn" style="color:var(--bdx)" href="tel:{tel}">{t("Appeler Franck", "Call Franck")}</a>
  </div>
 </div>
 <div class="cadre" data-rv style="--d:.15s">
  <img class="ph" src="photos/hero.jpg" width="960" height="1280" alt="{a("Les casiers de La Fayette Wine Shop et ses suspensions à filament")}">
  <div class="etiq"><span class="caps" style="color:var(--gris)">{t("Retrait ou livraison", "Pick-up or delivery")}</span><b>{t("Commandez avant de passer", "Order before you drop by")}</b></div>
  {DESSIN}
 </div>
</div></section>

<div class="faits"><div class="wrap">
 <div class="fait"><span class="caps">Click &amp; collect</span><b>{t("Votre commande prête en boutique", "Your order ready in store")}</b></div>
 <div class="fait"><span class="caps">{t("Livraison", "Delivery")}</span><b>{t("Villa, bateau, bureau, partout sur l'île", "Villa, boat, office, anywhere on the island")}</b></div>
 <div class="fait"><span class="caps">{t("Paiement", "Payment")}</span><b>{t("Sur place ou en ligne par PayPal", "In person or online with PayPal")}</b></div>
</div></div>

<section class="bloc" id="cave"><div class="wrap">
 <div class="tete" data-rv>
  <div><p class="caps">{t("La cave", "The cellar")}</p><div class="filet"></div>
  <h2 style="margin-top:30px">{t("Une sélection <em>à emporter</em>", "A selection <em>to take home</em>")}</h2></div>
  <p class="txt">{t("Un aperçu de la cave. Vous cherchez une bouteille, un millésime, un grand format ? Demandez-le dans votre commande : Franck vous répond.",
                    "A glimpse of the cellar. Looking for a particular bottle, vintage or large format? Ask in your order: Franck will get back to you.")}</p>
 </div>
 <div class="filtres" id="filtres" role="group" aria-label="{a('Catégories')}"></div>
 <div class="vins" id="vins"></div>
 <p class="cave-note">{t("Les prix affichés sont ceux de la boutique ; « sur demande » : la cave vous confirme le prix avec votre commande. Disponibilités selon arrivages.",
                         "Prices shown are in-store prices; “on request”: the shop confirms the price with your order. Availability depends on deliveries.")}</p>
</div></section>

<section class="bloc etapes-s" id="commander"><div class="wrap">
 <div data-rv><p class="caps">{t("Commander", "How to order")}</p><div class="filet"></div>
 <h2 style="margin-top:30px">{t("Simple <em>comme un clic</em>", "As simple <em>as a click</em>")}</h2></div>
 <ol class="etapes">{etapes_html}</ol>
 <div class="paiements">
  <div data-rv><span class="caps" style="color:var(--bdx)">{t("Sur place", "In person")}</span><b>{t("Au retrait ou à la livraison", "On pick-up or on delivery")}</b><p>{t("Vous réglez à la boutique ou au moment où l'on vous livre.", "Pay at the shop, or when your order is delivered.")}</p></div>
  <div data-rv style="--d:.1s"><span class="caps" style="color:var(--bdx)">{t("En ligne", "Online")}</span><b>PayPal</b><p>{t("Dès que la cave confirme votre commande, vous recevez un lien de paiement PayPal sécurisé.", "As soon as the shop confirms your order, you receive a secure PayPal payment link.")}</p></div>
 </div>
</div></section>

<section class="bloc boutique"><div class="wrap">
 <div class="duo">
  <figure data-rv><img src="photos/magnums.jpg" width="960" height="1280" loading="lazy" alt="{a("Le mur des grands formats et la vitrine de verres Riedel")}"><figcaption class="caps legende">{t("Grands formats &amp; verres", "Large formats &amp; glassware")}</figcaption></figure>
  <figure data-rv style="--d:.12s"><img src="photos/comptoir.jpg" width="960" height="1280" loading="lazy" alt="{a("Le comptoir de la boutique")}"><figcaption class="caps legende">{t("Le comptoir", "The counter")}</figcaption></figure>
 </div>
 <div data-rv style="--d:.1s">
  <p class="caps">{t("La boutique", "The shop")}</p><div class="filet"></div>
  <h2 style="margin-top:30px">{t("Le conseil <em>en plus</em>", "Advice <em>included</em>")}</h2>
  <p class="lead">{t("Un dîner en villa, un apéritif sur le pont, un cadeau : dites-nous l'occasion, on trouve la bouteille.",
                     "A villa dinner, drinks on deck, a gift: tell us the occasion and we'll find the bottle.")}</p>
  <p class="txt">{t("Rue La Fayette, à Gustavia : des casiers du sol au plafond, un mur de grands formats, des carafes et des verres Riedel, et tout ce qu'il faut pour servir le vin.",
                    "Rue La Fayette in Gustavia: racks from floor to ceiling, a wall of large formats, Riedel decanters and glasses, and everything you need to serve wine.")}</p>
  <div class="actions"><a class="btn plein" href="#cave">{t("Voir la cave", "See the cellar")} {FLECHE}</a></div>
 </div>
</div></section>

<section class="bloc pros" id="pros"><div class="wrap">
 <div data-rv>
  <p class="caps">{t("Professionnels", "Trade")}</p><div class="filet"></div>
  <h2 style="margin-top:30px">{t("Un compte pro <em>pour votre maison</em>", "A trade account <em>for your business</em>")}</h2>
  <p class="txt">{t("Commandes en volume, livraisons régulières et suivi de vos bouteilles : chaque établissement voit ce qui est sorti et ce qui est rentré, commande par commande.",
                    "Volume orders, regular deliveries and bottle tracking: each business sees what went out and what came back, order by order.")}</p>
  <ul>{pros_html}</ul>
 </div>
 <form id="f-pro" data-rv style="--d:.12s">
  <p class="caps" style="color:var(--bdx)">{t("Ouvrir un compte pro", "Open a trade account")}</p>
  <h3 style="margin-top:12px">{t("Parlons de vos besoins", "Tell us what you need")}</h3>
  <div class="champs">
   <label class="l2">{t("Établissement", "Business")}<input name="etab" required autocomplete="organization"></label>
   <label>{t("Nom", "Name")}<input name="nom" required autocomplete="name"></label>
   <label>{t("Téléphone", "Phone")}<input name="tel" type="tel" required autocomplete="tel"></label>
   <label class="l2">{t("Vos besoins (volumes, fréquence…)", "Your needs (volumes, frequency…)")}<textarea name="besoin" rows="3"></textarea></label>
  </div>
  <div class="actions" style="margin-top:22px"><button class="btn plein" type="submit">{t("Envoyer par WhatsApp", "Send via WhatsApp")} {FLECHE}</button></div>
  <p class="legal">{t("Votre demande s'ouvre dans WhatsApp, adressée directement à Franck.", "Your request opens in WhatsApp, addressed directly to Franck.")}</p>
 </form>
</div></section>

<section class="bloc acces" id="acces"><div class="wrap">
 <div data-rv>
  <p class="caps">{t("Nous trouver", "Find us")}</p><div class="filet"></div>
  <h2 style="margin-top:30px">{t("Rue La Fayette, <em>Gustavia</em>", "Rue La Fayette, <em>Gustavia</em>")}</h2>
  <figure><img src="photos/cave.jpg" width="960" height="1280" loading="lazy" alt="{a("L'intérieur de La Fayette Wine Shop, vitrine sur la rue")}"></figure>
 </div>
 <div class="carte" data-rv style="--d:.12s">
  <p class="caps" style="color:var(--bdx)">{t("La boutique", "The shop")}</p>
  <h3>La Fayette Wine Shop</h3>
  <address>Rue La Fayette<br>97133 Gustavia, Saint-Barthélemy</address>
  <p class="repere">{t("Horaires : appelez-nous, ou commandez en ligne et choisissez votre créneau.", "Opening hours: give us a call, or order online and choose your time slot.")}</p>
  <dl>
   <div><dt>{t("Téléphone", "Phone")}</dt><dd><a href="tel:{tel}"><span lang="fr">{tel_aff}</span><span lang="en">{tel_int}</span></a></dd></div>
   <div><dt>E-mail</dt><dd><a href="mailto:{mail}">{mail}</a></dd></div>
   <div><dt>{t("Contact", "Contact")}</dt><dd>Franck</dd></div>
  </dl>
  <div class="actions">
   <a class="btn plein" href="tel:{tel}">{t("Appeler", "Call")}</a>
   <a class="btn" style="color:var(--bdx)" href="{maps}" target="_blank" rel="noopener">{t("Itinéraire", "Directions")} {FLECHE}</a>
  </div>
 </div>
</div></section>
</main>

<footer><div class="wrap">
 <div>{marque}
  <p style="margin-top:26px">© 2026 La Fayette Wine Shop · Rue La Fayette, Gustavia, Saint-Barthélemy</p>
  <p class="evin">{t("L'abus d'alcool est dangereux pour la santé, à consommer avec modération. Vente d'alcool interdite aux mineurs.", "Alcohol abuse is dangerous for your health; please drink responsibly. No sale of alcohol to minors.")}</p></div>
 <div style="text-align:right"><span class="kp">{t("Site réalisé par Kapicua", "Website by Kapicua")}</span><br><a href="gestion/" style="opacity:.55">{t("Espace gestion", "Staff area")}</a></div>
</div></footer>

<div class="flottant">
 <a class="btn ligne-c" href="tel:{tel}">{t("Appeler", "Call")}</a>
 <button class="btn clair" type="button" data-panier>{t("Panier", "Basket")} · <span data-n>0</span></button>
</div>

<div class="voile" id="voile"></div>
<aside class="tiroir" id="tiroir" role="dialog" aria-modal="true" aria-labelledby="ti-titre" aria-hidden="true">
 <div class="ti-tete"><h2 id="ti-titre">{t("Votre panier", "Your basket")}</h2><button class="fermer" type="button" id="fermer" aria-label="Fermer / Close">×</button></div>
 <div class="ti-corps" id="ti-corps"></div>
</aside>
<div class="toast" id="toast" role="status" aria-live="polite"></div>

<script>document.documentElement.classList.add("js");</script>
<script src="config.js"></script>
<script src="../kp-app/store.js"></script>
<script>
(function () {{
 var C = window.KP, S = window.KPStore, H = document.documentElement;
 var TEL = {json.dumps(s["tel_e164"].replace("+", ""))};
 var CATS = C.categories || [];
 function $(x, r) {{ return (r || document).querySelector(x); }}
 function $$(x, r) {{ return Array.prototype.slice.call((r || document).querySelectorAll(x)); }}
 function esc(x) {{ return String(x == null ? "" : x).replace(/[&<>"']/g, function (c) {{ return {{ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }}[c]; }}); }}
 function L(fr, en) {{ return '<span lang="fr">' + fr + '</span><span lang="en">' + (en == null ? fr : en) + "</span>"; }}
 function lg() {{ return H.getAttribute("data-lang"); }}
 function eur(n) {{ return (Number(n) || 0).toLocaleString(lg() === "en" ? "en-GB" : "fr-FR", {{ style: "currency", currency: "EUR", minimumFractionDigits: n % 1 ? 2 : 0 }}); }}
 function catDe(id) {{ for (var i = 0; i < CATS.length; i++) if (CATS[i][0] === id) return CATS[i]; return ["autres", "Autres", "More", "#B79A8F"]; }}

 /* Langue */
 var CLE = "kp-lang";
 function choisir(l) {{
  H.setAttribute("data-lang", l); H.lang = l;
  $$("#langues button").forEach(function (b) {{ var on = b.dataset.l === l; b.classList.toggle("on", on); b.setAttribute("aria-pressed", on); }});
  try {{ localStorage.setItem(CLE, l); }} catch (e) {{}}
  if (prods.length) {{ rendre(); tiroir(); }}
 }}
 $$("#langues button").forEach(function (b) {{ b.onclick = function () {{ choisir(b.dataset.l); }}; }});

 /* Panier (gardé sur l'appareil) */
 var prods = [], filtre = "tout", panier = {{}}, PK = "lf-panier";
 try {{ panier = JSON.parse(localStorage.getItem(PK)) || {{}}; }} catch (e) {{}}
 function garder() {{ try {{ localStorage.setItem(PK, JSON.stringify(panier)); }} catch (e) {{}} }}
 function nb() {{ var n = 0; for (var k in panier) n += panier[k]; return n; }}
 function lignes() {{ return prods.filter(function (p) {{ return panier[p.id] > 0; }}); }}
 function compteur() {{ var n = nb(); $$("[data-n]").forEach(function (e) {{ e.textContent = n; e.setAttribute("data-v", n); }}); }}
 function toast(m) {{ var e = $("#toast"); e.innerHTML = m; e.classList.add("on"); clearTimeout(toast.t); toast.t = setTimeout(function () {{ e.classList.remove("on"); }}, 2200); }}
 function changer(id, d) {{
  panier[id] = Math.max(0, (panier[id] || 0) + d); if (!panier[id]) delete panier[id];
  garder(); compteur(); rendreQte(); if ($("#tiroir").classList.contains("on")) tiroir();
  if (d > 0) toast(L("Ajouté au panier", "Added to basket"));
 }}

 /* Catalogue */
 function rendre() {{
  var presentes = CATS.filter(function (c) {{ return prods.some(function (p) {{ return (p.cat || "autres") === c[0]; }}); }});
  if (prods.some(function (p) {{ return !p.cat || !CATS.some(function (c) {{ return c[0] === p.cat; }}); }})) presentes.push(catDe("autres"));
  $("#filtres").innerHTML = '<button type="button" data-f="tout" class="' + (filtre === "tout" ? "on" : "") + '">' + L("Tout", "All") + "</button>" +
   presentes.map(function (c) {{ return '<button type="button" data-f="' + c[0] + '" class="' + (filtre === c[0] ? "on" : "") + '">' + L(c[1], c[2]) + "</button>"; }}).join("");
  $$("#filtres button").forEach(function (b) {{ b.onclick = function () {{ filtre = b.dataset.f; rendre(); }}; }});
  var liste = prods.filter(function (p) {{ var c = catDe(p.cat)[0]; return filtre === "tout" || c === filtre; }});
  $("#vins").innerHTML = liste.map(function (p) {{
   var c = catDe(p.cat);
   return '<article class="vin" style="--c:' + c[3] + '"><span class="cat caps"><i></i>' + L(c[1], c[2]) + "</span><h3>" + esc(p.nom) + "</h3><p>" + esc(p.desc) + "</p>" +
    (p.photo ? '<img src="' + esc(p.photo) + '" alt="' + esc(p.nom) + '" loading="lazy">' : "") +
    '<div class="pied">' + (p.prix == null ? '<span class="prix sd">' + L("Prix sur demande", "Price on request") + "</span>" : '<span class="prix">' + eur(p.prix) + "</span>") +
    '<span data-q="' + p.id + '"></span></div></article>';
  }}).join("");
  rendreQte();
 }}
 function rendreQte() {{
  $$("[data-q]").forEach(function (z) {{
   var id = z.dataset.q, q = panier[id] || 0;
   z.innerHTML = q ? '<span class="qte"><button type="button" data-m aria-label="−">−</button><b>' + q + '</b><button type="button" data-p aria-label="+">+</button></span>'
                   : '<button class="ajout" type="button" data-p>' + L("Ajouter", "Add") + " +</button>";
   var m = $("[data-m]", z), p = $("[data-p]", z);
   if (m) m.onclick = function () {{ changer(id, -1); }};
   if (p) p.onclick = function () {{ changer(id, 1); }};
  }});
 }}

 /* Tiroir : panier puis commande */
 var mode = "retrait", fini = null;
 function ouvrir() {{ fini = null; tiroir(); $("#tiroir").classList.add("on"); $("#voile").classList.add("on"); $("#tiroir").setAttribute("aria-hidden", "false"); document.body.classList.add("bloque"); setTimeout(function () {{ $("#fermer").focus(); }}, 50); }}
 function fermer() {{ $("#tiroir").classList.remove("on"); $("#voile").classList.remove("on"); $("#tiroir").setAttribute("aria-hidden", "true"); document.body.classList.remove("bloque"); }}
 $$("[data-panier]").forEach(function (b) {{ b.onclick = ouvrir; }});
 $("#fermer").onclick = fermer; $("#voile").onclick = fermer;
 document.addEventListener("keydown", function (e) {{ if (e.key === "Escape") fermer(); }});

 function tiroir() {{
  var z = $("#ti-corps");
  if (fini) {{ z.innerHTML = fini; return; }}
  var ls = lignes();
  if (!ls.length) {{ z.innerHTML = '<p class="vide">' + L("Votre panier est vide.", "Your basket is empty.") + '</p><a class="btn plein" href="#cave" id="vers-cave">' + L("Découvrir la cave", "Browse the cellar") + "</a>"; $("#vers-cave").onclick = fermer; return; }}
  var inconnu = ls.some(function (p) {{ return p.prix == null; }});
  var tot = ls.reduce(function (s, p) {{ return s + (p.prix || 0) * panier[p.id]; }}, 0);
  var f = $("#f-cmd"), garde = {{}};
  if (f) $$("input,select,textarea", f).forEach(function (i) {{ if (i.name) garde[i.name] = i.type === "checkbox" || i.type === "radio" ? (i.checked ? i.value : garde[i.name]) : i.value; }});
  var auj = S.dloc();
  z.innerHTML = ls.map(function (p) {{
   return '<div class="ligne"><div><h4>' + esc(p.nom) + "</h4><small>" + (p.prix == null ? L("Prix sur demande", "Price on request") : eur(p.prix) + " × " + panier[p.id]) + '</small></div><span class="qte"><button type="button" data-tm="' + p.id + '" aria-label="−">−</button><b>' + panier[p.id] + '</b><button type="button" data-tp="' + p.id + '" aria-label="+">+</button></span></div>';
  }}).join("") +
   '<div class="total"><span>' + L("Total", "Total") + "</span>" + (inconnu ? '<span class="sd">' + (tot ? eur(tot) + " + " : "") + L("prix confirmés par la cave", "prices confirmed by the shop") + "</span>" : "<span>" + eur(tot) + "</span>") + "</div>" +
   (mode === "livraison" ? '<p class="legal" style="margin-top:0">' + L("Frais de livraison confirmés par la cave selon le lieu.", "Delivery charge confirmed by the shop depending on the location.") + "</p>" : "") +
   '<div class="mode" role="group"><button type="button" data-mode="retrait" class="' + (mode === "retrait" ? "on" : "") + '">' + L("Retrait en boutique", "Store pick-up") + '</button><button type="button" data-mode="livraison" class="' + (mode === "livraison" ? "on" : "") + '">' + L("Livraison", "Delivery") + "</button></div>" +
   '<form id="f-cmd" class="champs">' +
   "<label>" + L("Jour", "Day") + '<input type="date" name="jour" min="' + auj + '" value="' + auj + '" required></label>' +
   "<label>" + L("Moment", "Time") + '<select name="moment"><option value="Matin">' + (lg() === "en" ? "Morning" : "Matin") + '</option><option value="Midi">' + (lg() === "en" ? "Midday" : "Midi") + '</option><option value="Après-midi">' + (lg() === "en" ? "Afternoon" : "Après-midi") + '</option><option value="Fin de journée">' + (lg() === "en" ? "Late afternoon" : "Fin de journée") + "</option></select></label>" +
   (mode === "livraison" ?
    "<label>" + L("Lieu", "Place") + '<select name="lieu">' + [["Villa", "Villa"], ["Bateau", "Boat"], ["Hôtel", "Hotel"], ["Bureau", "Office"], ["Autre", "Other"]].map(function (o) {{ return '<option value="' + o[0] + '">' + (lg() === "en" ? o[1] : o[0]) + "</option>"; }}).join("") + "</select></label>" +
    "<label>" + L("Quartier", "Area") + '<input name="quartier" placeholder="' + (lg() === "en" ? "e.g. Saint-Jean, Gustavia harbour" : "ex. Saint-Jean, port de Gustavia") + '" required></label>' +
    '<label class="l2">' + L("Adresse, nom de la villa ou du bateau", "Address, villa or boat name") + '<input name="adresse" required></label>' : "") +
   '<div class="l2 grp"><span class="lab">' + L("Paiement", "Payment") + '</span><div class="pay">' +
    '<label><input type="radio" name="pay" value="place" checked><span><b>' + (mode === "livraison" ? L("À la livraison", "On delivery") : L("Au retrait, en boutique", "On pick-up, in store")) + "</b>" + L("Vous réglez sur place.", "You pay in person.") + "</span></label>" +
    '<label><input type="radio" name="pay" value="paypal"><span><b>' + L("En ligne par PayPal", "Online with PayPal") + "</b>" + L("Lien de paiement envoyé dès que la cave confirme.", "Payment link sent once the shop confirms.") + "</span></label></div></div>" +
   "<label>" + L("Nom", "Name") + '<input name="nom" required autocomplete="name"></label>' +
   "<label>" + L("Téléphone / WhatsApp", "Phone / WhatsApp") + '<input name="tel" type="tel" required autocomplete="tel"></label>' +
   '<label class="l2"><span>' + L("E-mail", "E-mail") + ' <span id="mail-req"></span></span><input name="email" type="email" autocomplete="email"></label>' +
   '<label class="l2">' + L("Une précision, une bouteille à demander ?", "Anything to add, a bottle to ask for?") + '<textarea name="note" rows="2"></textarea></label>' +
   '<label class="l2 coche"><input type="checkbox" name="age" value="1" required><span>' + L("Je certifie avoir 18 ans ou plus. La cave peut demander une pièce d'identité au retrait ou à la livraison.", "I confirm I am 18 or over. ID may be requested on pick-up or delivery.") + "</span></label>" +
   '<div class="l2"><button class="btn plein" type="submit" style="width:100%">' + L("Envoyer ma commande", "Place my order") + "</button>" +
   '<p class="legal">' + L("Rien n'est débité maintenant : la cave confirme la disponibilité, le créneau et le total. Vos coordonnées servent uniquement à traiter votre commande.", "Nothing is charged now: the shop confirms availability, time slot and total. Your details are only used to handle your order.") + "</p></div></form>";
  f = $("#f-cmd");
  for (var k in garde) {{ var el = f.elements[k]; if (!el) continue; if (el.length && el[0] && el[0].type === "radio") $$('[name="' + k + '"]', f).forEach(function (r) {{ r.checked = r.value === garde[k]; }}); else if (el.type === "checkbox") el.checked = !!garde[k]; else el.value = garde[k]; }}
  function mailReq() {{ var pp = f.pay.value === "paypal"; f.email.required = pp; $("#mail-req").innerHTML = pp ? L("(pour le lien PayPal)", "(for the PayPal link)") : L("(facultatif)", "(optional)"); }}
  $$('[name="pay"]', f).forEach(function (r) {{ r.onchange = mailReq; }}); mailReq();
  $$("[data-tm]", z).forEach(function (b) {{ b.onclick = function () {{ changer(b.dataset.tm, -1); }}; }});
  $$("[data-tp]", z).forEach(function (b) {{ b.onclick = function () {{ changer(b.dataset.tp, 1); }}; }});
  $$("[data-mode]", z).forEach(function (b) {{ b.onclick = function () {{ mode = b.dataset.mode; tiroir(); }}; }});
  f.onsubmit = async function (ev) {{
   ev.preventDefault();
   var btn = $("button[type=submit]", f); btn.disabled = true;
   var liv = mode === "livraison", pp = f.pay.value === "paypal";
   var d = {{ genre: "commande", mode: mode, retrait: f.jour.value + " " + f.moment.value,
    adresse: liv ? (f.lieu.value + " — " + f.adresse.value.trim() + " (" + f.quartier.value.trim() + ")") : "",
    paiement: pp ? "PayPal — lien à envoyer" : (liv ? "À la livraison" : "Au retrait"),
    nom: f.nom.value.trim(), tel: f.tel.value.trim(), email: f.email.value.trim(), note: f.note.value.trim(),
    lignes: lignes().map(function (p) {{ return {{ pid: p.id, nom: p.nom, qte: panier[p.id], prix: p.prix }}; }}) }};
   try {{
    await S.demande(d);
    var recap = d.lignes.map(function (l) {{ return l.qte + " × " + esc(l.nom); }}).join("<br>");
    panier = {{}}; garder(); compteur(); rendreQte();
    fini = '<div class="ok"><p class="caps" style="color:var(--bdx)">' + L("Commande envoyée", "Order sent") + "</p><h3 style=\\"margin-top:12px\\">" + L("Merci, " + esc(d.nom) + " !", "Thank you, " + esc(d.nom) + "!") + "</h3>" +
     "<p>" + L("La cave vous confirme très vite par téléphone ou WhatsApp : disponibilité, créneau et total.", "The shop will confirm shortly by phone or WhatsApp: availability, time slot and total.") +
     (pp ? " " + L("Le lien de paiement PayPal suivra.", "The PayPal payment link will follow.") : "") + "</p>" +
     '<p style="color:var(--encre)">' + recap + "</p>" +
     '<p>' + (liv ? L("Livraison", "Delivery") : L("Retrait", "Pick-up")) + " · " + esc(d.retrait) + (liv ? "<br>" + esc(d.adresse) : "") + "</p>" +
     '<div class="actions"><a class="btn" style="color:var(--bdx)" href="tel:+' + TEL + '">' + L("Appeler la cave", "Call the shop") + "</a></div></div>";
    tiroir();
   }} catch (e) {{ btn.disabled = false; alert(lg() === "en" ? "Sending failed. Please call us, thank you!" : "Envoi impossible pour le moment. Appelez-nous, merci !"); }}
  }};
 }}

 /* Compte pro → WhatsApp à Franck */
 $("#f-pro").onsubmit = function (ev) {{
  ev.preventDefault(); var f = ev.target;
  var m = "Bonjour Franck, je souhaite ouvrir un compte pro chez La Fayette Wine Shop.\\nÉtablissement : " + f.etab.value.trim() + "\\nNom : " + f.nom.value.trim() + "\\nTéléphone : " + f.tel.value.trim() + (f.besoin.value.trim() ? "\\nBesoins : " + f.besoin.value.trim() : "");
  window.open("https://wa.me/" + TEL + "?text=" + encodeURIComponent(m), "_blank", "noopener");
 }};

 /* Apparitions */
 var cibles = $$("[data-rv]");
 if ("IntersectionObserver" in window) {{
  var io = new IntersectionObserver(function (es) {{ es.forEach(function (e) {{ if (e.isIntersecting) {{ e.target.classList.add("in"); io.unobserve(e.target); }} }}); }}, {{ rootMargin: "0px 0px -8% 0px" }});
  cibles.forEach(function (c) {{ io.observe(c); }});
 }} else cibles.forEach(function (c) {{ c.classList.add("in"); }});

 var l; try {{ l = localStorage.getItem(CLE); }} catch (e) {{}}
 if (l !== "fr" && l !== "en") l = (navigator.language || "fr").slice(0, 2) === "fr" ? "fr" : "en";
 choisir(l);
 compteur();
 S.publique().then(function (p) {{
  prods = (p.produits || []).filter(function (x) {{ return x.dispo; }});
  for (var k in panier) if (!prods.some(function (x) {{ return x.id === k; }})) delete panier[k];
  garder(); compteur(); rendre();
 }}).catch(function () {{}});
}})();
</script>
</body>
</html>
"""
