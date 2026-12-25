# Gabarit « wafla » (20/12/2026) — WAFLA, oasis de Siwa (Égypte) : deux bungalows identiques et une maison
# d'une chambre, indépendants, autour d'une piscine commune. Direction artistique « atelier » (Kapicua / Encárgalo)
# en trois langues : français, anglais et arabe (mise en page de droite à gauche, police arabe dédiée).
# Tarifs jamais affichés (choix de Cédric, 25/12/2026) : ils servent seulement au calcul du total une fois les dates choisies.
# Tarifs, capacités, horaires, annulation et coordonnées : donnés par Valérie (12/2026). La demande arrive dans « Réservations » de l'espace de gestion.
import html
import json
import re

LANGS = ("fr", "en", "ar")
NOMS = (("FR", "Français"), ("EN", "English"), ("عربي", "العربية"))


def fr_typo(x):
    return re.sub(r" ([:;?!»])", "\u202f\\1", x).replace("« ", "«\u202f")


def apos(x):
    return re.sub(r"'(?![^<]*>)", "\u2019", x)


def t(*v):
    if len(v) == 1:
        v = v[0]
    assert len(v) == 3, v
    v = (fr_typo(apos(v[0])), apos(v[1]), v[2])
    return "".join(f'<span lang="{l}">{x}</span>' for l, x in zip(LANGS, v))


def signe(cls="signe", trait="currentColor"):
    """Monogramme WAFLA : une porte en arc de l'architecture de Siwa, le soleil dedans, la dune au pied."""
    return (f'<svg class="{cls}" viewBox="0 0 64 64" fill="none" stroke="{trait}" stroke-width="1.6" aria-hidden="true">'
            '<path d="M14 56V28a18 18 0 0 1 36 0v28"/><circle cx="32" cy="30" r="6.5"/>'
            '<path d="M14 49c6-4.5 12-4.5 18-1.5s12 3 18-1.5"/><path d="M8 56h48"/></svg>')


PERS = (("1 personne", "1 guest", "شخص واحد"), ("2 personnes", "2 guests", "شخصان"), ("3 personnes", "3 guests", "3 أشخاص"))


def page(s):
    W = s["wafla"]
    acc = W["accent"]
    lat, lon = W["lat"], W["lon"]
    gmaps = f"https://www.google.com/maps/search/?api=1&query={lat},{lon}"
    langs = "".join(f'<button type="button" data-l="{l}" aria-label="{n}">{c}</button>' for l, (c, n) in zip(LANGS, NOMS))

    logts = "".join(f"""<li class="logt" data-rv>
  <figure class="ph-logt"><img src="{L['photo']}" alt="" loading="lazy" referrerpolicy="no-referrer"><span class="num">{i + 1:02d}</span></figure>
  <div><h3>{t(L['nom'])}</h3><p>{t(L['desc'])}</p></div>
  <div class="logt-pied"><span class="caps muet">{t(L['detail'])}</span>
   <a class="btn vide" href="#reserver" data-logt="{i}">{t("Réserver", "Book", "احجز")}<span class="fl"></span></a></div>
 </li>""" for i, L in enumerate(W["logements"]))

    oasis = "".join(f'<li class="ligne" data-rv><h3>{t(h)}</h3><p>{t(x)}</p></li>' for h, x in W["oasis"])
    romains = ("I", "II", "III")
    etapes = "".join(f'<li><span class="rom">{romains[i]}</span>{t(e)}</li>' for i, e in enumerate(W["etapes"]))
    LOGTS = [list(L["nom"]) for L in W["logements"]]
    PRIX = [L["prix"] for L in W["logements"]]
    galerie = "".join(f'<figure data-rv><img src="{x}" alt="" loading="lazy" referrerpolicy="no-referrer"></figure>' for x in W["galerie"])
    A = W["avis"]
    scores = "".join(f'<div class="score"><span class="caps">{t(n)}</span><b>{v}</b><span class="barre-n"><i style="width:{float(v.replace(",", ".")) * 10:.0f}%"></i></span></div>' for n, v in A["scores"])
    citations = "".join(
        f'<figure class="citation" data-rv data-src="{c["lang"]}" style="margin:0">'
        f'<blockquote class="orig" dir="ltr">{html.escape(c["texte"])}</blockquote>'
        + "".join(f'<blockquote class="trad" lang="{l}" hidden>{html.escape(x)}</blockquote>' for l, x in zip(LANGS, c["tr"]))
        + f'<p class="caps muet">{html.escape(c["nom"])} · {t(c["pays"])} · {t(c["date"])}</p>'
        f'<button type="button" class="trad-btn caps">{t("Traduire", "Translate", "ترجمة")}</button>'
        f'<button type="button" class="orig-btn caps" hidden>{t("Voir l’original", "See original", "النص الأصلي")}</button></figure>'
        for c in A["citations"])

    TX = {
        "ok_t": ["Demande envoyée.", "Request sent.", "تم إرسال طلبكم."],
        "ok_p": ["Nous vous confirmons la disponibilité par WhatsApp ou par e-mail, avec les coordonnées pour le virement.",
                 "We'll confirm availability by WhatsApp or email, with the bank transfer details.",
                 "سنؤكد لكم التوفر عبر واتساب أو البريد الإلكتروني، مع بيانات التحويل المصرفي."],
        "err": ["Envoi impossible pour le moment. Réessayez dans un instant.", "Couldn't send right now. Please try again in a moment.",
                "تعذّر الإرسال حاليًا. يُرجى المحاولة بعد قليل."],
        "nuit": [["nuit", "nuits"], ["night", "nights"], ["ليلة", "ليالٍ"]],
        "dates": ["Choisissez vos dates d'arrivée et de départ.", "Choose your arrival and departure dates.", "اختاروا تاريخَي الوصول والمغادرة."],
        "ordre": ["La date de départ doit suivre la date d'arrivée.", "Departure must be after arrival.", "يجب أن يكون تاريخ المغادرة بعد تاريخ الوصول."],
        "sejour": ["Votre séjour", "Your stay", "إقامتكم"],
    }

    return f"""<!DOCTYPE html>
<html lang="fr" dir="ltr">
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
@font-face{{font-family:Naskh;font-weight:400;font-display:swap;src:url(/fonts-ar/noto-naskh-arabic-arabic-400-normal.woff2) format('woff2')}}
@font-face{{font-family:Naskh;font-weight:600;font-display:swap;src:url(/fonts-ar/noto-naskh-arabic-arabic-600-normal.woff2) format('woff2')}}
:root{{--ink:#15120f;--soft:#5b544c;--mute:#948a7f;--line:#e6ded2;--sable:#f5efe6;--paper:#fff;--acc:{acc};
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

/* Arabe : police Naskh, pas d'espacement entre lettres (il casserait les liaisons), pas d'italique */
html[lang=ar] body{{font-family:Naskh,"Geeza Pro","Noto Naskh Arabic",Tahoma,sans-serif;font-weight:400;font-size:18px;line-height:1.9}}
[lang=ar]{{font-family:Naskh,"Geeza Pro","Noto Naskh Arabic",Tahoma,sans-serif}}
html[lang=ar] .caps{{font-family:Naskh,Tahoma,sans-serif;font-size:13.5px;letter-spacing:0;text-transform:none;font-weight:600}}
html[lang=ar] h1,html[lang=ar] h2,html[lang=ar] h3{{font-family:Naskh,"Geeza Pro",serif;font-weight:600;line-height:1.35;letter-spacing:0}}
html[lang=ar] h1 em,html[lang=ar] h2 em{{font-style:normal;color:var(--acc)}}
html[lang=ar] .btn{{letter-spacing:0;font-size:14px;font-family:Naskh,Tahoma,sans-serif;font-weight:600}}
html[dir=rtl] .btn .fl{{transform:scaleX(-1)}}

/* Bandeau */
.strip{{background:var(--ink);color:#fff}}
.strip .w{{display:flex;justify-content:space-between;align-items:center;min-height:38px;gap:16px}}
.dispo{{display:inline-flex;align-items:center;gap:10px;color:#cfc8bf}}
.dispo i{{width:6px;height:6px;border-radius:50%;background:{acc};box-shadow:0 0 0 3px rgba(168,100,58,.25)}}
.langs{{display:flex;gap:18px}}
.langs button{{background:none;border:0;color:#9a9188;font:400 10.5px var(--sans);letter-spacing:.2em;padding:8px 0;border-bottom:1px solid transparent;transition:color .3s}}
.langs button[data-l=ar]{{font:600 14px Naskh,Tahoma,sans-serif;letter-spacing:0;padding:4px 0 5px}}
.langs button:hover{{color:#fff}}
.langs button[aria-pressed=true]{{color:#fff;border-bottom-color:#fff}}

/* En-tête */
header.tete{{position:sticky;top:0;z-index:30;background:rgba(255,255,255,.96);backdrop-filter:saturate(1.4) blur(10px);-webkit-backdrop-filter:saturate(1.4) blur(10px);border-bottom:1px solid var(--line);transition:box-shadow .4s}}
header.tete.bas{{box-shadow:0 1px 0 var(--line),0 10px 30px -24px rgba(0,0,0,.35)}}
.barre{{display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr);align-items:center;height:88px;transition:height .4s var(--ease)}}
header.tete.bas .barre{{height:70px}}
.nav{{display:flex;gap:clamp(16px,1.9vw,30px);white-space:nowrap}}
.nav a,.act a{{padding:6px 0;border-bottom:1px solid transparent;transition:border-color .3s}}
.nav a:hover,.act a:hover{{border-bottom-color:var(--ink)}}
.mark{{display:flex;align-items:center;gap:14px;line-height:1;direction:ltr}}
.mark .signe{{width:34px;height:34px;color:var(--acc);flex:none}}
.mark span{{display:flex;flex-direction:column}}
.mark b{{font:500 25px/1 var(--serif);letter-spacing:.34em;text-transform:uppercase;white-space:nowrap}}
.mark small{{font:400 9px/1 var(--sans);letter-spacing:.32em;text-transform:uppercase;color:var(--mute);margin-top:8px}}
html[lang=ar] .mark small{{font:600 12px/1 Naskh,Tahoma,sans-serif;letter-spacing:0;text-transform:none;margin-top:6px;direction:rtl}}
.act{{display:flex;justify-content:flex-end;align-items:center;gap:26px;white-space:nowrap}}

/* Boutons */
.btn{{display:inline-flex;align-items:center;justify-content:center;gap:12px;height:52px;padding:0 30px;border:1px solid var(--ink);font:400 10.5px/1 var(--sans);letter-spacing:.24em;text-transform:uppercase;transition:background .35s var(--ease),color .35s var(--ease),border-color .35s;background:none}}
.btn.noir{{background:var(--ink);color:#fff}}
.btn.noir:hover{{background:#2d2822}}
.btn.vide:hover{{background:var(--ink);color:#fff}}
.btn .fl{{display:inline-block;width:18px;height:1px;background:currentColor;position:relative;transition:width .35s var(--ease)}}
.btn .fl::after{{content:"";position:absolute;right:0;top:-3px;width:7px;height:7px;border-top:1px solid currentColor;border-right:1px solid currentColor;transform:rotate(45deg)}}
.btn:hover .fl{{width:26px}}

/* Ouverture */
.ouv{{padding:112px 0 0;position:relative}}
.ouv .caps{{color:var(--mute)}}
.ouv h1{{font-size:clamp(54px,8.4vw,128px);margin:26px 0 0;max-width:10.5em}}
.ouv h1 em{{color:var(--acc)}}
html[lang=ar] .ouv h1{{font-size:clamp(42px,6.4vw,92px)}}
.horizon{{display:block;width:100%;height:auto;margin-top:58px;color:var(--acc)}}
.horizon path,.horizon circle{{vector-effect:non-scaling-stroke}}
.sous-ouv{{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:60px;align-items:end;margin-top:40px;padding-bottom:70px}}
.sous-ouv p{{font-size:clamp(17px,1.5vw,19px);line-height:1.65;color:var(--soft);max-width:32em}}
html[lang=ar] .sous-ouv p{{font-size:20px;line-height:1.95}}
.sous-ouv .actions{{display:flex;gap:12px;flex-wrap:wrap}}
.faits{{display:grid;grid-template-columns:repeat(3,1fr);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}}
.fait{{padding:28px 0 30px}}
.fait+.fait{{padding-inline-start:36px;border-inline-start:1px solid var(--line)}}
.fait .caps{{display:block;color:var(--mute)}}
.fait b{{display:block;font:500 26px/1.25 var(--serif);margin-top:8px}}
html[lang=ar] .fait b{{font:600 21px/1.6 Naskh,serif}}

/* Sections */
section.s{{padding:140px 0}}
.sable{{background:var(--sable)}}
.deux{{display:grid;grid-template-columns:5fr 7fr;gap:90px;align-items:start}}
.titre .caps{{color:var(--mute)}}
.titre h2{{font-size:clamp(40px,4.8vw,66px);margin-top:20px}}
html[lang=ar] .titre h2{{font-size:clamp(32px,3.6vw,48px)}}
.titre .trait{{width:40px;height:1px;background:var(--acc);margin-top:30px}}
.lieu .lead{{font:italic 500 clamp(25px,2.4vw,33px)/1.38 var(--serif);text-wrap:pretty}}
html[lang=ar] .lieu .lead{{font:600 clamp(22px,2vw,27px)/1.8 Naskh,serif}}
.lieu .txt p+p{{margin-top:22px;color:var(--soft);max-width:34em}}

/* Logements */
.logts{{margin-top:80px;border-top:1px solid var(--ink)}}
.logt{{display:grid;grid-template-columns:4fr 5fr 3fr;gap:44px;padding:40px 0 42px;border-bottom:1px solid var(--line);align-items:start}}
.logt .num{{font:italic 500 20px/1.2 var(--serif);color:var(--acc)}}
.logt h3{{font-size:clamp(30px,2.8vw,40px)}}
.logt p{{color:var(--soft);max-width:30em;margin-top:12px}}
.logt-pied{{display:flex;flex-direction:column;align-items:flex-end;gap:18px;padding-top:8px;text-align:end}}
.note-tarif{{margin-top:34px;color:var(--soft);font-size:14.5px;max-width:44em}}

/* L'oasis */
.liste{{margin-top:70px;border-top:1px solid var(--ink)}}
.ligne{{display:grid;grid-template-columns:5fr 7fr;gap:90px;padding:34px 0 36px;border-bottom:1px solid var(--line)}}
.ligne h3{{font-size:clamp(26px,2.4vw,33px)}}
.ligne p{{color:var(--soft);max-width:30em;padding-top:6px}}

/* Photos */
.ph-ouv img{{object-position:50% 62%}}
.ph-ouv{{margin:52px 0 0;aspect-ratio:21/9;overflow:hidden;background:var(--sable)}}
.ph-ouv img,.ph-large img,.ph-logt img,.grille-ph img{{width:100%;height:100%;object-fit:cover;display:block}}
.ph-large{{margin:60px 0 0;aspect-ratio:21/8;overflow:hidden;background:var(--sable)}}
.ph-logt{{margin:0;position:relative;aspect-ratio:4/3;overflow:hidden;background:#e9e0d3}}
.logt:nth-child(2) .ph-logt img{{object-position:50% 60%}}
.ph-logt .num{{position:absolute;top:14px;inset-inline-start:14px;background:rgba(255,255,255,.92);color:var(--acc);padding:4px 10px 3px}}
.galerie{{padding:0 0 140px}}
.grille-ph{{display:grid;grid-template-columns:repeat(4,1fr);grid-auto-rows:220px;gap:10px}}
.grille-ph figure{{margin:0;overflow:hidden;background:var(--sable)}}
.grille-ph figure:nth-child(1){{grid-column:span 2;grid-row:span 2}}
.grille-ph figure:nth-child(6),.grille-ph figure:nth-child(9),.grille-ph figure:nth-child(10){{grid-column:span 2}}
.grille-ph img{{transition:scale 1.2s var(--ease)}}
.grille-ph figure:hover img{{scale:1.04}}
/* Photos redressées : verticales et horizon remis droits, sans retoucher les images */
.ph-ouv,.ph-large,.ph-logt,.grille-ph figure{{container-type:inline-size}}
figure img[src*="/729312733."]{{transform:perspective(100cqw) rotateX(2deg) rotate(-1.4deg) scale(1.072)}}
figure img[src*="/729312496."]{{transform:perspective(100cqw) rotateX(4.6deg) rotate(-2.1deg) scale(1.092)}}
figure img[src*="/728911477."]{{transform:perspective(100cqw) rotateX(5.2deg) rotate(-2.6deg) scale(1.108)}}
figure img[src*="/947082741."]{{transform:perspective(100cqw) rotateX(-2.6deg) rotate(-1.7deg) scale(1.066)}}
figure img[src*="/728911883."]{{transform:perspective(100cqw) rotateX(-6deg) rotate(-1.0deg) scale(1.082)}}
figure img[src*="/611544399."]{{transform:perspective(100cqw) rotateX(8deg) rotate(0deg) scale(1.082)}}
figure img[src*="/729311845."]{{transform:perspective(100cqw) rotateX(-6deg) rotate(-1.5deg) scale(1.092)}}
figure img[src*="/728910909."]{{transform:rotate(0.9deg) scale(1.030)}}
figure img[src*="/611544381."]{{transform:perspective(100cqw) rotateX(10deg) rotate(-1.5deg) scale(1.138)}}
figure img[src*="/947075455."]{{transform:perspective(100cqw) rotateX(3.5deg) rotate(0.4deg) scale(1.044)}}
figure img[src*="/611544389."]{{transform:perspective(100cqw) rotateX(1.8deg) rotate(1.1deg) scale(1.068)}}
figure img[src*="/611544339."]{{transform:rotate(0.3deg) scale(1.020)}}
@media (max-width:700px){{.ph-ouv{{aspect-ratio:4/3;margin-top:34px}}.ph-large{{aspect-ratio:4/3}}.grille-ph{{grid-template-columns:1fr 1fr;grid-auto-rows:150px;gap:6px}}.grille-ph figure:nth-child(6),.grille-ph figure:nth-child(9){{grid-column:span 1}}.galerie{{padding-bottom:90px}}}}

/* Avis */
.avis-tete{{display:grid;grid-template-columns:5fr 7fr;gap:90px;align-items:end}}
.note-g{{display:flex;align-items:baseline;gap:18px}}
.note-g b{{font:500 clamp(84px,9vw,128px)/.9 var(--serif);color:var(--acc);font-variant-numeric:lining-nums}}
.note-g span{{color:var(--soft)}}
.scores{{display:grid;grid-template-columns:1fr 1fr;gap:0 70px;border-top:1px solid var(--ink);padding-top:10px}}
.score{{display:grid;grid-template-columns:1fr auto;align-items:baseline;gap:6px 16px;padding:20px 0 18px}}
.score .barre-n{{grid-column:1/-1;height:2px;background:var(--line);position:relative;overflow:hidden}}
.score .barre-n i{{position:absolute;inset-block:0;inset-inline-start:0;background:var(--acc)}}
.score b{{font:500 26px/1 var(--serif);font-variant-numeric:lining-nums}}
.score .caps{{color:var(--soft)}}
.citations{{display:grid;grid-template-columns:repeat(3,1fr);gap:0;margin-top:70px;border-top:1px solid var(--line)}}
.citation{{padding:38px 34px 40px 0;border-bottom:1px solid var(--line)}}
.citation:not(:nth-child(3n+1)){{padding-inline-start:34px;border-inline-start:1px solid var(--line)}}
.citation blockquote{{margin:0;font:italic 500 22px/1.45 var(--serif);text-wrap:pretty}}
.citation blockquote::before{{content:"“";display:block;font:500 54px/.6 var(--serif);color:var(--acc);margin-bottom:14px;font-style:normal}}
.citation p{{margin-top:22px}}
.trad-btn,.orig-btn{{background:none;border:0;padding:0;margin-top:14px;color:var(--acc);border-bottom:1px solid currentColor;cursor:pointer}}
.citation .trad[lang=ar]{{font:600 19px/1.8 Naskh,serif}}
.source{{margin-top:34px;color:var(--mute);font-size:13px}}
@media (max-width:1000px){{.avis-tete{{grid-template-columns:1fr;gap:34px}}.citations{{grid-template-columns:1fr}}.citation,.citation:not(:nth-child(3n+1)){{padding:30px 0;border-inline-start:0}}}}
@media (max-width:700px){{.scores{{grid-template-columns:1fr}}.citation blockquote{{font-size:20px}}}}

/* Réserver */
.dem{{display:grid;grid-template-columns:5fr 7fr;gap:90px;align-items:start}}
.dem .txt>p{{color:var(--soft);margin-top:26px;max-width:28em}}
.etapes{{margin-top:44px;border-top:1px solid var(--line)}}
.etapes li{{display:grid;grid-template-columns:52px 1fr;padding:16px 0;border-bottom:1px solid var(--line);font-size:15px}}
html[lang=ar] .etapes li{{font-size:17px}}
.rom{{font:italic 500 19px/1.4 var(--serif);color:var(--acc)}}
form.f{{background:#fff;border:1px solid var(--line);padding:50px 54px 54px;display:grid;grid-template-columns:1fr 1fr;gap:30px 36px}}
.champ{{display:flex;flex-direction:column;gap:6px}}
.champ .caps{{color:var(--mute)}}
.large{{grid-column:1/-1}}
.f input,.f select,.f textarea{{font:300 16px/1.5 var(--sans);color:var(--ink);background:transparent;border:0;border-bottom:1px solid #d2c9bd;border-radius:0;padding:10px 0 11px;outline:none;width:100%;transition:border-color .3s;-webkit-appearance:none;appearance:none}}
html[lang=ar] .f input,html[lang=ar] .f select,html[lang=ar] .f textarea{{font:400 17px/1.6 Naskh,Tahoma,sans-serif}}
.f input[type=date]{{min-height:46px}}
.f textarea{{resize:vertical;min-height:84px}}
.f select{{background-image:linear-gradient(45deg,transparent 50%,var(--ink) 50%),linear-gradient(135deg,var(--ink) 50%,transparent 50%);background-position:calc(100% - 9px) 55%,calc(100% - 4px) 55%;background-size:5px 5px;background-repeat:no-repeat;padding-inline-end:24px}}
html[dir=rtl] .f select{{background-position:9px 55%,4px 55%}}
.f input:focus,.f select:focus,.f textarea:focus{{border-bottom-color:var(--ink)}}
.f input::placeholder,.f textarea::placeholder{{color:#b8afa4}}
.recap{{grid-column:1/-1;display:flex;justify-content:space-between;align-items:baseline;gap:20px;padding:18px 22px;background:var(--sable);border-inline-start:2px solid var(--acc)}}
.recap[hidden]{{display:none}}
.recap b{{font:500 24px/1.2 var(--serif)}}
html[lang=ar] .recap b{{font:600 20px/1.5 Naskh,serif}}
.f .pied{{grid-column:1/-1;display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap;padding-top:6px}}
.f .mention{{font-size:12.5px;color:var(--mute);max-width:27em;line-height:1.6}}
html[lang=ar] .f .mention{{font-size:14px}}
.f .err{{grid-column:1/-1;color:#9b2c2c;font-size:14px;display:none}}
.merci{{background:#fff;border:1px solid var(--line);padding:56px}}
.merci h3{{font-size:44px}}
.merci p{{margin-top:14px;color:var(--soft)}}

/* Venir */
.noir{{background:var(--ink);color:#fff}}
.noir .caps{{color:#9a9188}}
.noir .titre .trait{{background:#fff}}
.venir p.note{{color:#c4bcb2;margin-top:28px;max-width:28em}}
.coord{{border-top:1px solid #3a342e}}
.coord>div{{display:grid;grid-template-columns:150px 1fr;padding:24px 0;border-bottom:1px solid #3a342e;align-items:baseline;gap:20px}}
.coord address,.coord .v{{font:500 23px/1.4 var(--serif);font-style:normal}}
html[lang=ar] .coord address,html[lang=ar] .coord .v{{font:600 19px/1.7 Naskh,serif}}
.coord .gps{{font:400 14px/1.5 var(--sans);color:#c4bcb2;direction:ltr;unicode-bidi:isolate}}
.carte{{margin-top:34px;border:1px solid #3a342e;aspect-ratio:16/10;background:#221d18;overflow:hidden}}
.carte iframe{{width:100%;height:100%;border:0;filter:grayscale(.55) contrast(1.05) sepia(.18)}}
.venir .actions{{display:flex;gap:12px;margin-top:28px;flex-wrap:wrap}}
.noir .btn{{border-color:#fff}}
.noir .btn.blanc{{background:#fff;color:var(--ink)}}
.noir .btn.blanc:hover{{background:#ece6de}}
.noir .btn.vide:hover{{background:#fff;color:var(--ink)}}

footer{{background:var(--ink);color:#9a9188;border-top:1px solid #2e2924;padding:60px 0 64px;font-size:13px}}
footer .w{{display:flex;justify-content:space-between;align-items:flex-end;gap:30px;flex-wrap:wrap}}
footer .mark{{color:#fff}}
footer .mark b{{font-size:20px}}
footer .liens{{display:flex;gap:28px;flex-wrap:wrap}}
footer a:hover{{color:#fff}}

.annonce{{background:var(--acc);color:#fff;text-align:center;padding:10px 20px;font-size:13.5px}}
.annonce.ferme{{background:#7a2323}}
.appel{{display:none}}

.js [data-rv]{{opacity:0;transform:translateY(18px);transition:opacity 1s var(--ease),transform 1s var(--ease)}}
.js [data-rv].in{{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}.js [data-rv]{{opacity:1;transform:none;transition:none}}}}

@media (max-width:1000px){{
 .nav{{display:none}}
 .barre{{grid-template-columns:auto 1fr;height:74px}}
 .deux,.dem,.ligne{{grid-template-columns:1fr;gap:28px}}
 .ligne{{gap:8px}}
 .logt{{grid-template-columns:1fr 1.3fr;gap:16px 26px}}
 .logt-pied{{grid-column:2;align-items:flex-start;text-align:start}}
 .ph-logt{{grid-row:span 2}}
 .logt-pied{{justify-content:flex-end}}
 .sous-ouv{{grid-template-columns:1fr;gap:34px}}
}}
@media (max-width:700px){{
 body{{font-size:15.5px}}
 html[lang=ar] body{{font-size:17px}}
 .w{{padding:0 20px}}
 .strip .dispo span{{font-size:10px}}
 html[lang=ar] .strip .dispo span{{font-size:12.5px}}
 .langs{{gap:12px}}
 .barre,header.tete.bas .barre{{height:66px}}
 .mark{{gap:10px}}
 .mark .signe{{width:26px;height:26px}}
 .mark b{{font-size:18px;letter-spacing:.26em}}
 .mark small{{font-size:8px;letter-spacing:.22em;margin-top:6px}}
 .act .lieu-l{{display:none}}
 .act{{gap:0;font-size:9.5px;letter-spacing:.16em}}
 .ouv{{padding-top:60px}}
 .ouv h1{{font-size:clamp(44px,12.5vw,62px)}}
 html[lang=ar] .ouv h1{{font-size:clamp(34px,9.5vw,46px)}}
 .horizon{{margin-top:38px}}
 .sous-ouv{{margin-top:26px;padding-bottom:48px}}
 .sous-ouv .actions .btn{{flex:1 1 100%}}
 .faits{{grid-template-columns:1fr}}
 .fait,.fait+.fait{{padding:18px 0;border-inline-start:0;padding-inline-start:0}}
 .fait+.fait{{border-top:1px solid var(--line)}}
 .fait b{{font-size:22px}}
 section.s{{padding:90px 0}}
 .logts,.liste{{margin-top:48px}}
 .logt{{grid-template-columns:1fr;padding:30px 0}}
 .logt-pied{{grid-column:1}}
 .ph-logt{{grid-row:auto}}
 .logt-pied .btn{{width:100%}}
 form.f{{grid-template-columns:1fr;padding:30px 22px 34px;gap:24px}}
 .recap{{flex-direction:column;gap:4px}}
 .f .pied .btn{{width:100%}}
 .coord>div{{grid-template-columns:1fr;gap:6px}}
 footer{{padding-bottom:110px}}
 .appel{{display:grid;grid-template-columns:1fr;position:fixed;left:0;right:0;bottom:0;z-index:40;background:#fff;border-top:1px solid var(--line);padding:10px 12px calc(10px + env(safe-area-inset-bottom));transform:translateY(110%);transition:transform .45s var(--ease)}}
 .appel.on{{transform:none}}
 .appel .btn{{height:48px}}
}}
</style>
</head>
<body>
<div class="strip"><div class="w">
 <span class="dispo caps"><i></i><span>{t(W['strip'])}</span></span>
 <div class="langs" id="langs" role="group" aria-label="Langue / Language / اللغة">{langs}</div>
</div></div>
<header class="tete" id="tete"><div class="w barre">
 <nav class="nav caps" aria-label="Menu">
  <a href="#logements">{t("Les logements", "The rooms", "الإقامات")}</a>
  <a href="#avis">{t("Avis", "Reviews", "التقييمات")}</a>
  <a href="#oasis">{t("L'oasis", "The oasis", "الواحة")}</a>
  <a href="#venir">{t("Venir", "Getting here", "الوصول")}</a>
 </nav>
 <a class="mark" href="#contenu" aria-label="WAFLA, Siwa">{signe()}<span><b>Wafla</b><small>{t(W['sous'])}</small></span></a>
 <div class="act caps"><a class="lieu-l" href="#venir">Siwa</a><a href="#reserver">{t("Réserver", "Book", "احجز")}</a></div>
</div></header>

<main id="contenu">
<section class="ouv"><div class="w">
 <p class="caps" data-rv>{t(W['eyebrow'])}</p>
 <h1 data-rv>{t(W['h1'])}</h1>
 <figure class="ph-ouv" data-rv><img src="{W['photo_ouv']}" alt="WAFLA, Siwa" referrerpolicy="no-referrer" fetchpriority="high"></figure>
 <svg class="horizon" hidden data-rv viewBox="0 0 1200 120" preserveAspectRatio="none" fill="none" stroke="currentColor" stroke-width="1" aria-hidden="true">
  <circle cx="930" cy="44" r="22"/>
  <path d="M0 104c90-24 170-36 260-26s150 30 240 22 170-48 280-50 190 34 270 40 110-6 150-12"/>
  <path d="M0 116c120-14 240-18 380-8s260 6 420-6 300-4 400 4" opacity=".45"/>
 </svg>
 <div class="sous-ouv">
  <p data-rv>{t(W['intro'])}</p>
  <div class="actions" data-rv>
   <a class="btn noir" href="#reserver">{t("Réserver en direct", "Book direct", "احجز مباشرةً")}<span class="fl"></span></a>
   <a class="btn vide" href="#logements">{t("Voir les logements", "See the rooms", "اكتشف الإقامات")}</a>
  </div>
 </div>
 <div class="faits" data-rv>{"".join(f'<div class="fait"><span class="caps">{t(a)}</span><b>{t(b)}</b></div>' for a, b in W['faits'])}</div>
</div></section>

<section class="s lieu"><div class="w deux">
 <div class="titre" data-rv><p class="caps">Wafla</p><h2>{t(W['lieu_h2'])}</h2><div class="trait"></div></div>
 <div class="txt" data-rv><p class="lead">{t(W['lieu_lead'])}</p><p>{t(W['lieu_p'])}</p></div>
</div></section>

<section class="s sable" id="logements"><div class="w">
 <div class="titre" data-rv><p class="caps">{t("Les logements", "The rooms", "الإقامات")}</p><h2>{t(W['logts_h2'])}</h2></div>
 <ul class="logts">{logts}</ul>
 <p class="note-tarif" data-rv>{t(W['note_tarif'])}</p>
</div></section>

<section class="s" id="avis"><div class="w">
 <div class="avis-tete">
  <div class="titre" data-rv><p class="caps">{t("Avis des voyageurs", "Guest reviews", "تقييمات الضيوف")}</p><h2>{t(A['h2'])}</h2><div class="trait"></div></div>
  <div data-rv>
   <div class="note-g"><b>{A['note']}</b><span>{t(A['sous'])}</span></div>
  </div>
 </div>
 <div class="scores" data-rv style="margin-top:60px">{scores}</div>
 <div class="citations">{citations}</div>
 <p class="source" data-rv>{t(A['source'])}</p>
</div></section>

<section class="galerie" aria-label="Photos"><div class="w"><div class="grille-ph">{galerie}</div></div></section>

<section class="s" id="oasis"><div class="w">
 <div class="titre" data-rv><p class="caps">{t("Autour de vous", "Around you", "من حولكم")}</p><h2>{t(W['oasis_h2'])}</h2></div>
 <figure class="ph-large" data-rv><img src="{W['photo_oasis']}" alt="" loading="lazy" referrerpolicy="no-referrer"></figure>
 <ul class="liste">{oasis}</ul>
</div></section>

<section class="s sable" id="reserver"><div class="w dem">
 <div class="txt" data-rv>
  <div class="titre"><p class="caps">{t("Réserver en direct", "Book direct", "الحجز المباشر")}</p><h2>{t(W['resa_h2'])}</h2><div class="trait"></div></div>
  <p>{t(W['resa_p'])}</p>
  <ol class="etapes">{etapes}</ol>
 </div>
 <form class="f" id="resa" data-rv novalidate>
  <label class="champ large"><span class="caps">{t("Logement", "Accommodation", "الإقامة")}</span><select name="logt"></select></label>
  <label class="champ"><span class="caps">{t("Arrivée", "Arrival", "الوصول")}</span><input name="arrivee" type="date" required></label>
  <label class="champ"><span class="caps">{t("Départ", "Departure", "المغادرة")}</span><input name="depart" type="date" required></label>
  <label class="champ"><span class="caps">{t("Voyageurs", "Guests", "عدد الضيوف")}</span><select name="personnes"></select></label>
  <label class="champ"><span class="caps">{t("Nom", "Name", "الاسم")}</span><input name="nom" autocomplete="name" required></label>
  <label class="champ"><span class="caps">{t("Téléphone ou WhatsApp", "Phone or WhatsApp", "الهاتف أو واتساب")}</span><input name="tel" type="tel" autocomplete="tel" dir="ltr" required></label>
  <label class="champ"><span class="caps">E-mail</span><input name="email" type="email" autocomplete="email" dir="ltr"></label>
  <label class="champ large"><span class="caps">{t("Un mot pour nous, facultatif", "A note for us, optional", "ملاحظة لنا، اختيارية")}</span><textarea name="note" rows="3"></textarea></label>
  <div class="recap" id="recap" hidden><span class="caps">{t("Votre séjour", "Your stay", "إقامتكم")}</span><b id="recap-t"></b></div>
  <p class="err" id="err"></p>
  <div class="pied">
   <p class="mention">{t(W['mention'])}</p>
   <button class="btn noir">{t("Envoyer la demande", "Send request", "إرسال الطلب")}<span class="fl"></span></button>
  </div>
 </form>
</div></section>

<section class="s noir venir" id="venir"><div class="w deux">
 <div data-rv>
  <div class="titre"><p class="caps">{t("Venir", "Getting here", "الوصول")}</p><h2>{t(W['venir_h2'])}</h2><div class="trait"></div></div>
  <p class="note">{t(W['venir_p'])}</p>
 </div>
 <div data-rv>
  <div class="coord">
   <div><span class="caps">{t("Adresse", "Address", "العنوان")}</span><address>{t(W['adresse'])}</address></div>
   <div><span class="caps">GPS</span><span class="gps">{lat}° N, {lon}° E</span></div>
   <div><span class="caps">{t("Nous écrire", "Contact", "راسلونا")}</span><span class="v"><a href="https://wa.me/{s['tel_e164'].lstrip('+')}" target="_blank" rel="noopener">WhatsApp <bdi dir="ltr">{s['tel_display']}</bdi></a><br><a href="mailto:{s['email']}" dir="ltr">{s['email']}</a></span></div>
  </div>
  <div class="carte"><iframe title="Carte · Map · خريطة" loading="lazy" id="carte" data-src="https://maps.google.com/maps?q={lat},{lon}&z=14&output=embed&hl="></iframe></div>
  <div class="actions">
   <a class="btn blanc" href="{gmaps}" target="_blank" rel="noopener">{t("Itinéraire", "Directions", "الاتجاهات")}<span class="fl"></span></a>
   <a class="btn vide" href="#reserver">{t("Réserver", "Book", "احجز")}</a>
  </div>
 </div>
</div></section>
</main>

<footer><div class="w">
 <div><a class="mark" href="#contenu">{signe()}<span><b>Wafla</b><small>{t(W['sous'])}</small></span></a>
  <p style="margin-top:24px">© 2026 WAFLA · Siwa</p></div>
 <div class="liens caps">
  <span>{t("Site pilote · Kapicua", "Pilot site · Kapicua", "موقع تجريبي · Kapicua")}</span>
  <a href="gestion/">{t("Espace gestion", "Back office", "لوحة الإدارة")}</a>
 </div>
</div></footer>
<div class="appel" id="appel"><a class="btn noir" href="#reserver">{t("Réserver en direct", "Book direct", "احجز مباشرةً")}<span class="fl"></span></a></div>

<script>document.documentElement.classList.add("js");</script>
<script src="config.js"></script>
<script src="../kp-app/store.js"></script>
<script>
(function () {{
 var H = document.documentElement, LG = {json.dumps(list(LANGS))}, TX = {json.dumps(TX, ensure_ascii=False)}, LOGTS = {json.dumps(LOGTS, ensure_ascii=False)}, PRIX = {json.dumps(PRIX)}, PERS = {json.dumps(PERS, ensure_ascii=False)};
 function $(s) {{ return document.querySelector(s); }}
 function esc(s) {{ return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {{ return {{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}}[c]; }}); }}
 function li() {{ return Math.max(0, LG.indexOf(H.lang)); }}
 function trois(a) {{ return LG.map(function (l, i) {{ return '<span lang="' + l + '">' + esc(a[i]) + "</span>"; }}).join(""); }}
 var cle = "wafla-lang", f = $("#resa");

 function remplir() {{
  var sel = f.logt, g = sel.value;
  sel.innerHTML = LOGTS.map(function (p, i) {{ return '<option value="' + i + '">' + esc(p[li()]) + "</option>"; }}).join("");
  if (g) sel.value = g;
  voyageurs();
 }}
 /* Voyageurs : jamais plus que la capacité du logement choisi */
 function voyageurs() {{
  var sel = f.personnes, max = PRIX[+f.logt.value || 0].length, g = Math.min(+sel.value || 2, max);
  sel.innerHTML = PERS.slice(0, max).map(function (p, i) {{ return '<option value="' + (i + 1) + '">' + esc(p[li()]) + "</option>"; }}).join("");
  sel.value = g;
 }}
 function tarif() {{ return PRIX[+f.logt.value || 0][(+f.personnes.value || 1) - 1]; }}
 function choisir(l) {{
  H.lang = l; H.dir = l === "ar" ? "rtl" : "ltr";
  var carte = document.getElementById("carte"); if (carte && carte.dataset.l !== l) {{ carte.dataset.l = l; carte.src = carte.dataset.src + l; }}
  document.querySelectorAll("#langs button").forEach(function (b) {{ b.setAttribute("aria-pressed", b.dataset.l === l); }});
  try {{ localStorage.setItem(cle, l); }} catch (e) {{}}
  remplir(); recap(); avis();
 }}
 document.querySelectorAll("#langs button").forEach(function (b) {{ b.onclick = function () {{ choisir(b.dataset.l); }}; }});

 /* Avis : traduire dans la langue de la page, ou revenir à l'original */
 function avis() {{
  document.querySelectorAll(".citation").forEach(function (c) {{
   var meme = c.dataset.src === H.lang, tr = c.classList.contains("tr");
   c.querySelector(".orig").hidden = tr && !meme;
   c.querySelectorAll(".trad").forEach(function (b) {{ b.hidden = !(tr && !meme); }});
   c.querySelector(".trad-btn").hidden = meme || tr;
   c.querySelector(".orig-btn").hidden = meme || !tr;
  }});
 }}
 document.querySelectorAll(".citation").forEach(function (c) {{
  c.querySelector(".trad-btn").onclick = function () {{ c.classList.add("tr"); avis(); }};
  c.querySelector(".orig-btn").onclick = function () {{ c.classList.remove("tr"); avis(); }};
 }});

 /* « Réserver » sur un logement : il est présélectionné dans le formulaire */
 document.querySelectorAll("[data-logt]").forEach(function (a) {{ a.addEventListener("click", function () {{ f.logt.value = a.dataset.logt; voyageurs(); recap(); }}); }});

 /* Dates : à partir d'aujourd'hui (heure de Siwa, UTC+2), départ au moins le lendemain */
 function iso(d) {{ return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); }}
 var auj = new Date(Date.now() + new Date().getTimezoneOffset() * 6e4 + 2 * 36e5);
 f.arrivee.min = iso(auj);
 function nuits() {{
  if (!f.arrivee.value || !f.depart.value) return 0;
  return Math.round((new Date(f.depart.value + "T12:00") - new Date(f.arrivee.value + "T12:00")) / 864e5);
 }}
 function fdate(s) {{ return new Date(s + "T12:00").toLocaleDateString(["fr-FR", "en-GB", "ar-EG"][li()], {{ day: "numeric", month: "long" }}); }}
 function recap() {{
  var n = nuits(), r = $("#recap");
  if (f.arrivee.value) {{ var d = new Date(f.arrivee.value + "T12:00"); d.setDate(d.getDate() + 1); f.depart.min = iso(d); }}
  if (n > 0) {{
   r.hidden = false;
   $("#recap-t").textContent = fdate(f.arrivee.value) + " → " + fdate(f.depart.value) + " · " + n + " " + TX.nuit[li()][n > 1 ? 1 : 0] + " · " + (n * tarif()) + " €";
  }} else r.hidden = true;
 }}
 f.arrivee.addEventListener("change", function () {{ if (f.depart.value && nuits() <= 0) f.depart.value = ""; recap(); }});
 f.depart.addEventListener("change", recap);
 f.logt.addEventListener("change", function () {{ voyageurs(); recap(); }});
 f.personnes.addEventListener("change", recap);

 f.onsubmit = async function (ev) {{
  ev.preventDefault();
  var err = $("#err"); err.style.display = "none";
  var manque = [f.arrivee, f.depart, f.nom, f.tel].filter(function (x) {{ return !x.value.trim(); }});
  manque.forEach(function (x) {{ x.style.borderBottomColor = "#9b2c2c"; }});
  if (manque.length) {{ if (!f.arrivee.value || !f.depart.value) {{ err.textContent = TX.dates[li()]; err.style.display = "block"; }} manque[0].focus(); return; }}
  var n = nuits();
  if (n <= 0) {{ err.textContent = TX.ordre[li()]; err.style.display = "block"; f.depart.focus(); return; }}
  var lg = LOGTS[+f.logt.value] || LOGTS[0];
  var ex = ["Départ : " + f.depart.value + " (" + n + " nuit" + (n > 1 ? "s" : "") + ")", "Montant : " + n + " x " + tarif() + " € = " + (n * tarif()) + " €"];
  if (f.note.value.trim()) ex.push(f.note.value.trim());
  ex.push("langue du client : " + H.lang.toUpperCase());
  try {{
   await KPStore.demande({{ genre: "rdv", date: f.arrivee.value, heure: "", personnes: f.personnes.value.trim(), prestation: lg[0],
     nom: f.nom.value.trim(), tel: f.tel.value.trim(), email: f.email.value.trim(), note: ex.join(" — ") }});
   var box = document.createElement("div"); box.className = "merci";
   box.innerHTML = "<h3>" + trois(TX.ok_t) + "</h3><p>" + trois(TX.ok_p) + "</p>";
   f.replaceWith(box);
  }} catch (e) {{ err.textContent = TX.err[li()]; err.style.display = "block"; }}
 }};

 /* Annonce ou fermeture, réglées depuis l'espace de gestion */
 KPStore.publique().then(function (p) {{
  var s = p.site || {{}}, st = $(".strip");
  if (s.ferme) st.insertAdjacentHTML("beforebegin", '<div class="annonce ferme">' + esc(s.ferme_msg || "Complet · Fully booked · مكتمل الحجز") + "</div>");
  else if (s.annonce) st.insertAdjacentHTML("beforebegin", '<div class="annonce"><span lang="fr">' + esc(s.annonce) + '</span><span lang="en">' + esc(s.annonce_en || s.annonce) + '</span><span lang="ar">' + esc(s.annonce_en || s.annonce) + "</span></div>");
 }}).catch(function () {{}});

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
