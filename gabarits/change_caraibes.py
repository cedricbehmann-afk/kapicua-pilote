# Change Caraïbes — site une page, dans la direction artistique de Kapicua et d'Encárgalo (09/12/2026, demande de Cédric :
# « même si c'est une page simple, un rendu premium, aux couleurs de son entreprise »).
# Ivoire, encre, bleu marine de l'enseigne, or ; Cormorant Garamond + Inter ; filets d'un pixel ; mot-marque en capitales espacées.
# Informations confirmées par M. Majorel (e-mails des 08 et 09/12/2026). Rien d'inventé : pas de taux, pas de prix.
# Pas de réservation de devises (demande du commerce) : les clients appellent. Pas d'espace de gestion (offre Instagram + site une page).
# Photos prises sur place le 09/12/2026, retouchées (photos/change-caraibes/, plaques et passants floutés).
import html
import json
import re

LANGS = ("fr", "en", "es", "pt")
NOMS = ("Français", "English", "Español", "Português")


def fr_typo(x):
    """Espaces fines insécables avant : ; ? ! » en français (pas dans les URL ni les heures)."""
    return re.sub(r" ([:;?!»])", " \\1", x).replace("« ", "« ")


def apos(x):
    """Apostrophe typographique, hors balises."""
    return re.sub(r"'(?![^<]*>)", "’", x)


def t(*v):
    """Texte en 4 langues : t(fr, en, es, pt)."""
    assert len(v) == 4, v
    v = (fr_typo(apos(v[0])),) + tuple(apos(x) for x in v[1:])
    return "".join(f'<span lang="{l}">{x}</span>' for l, x in zip(LANGS, v))


FLECHE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15M14 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.4"/></svg>'


def page(s):
    tel = s["tel_e164"]
    maps = s["maps"]
    mail = s["email"]

    services = [
        (t("Change de devises", "Currency exchange", "Cambio de divisas", "Câmbio de moedas"),
         t("Achat et vente de devises au guichet : dollars américains, livres sterling et autres devises.",
           "Buy and sell currency at the counter: US dollars, pounds sterling and other currencies.",
           "Compra y venta de divisas en ventanilla: dólares estadounidenses, libras esterlinas y otras divisas.",
           "Compra e venda de moedas no balcão: dólares americanos, libras esterlinas e outras moedas.")),
        (t("Montants importants", "Large amounts", "Importes elevados", "Montantes elevados"),
         t("Pour les montants importants, un meilleur cours. Appelez-nous et expliquez-nous votre opération.",
           "Get more money for large amounts. Call us and tell us what you need.",
           "Para importes elevados, un mejor tipo de cambio. Llámenos y explíquenos su operación.",
           "Para montantes elevados, uma taxa melhor. Ligue-nos e explique-nos a sua operação.")),
        (t("Transferts d'argent", "Money transfers", "Envíos de dinero", "Transferências de dinheiro"),
         t("Transfert d'argent immédiat dans le monde, vers des personnes physiques et des comptes bancaires, avec Western Union, MoneyGram et Global Transfert.",
           "Instant money transfers worldwide, to individuals and to bank accounts, with Western Union, MoneyGram and Global Transfert.",
           "Envíos de dinero inmediatos a todo el mundo, a personas físicas y a cuentas bancarias, con Western Union, MoneyGram y Global Transfert.",
           "Transferências de dinheiro imediatas para todo o mundo, para pessoas singulares e contas bancárias, com Western Union, MoneyGram e Global Transfert.")),
        (t("Or & métaux précieux", "Gold & precious metals", "Oro y metales preciosos", "Ouro e metais preciosos"),
         t("Achat et vente d'or et de métaux précieux : lingots et pièces d'investissement.",
           "Buying and selling gold and precious metals: investment bars and coins.",
           "Compra y venta de oro y metales preciosos: lingotes y monedas de inversión.",
           "Compra e venda de ouro e metais preciosos: lingotes e moedas de investimento.")),
    ]
    serv_html = "".join(f'<li class="ligne" data-rv><h3>{h}</h3><p>{p}</p></li>' for h, p in services)

    jours = [
        (t("Lundi", "Monday", "Lunes", "Segunda-feira"), 1, "8h – 13h · 15h – 17h"),
        (t("Mardi", "Tuesday", "Martes", "Terça-feira"), 2, "8h – 13h · 15h – 17h"),
        (t("Mercredi", "Wednesday", "Miércoles", "Quarta-feira"), 3, "8h – 13h"),
        (t("Jeudi", "Thursday", "Jueves", "Quinta-feira"), 4, "8h – 13h · 15h – 17h"),
        (t("Vendredi", "Friday", "Viernes", "Sexta-feira"), 5, "8h – 13h · 15h – 17h"),
        (t("Samedi", "Saturday", "Sábado", "Sábado"), 6, "8h – 12h"),
        (t("Dimanche", "Sunday", "Domingo", "Domingo"), 0, None),
    ]
    ferme = t("Fermé", "Closed", "Cerrado", "Fechado")
    heures = "".join(f'<tr data-j="{j}"><th>{nom}</th><td>{h if h else ferme}</td></tr>' for nom, j, h in jours)

    # Horaires réels, en minutes (statut « ouvert / fermé » en direct).
    planning = {1: [[480, 780], [900, 1020]], 2: [[480, 780], [900, 1020]], 3: [[480, 780]],
                4: [[480, 780], [900, 1020]], 5: [[480, 780], [900, 1020]], 6: [[480, 720]], 0: []}
    TX = {
        "ouvert": ["Ouvert", "Open", "Abierto", "Aberto"],
        "ferme_now": ["Fermé", "Closed", "Cerrado", "Fechado"],
        "jusqua": ["jusqu’à", "until", "hasta las", "até às"],
        "reouv": ["réouverture", "reopens", "reabre", "reabre"],
        "auj": ["aujourd’hui", "today", "hoy", "hoje"],
        "dem": ["demain", "tomorrow", "mañana", "amanhã"],
        "jours": [["dimanche", "lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi"],
                  ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
                  ["domingo", "lunes", "martes", "miércoles", "jueves", "viernes", "sábado"],
                  ["domingo", "segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado"]],
        "a": ["à", "at", "a las", "às"],
    }
    langs = "".join(f'<button type="button" data-l="{l}" aria-label="{n}">{l.upper()}</button>' for l, n in zip(LANGS, NOMS))
    appeler = t("Appeler", "Call", "Llamar", "Ligar")
    itin = t("Itinéraire", "Directions", "Cómo llegar", "Direções")
    a = lambda x: html.escape(x, quote=True)

    return f"""<!DOCTYPE html>
<html lang="fr" data-lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{a(s['title'])}</title>
<meta name="description" content="{a(s['meta_desc'])}">
<meta name="robots" content="noindex,nofollow">
<meta name="theme-color" content="#14264A">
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
:root{{--ivoire:#F7F5F0;--sable:#EFEBE2;--encre:#111A2B;--gris:#5C6573;--marine:#14264A;--marine2:#0D1A35;--or:#B8902F;--or2:#D9B866;--trait:rgba(17,26,43,.14);--serif:'Cormorant Garamond',Georgia,serif;--sans:'Inter',system-ui,sans-serif;--ease:cubic-bezier(.2,.7,.2,1)}}
*{{box-sizing:border-box;margin:0;padding:0}}
html{{scroll-behavior:smooth;-webkit-text-size-adjust:100%}}
{" ".join(f"html[data-lang={l}] [lang]:not([lang={l}]):not(html){{display:none!important}}" for l in LANGS)}
body{{font:300 17px/1.7 var(--sans);color:var(--encre);background:var(--ivoire);-webkit-font-smoothing:antialiased}}
a{{color:inherit;text-decoration:none}}
img,svg{{display:block;max-width:100%}}
.wrap{{max-width:1240px;margin:0 auto;padding:0 40px}}
.caps{{font:500 10.5px/1.4 var(--sans);letter-spacing:.26em;text-transform:uppercase}}
h1,h2,h3{{font-family:var(--serif);font-weight:500;line-height:1.04;letter-spacing:-.01em}}
h1 em,h2 em{{font-style:italic;color:var(--or)}}
h2{{font-size:clamp(40px,5vw,64px)}}
.filet{{width:44px;height:1px;background:var(--or);margin:24px 0 0}}
.btn{{display:inline-flex;align-items:center;justify-content:center;gap:14px;height:52px;padding:0 28px;font:500 11px/1 var(--sans);letter-spacing:.22em;text-transform:uppercase;border:1px solid currentColor;transition:background .35s var(--ease),color .35s var(--ease)}}
.btn svg{{width:16px;height:16px;transition:transform .35s var(--ease)}}
.btn:hover svg{{transform:translateX(4px)}}
.btn.plein{{background:var(--marine);border-color:var(--marine);color:#fff}}
.btn.plein:hover{{background:var(--marine2)}}
.btn.clair{{background:#fff;border-color:#fff;color:var(--marine)}}
.btn.clair:hover{{background:var(--ivoire)}}
.btn.ligne-c{{color:#fff;border-color:rgba(255,255,255,.6)}}
.btn.ligne-c:hover{{background:rgba(255,255,255,.1)}}

/* Bandeau, entête */
.bandeau{{background:var(--marine);color:rgba(255,255,255,.8)}}
.bandeau .wrap{{display:flex;justify-content:space-between;align-items:center;height:36px}}
.statut{{display:inline-flex;align-items:center;gap:9px}}
.statut i{{width:6px;height:6px;border-radius:50%;background:#8C95A3}}
.statut.on i{{background:#6FCB98}}
.langues{{display:flex;gap:16px}}
.langues button{{background:none;border:0;color:rgba(255,255,255,.62);font:500 10.5px/1 var(--sans);letter-spacing:.2em;cursor:pointer;padding:6px 0;border-bottom:1px solid transparent}}
.langues button.on{{color:#fff;border-bottom-color:var(--or2)}}
header.nav{{position:sticky;top:0;z-index:40;background:rgba(247,245,240,.94);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border-bottom:1px solid var(--trait)}}
header.nav .wrap{{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;height:84px}}
nav.liens{{display:flex;gap:30px}}
nav.liens a,.droite a{{opacity:.85;transition:opacity .3s}}
nav.liens a:hover,.droite a:hover{{opacity:1}}
.marque{{text-align:center;line-height:1}}
.marque b{{display:block;font:500 24px/1 var(--serif);letter-spacing:.3em;text-transform:uppercase;padding-left:.3em}}
.marque small{{display:block;margin-top:9px;color:var(--gris)}}
.droite{{display:flex;justify-content:flex-end;gap:26px}}

/* Héros plein cadre */
.heros{{position:relative;min-height:min(82vh,760px);display:flex;align-items:flex-end;color:#fff;overflow:hidden;background:var(--marine2)}}
.heros img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:28% 40%;transform:scale(1.04);animation:zoom 2.4s var(--ease) forwards}}
@keyframes zoom{{to{{transform:scale(1)}}}}
.heros::after{{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(13,26,53,.93) 0%,rgba(13,26,53,.84) 40%,rgba(13,26,53,.3) 72%,rgba(13,26,53,.08) 100%),linear-gradient(0deg,rgba(13,26,53,.5),rgba(13,26,53,0) 45%)}}
.heros .wrap{{position:relative;z-index:1;width:100%;padding-top:120px;padding-bottom:76px}}
.heros .caps{{color:var(--or2)}}
.heros .caps .pt{{font-style:normal}}.heros .caps .an{{white-space:nowrap}}
.heros h1{{font-size:clamp(54px,7.6vw,112px);margin-top:22px;max-width:780px}}
.heros h1 em{{color:var(--or2)}}
.heros .intro{{max-width:520px;margin-top:24px;font-size:18px;color:rgba(255,255,255,.84)}}
.devise{{margin-top:26px;font:italic 500 clamp(22px,2.2vw,27px)/1.3 var(--serif);color:#fff}}
.devise small{{display:block;margin-top:6px;font:300 13px/1.5 var(--sans);font-style:normal;color:rgba(255,255,255,.66)}}
html[data-lang=en] .devise small{{display:none}}
.actions{{display:flex;flex-wrap:wrap;gap:12px;margin-top:36px}}

/* Réseaux de transfert */
.reseaux{{background:#fff;border-bottom:1px solid var(--trait)}}
.reseaux .wrap{{display:flex;align-items:center;justify-content:space-between;gap:40px;padding-top:30px;padding-bottom:30px}}
.reseaux .caps{{color:var(--gris);max-width:240px}}
.logos{{display:flex;align-items:center;gap:56px}}
.logos img{{height:38px;width:auto}}
.logos img.gt{{height:34px}}

/* Bande de faits */
.faits{{border-bottom:1px solid var(--trait);background:#fff}}
.faits .wrap{{display:grid;grid-template-columns:repeat(3,1fr)}}
.fait{{padding:28px 30px 30px 0}}
.fait+.fait{{padding-left:30px;border-left:1px solid var(--trait)}}
.fait .caps{{color:var(--gris)}}
.fait b{{display:block;margin-top:10px;font:500 22px/1.25 var(--serif)}}

/* Sections */
section.bloc{{padding:130px 0}}
.maison .wrap{{display:grid;grid-template-columns:1fr 1fr;gap:90px;align-items:center}}
.maison .lead{{font:italic 500 clamp(24px,2.4vw,30px)/1.4 var(--serif);margin-top:34px}}
.maison p.txt{{color:var(--gris);margin-top:20px;max-width:520px}}
.maison figure img{{width:100%;aspect-ratio:4/5;height:auto;object-fit:cover}}
.legende{{margin-top:12px;color:var(--gris)}}
.services{{background:var(--sable)}}
.services .tete{{display:flex;justify-content:space-between;align-items:flex-end;gap:40px}}
ul.liste{{list-style:none;margin-top:70px;border-top:1px solid var(--encre)}}
.ligne{{display:grid;grid-template-columns:1fr 1fr;gap:40px;padding:34px 0;border-bottom:1px solid var(--trait)}}
.ligne h3{{font-size:clamp(28px,2.8vw,36px)}}
.ligne p{{color:var(--gris);max-width:500px;padding-top:6px}}

.orbloc{{background:#fff}}
.orbloc .wrap{{display:grid;grid-template-columns:1fr 1fr;gap:80px;align-items:start}}
.orbloc figure img{{width:100%;height:auto;aspect-ratio:4/3;object-fit:cover}}
.orbloc p.txt{{color:var(--gris);margin-top:26px;max-width:520px}}
.poids{{display:grid;grid-template-columns:repeat(4,1fr);margin-top:34px;border-top:1px solid var(--encre)}}
.poids span{{padding:16px 0;border-bottom:1px solid var(--trait);font:500 24px/1 var(--serif);text-align:center}}
.poids span+span{{border-left:1px solid var(--trait)}}
.poids span:nth-child(4n+1){{border-left:0}}
.orbloc .note{{margin-top:18px;font-size:14px;color:var(--gris)}}
.orbloc img.saamp{{margin-top:28px;width:100%;height:auto;aspect-ratio:auto;object-fit:contain;border:1px solid var(--trait)}}
.montants{{background:var(--marine);color:#fff;text-align:center}}
.montants .caps{{color:var(--or2)}}
.montants h2{{font-size:clamp(46px,6.4vw,92px);margin-top:26px}}
.montants h2 em{{color:var(--or2)}}
.montants p{{max-width:560px;margin:26px auto 0;color:rgba(255,255,255,.78)}}
.montants .actions{{justify-content:center}}

.galerie .grille{{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:60px}}
.galerie img{{width:100%;aspect-ratio:4/3;height:auto;object-fit:cover}}

.acces{{border-top:1px solid var(--trait)}}
.acces .wrap{{display:grid;grid-template-columns:1.1fr .9fr;gap:90px}}
table.h{{width:100%;border-collapse:collapse;margin-top:44px;border-top:1px solid var(--encre)}}
table.h th,table.h td{{padding:16px 0;border-bottom:1px solid var(--trait);font-weight:300;text-align:left}}
table.h td{{text-align:right;font-variant-numeric:tabular-nums}}
table.h tr.auj th,table.h tr.auj td{{font-weight:500}}
table.h tr.auj th::after{{content:"";display:inline-block;width:5px;height:5px;border-radius:50%;background:var(--or);margin-left:12px;vertical-align:middle}}
.carte{{border:1px solid var(--trait);background:#fff;padding:48px;align-self:start}}
.carte h3{{font-size:38px;margin-top:16px}}
.carte address{{font-style:normal;margin-top:20px}}
.carte .repere{{margin-top:14px;color:var(--gris)}}
.carte dl{{margin-top:28px;border-top:1px solid var(--trait)}}
.carte dl div{{display:flex;justify-content:space-between;gap:20px;padding:14px 0;border-bottom:1px solid var(--trait)}}
.carte dt{{color:var(--gris)}}
.carte dd a{{border-bottom:1px solid var(--or)}}
.carte .actions{{margin-top:32px}}

footer{{background:var(--marine2);color:rgba(255,255,255,.62);padding:80px 0 110px;font-size:13px}}
footer .wrap{{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:30px}}
footer .marque{{text-align:left}}
footer .marque b{{color:#fff}}
footer .marque small{{color:var(--or2)}}
.appel{{display:none}}

.js [data-rv]{{opacity:0;transform:translateY(24px);transition:opacity 1.1s var(--ease),transform 1.1s var(--ease);transition-delay:var(--d,0s)}}
.js [data-rv].in{{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){{.js [data-rv]{{opacity:1;transform:none;transition:none}}.heros img{{animation:none;transform:none}}}}

@media (max-width:980px){{
 nav.liens{{display:none}}
 header.nav .wrap{{grid-template-columns:auto 1fr;height:70px}}
 .marque{{text-align:left}}
 .maison .wrap,.acces .wrap{{grid-template-columns:1fr;gap:56px}}
 .services .tete{{display:block}}
}}
@media (max-width:700px){{
 body{{font-size:16px}}
 .wrap{{padding:0 22px}}
 .marque b{{font-size:17px;letter-spacing:.2em}}
 .marque small{{display:none}}
 .droite .num{{display:none}}
 .heros{{min-height:88vh}}
 .heros .caps .pt{{display:none}}.heros .caps .an{{display:block;margin-top:6px}}
 .heros img{{object-position:22% 40%}}
 .heros::after{{background:linear-gradient(0deg,rgba(13,26,53,.96) 0%,rgba(13,26,53,.88) 62%,rgba(13,26,53,.5) 100%)}}
 .heros .wrap{{padding-bottom:48px}}
 .heros .actions .btn{{flex:1 1 100%}}
 .reseaux .wrap{{flex-direction:column;align-items:flex-start;gap:18px}}
 .logos{{gap:26px;flex-wrap:wrap}}
 .logos img{{height:28px}}
 .logos img.gt{{height:26px}}
 .faits .wrap{{grid-template-columns:1fr}}
 .fait,.fait+.fait{{padding:22px 0;border-left:0}}
 .fait+.fait{{border-top:1px solid var(--trait)}}
 section.bloc{{padding:90px 0}}
 .ligne{{grid-template-columns:1fr;gap:10px;padding:28px 0}}
 .galerie .grille{{grid-template-columns:1fr}}
 .orbloc .wrap{{grid-template-columns:1fr;gap:44px}}
 .poids span{{font-size:20px}}
 .carte{{padding:34px 24px}}
 .carte .actions .btn{{flex:1 1 100%}}
 .appel{{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:50;background:var(--marine);padding:10px 12px calc(10px + env(safe-area-inset-bottom));gap:10px}}
 .appel .btn{{flex:1;height:48px;padding:0 10px}}
}}
</style>
</head>
<body>
<div class="bandeau"><div class="wrap">
 <span class="statut caps" id="statut"><i></i><span id="statut-t">&nbsp;</span></span>
 <div class="langues" id="langues" role="group" aria-label="Langue / Language">{langs}</div>
</div></div>
<header class="nav"><div class="wrap">
 <nav class="liens caps">
  <a href="#services">{t("Services", "Services", "Servicios", "Serviços")}</a>
  <a href="#montants">{t("Gros montants", "Large amounts", "Grandes importes", "Grandes montantes")}</a>
  <a href="#acces">{t("Horaires & accès", "Hours & directions", "Horario y acceso", "Horário e acesso")}</a>
 </nav>
 <a class="marque" href="#top"><b>Change Caraïbes</b><small class="caps">Gustavia · Saint-Barthélemy</small></a>
 <div class="droite caps"><a class="num" href="tel:{tel}">05 90 27 57 57</a><a href="tel:{tel}">{appeler}</a></div>
</div></header>

<main id="top">
<section class="heros">
 <img src="photos/hero.jpg" width="2000" height="1087" alt="{a("La façade de Change Caraïbes, rue de la République à Gustavia")}">
 <div class="wrap">
  <p class="caps" data-rv>{t("Bureau de change · Gustavia<i class=\"pt\"> · </i><span class=\"an\">Depuis 1995</span>", "Currency exchange · Gustavia<i class=\"pt\"> · </i><span class=\"an\">Since 1995</span>", "Casa de cambio · Gustavia<i class=\"pt\"> · </i><span class=\"an\">Desde 1995</span>", "Casa de câmbio · Gustavia<i class=\"pt\"> · </i><span class=\"an\">Desde 1995</span>")}</p>
  <h1 data-rv style="--d:.1s">{t("Devises, transferts<br><em>&amp; or.</em>", "Currency, transfers<br><em>&amp; gold.</em>", "Divisas, envíos<br><em>y oro.</em>", "Moedas, transferências<br><em>e ouro.</em>")}</h1>
  <p class="intro" data-rv style="--d:.2s">{t(
      "Au cœur de Gustavia, une agence indépendante pour changer vos devises, envoyer de l'argent partout dans le monde, acheter ou vendre de l'or.",
      "In the heart of Gustavia, an independent office to exchange currency, send money worldwide, and buy or sell gold.",
      "En el corazón de Gustavia, una agencia independiente para cambiar divisas, enviar dinero a todo el mundo y comprar o vender oro.",
      "No coração de Gustavia, uma agência independente para trocar moeda, enviar dinheiro para todo o mundo e comprar ou vender ouro.")}</p>
  <p class="devise" data-rv style="--d:.25s">« Get more money for large amounts »<small>{t("Un meilleur cours pour les montants importants", "", "Un mejor tipo de cambio para importes elevados", "Uma taxa melhor para montantes elevados")}</small></p>
  <div class="actions" data-rv style="--d:.3s">
   <a class="btn clair" href="tel:{tel}">05 90 27 57 57</a>
   <a class="btn ligne-c" href="#acces">{t("Horaires & accès", "Hours & directions", "Horario y acceso", "Horário e acesso")} {FLECHE}</a>
  </div>
 </div>
</section>

<div class="reseaux"><div class="wrap">
 <span class="caps">{t("Transferts d'argent immédiats, partout dans le monde, avec", "Instant money transfers worldwide with", "Envíos de dinero inmediatos a todo el mundo con", "Transferências imediatas para todo o mundo com")}</span>
 <div class="logos"><img src="photos/western-union.png" width="1134" height="269" alt="Western Union"><img src="photos/moneygram.png" width="899" height="214" alt="MoneyGram"><img class="gt" src="photos/global-transfert.png" width="946" height="170" alt="Global Transfert"></div>
</div></div>

<div class="faits"><div class="wrap">
 <div class="fait"><span class="caps">{t("Transferts d'argent", "Money transfers", "Envíos de dinero", "Transferências")}</span><b>{t("Vers personnes physiques & comptes bancaires", "To individuals & bank accounts", "A personas físicas y cuentas bancarias", "Para pessoas singulares e contas bancárias")}</b></div>
 <div class="fait"><span class="caps">{t("Métaux précieux", "Precious metals", "Metales preciosos", "Metais preciosos")}</span><b>{t("Lingots & pièces d'investissement", "Investment bars & coins", "Lingotes y monedas de inversión", "Lingotes e moedas de investimento")}</b></div>
 <div class="fait"><span class="caps">{t("Adresse", "Address", "Dirección", "Morada")}</span><b>10, rue de la République</b></div>
</div></div>

<section class="bloc maison"><div class="wrap">
 <div data-rv>
  <p class="caps">{t("La maison", "The house", "La casa", "A casa")}</p>
  <div class="filet"></div>
  <h2 style="margin-top:30px">{t("Une agence <em>locale</em> et indépendante", "A <em>local</em>, independent office", "Una agencia <em>local</em> e independiente", "Uma agência <em>local</em> e independente")}</h2>
  <p class="lead">{t(
      "Résidents comme visiteurs trouvent ici, au même guichet, le change, les transferts d'argent et l'or.",
      "Residents and visitors alike find currency exchange, money transfers and gold here, all at the same counter.",
      "Residentes y visitantes encuentran aquí, en la misma ventanilla, el cambio de divisas, los envíos de dinero y el oro.",
      "Residentes e visitantes encontram aqui, no mesmo balcão, o câmbio, as transferências de dinheiro e o ouro.")}</p>
  <p class="txt">{t(
      "Change Caraïbes est une agence autonome, au service de ses clients depuis 1995. Vous la trouverez au 10, rue de la République, à Gustavia. Un seul interlocuteur, sur place, pour toutes vos opérations.",
      "Change Caraïbes is an independent office that has been serving its customers since 1995. You will find it at 10 rue de la République in Gustavia. One point of contact, on site, for all your transactions.",
      "Change Caraïbes es una agencia independiente, al servicio de sus clientes desde 1995. La encontrará en el 10 de la rue de la République, en Gustavia. Un único interlocutor, en persona, para todas sus operaciones.",
      "A Change Caraïbes é uma agência independente, ao serviço dos seus clientes desde 1995. Encontra-a no n.º 10 da rue de la République, em Gustavia. Um único interlocutor, no local, para todas as suas operações.")}</p>
 </div>
 <figure data-rv style="--d:.12s"><img src="photos/porte.jpg" width="1080" height="1350" loading="lazy" alt="{a("L'entrée de Change Caraïbes, au 10 rue de la République")}"><figcaption class="caps legende">{t("La porte bleue, au n° 10", "The blue door, at no. 10", "La puerta azul, en el n.º 10", "A porta azul, no n.º 10")}</figcaption></figure>
</div></section>

<section class="bloc services" id="services"><div class="wrap">
 <div class="tete" data-rv>
  <div><p class="caps">{t("Nos services", "Our services", "Nuestros servicios", "Os nossos serviços")}</p><div class="filet"></div>
  <h2 style="margin-top:30px">{t("Tout au <em>même guichet</em>", "All at <em>one counter</em>", "Todo en la <em>misma ventanilla</em>", "Tudo no <em>mesmo balcão</em>")}</h2></div>
 </div>
 <ul class="liste">{serv_html}</ul>
</div></section>

<section class="bloc orbloc" id="or"><div class="wrap">
 <figure data-rv><img src="photos/pieces.jpg" width="1179" height="646" loading="lazy" alt="{a("Pièces d'or et d'argent")}"><figcaption class="caps legende">{t("Pièces d'investissement", "Investment coins", "Monedas de inversión", "Moedas de investimento")}</figcaption>  <img class="saamp" src="photos/lingots-saamp.jpg" width="1179" height="724" loading="lazy" alt="{a("Lingots SAAMP d'or d'investissement : 5 g, 10 g, 1 oz, 50 g et 100 g")}"><figcaption class="caps legende">{t("Lingots SAAMP certifiés", "Certified SAAMP bars", "Lingotes SAAMP certificados", "Lingotes SAAMP certificados")}</figcaption></figure>
 <div data-rv style="--d:.12s">
  <p class="caps">{t("Or d'investissement", "Investment gold", "Oro de inversión", "Ouro de investimento")}</p><div class="filet"></div>
  <h2 style="margin-top:30px">{t("Lingots <em>&amp; pièces</em>", "Bars <em>&amp; coins</em>", "Lingotes <em>y monedas</em>", "Lingotes <em>e moedas</em>")}</h2>
  <p class="txt">{t("Achat et vente d'or au guichet : lingots SAAMP d'or fin 999,9, or garanti 100 % français, et pièces d'investissement.",
                    "Gold bought and sold at the counter: SAAMP bars in 999.9 fine gold, guaranteed 100% French gold, and investment coins.",
                    "Compra y venta de oro en ventanilla: lingotes SAAMP de oro fino 999,9, oro garantizado 100 % francés, y monedas de inversión.",
                    "Compra e venda de ouro no balcão: lingotes SAAMP de ouro fino 999,9, ouro garantido 100 % francês, e moedas de investimento.")}</p>
  <div class="poids"><span>5 g</span><span>10 g</span><span>1 oz</span><span>50 g</span><span>100 g</span><span>250 g</span><span>500 g</span><span>1 kg</span></div>
  <p class="note">{t("Le cours de l'or varie chaque jour : appelez-nous pour le prix et la disponibilité.", "Gold prices change daily: call us for prices and availability.", "El precio del oro varía cada día: llámenos para el precio y la disponibilidad.", "O preço do ouro varia todos os dias: ligue-nos para saber o preço e a disponibilidade.")}</p>
 </div>
</div></section>

<section class="bloc montants" id="montants"><div class="wrap" data-rv>
 <p class="caps">{t("Montants importants", "Large amounts", "Importes elevados", "Montantes elevados")}</p>
 <h2><em>Get more money</em><br>for large amounts</h2>
 <p>{t("Le cours varie en permanence : appelez-nous et expliquez-nous exactement ce que vous voulez faire. Plus le montant est important, meilleur est le cours.",
       "Exchange rates change all the time: call us and tell us exactly what you want to do. The larger the amount, the better the rate.",
       "El tipo de cambio varía constantemente: llámenos y explíquenos exactamente lo que desea hacer. Cuanto mayor es el importe, mejor es el tipo.",
       "A taxa de câmbio varia constantemente: ligue-nos e explique-nos exatamente o que pretende fazer. Quanto maior o montante, melhor a taxa.")}</p>
 <div class="actions"><a class="btn clair" href="tel:{tel}">05 90 27 57 57</a><a class="btn ligne-c" href="mailto:{mail}">{t("Écrire", "Email us", "Escribir", "Escrever")} {FLECHE}</a></div>
</div></section>

<section class="bloc galerie"><div class="wrap">
 <div data-rv><p class="caps">{t("Sur place", "On site", "En persona", "No local")}</p><div class="filet"></div>
 <h2 style="margin-top:30px">{t("Rue de la République, <em>au cœur de Gustavia</em>", "Rue de la République, <em>in the heart of Gustavia</em>", "Rue de la République, <em>en el corazón de Gustavia</em>", "Rue de la République, <em>no coração de Gustavia</em>")}</h2></div>
 <div class="grille">
  <figure data-rv><img src="photos/or.jpg" width="1250" height="937" loading="lazy" alt="{a("Panneau : or, lingots et pièces d'investissement, achat et vente")}"><figcaption class="caps legende">{t("Or · lingots & pièces", "Gold · bars & coins", "Oro · lingotes y monedas", "Ouro · lingotes e moedas")}</figcaption></figure>
  <figure data-rv style="--d:.1s"><img src="photos/panneau.jpg" width="1300" height="975" loading="lazy" alt="{a("Panneau Change Caraïbes et Western Union")}"><figcaption class="caps legende">{t("Transferts · Western Union", "Transfers · Western Union", "Envíos · Western Union", "Transferências · Western Union")}</figcaption></figure>
 </div>
</div></section>

<section class="bloc acces" id="acces"><div class="wrap">
 <div data-rv>
  <p class="caps">{t("Horaires", "Opening hours", "Horario", "Horário")}</p><div class="filet"></div>
  <h2 style="margin-top:30px">{t("Nous <em>rendre visite</em>", "Visit <em>us</em>", "<em>Visítenos</em>", "<em>Visite-nos</em>")}</h2>
  <table class="h"><tbody>{heures}</tbody></table>
 </div>
 <div class="carte" data-rv style="--d:.12s">
  <p class="caps" style="color:var(--or)">{t("Nous trouver", "Find us", "Dónde estamos", "Onde estamos")}</p>
  <h3>Change Caraïbes</h3>
  <address>10, rue de la République<br>97133 Gustavia, Saint-Barthélemy</address>
  <p class="repere">{t("La porte bleue « Change Caraïbes », à côté de Creed.", "The blue “Change Caraïbes” door, next to Creed.", "La puerta azul «Change Caraïbes», al lado de Creed.", "A porta azul «Change Caraïbes», ao lado da Creed.")}</p>
  <dl>
   <div><dt>{t("Téléphone", "Phone", "Teléfono", "Telefone")}</dt><dd><a href="tel:{tel}">05 90 27 57 57</a></dd></div>
   <div><dt>E-mail</dt><dd><a href="mailto:{mail}">{mail}</a></dd></div>
  </dl>
  <div class="actions">
   <a class="btn plein" href="tel:{tel}">{appeler}</a>
   <a class="btn" style="color:var(--marine)" href="{maps}" target="_blank" rel="noopener">{itin} {FLECHE}</a>
  </div>
 </div>
</div></section>
</main>

<footer><div class="wrap">
 <div><a class="marque" href="#top"><b>Change Caraïbes</b><small class="caps">Gustavia · Saint-Barthélemy</small></a>
  <p style="margin-top:26px">© 2026 Change Caraïbes · 10, rue de la République, Gustavia</p></div>
 <span>{t("Site réalisé par Kapicua", "Website by Kapicua", "Sitio realizado por Kapicua", "Site criado pela Kapicua")}</span>
</div></footer>
<div class="appel">
 <a class="btn clair" href="tel:{tel}">{appeler}</a>
 <a class="btn ligne-c" href="{maps}" target="_blank" rel="noopener">{itin}</a>
</div>

<script>document.documentElement.classList.add("js");</script>
<script>
(function () {{
 var H = document.documentElement, LG = ["fr", "en", "es", "pt"], TX = {json.dumps(TX, ensure_ascii=False)};
 var PLAN = {json.dumps(planning)};
 function $(s) {{ return document.querySelector(s); }}
 function li() {{ return LG.indexOf(H.getAttribute("data-lang")); }}
 function tx(k) {{ return TX[k][li()]; }}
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
