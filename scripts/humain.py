#!/usr/bin/env python3
"""Retire des sites pilotes ce qui fait « page générée » : surtitres, flèches, italiques colorées, points de statut,
apparitions au défilement, numéros décoratifs, grilles de cartes à icônes. Relançable ; appelé aussi à la fin de build.py."""
import os, re

PUB = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "public")
MAISON = "black-swan chef-carte-d-or lbp-charpente malol mc-coaching modernisme saint-barth-baby-sitting spim-menuiserie splash villa-management-services change-caraibes la-fayette leo-estate wafla offre/dossier".split()
BASE = "brin-d-ile laplace-services les-bananiers ti-corail ti-salon we-play".split()

CSS_MAISON = """
.caps:not(.bdc):has(+h1),.caps:has(+h2),.caps:has(+.filet),.caps:has(+.filet)+.filet,.titre .trait{display:none}
.caps:has(+h2)+h2,.filet+h2{margin-top:0!important}
h1 em,h1 i,h2 em,.ouv h1 em,.heros h1 em,.pros h2 em,.montants h2 em{font-style:normal;color:inherit}
.lead,.maison .lead,.boutique .lead,.lieu .lead,.rom,.devise,.groupe-t .nb,.citation blockquote,.cadre .etiq b,.ligne:hover h3{font-style:normal}
.btn svg:has(path[d^="M4 12h15"]),.fl,.dispo i,.statut i,.ph-logt .num,ol.etapes .num{display:none!important}
.js [data-rv],[data-rv]{opacity:1;transform:none;transition:none}
"""
CSS_BASE = """
.kicker:has(+h1),.kicker:has(+h2),.card .ico{display:none}
body .hero h1 em,body .hero h1 .hand,body .hero h1 .s,body .hero h1 span.j{font-family:inherit;font-style:normal;font-size:inherit;color:inherit;letter-spacing:inherit}
.cards{grid-template-columns:repeat(2,minmax(0,1fr));gap:0 56px;margin-top:32px}
.cards .card{background:none;border:0;border-top:1px solid var(--line);border-radius:0;box-shadow:none;padding:20px 0 24px;transform:none}
.cards .card h3{margin-bottom:4px}
@media (max-width:700px){.cards{grid-template-columns:1fr}}
"""
TEXTES = {
    "les-bananiers": [("Simple, généreux, convivial", "Ce qu'on mange ici"), ("Simple, generous, friendly", "What we serve"),
                      ("l'esprit d'une vraie table de quartier", "l'esprit d'une table de quartier")],
    "ti-corail": [("cuisine en toute simplicité les produits de l'île", "cuisine les produits de l'île")],
    "ti-salon": [("Prendre soin, simplement", "Le salon de La Pointe"), ("Simply, beautifully cared for", "The salon at La Pointe"),
                 ("ou un vrai moment de soin", "ou un soin")],
    "wafla": [("</h1>\n <figure", '</h1>\n <p class="k-note"><span lang="fr">9,8 / 10 sur Booking · 134 avis vérifiés</span><span lang="en">9.8 / 10 on Booking · 134 verified reviews</span><span lang="ar">9.8 / 10 على Booking · 134 تقييمًا موثقًا</span></p>\n <figure')],
    "conciergerie": [(' <span aria-hidden="true">&#8594;</span>', '')],
    "encargalo": [('<span lang="fr">Noël 2026</span>', '<span lang="fr">Idées cadeaux</span>'), ('<span lang="en">Christmas 2026</span>', '<span lang="en">Gift ideas</span>'),
                  ('<span lang="es">Navidad 2026</span>', '<span lang="es">Ideas de regalo</span>'), ('<span lang="fr">Noël</span>', '<span lang="fr">Cadeaux</span>'),
                  ('<span lang="en">Christmas</span>', '<span lang="en">Gifts</span>'), ('<span lang="es">Navidad</span>', '<span lang="es">Regalos</span>'),
                  ('"Regalo de Navidad "', '"Regalo "'), ('gift: "Regalo de Navidad"', 'gift: "Idea de regalo"'), ('gift: "Cadeau de Noël"', 'gift: "Idée cadeau"'), ('gift: "Christmas gift"', 'gift: "Gift idea"')],
    "la-fayette": [("Simple <em>comme un clic</em>", "Comment commander"), ("As simple <em>as a click</em>", "How to order")],
    "saint-barth-baby-sitting": [("Une garde, <em>simplement</em>", "Faire garder vos enfants"), ("Childcare, <em>made simple</em>", "Book a babysitter"),
                                 ("Un cuidado, <em>sin complicaciones</em>", "Reservar una niñera"), ("Um cuidado, <em>simplesmente</em>", "Reservar uma babysitter")],
}

# Pages longues : listes repliées derrière un bouton. (sélecteur, visibles sur téléphone, visibles sur ordinateur ; 0 = tout)
PLIS = {
    "conciergerie": [("#sv-grid", 3, 6), ("#dp-act", 4, 0), (".heritage .facts", 3, 0)],
    "leo-estate": [(".biens", 3, 0), ("#las-terrenas .liste", 3, 0), (".equipe", 1, 2)],
    "offre": [(".prices", 3, 0)],
    "wafla": [("#avis .citations", 2, 3), (".grille-ph", 5, 0)],
    "la-fayette": [("#vins", 4, 6)],
}
# Marges des sections resserrées sur téléphone
LEGER = {"wafla": ".k-note{margin-top:18px;font-size:17px;font-weight:500}.lieu,#oasis .ligne p{display:none}@media (max-width:700px){.faits,.scores{display:none!important}}\n"}
COURT = {"wafla": ".scores{grid-template-columns:1fr 1fr!important;gap:0 26px!important}", "leo-estate": ".cat{aspect-ratio:16/7!important}",
         "conciergerie": ".dp-svc,.dp-r .eyebrow:has(+.dp-svc){display:none}"}
SERRE = {"conciergerie": "section:not(.hero):not(.contact)", "leo-estate": ".s", "wafla": ".s", "offre": ".sec", "change-caraibes": ".bloc,#services,#or,#montants,#acces",
         "la-fayette": ".bloc,.pros", "encargalo": ".xmas,.cotiza,.edit,.pts,.info"}

PLI_JS = """<script id="k-pli">(function(){var P=%s,H=document.documentElement,T={fr:["Voir tout","Réduire"],en:["See all","Show less"],es:["Ver todo","Ver menos"],pt:["Ver tudo","Ver menos"],it:["Vedi tutto","Riduci"],de:["Alle anzeigen","Weniger"],ar:["عرض الكل","عرض أقل"]};
function lg(){return T[H.lang]||T[H.dataset.lang]||T.fr}
P.forEach(function(p,i){var L=document.querySelector(p[0]);if(!L)return;L.classList.add("k-pli","k-pli"+i);var b=document.createElement("button");b.type="button";b.className="k-tout";L.after(b);
function maj(){var n=matchMedia("(max-width:700px)").matches?p[1]:p[2],c=L.children.length,o=L.classList.contains("k-ouvert");b.hidden=!n||c<=n;b.textContent=lg()[o?1:0]+(o?"":" ("+c+")");b.setAttribute("aria-expanded",o)}
b.onclick=function(){var o=L.classList.toggle("k-ouvert");maj();if(!o)L.scrollIntoView({block:"start"})};
function cible(h){var e=h&&h.length>1&&document.getElementById(h.slice(1));if(e&&e!==L&&L.contains(e)){L.classList.add("k-ouvert");maj()}}
document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest('a[href^="#"]');if(a)cible(a.getAttribute("href"))},true);
var z=L.closest("section");z&&["input","click"].forEach(function(k){z.addEventListener(k,function(e){if(p[0]==="#sv-grid"&&!L.contains(e.target)&&e.target!==b&&e.target.closest("input,button")){L.classList.add("k-ouvert");maj()}})});
new MutationObserver(maj).observe(L,{childList:true});new MutationObserver(maj).observe(H,{attributes:true,attributeFilter:["lang","data-lang"]});addEventListener("resize",maj);maj();cible(location.hash)})})();</script>"""


def plis(slug):
    import json
    P = PLIS.get(slug, []); css = ""
    for i, (_, m, o) in enumerate(P):
        if m: css += f"@media (max-width:700px){{.k-pli{i}:not(.k-ouvert)>:nth-child(n+{m + 1}){{display:none!important}}}}\n"
        if o: css += f"@media (min-width:701px){{.k-pli{i}:not(.k-ouvert)>:nth-child(n+{o + 1}){{display:none!important}}}}\n"
    if P: css += ".k-tout{display:block;margin:26px auto 0;padding:13px 26px;background:none;border:1px solid currentColor;color:inherit;font:inherit;font-size:14px;cursor:pointer}.k-tout[hidden]{display:none}\n"
    css += LEGER.get(slug, "")
    if slug in SERRE: css += f"@media (max-width:700px){{{SERRE[slug]}{{padding-top:54px!important;padding-bottom:54px!important}}{COURT.get(slug, "")}}}\n"
    return css, (PLI_JS % json.dumps([list(x) for x in P]) if P else "")


def passer(slugs, css):
    for slug in slugs:
        plus, js = plis(slug)
        p = os.path.join(PUB, slug, "index.html")
        if not os.path.exists(p): continue
        s = open(p, encoding="utf-8").read()
        if css: s = re.sub(r'<style id="k-humain">.*?</style>\n?', "", s, flags=re.S)
        s = re.sub(r'<style id="k-long">.*?</style>\n?|<script id="k-pli">.*?</script>\n?', "", s, flags=re.S)
        if css: s = s.replace("</head>", f'<style id="k-humain">{css}</style>\n</head>', 1)
        if plus: s = s.replace("</head>", f'<style id="k-long">\n{plus}</style>\n</head>', 1)
        if js:
            i = s.rindex("</body>"); s = s[:i] + js + "\n" + s[i:]
        for a, b in TEXTES.get(slug, []): s = s.replace(a, b)
        assert 'id="k-humain"' in s, slug
        open(p, "w", encoding="utf-8").write(s)


def tout():
    passer(MAISON, CSS_MAISON); passer(BASE, CSS_BASE)
    passer(["conciergerie", "offre", "encargalo"], "")  # leur bloc k-humain est écrit à la main


if __name__ == "__main__":
    tout()
