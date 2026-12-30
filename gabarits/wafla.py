# Gabarit « wafla », version 2 (29/12/2026) — WAFLA, oasis de Siwa (Égypte). Demande de Cédric : épuré, une seule couleur sur blanc,
# traits fins, sceau, vrai menu, page courte (réservation, menu et détails dans des panneaux), photos qui arrivent en douceur.
# Trois langues : français, anglais, arabe (de droite à gauche).
# Tarifs jamais affichés (choix de Cédric, 25 et 28/12/2026) : ils servent seulement au total une fois les dates choisies.
# Photos : public/wafla/img/<id>-480|800|1159.webp, déjà redressées ; aperçus flous dans wafla_flou.json.
# Ce gabarit est écrit directement au propre : il ne passe PAS par scripts/humain.py.
import html
import json
import os
import re

LANGS = ("fr", "en", "ar")
NOMS = (("Français", "fr"), ("English", "en"), ("العربية", "ar"))
FLOU = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "wafla_flou.json"), encoding="utf-8"))


def fr_typo(x):
    return re.sub(r" ([:;?!»])", "\u202f\\1", x).replace("« ", "«\u202f")


def apos(x):
    return re.sub(r"'(?![^<]*>)", "\u2019", x)


def t(*v):
    if len(v) == 1:
        v = v[0]
    assert len(v) == 3, v
    v = [re.sub(r"</?em>", "", x) for x in v]
    v = (fr_typo(apos(v[0])), apos(v[1]), v[2])
    return "".join(f'<span lang="{l}">{x}</span>' for l, x in zip(LANGS, v))


def ident(src):
    return re.search(r"/(\d+)\.jpg", src).group(1)


def img(src, tailles, alt="", tot=False, cls=""):
    """Photo légère : aperçu flou tout de suite, puis fondu vers la vraie image."""
    i = ident(src)
    s = ", ".join(f"/wafla/img/{i}-{w}.webp {w}w" for w in (480, 800, 1159))
    ch = 'fetchpriority="high"' if tot else 'loading="lazy"'
    return (f'<span class="ph {cls}" style="background-image:url({FLOU[i]})"><img src="/wafla/img/{i}-800.webp" srcset="{s}" sizes="{tailles}" '
            f'width="1159" height="869" alt="{html.escape(alt)}" decoding="async" {ch}></span>')


def sceau(cls="sceau"):
    return (f'<svg class="{cls}" viewBox="0 0 200 200" fill="none" stroke="currentColor" role="img" aria-label="WAFLA, Siwa">'
            '<circle cx="100" cy="100" r="97" stroke-width="1.2"/><circle cx="100" cy="100" r="66" stroke-width=".9"/>'
            '<path id="wh" d="M23.5 100a76.5 76.5 0 0 1 153 0" stroke="none"/><path id="wb" d="M12 100a88 88 0 0 0 176 0" stroke="none"/>'
            '<g fill="currentColor" stroke="none" font-family="Inter,Arial,sans-serif" font-weight="500" text-anchor="middle">'
            '<text font-size="19" letter-spacing="9"><textPath href="#wh" startOffset="51%">WAFLA</textPath></text>'
            '<text font-size="11.5" letter-spacing="3.4"><textPath href="#wb" startOffset="50%">SIWA OASIS</textPath></text></g>'
            '<g stroke-width="1.5" stroke-linecap="round"><path d="M74 129V96a26 26 0 0 1 52 0v33"/><circle cx="100" cy="97" r="9"/>'
            '<path d="M74 119c9-6.500 17-6.500 26-2s17 4.500 26-2"/><path d="M60 129h80"/>'
            '<path d="M58 129c1-12 0-22-3-31m0 0c-5-4-10-3-13 1m13-1c-2-6-7-8-12-7m12 7c0-6 3-10 8-11m-8 11c4-4 9-4 12-1"/></g></svg>')


PERS = (("1 personne", "1 guest", "شخص واحد"), ("2 personnes", "2 guests", "شخصان"), ("3 personnes", "3 guests", "3 أشخاص"))
FERMER = '<button type="button" class="x" data-ferme aria-label="Fermer · Close · إغلاق"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3"><path d="M5 5l14 14M19 5L5 19"/></svg></button>'


def page(s):
    W = s["wafla"]
    lat, lon = W["lat"], W["lon"]
    gmaps = f"https://www.google.com/maps/search/?api=1&query={lat},{lon}"
    wa = f"https://wa.me/{s['tel_e164'].lstrip('+')}"
    langs = "".join(f'<button type="button" data-l="{l}">{n}</button>' for n, l in NOMS)
    RES = ("Réserver", "Book", "احجز")

    logts = "".join(f"""<li><button type="button" class="carte-l" data-ouvre="logt{i}">{img(L['photo'], '(max-width:760px) 82vw, 33vw')}
  <b>{t(L['nom'])}</b><span class="d">{t(L['detail'])}</span></button></li>""" for i, L in enumerate(W["logements"]))
    fiches = "".join(f"""<dialog class="pan" id="logt{i}" aria-label="{L['nom'][0]}">{FERMER}<div class="pan-in fiche">{img(L['photo'], '(max-width:760px) 100vw, 640px')}
  <h2>{t(L['nom'])}</h2><p>{t(L['desc'])}</p><p class="d">{t(L['detail'])}</p>
  <p class="d">{t("Petit-déjeuner compris, wifi et parking gratuits, piscine commune.", "Breakfast included, free wifi and parking, shared pool.", "الإفطار مشمول، واي فاي وموقف سيارات مجانًا، ومسبح مشترك.")}</p>
  <button type="button" class="btn plein" data-ouvre="resa" data-logt="{i}">{t(RES)}</button></div></dialog>""" for i, L in enumerate(W["logements"]))

    PH = [W["photo_ouv"]] + W["galerie"] + [W["photo_oasis"]]
    bande = "".join(f'<li><button type="button" data-photo="{i}" aria-label="Photo {i + 1}">{img(x, "(max-width:760px) 78vw, 560px")}</button></li>' for i, x in enumerate(PH))
    A = W["avis"]
    cites = "".join(
        f'<li class="cite" data-src="{c["lang"]}"><blockquote class="orig" dir="ltr">{html.escape(c["texte"])}</blockquote>'
        + "".join(f'<blockquote class="trad" lang="{l}">{html.escape(x).replace("&#x27;", "\u2019")}</blockquote>' for l, x in zip(LANGS, c["tr"]))
        + f'<p class="d">{html.escape(c["nom"])}, {t(c["pays"])}, {t(c["date"])}</p></li>' for c in A["citations"])

    def com(f, alt):
        """Photo Wikimedia Commons, affichée depuis leur serveur (dossier/fichier)."""
        u, n = "https://thumb.wikimedia.org/wikipedia/commons/thumb/" + f, f.rsplit("/", 1)[1]
        return (f'<span class="ph"><img src="{u}/960px-{n}" srcset="{u}/500px-{n} 500w, {u}/960px-{n} 960w" sizes="(max-width:760px) 74vw, 25vw" '
                f'width="960" height="720" alt="{alt}" loading="lazy" decoding="async"></span>')
    oasis = "".join(f'<li><button type="button" data-photo="{len(PH) + i}">{com(f, html.escape(h[1]))}<b>{t(h)}</b><span class="d">{t(x)}</span></button></li>' for i, ((h, x), f) in enumerate(zip(W["oasis"], W["oasis_photos"])))
    infos = [
        (("Arrivée et départ", "Arrival and departure", "الوصول والمغادرة"),
         "<p>" + t("Arrivée à partir de 14 h, départ avant 12 h.", "Check-in from 2 pm, check-out by noon.", "الوصول ابتداءً من الساعة 2 بعد الظهر، والمغادرة قبل الساعة 12 ظهرًا.") + "</p>"),
        (("Annulation", "Cancellation", "الإلغاء"),
         "<p>" + t("Gratuite jusqu'à une semaine avant l'arrivée. Passé ce délai, le séjour n'est pas remboursable.", "Free up to one week before arrival. After that, the stay is non-refundable.", "مجاني حتى أسبوع واحد قبل تاريخ الوصول، وبعد ذلك لا يُسترد المبلغ.") + "</p>"),
        (("Paiement", "Payment", "الدفع"),
         "<p>" + t("Par virement bancaire, une fois la disponibilité confirmée.", "By bank transfer, once availability is confirmed.", "بتحويل مصرفي، بعد تأكيد التوفر.") + "</p>"),
        (("Compris dans le séjour", "Included in your stay", "ما يشمله السعر"),
         "<p>" + t("Petit-déjeuner, piscine commune, wifi et parking. Les animaux sont acceptés. Vélos, massages, transferts et excursions s'organisent sur place.", "Breakfast, shared pool, wifi and parking. Pets are welcome. Bikes, massages, transfers and excursions are arranged on site.", "الإفطار والمسبح المشترك والواي فاي وموقف السيارات. يُسمح بالحيوانات الأليفة. ويمكن ترتيب الدراجات والتدليك والتنقلات والرحلات في المكان.") + "</p>"),
        (("Venir", "Getting here", "الوصول إلينا"),
         f'<p>{t(W["adresse"])}</p><div class="plan"><iframe title="Carte · Map · خريطة" id="carte" data-src="https://maps.google.com/maps?q={lat},{lon}&amp;z=14&amp;output=embed&amp;hl="></iframe></div>'
         f'<p><a class="lien" href="{gmaps}" target="_blank" rel="noopener">{t("Ouvrir l’itinéraire", "Open directions", "فتح الاتجاهات")}</a></p>'),
    ]
    acc = "".join(f'<details{" id=venir" if i == 4 else ""}><summary>{t(a)}</summary><div>{b}</div></details>' for i, (a, b) in enumerate(infos))
    menu = "".join(f'<a href="#{h}" data-ferme>{t(x)}</a>' for h, x in (
        ("logements", ("Les logements", "The stays", "الإقامات")), ("photos", ("Photos", "Photos", "الصور")),
        ("siwa", ("Autour de Siwa", "Around Siwa", "حول سيوة")),
        ("avis", ("Avis", "Reviews", "التقييمات")), ("infos", ("Infos pratiques", "Good to know", "معلومات عملية")),
        ("venir", ("Venir", "Getting here", "الوصول إلينا"))))

    choix = "".join(f'<button type="button" data-choix="{i}" aria-pressed="false">{img(L["photo"], "(max-width:760px) 130px, 200px")}<b>{t(L["nom"])}</b><span class="d">{t(L["detail"])}</span></button>' for i, L in enumerate(W["logements"]))
    nb = "".join(f'<button type="button" data-nb="{i + 1}" aria-pressed="false">{t(x)}</button>' for i, x in enumerate(PERS))
    suite = f'<button type="button" class="btn plein" data-suite>{t("Continuer", "Continue", "متابعة")}</button>'

    LOGTS = [list(L["nom"]) for L in W["logements"]]
    PRIX = [L["prix"] for L in W["logements"]]
    IDS = [f"/wafla/img/{ident(x)}-1159.webp" for x in PH] + [f"https://thumb.wikimedia.org/wikipedia/commons/thumb/{f}/1280px-{f.rsplit('/', 1)[1]}" for f in W["oasis_photos"]]
    TX = {
        "ok_t": ["Demande envoyée", "Request sent", "تم إرسال طلبكم"],
        "ok_p": ["Nous vous confirmons la disponibilité par WhatsApp ou par téléphone, avec les coordonnées pour le virement.", "We'll confirm availability by WhatsApp or phone, with the bank transfer details.", "سنؤكد لكم التوفر عبر واتساب أو الهاتف، مع بيانات التحويل المصرفي."],
        "err": ["Envoi impossible pour le moment. Réessayez dans un instant.", "Couldn't send right now. Please try again in a moment.", "تعذّر الإرسال حاليًا. يُرجى المحاولة بعد قليل."],
        "nuit": [["nuit", "nuits"], ["night", "nights"], ["ليلة", "ليالٍ"]],
        "du": ["Du {a} au {b}, {n}", "{a} to {b}, {n}", "من {a} إلى {b}، {n}"],
        "dates": ["Choisissez vos dates d'arrivée et de départ.", "Choose your arrival and departure dates.", "اختاروا تاريخَي الوصول والمغادرة."],
        "ordre": ["La date de départ doit suivre la date d'arrivée.", "Departure must be after arrival.", "يجب أن يكون تاريخ المغادرة بعد تاريخ الوصول."],
        "pris": ["Déjà réservé du {a} au {b}. Choisissez d'autres dates.", "Already booked from {a} to {b}. Please choose other dates.", "محجوز من {a} إلى {b}. يُرجى اختيار تواريخ أخرى."],
        "libre": ["{l} est libre à vos dates.", "{l} is free on your dates.", "{l} متاح في تواريخكم."],
        "nom": ["Indiquez votre nom.", "Enter your name.", "أدخلوا الاسم."],
        "tel": ["Indiquez un numéro où vous joindre.", "Enter a number we can reach you on.", "أدخلوا رقمًا للتواصل معكم."],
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
<meta property="og:title" content="WAFLA, oasis de Siwa">
<meta property="og:image" content="https://kapicua.company/wafla/img/{ident(W['galerie'][0])}.jpg">
<link rel="icon" href="data:image/svg+xml,{s['favicon']}">
<link rel="preload" href="/fonts-lux/cormorant-garamond-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>
<style>
@font-face{{font-family:Inter;font-weight:400;font-display:swap;src:url(/fonts-lux/inter-latin-400-normal.woff2) format('woff2')}}
@font-face{{font-family:Inter;font-weight:500;font-display:swap;src:url(/fonts-lux/inter-latin-500-normal.woff2) format('woff2')}}
@font-face{{font-family:Cormorant;font-weight:500;font-display:swap;src:url(/fonts-lux/cormorant-garamond-latin-500-normal.woff2) format('woff2')}}
@font-face{{font-family:Naskh;font-weight:400;font-display:swap;src:url(/fonts-ar/noto-naskh-arabic-arabic-400-normal.woff2) format('woff2')}}
@font-face{{font-family:Naskh;font-weight:600;font-display:swap;src:url(/fonts-ar/noto-naskh-arabic-arabic-600-normal.woff2) format('woff2')}}
:root{{--e:#74401f;--f:#e6d8cc;--serif:Cormorant,Georgia,serif;--sans:Inter,"Helvetica Neue",Arial,sans-serif;--m:clamp(22px,5vw,72px);--doux:cubic-bezier(.22,.7,.2,1)}}
*{{box-sizing:border-box;min-width:0;margin:0;padding:0}}
html{{scroll-behavior:smooth;scroll-padding-top:84px;-webkit-text-size-adjust:100%}}
{" ".join(f"html[lang={l}] body [lang]:not([lang={l}])" + "{display:none!important}" for l in LANGS)}
body{{background:#fff;color:var(--e);font:400 16px/1.7 var(--sans);-webkit-font-smoothing:antialiased;overflow-x:clip}}
ul{{list-style:none}}a{{color:inherit;text-decoration:none}}button{{font:inherit;color:inherit;background:none;border:0;cursor:pointer;text-align:inherit}}
:focus-visible{{outline:2px solid currentColor;outline-offset:3px}}
h1,h2{{font:500 clamp(34px,4.6vw,56px)/1.08 var(--serif);text-wrap:balance}}
.d{{font-size:15px;line-height:1.6}}
.lien{{border-bottom:1px solid currentColor;padding-bottom:2px}}
html[lang=ar] body,html[lang=ar] :is(input,select,textarea,button){{font-family:Naskh,"Geeza Pro",Tahoma,sans-serif}}
html[lang=ar] body{{font-size:18px;line-height:1.9}}
html[lang=ar] :is(h1,h2,summary,.carte-l b,.lieux b,.choix b,.nb button,.res-l b,.menu a,blockquote){{font-family:Naskh,"Geeza Pro",serif;font-weight:600;line-height:1.5}}

.ph{{display:block;position:relative;overflow:hidden;background-size:cover;background-position:center}}
.ph img{{display:block;width:100%;height:100%;object-fit:cover}}
.js .ph img{{opacity:0;transition:opacity .9s ease}}.js .ph img.la{{opacity:1}}

.btn{{display:inline-flex;align-items:center;justify-content:center;min-height:50px;padding:0 30px;border:1px solid currentColor;font-weight:500;font-size:15px;transition:background .3s,color .3s}}
.btn:hover,.btn.plein{{background:var(--e);color:#fff;border-color:var(--e)}}.btn.plein:hover{{background:#5b3016}}

header{{position:fixed;inset:0 0 auto;z-index:20;color:#fff;transition:background .4s,color .4s,box-shadow .4s}}
header>div{{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;height:72px;padding:0 var(--m)}}
header.pose{{background:#fff;color:var(--e);box-shadow:0 1px 0 var(--f)}}
.ouvre-menu{{display:flex;align-items:center;gap:12px;height:48px;justify-self:start;font-weight:500;font-size:15px}}
.ouvre-menu svg{{width:28px;height:28px}}
.nom{{font:500 25px/1 var(--serif);letter-spacing:.24em;margin-inline-end:-.24em;opacity:0;transition:opacity .4s;direction:ltr}}
header.pose .nom{{opacity:1}}
.res{{justify-self:end;height:48px;font-weight:500;font-size:15px}}.res span{{border-bottom:1px solid currentColor;padding-bottom:2px}}

.ouv{{position:relative;height:100svh;min-height:560px;max-height:1100px;color:#fff;display:grid;place-items:center;text-align:center;overflow:hidden}}
.ouv>.ph{{position:absolute;inset:0}}.ouv>.ph img{{object-position:44% 60%}}
.ouv>.ph::after{{content:"";position:absolute;inset:0;background:linear-gradient(rgba(28,14,5,.5),rgba(28,14,5,.34) 45%,rgba(28,14,5,.62))}}
.ouv-in{{position:relative;padding:90px var(--m) 70px;display:flex;flex-direction:column;align-items:center}}
.sceau{{width:clamp(148px,17vw,200px);height:auto;display:block}}
.ouv h1{{font-size:clamp(36px,5.6vw,68px);margin:30px 0 0;max-width:13em}}
.ouv .d{{margin-top:14px;font-size:16px}}
.ouv-in .btn{{margin-top:32px;background:#fff;color:var(--e);border-color:#fff}}

section{{padding:clamp(66px,9vw,118px) 0 0}}
.in{{padding:0 var(--m);max-width:1440px;margin:auto}}
.chapo{{text-align:center;max-width:760px;margin:auto;padding:0 var(--m)}}.chapo p{{margin-top:18px}}
.rangee{{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(16px,2vw,30px);margin-top:44px}}
.carte-l{{display:block;width:100%}}.carte-l .ph{{aspect-ratio:4/5}}
.carte-l img{{transition:opacity .9s ease,scale 1.4s var(--doux)!important}}.carte-l:hover img{{scale:1.035}}
.carte-l b{{display:block;font:500 28px/1.2 var(--serif);margin:18px 0 4px}}.carte-l .d{{display:block}}

.lieux{{grid-template-columns:repeat(4,1fr)}}.lieux .ph{{aspect-ratio:4/5;background:var(--f)}}.lieux button{{display:block;width:100%}}.lieux b{{display:block;font:500 26px/1.2 var(--serif);margin:16px 0 4px}}.lieux .d{{display:block}}
.credit{{font-size:12.5px;line-height:1.6;margin-top:26px}}.credit a{{text-decoration:underline;text-underline-offset:2px}}
.bande{{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;padding:0 var(--m);scroll-padding:0 var(--m);margin-top:40px}}
.bande::-webkit-scrollbar{{display:none}}.bande li{{flex:0 0 min(78vw,560px);scroll-snap-align:start}}
.bande button{{display:block;width:100%}}.bande .ph{{aspect-ratio:4/3}}

.glisse{{overflow-x:auto;overflow-y:hidden;scrollbar-width:none;margin-top:40px}}.glisse::-webkit-scrollbar{{display:none}}
.gl{{width:max-content;overflow:visible!important;scroll-snap-type:none!important;margin:0!important;will-change:transform}}.in .glisse{{margin-inline:calc(-1*var(--m))}}

.avis{{text-align:center}}.cites{{display:grid;max-width:820px;margin:30px auto 0}}
.cite{{grid-area:1/1;visibility:hidden;opacity:0;transition:opacity .5s,visibility .5s;align-self:center}}.cite.la{{visibility:visible;opacity:1}}
blockquote{{font:500 clamp(23px,2.7vw,32px)/1.36 var(--serif);text-wrap:pretty;margin-bottom:18px}}
.fl-av{{display:flex;justify-content:center;gap:8px;margin-top:20px}}.fl-av button{{width:48px;height:48px;display:grid;place-items:center}}.fl-av svg{{width:24px}}html[dir=rtl] .fl-av svg{{transform:scaleX(-1)}}

.acc{{max-width:820px;margin:36px auto 0;border-top:1px solid var(--f)}}
details{{border-bottom:1px solid var(--f)}}
summary{{font:500 25px/1.3 var(--serif);padding:20px 0;cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center;gap:20px}}
summary::-webkit-details-marker{{display:none}}
summary::after{{content:"";width:15px;height:15px;flex:none;background:linear-gradient(currentColor,currentColor) center/100% 1.3px no-repeat,linear-gradient(currentColor,currentColor) center/1.3px 100% no-repeat;transition:transform .3s}}
details[open] summary::after{{transform:rotate(45deg)}}
details>div{{padding:0 0 26px;max-width:62ch}}details p+p{{margin-top:14px}}
.plan{{aspect-ratio:16/9;margin:18px 0;background:var(--f)}}.plan iframe{{width:100%;height:100%;border:0;display:block}}

footer{{margin-top:clamp(70px,9vw,120px);border-top:1px solid var(--f);text-align:center;padding:56px var(--m) 60px}}
footer .sceau{{width:112px;margin:auto}}footer p{{margin-top:18px}}footer .petit{{font-size:14px}}
.annonce{{position:relative;z-index:21;background:var(--e);color:#fff;text-align:center;padding:10px 20px;font-size:15px}}

dialog{{border:0;color:var(--e);background:#fff;max-width:none;max-height:none}}
dialog::backdrop{{background:rgba(40,20,8,.45)}}
.x{{position:absolute;top:12px;inset-inline-end:12px;width:48px;height:48px;display:grid;place-items:center;z-index:3;background:#fff}}.x svg{{width:26px}}
.menu{{position:fixed;inset:0 auto 0 0;width:min(430px,100vw);height:100dvh;overflow:auto}}html[dir=rtl] .menu{{inset:0 0 0 auto}}
.menu[open]{{animation:glisse .42s var(--doux)}}html[dir=rtl] .menu[open]{{animation-name:glisse-d}}
@keyframes glisse{{from{{transform:translateX(-100%)}}}}@keyframes glisse-d{{from{{transform:translateX(100%)}}}}@keyframes monte{{from{{transform:translateY(36px);opacity:0}}}}
.menu-in{{min-height:100%;display:flex;flex-direction:column;padding:34px 34px 36px}}
.menu .sceau{{width:104px}}.menu nav{{display:grid;margin:34px 0}}.menu nav a{{font:500 32px/1 var(--serif);padding:12px 0}}
.langs{{display:flex;gap:22px;margin-top:auto;padding-top:28px}}.langs button{{min-height:44px;border-bottom:1px solid transparent}}.langs button[aria-pressed=true]{{border-color:currentColor;font-weight:500}}
.menu .d{{margin-top:14px}}
.pan{{position:fixed;inset:0;margin:auto;width:min(680px,100vw);height:fit-content;max-height:100dvh;overflow:auto}}.pan[open]{{animation:monte .4s var(--doux)}}
.pan-in{{padding:44px clamp(22px,5vw,48px) 44px}}
.fiche{{padding-top:0}}.fiche .ph{{aspect-ratio:4/3;margin:0 calc(-1*clamp(22px,5vw,48px)) 28px}}.fiche p{{margin-top:12px}}.fiche .btn{{width:100%;margin-top:26px}}
form fieldset{{border:0;display:none}}form fieldset.la{{display:block;animation:monte .45s var(--doux)}}
form h2{{font-size:clamp(31px,4.4vw,42px);margin-bottom:26px;outline:0!important;padding-inline-end:30px}}
.fil{{display:flex;align-items:center;gap:16px;height:32px;margin-bottom:26px}}.fil i{{flex:1;height:1px;background:var(--f);position:relative;max-width:220px}}.fil i::after{{content:"";position:absolute;inset:-.5px auto -.5px 0;inset-inline-start:0;width:var(--p,0%);background:var(--e);transition:width .5s var(--doux)}}
.retour{{width:48px;height:48px;margin-inline-start:-14px;display:grid;place-items:center}}.retour[hidden]{{display:none}}.retour svg{{width:24px}}html[dir=rtl] .retour svg{{transform:scaleX(-1)}}
.choix{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}}.choix button{{display:block}}.choix .ph{{aspect-ratio:4/5;outline:1px solid transparent;outline-offset:4px;transition:outline-color .3s}}.choix [aria-pressed=true] .ph,.choix button:hover .ph{{outline-color:var(--e)}}
.choix b{{display:block;font:500 25px/1.2 var(--serif);margin-top:14px}}.choix .d{{display:block;font-size:14px}}
.nb{{display:grid;border-top:1px solid var(--f)}}.nb button{{font:500 27px/1.2 var(--serif);padding:18px 0;border-bottom:1px solid var(--f);transition:padding .3s var(--doux)}}.nb button:hover,.nb [aria-pressed=true]{{padding-inline-start:14px;border-color:var(--e)}}.nb [hidden]{{display:none}}
.champ{{display:block;margin-bottom:24px}}.champ input,.champ textarea{{display:block;width:100%;min-width:0;-webkit-appearance:none;appearance:none;text-align:start;border:0;border-bottom:1px solid #b99a84;background:none;color:inherit;font:400 18px/1.5 var(--sans);height:48px;border-radius:0;outline:0}}
.champ textarea{{height:76px;resize:none;padding-top:8px}}.champ :focus{{border-bottom-color:var(--e);box-shadow:0 1px 0 var(--e)}}
.dates{{display:grid;grid-template-columns:1fr 1fr;gap:0 24px}}
.total{{display:flex;justify-content:space-between;align-items:baseline;gap:16px;border-top:1px solid var(--f);padding-top:18px}}.total b{{font:500 36px/1 var(--serif);white-space:nowrap;font-variant-numeric:lining-nums}}.total[hidden]{{display:none}}
.err{{color:#a3201b;margin-top:16px}}.err:empty{{display:none}}form .btn{{width:100%;margin-top:26px}}form .d{{font-size:14px;margin-top:14px}}
.res-l{{display:flex;gap:18px;align-items:center;margin-bottom:24px}}.res-l .ph{{width:112px;aspect-ratio:1;flex:none}}.res-l b{{display:block;font:500 26px/1.2 var(--serif)}}
.vis{{position:fixed;inset:0;width:100vw;height:100dvh;background:#1c0e05;color:#fff;overflow:hidden}}.vis .x{{background:none;color:#fff}}
.vis ul{{display:flex;height:100%;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none}}.vis ul::-webkit-scrollbar{{display:none}}
.vis li{{flex:0 0 100%;height:100%;display:grid;place-items:center;scroll-snap-align:center;padding:60px 0}}.vis li img{{width:100%;height:100%;object-fit:contain}}

@media (max-width:760px){{
 header>div{{height:64px}}.ouvre-menu .m{{display:none}}.nom{{font-size:22px}}
 .ouv-in{{padding:70px var(--m) 60px}}
 .rangee{{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;margin-inline:calc(-1*var(--m));padding:0 var(--m);scroll-padding:0 var(--m);gap:14px;margin-top:32px}}
 .rangee::-webkit-scrollbar{{display:none}}.lieux li{{flex-basis:66vw!important}}.rangee li{{flex:0 0 74vw;scroll-snap-align:start}}
 .choix{{grid-template-columns:1fr;gap:0;border-top:1px solid var(--f)}}.choix button{{display:grid;grid-template-columns:128px 1fr;column-gap:18px;align-items:center;padding:12px 0;border-bottom:1px solid var(--f)}}.choix .ph{{grid-row:1/3;aspect-ratio:1;outline-offset:2px}}.choix b{{margin:0;align-self:end}}.choix .d{{align-self:start}}
 #resa{{height:100dvh}}
 .pan{{width:100vw;margin:auto 0 0;inset:auto 0 0}}
}}
@media (prefers-reduced-motion:reduce){{*,*::before{{animation:none!important;transition:none!important}}html{{scroll-behavior:auto}}}}
</style>
<script>document.documentElement.classList.add("js")</script>
</head>
<body>
<header id="tete"><div>
 <button type="button" class="ouvre-menu" data-ouvre="menu" aria-label="Menu"><svg viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M2 8h24M2 14h24M2 20h24"/></svg><span class="m">{t("Menu", "Menu", "القائمة")}</span></button>
 <a class="nom" href="#haut" aria-label="WAFLA">WAFLA</a>
 <button type="button" class="res" data-ouvre="resa">{t(RES)}</button>
</div></header>

<main>
<div class="ouv" id="haut">{img(W['galerie'][0], '(max-aspect-ratio:4/3) 134vh, 100vw', 'WAFLA', True)}
 <div class="ouv-in">{sceau()}<h1>{t(W['h1'])}</h1>
  <button type="button" class="btn" data-ouvre="resa">{t("Réserver mon séjour", "Book my stay", "احجزوا إقامتكم")}</button></div>
</div>

<section id="logements"><div class="chapo"><h2>{t(W['logts_h2'])}</h2><p>{t(W['intro'])}</p></div>
 <div class="in"><ul class="rangee">{logts}</ul></div></section>

<section id="photos"><div class="chapo"><h2>{t("Au fil des jours", "Day by day", "يومًا بعد يوم")}</h2></div><ul class="bande">{bande}</ul></section>

<section id="siwa"><div class="chapo"><h2>{t("Autour de Siwa", "Around Siwa", "حول سيوة")}</h2></div>
 <div class="in"><ul class="rangee lieux">{oasis}</ul><p class="credit">{W['oasis_credit']}</p></div></section>

<section id="avis" class="avis"><div class="in"><h2>{t("9,8 sur 10", "9.8 out of 10", "9.8 من 10")}</h2>
 <p class="d" style="margin-top:12px">{t("134 avis vérifiés sur Booking.com", "134 verified reviews on Booking.com", "134 تقييمًا موثقًا على Booking.com")}</p>
 <ul class="cites" id="cites">{cites}</ul>
 <p class="d"><button type="button" class="lien" id="orig"></button></p>
 <div class="fl-av"><button type="button" data-pas="-1" aria-label="Avis précédent · Previous · السابق"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3"><path d="M15 4l-8 8 8 8"/></svg></button><button type="button" data-pas="1" aria-label="Avis suivant · Next · التالي"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3"><path d="M9 4l8 8-8 8"/></svg></button></div>
</div></section>

<section id="infos"><div class="in"><h2 style="text-align:center">{t("Infos pratiques", "Good to know", "معلومات عملية")}</h2><div class="acc">{acc}</div></div></section>
</main>

<footer>{sceau().replace('id="wh"', 'id="wh2"').replace('id="wb"', 'id="wb2"').replace('#wh"', '#wh2"').replace('#wb"', '#wb2"')}
 <p><a class="lien" href="{wa}" target="_blank" rel="noopener">WhatsApp <bdi dir="ltr">{s['tel_display']}</bdi></a></p>
 <p><a class="lien" href="mailto:{s['email']}" dir="ltr">{s['email']}</a></p>
 <p class="petit">© 2026 WAFLA. {t("Site pilote par Kapicua.", "Pilot site by Kapicua.", "موقع تجريبي من Kapicua.")} <a class="lien" href="gestion/">{t("Espace gestion", "Back office", "لوحة الإدارة")}</a></p>
</footer>

<dialog class="menu" id="menu" aria-label="Menu">{FERMER}<div class="menu-in">{sceau().replace('id="wh"', 'id="wh3"').replace('id="wb"', 'id="wb3"').replace('#wh"', '#wh3"').replace('#wb"', '#wb3"')}
 <nav>{menu}</nav><button type="button" class="btn plein" data-ouvre="resa">{t(RES)}</button>
 <p class="d"><a class="lien" href="{wa}" target="_blank" rel="noopener">{t("Écrire sur WhatsApp", "Message on WhatsApp", "راسلونا عبر واتساب")}</a></p>
 <div class="langs" id="langs" role="group" aria-label="Langue · Language · اللغة">{langs}</div></div></dialog>
{fiches}
<dialog class="pan" id="resa" aria-label="Réserver · Book · احجز">{FERMER}<div class="pan-in">
 <div class="fil"><button type="button" class="retour" id="retour" aria-label="Retour · Back · رجوع" hidden><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3"><path d="M15 4l-8 8 8 8"/></svg></button><i id="fil"></i></div>
 <form id="f" novalidate>
  <fieldset><h2 tabindex="-1">{t("Où voulez-vous dormir ?", "Where would you like to sleep?", "أين تودّون الإقامة؟")}</h2><div class="choix">{choix}</div></fieldset>
  <fieldset><h2 tabindex="-1">{t("Vous serez combien ?", "How many of you?", "كم عددكم؟")}</h2><div class="nb">{nb}</div></fieldset>
  <fieldset><h2 tabindex="-1">{t("Quelles sont vos dates ?", "What are your dates?", "ما هي تواريخكم؟")}</h2><div class="dates">
   <label class="champ"><span>{t("Arrivée", "Arrival", "الوصول")}</span><input name="arrivee" type="date"></label>
   <label class="champ"><span>{t("Départ", "Departure", "المغادرة")}</span><input name="depart" type="date"></label></div>
   <div class="total" id="total" aria-live="polite" hidden><span id="total-t"></span><b id="total-m"></b></div>{suite}</fieldset>
  <fieldset><h2 tabindex="-1">{t("À quel nom ?", "What name is it under?", "باسم مَن؟")}</h2><label class="champ"><span>{t("Prénom et nom", "Full name", "الاسم الكامل")}</span><input name="nom" autocomplete="name" enterkeyhint="next"></label>{suite}</fieldset>
  <fieldset><h2 tabindex="-1">{t("Où vous répondre ?", "Where can we reach you?", "كيف نردّ عليكم؟")}</h2><label class="champ"><span>{t("Numéro WhatsApp ou téléphone, avec l'indicatif", "WhatsApp or phone number, with country code", "رقم واتساب أو الهاتف، مع رمز الدولة")}</span><input name="tel" type="tel" autocomplete="tel" dir="ltr" enterkeyhint="next"></label>{suite}</fieldset>
  <fieldset><h2 tabindex="-1">{t("Tout est bon ?", "All good?", "هل كل شيء صحيح؟")}</h2><div class="res-l" id="res-l"></div>
   <label class="champ"><span>{t("Un mot pour nous, facultatif", "A note for us, optional", "ملاحظة لنا، اختيارية")}</span><textarea name="note"></textarea></label>
   <button class="btn plein">{t("Envoyer la demande", "Send request", "إرسال الطلب")}</button><p class="d">{t(W['mention'])}</p></fieldset>
  <p class="err" id="err" role="alert"></p>
 </form></div></dialog>
<dialog class="vis" id="vis" aria-label="Photos">{FERMER}<ul></ul></dialog>

<script src="config.js"></script>
<script src="../kp-app/store.js"></script>
<script>
(function () {{
 var H = document.documentElement, LG = {json.dumps(list(LANGS))}, TX = {json.dumps(TX, ensure_ascii=False)}, LOGTS = {json.dumps(LOGTS, ensure_ascii=False)}, PRIX = {json.dumps(PRIX)}, PERS = {json.dumps(PERS, ensure_ascii=False)}, IDS = {json.dumps(IDS)};
 function $(s) {{ return document.querySelector(s); }}
 function $$(s) {{ return [].slice.call(document.querySelectorAll(s)); }}
 function esc(s) {{ return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {{ return {{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}}[c]; }}); }}
 function li() {{ return Math.max(0, LG.indexOf(H.lang)); }}
 function trois(a) {{ return LG.map(function (l, i) {{ return '<span lang="' + l + '">' + esc(a[i]) + "</span>"; }}).join(""); }}
 var f = $("#f"), cle = "wafla-lang";

 /* Photos : fondu une fois chargées */
 function fondu(i) {{ if (i.complete && i.naturalWidth) i.classList.add("la"); else {{ i.addEventListener("load", function () {{ i.classList.add("la"); }}); i.addEventListener("error", function () {{ i.classList.add("la"); }}); }} }}
 $$(".ph img").forEach(fondu);

 /* Panneaux : un seul ouvert à la fois, et le bouton retour du téléphone le ferme */
 var ouvert = null;
 function ferme(parRetour) {{ if (!ouvert) return; var d = ouvert; ouvert = null; d.close(); H.style.overflow = ""; if (!parRetour && history.state && history.state.pan) history.back(); }}
 function ouvre(id) {{ var d = document.getElementById(id), avait = !!ouvert; if (avait) {{ ouvert.close(); }} ouvert = d; d.showModal(); d.scrollTop = 0; H.style.overflow = "hidden"; if (!avait) history.pushState({{ pan: 1 }}, ""); }}
 addEventListener("popstate", function () {{ ferme(true); }});
 $$("dialog").forEach(function (d) {{ d.addEventListener("cancel", function (e) {{ e.preventDefault(); ferme(); }}); d.addEventListener("click", function (e) {{ if (e.target === d) ferme(); }}); }});
 document.addEventListener("click", function (e) {{
  var o = e.target.closest("[data-ouvre]"), x = e.target.closest("[data-ferme]"), p = e.target.closest("[data-photo]");
  if (o) {{ ouvre(o.dataset.ouvre); if (o.dataset.ouvre === "resa" && document.contains(f)) {{ if (o.dataset.logt) {{ prendre(+o.dataset.logt); va(1); }} else va(etape); }} }}
  else if (p) photo(+p.dataset.photo);
  else if (x) {{ var h = x.getAttribute("href"); if (h) e.preventDefault(); ferme(); if (h) setTimeout(function () {{ var c = $(h); if (c.tagName === "DETAILS") c.open = true; c.scrollIntoView(); }}, 60); }}
 }});
 function photo(i) {{
  var u = $("#vis ul"); if (!u.children.length) {{ u.innerHTML = IDS.map(function (n) {{ return '<li><img loading="lazy" alt="" src="' + n + '"></li>'; }}).join(""); }}
  ouvre("vis"); u.children[i].scrollIntoView({{ behavior: "instant", inline: "center" }});
 }}

 /* Glissement continu, en boucle sans couture. Un doigt posé rend la main au visiteur ; ça repart 2,5 s après. */
 function glisse(u) {{
  var box, an, P, D, vu = false, tactile = false, att, large = innerWidth;
  function sens() {{ return H.dir === "rtl" ? -1 : 1; }}
  function lance(x) {{
   P = Math.abs(u.children[u.children.length / 2].offsetLeft - u.children[0].offsetLeft); D = P / (innerWidth < 761 ? 38 : 52) * 1000;
   box.scrollLeft = 0; an = u.animate([{{ transform: "translate3d(0,0,0)" }}, {{ transform: "translate3d(" + -sens() * P + "px,0,0)" }}], {{ duration: D, iterations: Infinity }});
   an.currentTime = (x % P) / P * D; if (!vu) an.pause();
  }}
  function main() {{ if (an) {{ var x = (an.currentTime % D) / D * P; an.cancel(); an = null; box.scrollLeft = sens() * x; }} reprend(); }}
  function reprend() {{ clearTimeout(att); att = setTimeout(function () {{ if (!box) return; if (tactile || ouvert || box.querySelector(":focus-visible")) return reprend(); if (!an) lance(Math.abs(box.scrollLeft)); }}, 2500); }}
  function monte() {{
   if (box || u.scrollWidth - u.clientWidth < 8) return;
   [].slice.call(u.children).forEach(function (c) {{ var k = c.cloneNode(true); k.setAttribute("aria-hidden", "true"); k.querySelectorAll("button").forEach(function (b) {{ b.tabIndex = -1; }}); u.appendChild(k); k.querySelectorAll("img").forEach(fondu); }});
   box = document.createElement("div"); box.className = "glisse"; u.before(box); box.appendChild(u); u.classList.add("gl");
   ["touchstart", "pointerdown", "wheel", "focusin"].forEach(function (k) {{ box.addEventListener(k, function (e) {{
    if (k === "wheel" && Math.abs(e.deltaX) <= Math.abs(e.deltaY)) return; if (k === "focusin" && !e.target.matches(":focus-visible")) return;
    if (k === "touchstart") tactile = true; main(); }}, {{ passive: true }}); }});
   ["touchend", "touchcancel"].forEach(function (k) {{ box.addEventListener(k, function () {{ tactile = false; reprend(); }}, {{ passive: true }}); }});
   box.addEventListener("scroll", function () {{ if (!an) reprend(); }}, {{ passive: true }});
   if (matchMedia("(hover:hover)").matches) {{ box.addEventListener("mouseenter", function () {{ if (an) an.pause(); }}); box.addEventListener("mouseleave", function () {{ if (an && vu) an.play(); }}); }}
   new IntersectionObserver(function (e) {{ vu = e[0].isIntersecting; if (vu) box && box.querySelectorAll("img").forEach(function (i) {{ i.loading = "eager"; }}); if (an) an[vu ? "play" : "pause"](); }}, {{ rootMargin: "300px 0px" }}).observe(box);
   lance(0);
  }}
  function demonte() {{ if (!box) return; clearTimeout(att); if (an) an.cancel(); an = null; box.before(u); box.remove(); box = null; u.classList.remove("gl"); u.querySelectorAll('[aria-hidden="true"]').forEach(function (k) {{ if (k.parentNode === u) k.remove(); }}); }}
  addEventListener("resize", function () {{ if (innerWidth !== large) {{ large = innerWidth; demonte(); monte(); }} }});
  new MutationObserver(function () {{ demonte(); monte(); }}).observe(H, {{ attributes: true, attributeFilter: ["dir"] }});
  monte();
 }}
 if (!matchMedia("(prefers-reduced-motion:reduce)").matches && Element.prototype.animate) $$(".rangee,.bande").forEach(glisse);

 /* Séjour */
 function iso(d) {{ return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); }}
 var auj = iso(new Date(Date.now() + new Date().getTimezoneOffset() * 6e4 + 2 * 36e5));

 f.arrivee.min = f.depart.min = auj;
 var F = $$("#f fieldset"), etape = 0, logt = -1, pers = 0;
 function nuits() {{ return f.arrivee.value && f.depart.value ? Math.round((new Date(f.depart.value + "T12:00") - new Date(f.arrivee.value + "T12:00")) / 864e5) : 0; }}
 function lendemain(v) {{ var d = new Date(v + "T12:00"); d.setDate(d.getDate() + 1); return iso(d); }}
 function fdate(s) {{ return new Date(s + "T12:00").toLocaleDateString(["fr-FR", "en-GB", "ar-EG-u-nu-latn"][li()], {{ day: "numeric", month: "long" }}); }}
 function montant() {{ return nuits() * PRIX[logt][pers - 1]; }}
 function periode() {{ var n = nuits(); return TX.du[li()].replace("{{a}}", fdate(f.arrivee.value)).replace("{{b}}", fdate(f.depart.value)).replace("{{n}}", n + " " + TX.nuit[li()][n > 1 ? 1 : 0]); }}
 /* Dates déjà prises (Airbnb, Booking) : lues par /api/wafla/disponibilites. Sans réponse, la demande reste possible. */
 var PRISES = [];
 function litDates() {{ return fetch("/api/wafla/disponibilites").then(function (r) {{ return r.ok ? r.json() : {{}}; }}).then(function (x) {{ PRISES = x.logements || PRISES; if (document.contains(f)) total(); }}).catch(function () {{}}); }}
 function occupe(i) {{ return (PRISES[i] || []).filter(function (p) {{ return p[0] < f.depart.value && f.arrivee.value < p[1]; }})[0]; }}
 function pris() {{
  if (logt < 0 || nuits() <= 0) return ""; var p = occupe(logt); if (!p) return "";
  var m = TX.pris[li()].replace("{{a}}", fdate(p[0])).replace("{{b}}", fdate(p[1]));
  for (var i = 0; i < LOGTS.length; i++) if (PRISES[i] && PRIX[i].length >= pers && !occupe(i)) return m + " " + TX.libre[li()].replace("{{l}}", LOGTS[i][li()]);
  return m;
 }}
 litDates();
 function prendre(i) {{ logt = i; var max = PRIX[i].length; if (pers > max) pers = 0; $$("[data-nb]").forEach(function (b) {{ b.hidden = +b.dataset.nb > max; }}); marque(); }}
 function marque() {{ $$("[data-choix]").forEach(function (b) {{ b.setAttribute("aria-pressed", +b.dataset.choix === logt); }}); $$("[data-nb]").forEach(function (b) {{ b.setAttribute("aria-pressed", +b.dataset.nb === pers); }}); total(); }}
 function total() {{
  if (f.arrivee.value) f.depart.min = lendemain(f.arrivee.value);
  var non = pris(), ok = nuits() > 0 && logt >= 0 && pers > 0 && !non; $("#total").hidden = !ok; if (non && etape === 2) $("#err").textContent = non; if (!ok) return;
  $("#total-t").textContent = periode(); $("#total-m").textContent = montant() + "\u00a0€";
  $("#res-l").innerHTML = F[0].querySelectorAll(".ph")[logt].outerHTML + "<div><b>" + esc(LOGTS[logt][li()]) + "</b>" + esc(PERS[pers - 1][li()]) + "<br>" + esc(periode()) + "<br>" + montant() + "\u00a0€</div>"; $$("#res-l img").forEach(fondu);
 }}
 /* Une question à la fois */
 function va(i) {{
  etape = i; $("#err").textContent = ""; F.forEach(function (x, k) {{ x.classList.toggle("la", k === i); }});
  $("#retour").hidden = i === 0; $("#fil").style.setProperty("--p", (i + 1) / F.length * 100 + "%"); total(); $("#resa").scrollTop = 0;
  var c = (i === 3 || i === 4) ? F[i].querySelector("input") : F[i].querySelector("h2"); c.focus({{ preventScroll: true }});
 }}
 function manque() {{
  if (etape === 2) return !f.arrivee.value || !f.depart.value ? "dates" : nuits() <= 0 ? "ordre" : "";
  if (etape === 3) return f.nom.value.trim() ? "" : "nom";
  if (etape === 4) return f.tel.value.replace(/[^0-9]/g, "").length > 5 ? "" : "tel";
  return "";
 }}
 function suite() {{ var m = manque(); if (m) {{ $("#err").textContent = TX[m][li()]; return; }} if (etape === 2 && pris()) {{ total(); return; }} va(etape + 1); }}
 $("#retour").onclick = function () {{ va(etape - 1); }};
 $$("[data-suite]").forEach(function (b) {{ b.onclick = suite; }});
 $$("[data-choix]").forEach(function (b) {{ b.onclick = function () {{ prendre(+b.dataset.choix); va(1); }}; }});
 $$("[data-nb]").forEach(function (b) {{ b.onclick = function () {{ pers = +b.dataset.nb; marque(); va(2); }}; }});
 f.arrivee.addEventListener("change", function () {{ if (f.depart.value && nuits() <= 0) f.depart.value = ""; total(); }});
 f.depart.addEventListener("change", total);
 f.addEventListener("input", function () {{ $("#err").textContent = ""; }});
 f.addEventListener("keydown", function (e) {{ if (e.key === "Enter" && e.target.tagName === "INPUT") {{ e.preventDefault(); suite(); }} }});

 f.onsubmit = async function (ev) {{
  ev.preventDefault(); if (etape !== F.length - 1) return;
  var err = $("#err"), n = nuits(), b = F[etape].querySelector(".btn"); err.textContent = "";
  var ex = ["Départ : " + f.depart.value + " (" + n + " nuit" + (n > 1 ? "s" : "") + ")", "Montant : " + montant() + " €"];
  if (f.note.value.trim()) ex.push(f.note.value.trim()); ex.push("langue du client : " + H.lang.toUpperCase()); b.disabled = true;
  await litDates(); if (pris()) {{ b.disabled = false; va(2); return; }}
  try {{
   await KPStore.demande({{ genre: "rdv", date: f.arrivee.value, heure: "", personnes: String(pers), prestation: LOGTS[logt][0], nom: f.nom.value.trim(), tel: f.tel.value.trim(), email: "", note: ex.join(" — ") }});
   $("#resa .pan-in").innerHTML = '<h2 style="padding-top:20px">' + trois(TX.ok_t) + '</h2><p style="margin-top:16px">' + trois(TX.ok_p) + "</p>";
  }} catch (e) {{ err.textContent = TX.err[li()]; b.disabled = false; }}
 }};

 /* Avis : un à la fois, traduit, avec l'original à la demande */
 var C = $$(".cite"), k = 0, vo = false, OR = [["Voir l’original", "Voir la traduction"], ["See original", "See translation"], ["النص الأصلي", "الترجمة"]];
 function avis() {{ C.forEach(function (c, i) {{ var meme = c.dataset.src === H.lang; c.classList.toggle("la", i === k); c.querySelector(".orig").hidden = !(vo || meme); c.querySelectorAll(".trad").forEach(function (b) {{ b.hidden = vo || meme; }}); }}); var o = $("#orig"); o.textContent = OR[li()][vo ? 1 : 0]; o.parentNode.style.visibility = C[k].dataset.src === H.lang ? "hidden" : ""; }}
 $("#orig").onclick = function () {{ vo = !vo; avis(); }};
 $$("[data-pas]").forEach(function (b) {{ b.onclick = function () {{ k = (k + +b.dataset.pas + C.length) % C.length; vo = false; avis(); }}; }});

 /* Carte : chargée seulement quand on ouvre « Venir » */
 var carte = $("#carte"); function plan() {{ if ($("#venir").open && carte.dataset.l !== H.lang) {{ carte.dataset.l = H.lang; carte.src = carte.dataset.src + H.lang; }} }} $("#venir").addEventListener("toggle", plan);

 function choisir(l) {{
  H.lang = l; H.dir = l === "ar" ? "rtl" : "ltr"; $$("#langs button").forEach(function (b) {{ b.setAttribute("aria-pressed", b.dataset.l === l); }});
  try {{ localStorage.setItem(cle, l); }} catch (e) {{}}
  if (document.contains(f)) total(); avis(); plan();
 }}
 $$("#langs button").forEach(function (b) {{ b.onclick = function () {{ choisir(b.dataset.l); }}; }});

 KPStore.publique().then(function (p) {{ var s = p.site || {{}}, m = s.ferme ? s.ferme_msg || "Complet · Fully booked · مكتمل الحجز" : s.annonce; if (m) $("main").insertAdjacentHTML("afterbegin", '<div class="annonce" style="padding-top:78px">' + esc(m) + "</div>"); }}).catch(function () {{}});
 var tete = $("#tete"); function defile() {{ tete.classList.toggle("pose", scrollY > innerHeight * .55); }} addEventListener("scroll", defile, {{ passive: true }}); defile();
 var l; try {{ l = localStorage.getItem(cle); }} catch (e) {{}}
 if (LG.indexOf(l) < 0) {{ var nv = (navigator.language || "fr").slice(0, 2); l = LG.indexOf(nv) >= 0 ? nv : "en"; }}
 choisir(l);
}})();
</script>
</body>
</html>
"""
