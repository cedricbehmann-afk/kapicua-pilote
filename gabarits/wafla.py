# Gabarit « wafla » (20/12/2026) — WAFLA, oasis de Siwa (Égypte) : deux bungalows identiques et une maison
# d'une chambre, indépendants, autour d'une piscine commune. Refonte du 25/12/2026 au niveau des palaces de Saint-Barth : photos plein cadre en haute
# définition, barre de réservation sous l'ouverture, bleu nuit du lac de Siwa. En trois langues : français, anglais et arabe (mise en page de droite à gauche, police arabe dédiée).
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


def photo(url, alt="", tailles="100vw", tot=False):
    """Photo Booking : 1200 px sur téléphone, pleine définition (2667 px) sur grand écran."""
    grand = url.replace("max1280x900", "max3000x2000")
    return (f'<img src="{url}" srcset="{url} 1200w, {grand} 2667w" sizes="{tailles}" alt="{html.escape(alt)}" referrerpolicy="no-referrer" '
            + ('fetchpriority="high">' if tot else 'loading="lazy">'))


def page(s):
    W = s["wafla"]
    acc = W["accent"]
    lat, lon = W["lat"], W["lon"]
    gmaps = f"https://www.google.com/maps/search/?api=1&query={lat},{lon}"
    langs = "".join(f'<button type="button" data-l="{l}" aria-label="{n}">{c}</button>' for l, (c, n) in zip(LANGS, NOMS))

    def logt(i, tailles):
        L = W["logements"][i]
        return f"""<li class="logt">
  <figure class="ph">{photo(L['photo'], L['nom'][0] + ", WAFLA Siwa", tailles)}</figure>
  <div class="logt-t"><h3>{t(L['nom'])}</h3><p>{t(L['desc'])}</p><p class="det">{t(L['detail'])}</p>
   <a class="lien" href="#reserver" data-logt="{i}">{t("Réserver", "Book", "احجز")}</a></div>
 </li>"""

    logts = logt(0, "(max-width:800px) 100vw, 50vw") + logt(1, "(max-width:800px) 100vw, 50vw") + logt(2, "(max-width:800px) 100vw, 64vw")
    oasis = "".join(f'<li><h3>{t(h)}</h3><p>{t(x)}</p></li>' for h, x in W["oasis"])
    etapes = "".join(f'<li>{t(e)}</li>' for i, e in enumerate(W["etapes"]))
    LOGTS = [list(L["nom"]) for L in W["logements"]]
    PRIX = [L["prix"] for L in W["logements"]]
    galerie = "".join(f'<figure class="ph">{photo(x, "WAFLA, Siwa", "(max-width:800px) 86vw, 60vw")}</figure>' for x in W["galerie"])
    fleches = ('<div class="fleches"><button type="button" data-s="-1" aria-label="Précédent · Previous · السابق"><svg viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></svg></button>'
               '<button type="button" data-s="1" aria-label="Suivant · Next · التالي"><svg viewBox="0 0 24 24"><path d="M9 5l7 7-7 7"/></svg></button></div>')
    A = W["avis"]
    citations = "".join(
        f'<figure class="citation" data-src="{c["lang"]}" style="margin:0">'
        f'<blockquote class="orig" dir="ltr">{html.escape(c["texte"])}</blockquote>'
        + "".join(f'<blockquote class="trad" lang="{l}" hidden>{html.escape(x)}</blockquote>' for l, x in zip(LANGS, c["tr"]))
        + f'<p class="qui">{html.escape(c["nom"])}, {t(c["pays"])}, {t(c["date"])}</p>'
        f'<button type="button" class="trad-btn">{t("Traduire", "Translate", "ترجمة")}</button>'
        f'<button type="button" class="orig-btn" hidden>{t("Voir l’original", "See original", "النص الأصلي")}</button></figure>'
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
<meta name="theme-color" content="#17222d">
<meta property="og:title" content="{html.escape(s['title'])}">
<meta property="og:description" content="{html.escape(s['meta_desc'])}">
<meta property="og:image" content="{W['photo_ouv']}">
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
:root{{--ink:#17222d;--soft:#4c5964;--mute:#6f7a84;--line:#dcdfe1;--gris:#f3f4f3;--serif:"Cormorant Garamond",Georgia,serif;--sans:Inter,"Helvetica Neue",Arial,sans-serif;--g:clamp(20px,4.4vw,72px);--t:92px}}
*{{box-sizing:border-box;min-width:0}}
html{{scroll-behavior:smooth;scroll-padding-top:84px;-webkit-text-size-adjust:100%}}
{" ".join(f"html[lang={l}] body [lang]:not([lang={l}])" + "{display:none!important}" for l in LANGS)}
[hidden]{{display:none!important}}
body{{margin:0;background:#fff;color:var(--ink);font:300 17px/1.7 var(--sans);-webkit-font-smoothing:antialiased;overflow-x:clip}}
::selection{{background:var(--ink);color:#fff}}
a{{color:inherit;text-decoration:none}}
p,h1,h2,h3,ul,ol,figure,blockquote{{margin:0;padding:0}}
ul,ol{{list-style:none}}
button{{font:inherit;color:inherit;cursor:pointer;background:none;border:0;padding:0}}
:focus-visible{{outline:2px solid currentColor;outline-offset:4px}}
h1,h2,h3{{font-family:var(--serif);font-weight:500;line-height:1.06;text-wrap:balance}}
h1 em,h2 em{{font-style:normal}}
h2{{font-size:clamp(36px,4.2vw,62px)}}
h3{{font-size:clamp(28px,2.5vw,38px)}}
.w{{padding-inline:var(--g);max-width:1640px;margin-inline:auto}}
.lien{{display:inline-block;padding:10px 0 5px;border-bottom:1px solid currentColor;font-size:15px;font-weight:400;transition:opacity .25s}}
.lien:hover{{opacity:.6}}
.btn{{display:inline-flex;align-items:center;justify-content:center;min-height:54px;padding:0 34px;background:var(--ink);color:#fff;border:1px solid var(--ink);font-size:15px;font-weight:400;transition:background .25s,color .25s}}
.btn:hover{{background:#2b3a48}}
html[lang=ar] body{{font-family:Naskh,"Geeza Pro",Tahoma,sans-serif;font-weight:400;font-size:18px;line-height:1.9}}
html[lang=ar] :is(h1,h2,h3,blockquote,.lead){{font-family:Naskh,"Geeza Pro",serif!important;font-weight:600;line-height:1.45}}
html[lang=ar] h2{{font-size:clamp(30px,3.3vw,48px)}}

/* Photos : cadrées, verticales et horizon remis droits */
.ph{{overflow:hidden;background:#d9d6cf;container-type:size;width:100%}}
.ph img{{width:100%;height:100%;object-fit:cover;display:block}}
.ph img[src*="/729312733."]{{transform:perspective(max(100cqw,133cqh)) rotateX(2deg) rotate(-1.4deg) scale(1.072)}}
.ph img[src*="/729312496."]{{transform:perspective(max(100cqw,133cqh)) rotateX(4.6deg) rotate(-2.1deg) scale(1.092)}}
.ph img[src*="/728911477."]{{transform:perspective(max(100cqw,133cqh)) rotateX(5.2deg) rotate(-2.6deg) scale(1.108)}}
.ph img[src*="/947082741."]{{transform:perspective(max(100cqw,133cqh)) rotateX(-2.6deg) rotate(-1.7deg) scale(1.066)}}
.ph img[src*="/728911883."]{{transform:perspective(max(100cqw,133cqh)) rotateX(-6deg) rotate(-1.0deg) scale(1.082)}}
.ph img[src*="/611544399."]{{transform:perspective(max(100cqw,133cqh)) rotateX(8deg) rotate(0deg) scale(1.082)}}
.ph img[src*="/729311845."]{{transform:perspective(max(100cqw,133cqh)) rotateX(-6deg) rotate(-1.5deg) scale(1.092)}}
.ph img[src*="/728910909."]{{transform:rotate(0.9deg) scale(1.030)}}
.ph img[src*="/611544381."]{{transform:perspective(max(100cqw,133cqh)) rotateX(10deg) rotate(-1.5deg) scale(1.138)}}
.ph img[src*="/947075455."]{{transform:perspective(max(100cqw,133cqh)) rotateX(3.5deg) rotate(0.4deg) scale(1.044)}}
.ph img[src*="/611544389."]{{transform:perspective(max(100cqw,133cqh)) rotateX(1.8deg) rotate(1.1deg) scale(1.068)}}
.ph img[src*="/611544339."]{{transform:rotate(0.3deg) scale(1.020)}}

/* En-tête posé sur la photo, puis fond blanc au défilement */
header.tete{{position:sticky;top:0;z-index:30;height:var(--t);margin-bottom:calc(-1*var(--t));color:#fff;transition:background .35s,color .35s}}
header.tete.bas{{background:#fff;color:var(--ink);box-shadow:0 1px 0 var(--line)}}
.barre{{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;height:100%;padding-inline:var(--g);font-size:14.5px;font-weight:400}}
.nav{{display:flex;gap:clamp(18px,2vw,34px);white-space:nowrap}}
.nav a:hover,.langs button:hover{{opacity:.65}}
.mark{{display:flex;flex-direction:column;align-items:center;line-height:1;direction:ltr}}
.mark b{{font:500 32px/1 var(--serif);letter-spacing:.26em;margin-inline-end:-.26em}}
.mark small{{font-size:12px;margin-top:7px;opacity:.85}}
.act{{display:flex;justify-content:flex-end;align-items:center;gap:30px}}
.langs{{display:flex;gap:16px}}
.langs button{{padding:8px 0;opacity:.75}}
.langs button[data-l=ar]{{font-family:Naskh,Tahoma,sans-serif}}
.langs button[aria-pressed=true]{{opacity:1;box-shadow:0 1px 0 currentColor}}
.act .res{{border:1px solid currentColor;padding:9px 22px 10px;transition:background .25s,color .25s}}
.act .res:hover{{background:#fff;color:var(--ink)}}
header.bas .act .res{{background:var(--ink);border-color:var(--ink);color:#fff}}

/* Ouverture */
.ouv{{position:relative;height:calc(100svh - 104px);min-height:540px;color:#fff}}
.ouv .ph{{position:absolute;inset:0;height:100%}}
.ouv .ph img{{object-position:50% 58%}}
.ouv::after{{content:"";position:absolute;inset:0;background:linear-gradient(rgba(12,20,28,.5),rgba(12,20,28,0) 28%,rgba(12,20,28,0) 45%,rgba(12,20,28,.72))}}
.ouv-t{{position:absolute;z-index:1;inset-inline:0;bottom:clamp(34px,6vh,64px);display:flex;justify-content:space-between;align-items:flex-end;gap:40px}}
.ouv h1{{font-size:clamp(44px,6.4vw,104px);max-width:10.5em;line-height:1}}
html[lang=ar] .ouv h1{{font-size:clamp(36px,5vw,76px);line-height:1.35}}
.ouv-t p{{flex:none;font-size:15.5px;font-weight:400;white-space:nowrap;padding-bottom:10px}}

/* Barre de réservation */
.vite{{display:grid;grid-template-columns:1fr 1fr 1fr auto;border-bottom:1px solid var(--line)}}
.vite label{{padding:20px var(--g) 18px;border-inline-end:1px solid var(--line);display:block}}
.vite label>span,.champ>span{{display:block;font-size:13.5px;font-weight:400;color:var(--mute)}}
.vite input,.vite select{{width:100%;border:0;background:transparent;color:var(--ink);font:400 18px/1.4 var(--sans);padding:6px 0 0;outline-offset:6px;height:36px;border-radius:0}}
.vite .btn{{min-height:104px;padding:0 clamp(30px,4vw,64px);font-size:16px}}

section.s{{padding-block:clamp(84px,10vw,168px)}}
.intro{{display:grid;grid-template-columns:7fr 5fr;gap:clamp(30px,7vw,130px);align-items:end}}
.lead{{font:500 clamp(29px,3.1vw,48px)/1.22 var(--serif);text-wrap:pretty}}
.intro p+p,.soft{{color:var(--soft)}}

/* Logements : les deux jumeaux côte à côte, la maison en grand */
.logts{{display:grid;grid-template-columns:1fr 1fr;gap:clamp(60px,7vw,110px) clamp(16px,2vw,32px);margin-top:clamp(36px,4.5vw,70px)}}
.logt .ph{{aspect-ratio:5/4}}
.logt-t{{padding-top:26px;max-width:33em}}
.logt-t p{{margin-top:12px;color:var(--soft)}}
.logt-t .det{{font-size:15px;color:var(--ink)}}
.logt-t .lien{{margin-top:14px}}
.logt:nth-child(3){{grid-column:1/-1;display:grid;grid-template-columns:8fr 4fr;gap:clamp(26px,4.4vw,76px);align-items:end}}
.logt:nth-child(3) .ph{{aspect-ratio:3/2}}
.logt:nth-child(3) .logt-t{{padding:0}}
.cond{{margin-top:clamp(56px,6vw,96px);padding-top:26px;border-top:1px solid var(--line);color:var(--soft);font-size:15.5px;max-width:none}}

/* La terrasse */
.terr{{background:var(--ink);color:#fff}}
.terr>.ph{{height:min(88vh,62vw)}}
.terr>.ph img{{object-position:50% 45%}}
.terr .t2{{display:grid;grid-template-columns:5fr 7fr;gap:clamp(30px,7vw,130px);padding-block:clamp(56px,7vw,110px) clamp(84px,9vw,150px)}}
.terr p{{color:#cdd4da;margin-top:24px;max-width:30em}}
.duo{{display:grid;grid-template-columns:7fr 5fr;gap:clamp(12px,1.6vw,26px)}}
.duo .ph{{height:clamp(260px,31vw,520px)}}

/* Avis et galerie : on fait glisser */
.tete-g{{display:flex;justify-content:space-between;align-items:flex-end;gap:30px}}
.tete-g .soft{{margin-top:14px}}
.fleches{{display:flex;gap:10px;flex:none}}
.fleches button{{width:52px;height:52px;border:1px solid var(--ink);display:grid;place-items:center;transition:background .25s,color .25s}}
.fleches button:hover{{background:var(--ink);color:#fff}}
.fleches svg{{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.4}}
html[dir=rtl] .fleches svg{{transform:scaleX(-1)}}
.rail{{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;gap:clamp(12px,1.6vw,26px);margin-top:clamp(36px,4.5vw,64px);padding-inline:var(--bord,var(--g));scroll-padding-inline:var(--bord,var(--g));--bord:max(var(--g),calc((100vw - 1640px)/2 + var(--g)))}}
.rail::-webkit-scrollbar{{display:none}}
.rail>*{{scroll-snap-align:start;flex:none}}
.citation{{width:min(84vw,600px);border-top:1px solid var(--ink);padding:28px clamp(0px,2vw,40px) 0 0}}
html[dir=rtl] .citation{{padding:28px 0 0 clamp(0px,2vw,40px)}}
.citation blockquote{{font:500 clamp(24px,2vw,31px)/1.32 var(--serif);text-wrap:pretty}}
html[lang=ar] .citation .orig{{font-family:var(--serif)!important;font-weight:500;line-height:1.32;text-align:left}}
.qui{{margin-top:22px;font-size:15px;color:var(--soft)}}
.trad-btn,.orig-btn{{margin-top:8px;font-size:14.5px;text-decoration:underline;text-underline-offset:4px;min-height:32px}}
.gal .rail{{margin-top:0}}
.gal .rail .ph{{width:auto;height:clamp(300px,46vw,680px);aspect-ratio:4/3;max-width:86vw}}
.gal .fleches{{justify-content:flex-end;margin-top:20px}}

/* Siwa */
.lac{{position:relative;color:#fff}}
.lac .ph{{height:min(92vh,64vw);min-height:460px}}
.lac .ph img{{object-position:50% 42%}}
.lac h2{{position:absolute;inset-inline:0;top:clamp(48px,8vw,120px);text-align:center;font-size:clamp(44px,6.4vw,104px)}}
.quatre{{display:grid;grid-template-columns:repeat(4,1fr);gap:clamp(24px,3.4vw,60px);padding-block:clamp(48px,5.5vw,90px) clamp(84px,9vw,150px)}}
.quatre h3{{font-size:clamp(25px,1.9vw,31px)}}
.quatre p{{margin-top:12px;color:var(--soft);font-size:16px}}

/* Réserver */
.resa{{background:var(--gris)}}
.dem{{display:grid;grid-template-columns:5fr 7fr;gap:clamp(36px,7vw,130px);align-items:start}}
.dem .txt>p{{color:var(--soft);margin-top:24px;max-width:28em}}
.etapes{{margin-top:34px;counter-reset:e}}
.etapes li{{counter-increment:e;display:flex;gap:16px;padding:8px 0;font-size:16px}}
.etapes li::before{{content:counter(e) ".";font-weight:400}}
form.f{{display:grid;grid-template-columns:1fr 1fr;gap:30px clamp(20px,2.6vw,44px)}}
.large{{grid-column:1/-1}}
.f input,.f select,.f textarea{{font:400 17px/1.5 var(--sans);color:var(--ink);background:transparent;border:0;border-bottom:1px solid #a9b1b7;border-radius:0;padding:8px 0 11px;width:100%;min-height:46px;outline:none;transition:border-color .2s}}
html[lang=ar] :is(.f,.vite) :is(input,select,textarea){{font-family:Naskh,Tahoma,sans-serif}}
.f textarea{{resize:vertical}}
.f :is(input,select,textarea):focus{{border-bottom-color:var(--ink);box-shadow:0 1px 0 var(--ink)}}
.recap{{grid-column:1/-1;padding:20px 24px;background:#fff}}
.recap b{{display:block;font:500 27px/1.3 var(--serif);font-variant-numeric:lining-nums}}
.recap span{{font-size:14px;color:var(--mute)}}
.f .pied{{grid-column:1/-1;display:flex;justify-content:space-between;align-items:center;gap:26px}}
.f .mention{{font-size:14px;color:var(--soft);max-width:30em;line-height:1.6}}
.f .pied .btn{{flex:none}}
.f .err{{grid-column:1/-1;color:#9b2c2c;font-size:15px;display:none}}
.merci h3{{font-size:clamp(34px,3.6vw,54px)}}
.merci p{{margin-top:16px;color:var(--soft);max-width:30em}}

/* Venir */
.venir{{display:grid;grid-template-columns:5fr 7fr;min-height:620px}}
.venir .txt{{padding:clamp(64px,8vw,130px) var(--g)}}
.venir .txt p{{margin-top:22px;color:var(--soft);max-width:28em}}
.venir address{{font-style:normal;margin-top:22px}}
.venir .ct{{margin-top:22px;display:flex;flex-direction:column;align-items:flex-start;gap:4px}}
.carte{{background:var(--gris);min-height:360px}}
.carte iframe{{width:100%;height:100%;border:0;display:block;filter:grayscale(1) contrast(.95)}}

footer{{background:var(--ink);color:#fff;padding:72px 0 56px;font-size:14.5px}}
footer .w{{display:flex;justify-content:space-between;align-items:flex-end;gap:30px;flex-wrap:wrap}}
footer .mark{{align-items:flex-start}}
footer p{{color:#b4bdc5}}
.annonce{{background:var(--ink);color:#fff;text-align:center;padding:10px 20px;font-size:14px;border-bottom:1px solid #3a4854}}
.annonce.ferme{{background:#7a2323}}
.appel{{display:none}}
@media (prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}*{{transition:none!important}}}}

@media (max-width:1080px){{.nav{{display:none}}.barre{{grid-template-columns:auto 1fr}}.mark{{align-items:flex-start}}.quatre{{grid-template-columns:1fr 1fr}}}}
@media (max-width:800px){{
 :root{{--t:72px}}
 body{{font-size:16.5px}}
 .mark b{{font-size:25px}}
 .act .res{{display:none}}
 .ouv{{height:calc(100svh - 66px)}}
 .ouv .ph img{{object-position:44% 50%}}
 .ouv-t{{flex-direction:column;align-items:flex-start;gap:14px}}
 .ouv-t p{{white-space:normal;padding:0}}
 .vite{{grid-template-columns:1fr 1fr}}
 .vite label{{padding:14px 20px 12px;border-bottom:1px solid var(--line)}}
 .vite label:nth-child(2){{border-inline-end:0}}
 .vite label:nth-child(3){{grid-column:1/-1;border-inline-end:0}}
 .vite .btn{{grid-column:1/-1;min-height:58px}}
 .intro,.terr .t2,.dem,.venir,.logts,.logt:nth-child(3){{grid-template-columns:1fr}}
 .logt:nth-child(3){{gap:26px}}
 .logt .ph{{margin-inline:calc(-1*var(--g));width:calc(100% + 2*var(--g))}}
 .logt:nth-child(3) .ph{{aspect-ratio:5/4}}
 .terr>.ph{{height:110vw}}
 .terr>.ph img{{object-position:42% 50%}}
 .duo{{grid-template-columns:1fr}}.duo .ph{{height:66vw}}
 .lac .ph{{height:120vw}}
 .quatre{{grid-template-columns:1fr;gap:28px}}
 .tete-g .fleches{{display:none}}
 form.f{{gap:22px 18px}}
 .f .pied{{flex-direction:column;align-items:stretch}}
 .carte{{height:90vw}}
 footer{{padding-bottom:120px}}
 .appel{{display:block;position:fixed;inset-inline:0;bottom:0;z-index:40;background:#fff;padding:10px 14px calc(10px + env(safe-area-inset-bottom));transform:translateY(110%);transition:transform .35s}}
 .appel.on{{transform:none;box-shadow:0 -1px 0 var(--line)}}
 .appel .btn{{width:100%}}
}}
</style>
</head>
<body>
<header class="tete" id="tete"><div class="barre">
 <nav class="nav" aria-label="Menu">
  <a href="#logements">{t("Les logements", "The rooms", "الإقامات")}</a>
  <a href="#terrasse">{t("Sur place", "At WAFLA", "في المكان")}</a>
  <a href="#oasis">{t("L'oasis", "The oasis", "الواحة")}</a>
  <a href="#venir">{t("Venir", "Getting here", "الوصول")}</a>
 </nav>
 <a class="mark" href="#contenu" aria-label="WAFLA, Siwa"><b>WAFLA</b><small>{t(W['sous'])}</small></a>
 <div class="act"><div class="langs" id="langs" role="group" aria-label="Langue / Language / اللغة">{langs}</div>
  <a class="res" href="#reserver">{t("Réserver", "Book", "احجز")}</a></div>
</div></header>

<main id="contenu">
<section class="ouv">
 <figure class="ph">{photo(W['photo_ouv'], "La piscine de WAFLA dans la palmeraie de Siwa", tot=True)}</figure>
 <div class="ouv-t w"><h1>{t(W['h1'])}</h1><p>{t(W['note_ouv'])}</p></div>
</section>
<form class="vite" id="vite">
 <label><span>{t("Arrivée", "Arrival", "الوصول")}</span><input name="arrivee" type="date"></label>
 <label><span>{t("Départ", "Departure", "المغادرة")}</span><input name="depart" type="date"></label>
 <label><span>{t("Voyageurs", "Guests", "عدد الضيوف")}</span><select name="personnes"></select></label>
 <button class="btn">{t("Réserver", "Book", "احجز")}</button>
</form>

<section class="s"><div class="w intro"><p class="lead">{t(W['intro'])}</p><p>{t(W['lieu_p'])}</p></div></section>

<section id="logements"><div class="w">
 <h2>{t(W['logts_h2'])}</h2>
 <ul class="logts">{logts}</ul>
 <p class="cond">{t(W['note_tarif'])}</p>
</div></section>
<div style="height:clamp(84px,10vw,168px)"></div>

<section class="terr" id="terrasse">
 <figure class="ph">{photo(W['photo_terrasse'], "La terrasse de WAFLA au coucher du soleil")}</figure>
 <div class="w"><div class="t2"><h2>{t(W['terr_h2'])}</h2><p style="margin:0">{t(W['terr_p'])}</p></div>
 <div class="duo">{"".join(f'<figure class="ph">{photo(x, "WAFLA, Siwa", "(max-width:800px) 100vw, 55vw")}</figure>' for x in W['duo'])}</div></div>
 <div style="height:clamp(20px,4.4vw,72px)"></div>
</section>

<section class="s" id="avis">
 <div class="w tete-g"><div><h2>{t(A['h2'])}</h2><p class="soft">{t(A['sous'])}</p></div>{fleches}</div>
 <div class="rail" tabindex="0">{citations}</div>
</section>

<section id="oasis">
 <div class="lac"><figure class="ph">{photo(W['photo_oasis'], "Coucher de soleil sur un lac de Siwa")}</figure><h2>{t(W['oasis_h2'])}</h2></div>
 <ul class="w quatre">{oasis}</ul>
</section>

<section class="gal" aria-label="Photos"><div class="rail" tabindex="0">{galerie}</div><div class="w">{fleches}</div></section>
<div style="height:clamp(60px,7vw,110px)"></div>

<section class="s resa" id="reserver"><div class="w dem">
 <div class="txt"><h2>{t(W['resa_h2'])}</h2>
  <p>{t(W['resa_p'])}</p>
  <ol class="etapes">{etapes}</ol>
 </div>
 <form class="f" id="resa" novalidate>
  <label class="champ large"><span>{t("Logement", "Accommodation", "الإقامة")}</span><select name="logt"></select></label>
  <label class="champ"><span>{t("Arrivée", "Arrival", "الوصول")}</span><input name="arrivee" type="date" required></label>
  <label class="champ"><span>{t("Départ", "Departure", "المغادرة")}</span><input name="depart" type="date" required></label>
  <label class="champ"><span>{t("Voyageurs", "Guests", "عدد الضيوف")}</span><select name="personnes"></select></label>
  <label class="champ"><span>{t("Nom", "Name", "الاسم")}</span><input name="nom" autocomplete="name" required></label>
  <label class="champ"><span>{t("Téléphone ou WhatsApp", "Phone or WhatsApp", "الهاتف أو واتساب")}</span><input name="tel" type="tel" autocomplete="tel" dir="ltr" required></label>
  <label class="champ"><span>{t("E-mail", "Email", "البريد الإلكتروني")}</span><input name="email" type="email" autocomplete="email" dir="ltr"></label>
  <label class="champ large"><span>{t("Un mot pour nous, facultatif", "A note for us, optional", "ملاحظة لنا، اختيارية")}</span><textarea name="note" rows="2"></textarea></label>
  <div class="recap" id="recap" hidden><span>{t("Votre séjour", "Your stay", "إقامتكم")}</span><b id="recap-t"></b></div>
  <p class="err" id="err" role="alert"></p>
  <div class="pied">
   <p class="mention">{t(W['mention'])}</p>
   <button class="btn">{t("Envoyer la demande", "Send request", "إرسال الطلب")}</button>
  </div>
 </form>
</div></section>

<section class="venir" id="venir">
 <div class="txt"><h2>{t(W['venir_h2'])}</h2>
  <p>{t(W['venir_p'])}</p>
  <address>{t(W['adresse'])}</address>
  <div class="ct"><a class="lien" href="https://wa.me/{s['tel_e164'].lstrip('+')}" target="_blank" rel="noopener">WhatsApp <bdi dir="ltr">{s['tel_display']}</bdi></a>
  <a class="lien" href="mailto:{s['email']}" dir="ltr">{s['email']}</a>
  <a class="lien" href="{gmaps}" target="_blank" rel="noopener">{t("Ouvrir l'itinéraire", "Get directions", "افتح الاتجاهات")}</a></div>
 </div>
 <div class="carte"><iframe title="Carte · Map · خريطة" loading="lazy" id="carte" data-src="https://maps.google.com/maps?q={lat},{lon}&z=14&output=embed&hl="></iframe></div>
</section>
</main>

<footer><div class="w">
 <a class="mark" href="#contenu"><b>WAFLA</b><small>{t(W['sous'])}</small></a>
 <p>© 2026 WAFLA. {t("Site réalisé par Kapicua", "Website by Kapicua", "تصميم الموقع: Kapicua")}</p>
</div></footer>
<div class="appel" id="appel"><a class="btn" href="#reserver">{t("Réserver", "Book", "احجز")}</a></div>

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
  var q = $("#vite").personnes, n = q.value || 2;
  q.innerHTML = PERS.map(function (p, i) {{ return '<option value="' + (i + 1) + '">' + esc(p[li()]) + "</option>"; }}).join(""); q.value = n;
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
  var s = p.site || {{}}, st = $("#tete");
  if (s.ferme) st.insertAdjacentHTML("beforebegin", '<div class="annonce ferme">' + esc(s.ferme_msg || "Complet · Fully booked · مكتمل الحجز") + "</div>");
  else if (s.annonce) st.insertAdjacentHTML("beforebegin", '<div class="annonce"><span lang="fr">' + esc(s.annonce) + '</span><span lang="en">' + esc(s.annonce_en || s.annonce) + '</span><span lang="ar">' + esc(s.annonce_en || s.annonce) + "</span></div>");
 }}).catch(function () {{}});


 /* Barre de réservation sous l'ouverture : remplit le formulaire et y amène */
 var v = $("#vite"); v.arrivee.min = f.arrivee.min;
 v.arrivee.onchange = function () {{ if (v.arrivee.value) {{ var d = new Date(v.arrivee.value + "T12:00"); d.setDate(d.getDate() + 1); v.depart.min = iso(d); if (v.depart.value && v.depart.value < v.depart.min) v.depart.value = ""; }} }};
 v.onsubmit = function (e) {{
  e.preventDefault();
  if (f.isConnected) {{
   if (+v.personnes.value > PRIX[+f.logt.value || 0].length) f.logt.value = 0;
   voyageurs(); f.personnes.value = v.personnes.value;
   if (v.arrivee.value) f.arrivee.value = v.arrivee.value;
   if (v.depart.value) f.depart.value = v.depart.value;
   recap();
  }}
  $("#reserver").scrollIntoView();
 }};
 /* Flèches des avis et de la galerie */
 document.querySelectorAll(".fleches").forEach(function (g) {{
  var rail = g.closest("section").querySelector(".rail");
  g.onclick = function (e) {{ var b = e.target.closest("button"); if (b) rail.scrollBy({{ left: b.dataset.s * (H.dir === "rtl" ? -1 : 1) * (rail.children[0].offsetWidth + 20), behavior: "smooth" }}); }};
 }});

 var tete = $("#tete"), appel = $("#appel");
 function defile() {{ var y = scrollY; tete.classList.toggle("bas", y > 40); var r = $("#reserver").getBoundingClientRect(); appel.classList.toggle("on", y > innerHeight && !(r.top < innerHeight * .8 && r.bottom > 80)); }}
 addEventListener("scroll", defile, {{ passive: true }}); defile();


 var l; try {{ l = localStorage.getItem(cle); }} catch (e) {{}}
 if (LG.indexOf(l) < 0) {{ var nv = (navigator.language || "fr").slice(0, 2); l = LG.indexOf(nv) >= 0 ? nv : "en"; }}
 choisir(l);
}})();
</script>
</body>
</html>
"""
