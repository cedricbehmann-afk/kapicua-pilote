# Contenus des 5 premiers sites pilotes — uniquement des informations publiques vérifiées
# (base Assistant Rabe + access.sb / guides). Pas de prix, rien d'inventé.
from urllib.parse import quote


def fav(letter, bg, fg):
    svg = (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><rect width='64' height='64' rx='14' fill='{bg}'/>"
           f"<text x='32' y='44' font-size='34' text-anchor='middle' font-family='Georgia,serif' fill='{fg}'>{letter}</text></svg>")
    return quote(svg)


def ico(path):
    return f'<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{path}</svg>'


I_CUP = ico('<path d="M4 9h13v5a6 6 0 0 1-6 6H10a6 6 0 0 1-6-6z"/><path d="M17 11h1.5a2.5 2.5 0 0 1 0 5H17"/><path d="M8 2.5c-.6 1 .6 1.8 0 3M12 2.5c-.6 1 .6 1.8 0 3"/>')
I_FISH = ico('<path d="M3 12c3-5 9-6 13-3l5-3v12l-5-3c-4 3-10 2-13-3z"/><circle cx="8" cy="11" r=".8" fill="currentColor"/>')
I_BAG = ico('<path d="M5 8h14l-1 13H6z"/><path d="M9 8a3 3 0 0 1 6 0"/>')
I_LEAF = ico('<path d="M5 19c0-9 6-14 15-14 0 9-5 15-14 15"/><path d="M5 19 14 10"/>')
I_STAR = ico('<path d="m12 3 2.6 5.6 6.1.7-4.5 4.2 1.2 6L12 16.6 6.6 19.5l1.2-6L3.3 9.3l6.1-.7z"/>')
I_PIE = ico('<circle cx="12" cy="12" r="9"/><path d="M12 3v9l7 5"/><circle cx="9" cy="8" r=".8" fill="currentColor"/><circle cx="15" cy="9" r=".8" fill="currentColor"/><circle cx="8" cy="14" r=".8" fill="currentColor"/>')
I_GLASS = ico('<path d="M7 3h10l-1 7a4 4 0 0 1-8 0z"/><path d="M12 14v6M8 21h8"/>')
I_POT = ico('<path d="M4 10h16v3a8 8 0 0 1-16 0z"/><path d="M2 10h20M9 6c0-1 1-1 1-2M14 6c0-1 1-1 1-2"/>')
I_SUN = ico('<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>')
I_FIRE = ico('<path d="M12 22c4 0 7-3 7-7 0-4-3-6-4-10-2 2-3 4-3 6-1-1-2-2-2-4-3 3-5 6-5 8 0 4 3 7 7 7z"/>')
I_BOWL = ico('<path d="M3 11h18a9 9 0 0 1-18 0z"/><path d="M8 7c1-2 3-2 4 0 1-2 3-2 4 0"/>')
I_SCIS = ico('<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M8.1 8.1 20 20M8.1 15.9 20 4"/>')
I_DROP = ico('<path d="M12 2.5S5 10 5 14.5a7 7 0 0 0 14 0C19 10 12 2.5 12 2.5z"/>')
I_SPARK = ico('<path d="M12 2v6M12 16v6M2 12h6M16 12h6M5 5l3.5 3.5M15.5 15.5 19 19M5 19l3.5-3.5M15.5 8.5 19 5"/>')
I_WAVE = ico('<path d="M3 8c3-3 6 3 9 0s6 3 9 0M3 14c3-3 6 3 9 0s6 3 9 0"/>')

SITES = []

# ───────────────────────── 1. LA CRÊPERIE ─────────────────────────
crepe_svg = """
<svg viewBox="0 0 520 440" role="img" aria-label="Crêpe pliée et café">
 <defs>
  <radialGradient id="cg" cx="45%" cy="40%" r="70%"><stop offset="0" stop-color="#F6CF7E"/><stop offset=".7" stop-color="#E5A94A"/><stop offset="1" stop-color="#C98A2E"/></radialGradient>
  <pattern id="mar" width="40" height="22" patternUnits="userSpaceOnUse"><rect width="40" height="22" fill="#FBF6EC"/><rect y="0" width="40" height="9" fill="#1D2D50"/></pattern>
 </defs>
 <ellipse cx="230" cy="270" rx="200" ry="150" fill="url(#mar)" opacity=".18"/>
 <ellipse cx="225" cy="285" rx="178" ry="120" fill="#fff" stroke="#1D2D50" stroke-width="4"/>
 <ellipse cx="225" cy="285" rx="140" ry="92" fill="none" stroke="#1D2D50" stroke-opacity=".15" stroke-width="2"/>
 <path d="M95 300 Q120 170 300 150 Q360 230 340 330 Q220 360 95 300Z" fill="url(#cg)"/>
 <path d="M95 300 Q210 255 340 330" fill="none" stroke="#B5781F" stroke-width="3" opacity=".6"/>
 <path d="M300 150 Q300 250 340 330" fill="none" stroke="#B5781F" stroke-width="2" opacity=".35"/>
 <g fill="#B0701C" opacity=".45">
  <ellipse cx="190" cy="215" rx="9" ry="5"/><ellipse cx="240" cy="190" rx="6" ry="4"/><ellipse cx="160" cy="265" rx="7" ry="4"/>
  <ellipse cx="275" cy="245" rx="10" ry="5"/><ellipse cx="225" cy="285" rx="6" ry="3"/><ellipse cx="300" cy="295" rx="7" ry="4"/>
 </g>
 <path d="M140 250 C170 230 200 260 230 236 S290 230 315 205" fill="none" stroke="#5B2E12" stroke-width="7" stroke-linecap="round"/>
 <path d="M160 285 C190 270 215 292 250 275 S300 280 325 262" fill="none" stroke="#5B2E12" stroke-width="5" stroke-linecap="round" opacity=".85"/>
 <g transform="translate(330 70)">
  <ellipse cx="85" cy="128" rx="80" ry="22" fill="#fff" stroke="#1D2D50" stroke-width="4"/>
  <path d="M30 40 h110 v40 a55 55 0 0 1-110 0z" fill="#fff" stroke="#1D2D50" stroke-width="4"/>
  <path d="M140 52 h12 a20 20 0 0 1 0 40 h-14" fill="none" stroke="#1D2D50" stroke-width="4"/>
  <ellipse cx="85" cy="40" rx="55" ry="10" fill="#6B3B1A" stroke="#1D2D50" stroke-width="4"/>
  <path d="M30 62 h110" stroke="#C8102E" stroke-width="6"/>
  <g fill="none" stroke="#1D2D50" stroke-width="3" stroke-linecap="round" opacity=".55">
   <path d="M62 22 c-8-10 8-14 0-26"/><path d="M85 18 c-8-10 8-14 0-26"/><path d="M108 22 c-8-10 8-14 0-26"/>
  </g>
 </g>
</svg>"""

SITES.append(dict(
    slug="la-creperie", name="La Crêperie", logo="La Crêperie<span style='color:var(--accent2)'>.</span>",
    title="La Crêperie — Galettes, crêpes & café à Gustavia, Saint-Barth",
    meta_desc="La Crêperie, rue du Roi Oscar II à Gustavia : galettes, crêpes, salades, burgers, poisson frais et vrai café. Sur place ou à emporter.",
    theme_color="#1D2D50", favicon=fav("C", "#1D2D50", "#FBF6EC"),
    fonts=[("Fraunces", "fraunces-latin-400-normal.woff2", 400), ("Fraunces", "fraunces-latin-700-normal.woff2", 700),
           ("Fraunces", "fraunces-latin-400-italic.woff2", 400, "italic"),
           ("DM Sans", "dm-sans-latin-400-normal.woff2", 400), ("DM Sans", "dm-sans-latin-500-normal.woff2", 500),
           ("DM Sans", "dm-sans-latin-700-normal.woff2", 700)],
    vars="--display:'Fraunces',Georgia,serif;--body:'DM Sans',system-ui,sans-serif;--bg:#FBF6EC;--ink:#1D2D50;--accent:#1D2D50;--onaccent:#FBF6EC;--accent2:#C8102E;--card:#fff;--line:rgba(29,45,80,.14);--navbg:rgba(251,246,236,.9);--radius:14px;--dw:700",
    css="""
.hero{padding:56px 0 0;position:relative;overflow:hidden}
.hero .wrap{display:grid;grid-template-columns:1.05fr 1fr;gap:30px;align-items:center}
.hero h1{font-size:clamp(44px,7vw,82px);letter-spacing:-.02em}
.hero h1 em{font-style:italic;font-weight:400;color:var(--accent2)}
.hero p{font-size:20px;margin:20px 0 28px;max-width:480px}
.stripes{height:56px;margin-top:40px;background:repeating-linear-gradient(180deg,#1D2D50 0 9px,#FBF6EC 9px 22px)}
.about{background:#fff}
.menu .card{border-top:5px solid var(--accent2)}
@media (max-width:760px){.hero .wrap{grid-template-columns:1fr}.hero svg{max-width:400px;margin:0 auto}}
""",
    hero=f"""<section class="hero"><div class="wrap">
 <div>
  <p class="kicker">Gustavia · Saint-Barthélemy</p>
  <h1><span lang="fr">Galettes, crêpes <em>&amp; vrai café</em></span><span lang="en">Galettes, crêpes <em>&amp; real coffee</em></span></h1>
  <p><span lang="fr">Une institution de l'île, au cœur de Gustavia. Sur place, en terrasse ou à emporter.</span><span lang="en">An island institution in the heart of Gustavia. Eat in, on the terrace, or take away.</span></p>
  <div class="actions">
   <a class="btn main" href="tel:+590590278407"><span lang="fr">Réserver · 05 90 27 84 07</span><span lang="en">Book · +590 590 27 84 07</span></a>
   <a class="btn ghost" href="#carte"><span lang="fr">Voir la carte</span><span lang="en">See the menu</span></a>
  </div>
 </div>
 {crepe_svg}
</div><div class="stripes"></div></section>""",
    nav_menu=("La carte", "Menu"),
    about_kicker=("Bienvenue", "Welcome"),
    about_title=("Du petit-déjeuner au dîner", "From breakfast to dinner"),
    about=("Alexandra et Eric vous accueillent rue du Roi Oscar II, près de la boutique Mackeen, en plein cœur de Gustavia. "
           "Une adresse idéale en famille : galettes et crêpes préparées dans les règles de l'art, mais aussi salades, burgers et poisson frais, en service continu.",
           "Alexandra and Eric welcome you on Rue du Roi Oscar II, near the Mackeen boutique, right in the heart of Gustavia. "
           "A perfect spot for families: galettes and crêpes made the traditional way, plus salads, burgers and fresh fish, served all day long."),
    menu_kicker=("À la carte", "On the menu"),
    menu_title=("De quoi régaler toute la table", "Something for everyone"),
    cards=[
        dict(fr="Galettes salées", en="Savoury galettes", dfr="Préparées dans les règles de l'art, garnies selon vos envies.", den="Made the traditional way, with the filling of your choice.", ico=I_STAR),
        dict(fr="Crêpes sucrées", en="Sweet crêpes", dfr="Le dessert préféré des petits… et des grands.", den="Everyone's favourite dessert, kids and grown-ups alike.", ico=I_PIE),
        dict(fr="Salades & burgers", en="Salads & burgers", dfr="Salade exotique, Spécial Tim Burger et autres classiques de la maison.", den="Exotic salad, the Spécial Tim Burger and other house classics.", ico=I_LEAF),
        dict(fr="Poisson frais", en="Fresh fish", dfr="Mahi-mahi sauce chien : la touche créole de la carte.", den="Mahi-mahi with sauce chien: the Creole touch on the menu.", ico=I_FISH),
        dict(fr="Coffee Corner", en="Coffee Corner", dfr="Café en grains fraîchement moulus, à table, en terrasse ou à emporter.", den="Coffee from freshly ground beans, at the table, on the terrace or to go.", ico=I_CUP),
        dict(fr="À emporter", en="Takeaway", dfr="Commandez, nous préparons, vous passez récupérer au restaurant.", den="Order ahead and pick it up at the restaurant.", ico=I_BAG),
    ],
    hours=[("Lundi – samedi", "Monday – Saturday", "9h – 22h", "9 am – 10 pm")],
    hours_note=("Service continu toute la journée.", "Non-stop service all day."),
    address=("Rue du Roi Oscar II, Gustavia<br>97133 Saint-Barthélemy", "Rue du Roi Oscar II, Gustavia<br>97133 St. Barthélemy"),
    tel_e164="+590590278407", tel_display="05 90 27 84 07", email="creperiestbarth@gmail.com",
    maps="https://www.google.com/maps/search/?api=1&query=17.89775,-62.84912",
    cta_call=("Appeler", "Call"),
))

# ───────────────────────── 2. LES BANANIERS ─────────────────────────
leaf = lambda tr, c1, c2: f"""<g transform="{tr}"><path d="M0 0 C60 -40 180 -40 260 10 C180 40 60 40 0 0Z" fill="{c1}"/>
 <path d="M0 0 C90 -8 180 0 260 10" stroke="{c2}" stroke-width="4" fill="none"/>
 <g stroke="{c2}" stroke-width="2" opacity=".55">
  <path d="M40 -3 L60 -26"/><path d="M80 -5 L104 -31"/><path d="M120 -5 L146 -30"/><path d="M160 -3 L186 -24"/><path d="M200 1 L222 -12"/>
  <path d="M40 -3 L62 18"/><path d="M80 -5 L106 22"/><path d="M120 -5 L148 24"/><path d="M160 -3 L188 22"/><path d="M200 1 L224 16"/>
 </g></g>"""

bananiers_svg = f"""
<svg class="leaves l" viewBox="0 0 340 600" preserveAspectRatio="xMinYMid meet" aria-hidden="true">
 {leaf("translate(-30 90) rotate(22)", "#2F6B45", "#1F4A30")}
 {leaf("translate(-40 300) rotate(-6)", "#3E7F52", "#1F4A30")}
 {leaf("translate(-50 520) rotate(-30)", "#2F6B45", "#1F4A30")}
</svg>
<svg class="leaves r" viewBox="0 0 340 600" preserveAspectRatio="xMaxYMid meet" aria-hidden="true">
 {leaf("translate(370 80) rotate(158)", "#3E7F52", "#1F4A30")}
 {leaf("translate(380 300) rotate(186)", "#2F6B45", "#1F4A30")}
 {leaf("translate(370 530) rotate(210)", "#3E7F52", "#1F4A30")}
</svg>"""

pizza_svg = """
<svg class="pizza" viewBox="0 0 300 300" role="img" aria-label="Pizza">
 <circle cx="150" cy="150" r="140" fill="#E9C27A"/>
 <circle cx="150" cy="150" r="140" fill="none" stroke="#C98B3E" stroke-width="10"/>
 <circle cx="150" cy="150" r="118" fill="#C4562B"/>
 <g fill="#F7EBD0"><circle cx="110" cy="105" r="22"/><circle cx="190" cy="120" r="20"/><circle cx="150" cy="190" r="24"/><circle cx="90" cy="180" r="18"/><circle cx="205" cy="195" r="17"/></g>
 <g fill="#2F6B45"><ellipse cx="120" cy="140" rx="10" ry="5" transform="rotate(-30 120 140)"/><ellipse cx="175" cy="160" rx="10" ry="5" transform="rotate(20 175 160)"/><ellipse cx="160" cy="95" rx="9" ry="4.5" transform="rotate(50 160 95)"/><ellipse cx="200" cy="225" rx="9" ry="4.5"/></g>
 <g stroke="#8E3A18" stroke-width="3" opacity=".5"><path d="M150 32 L150 268"/><path d="M48 92 L252 208"/><path d="M48 208 L252 92"/></g>
</svg>"""

SITES.append(dict(
    slug="les-bananiers", name="Les Bananiers", logo="Les Bananiers",
    title="Les Bananiers — Pizzas de Luigi & cuisine de quartier à Colombier, Saint-Barth",
    meta_desc="Les Bananiers à Colombier : pizzas fines de Luigi, cuisine française, créole, italienne et méditerranéenne, terrasse sous les bananiers. Sur place ou à emporter.",
    theme_color="#1F3A2B", favicon=fav("B", "#2F6B45", "#F3EFE4"),
    fonts=[("Playfair Display", "playfair-display-latin-400-normal.woff2", 400), ("Playfair Display", "playfair-display-latin-700-normal.woff2", 700),
           ("DM Sans", "dm-sans-latin-400-normal.woff2", 400), ("DM Sans", "dm-sans-latin-700-normal.woff2", 700),
           ("Caveat", "caveat-latin-600-normal.woff2", 600)],
    vars="--display:'Playfair Display',Georgia,serif;--body:'DM Sans',system-ui,sans-serif;--bg:#F3EFE4;--ink:#1F3A2B;--accent:#C4562B;--onaccent:#fff;--accent2:#2F6B45;--card:#FBF8F1;--line:rgba(31,58,43,.15);--navbg:rgba(243,239,228,.92);--radius:10px;--dw:700",
    css="""
.hero{position:relative;background:#1F3A2B;color:#F3EFE4;overflow:hidden;padding:90px 0 100px;text-align:center}
.hero .leaves{position:absolute;top:0;height:100%;width:30%;max-width:340px;opacity:.95}.hero .leaves.l{left:0}.hero .leaves.r{right:0}
.hero .wrap{position:relative}
.hero .script{font-family:'Caveat',cursive;font-size:34px;color:#E9C27A}
.hero h1{font-size:clamp(50px,9vw,104px);margin:6px 0 12px}
.hero p{font-size:20px;max-width:560px;margin:0 auto 30px;opacity:.92}
.hero .actions{justify-content:center}
.hero .btn.ghost{color:#F3EFE4}
.hero .pizza{width:190px;margin:44px auto 0;filter:drop-shadow(0 18px 30px rgba(0,0,0,.35))}
.menu .card h3{color:var(--accent)}
.infos-s{background:#E9E3D3}
@media (max-width:760px){.hero{padding:64px 0 70px}.hero .pizza{width:150px}.hero .leaves{width:38%;opacity:.45}}
""",
    hero=f"""<section class="hero">{bananiers_svg}<div class="wrap">
 <p class="script"><span lang="fr">Colombier · Saint-Barth</span><span lang="en">Colombier · St. Barth</span></p>
 <h1>Les Bananiers</h1>
 <p><span lang="fr">Les pizzas de Luigi et une cuisine généreuse, sous les bananiers de Colombier.</span><span lang="en">Luigi's pizzas and generous cooking, under the banana trees of Colombier.</span></p>
 <div class="actions">
  <a class="btn main" href="tel:+590590279348"><span lang="fr">Réserver · 05 90 27 93 48</span><span lang="en">Book · +590 590 27 93 48</span></a>
  <a class="btn ghost" href="#carte"><span lang="fr">La carte</span><span lang="en">The menu</span></a>
 </div>
 {pizza_svg}
</div></section>""",
    nav_menu=("La carte", "Menu"),
    about_kicker=("Restaurant de quartier", "Neighbourhood restaurant"),
    about_title=("On y vient, et on revient", "Come once, come back often"),
    about=("À Colombier, Les Bananiers cultive l'esprit d'une vraie table de quartier : on s'y retrouve pour un plat du jour, une suggestion du chef ou l'une des pizzas fines de Luigi. "
           "La carte mêle recettes françaises, créoles, italiennes et méditerranéennes, à des prix doux, sur une terrasse entourée de verdure.",
           "In Colombier, Les Bananiers has the spirit of a true neighbourhood spot: come for a dish of the day, a chef's suggestion or one of Luigi's thin-crust pizzas. "
           "The menu blends French, Creole, Italian and Mediterranean recipes at friendly prices, on a terrace surrounded by greenery."),
    menu_kicker=("À la carte", "On the menu"),
    menu_title=("Simple, généreux, convivial", "Simple, generous, friendly"),
    cards=[
        dict(fr="Les pizzas de Luigi", en="Luigi's pizzas", dfr="Pâte fine, garnitures franches : la spécialité de la maison.", den="Thin crust, honest toppings: the house speciality.", ico=I_PIE),
        dict(fr="Suggestions du chef", en="Chef's suggestions", dfr="Des plats de saison qui changent au fil des arrivages.", den="Seasonal dishes that change with what comes in.", ico=I_STAR),
        dict(fr="Créole & méditerranéen", en="Creole & Mediterranean", dfr="Une cuisine traditionnelle et variée, entre la France et la Caraïbe.", den="Traditional, varied cooking between France and the Caribbean.", ico=I_POT),
        dict(fr="Burgers & salades", en="Burgers & salads", dfr="Pour un déjeuner rapide ou une envie plus légère.", den="For a quick lunch or something lighter.", ico=I_LEAF),
        dict(fr="Vins à prix doux", en="Wines at fair prices", dfr="Une sélection pour accompagner pizzas et plats.", den="A selection to go with pizzas and dishes.", ico=I_GLASS),
        dict(fr="À emporter", en="Takeaway", dfr="Pensez à commander tôt, surtout pour les pizzas du soir.", den="Order early, especially for evening pizzas.", ico=I_BAG),
    ],
    hours=[("Mardi – vendredi", "Tuesday – Friday", "11h30 – 14h · 18h30 – 22h", "11:30 am – 2 pm · 6:30 – 10 pm"),
           ("Samedi", "Saturday", "18h30 – 22h", "6:30 – 10 pm"),
           ("Dimanche & lundi", "Sunday & Monday", "Fermé", "Closed")],
    address=("Route de Colombier, à côté de la boulangerie<br>97133 Saint-Barthélemy", "Route de Colombier, next to the bakery<br>97133 St. Barthélemy"),
    tel_e164="+590590279348", tel_display="05 90 27 93 48", email="lesbananiers97@gmail.com",
    maps="https://www.google.com/maps/search/?api=1&query=17.9116,-62.85319",
    cta_call=("Appeler", "Call"),
))

# ───────────────────────── 3. LE GRAIN DE SEL ─────────────────────────
saline_svg = """
<svg class="land" viewBox="0 120 1200 440" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
 <defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F7C9A9"/><stop offset=".55" stop-color="#FBE3CF"/><stop offset="1" stop-color="#FBF7F2"/></linearGradient>
  <linearGradient id="pond" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E9B3A8"/><stop offset="1" stop-color="#F3D2C6"/></linearGradient>
 </defs>
 <path d="M0 330 C140 250 260 240 380 300 C470 230 600 210 720 290 C820 250 960 250 1060 300 C1120 280 1170 290 1200 300 V560 H0Z" fill="#8FA98A"/>
 <path d="M0 370 C180 320 300 330 420 360 C560 320 700 320 820 360 C960 330 1080 340 1200 350 V560 H0Z" fill="#6F8D6E"/>
 <path d="M0 410 C300 395 900 395 1200 410 V560 H0Z" fill="url(#pond)"/>
 <g stroke="#fff" stroke-width="3" opacity=".55" stroke-linecap="round"><path d="M180 440 h120"/><path d="M520 455 h160"/><path d="M880 438 h110"/><path d="M340 480 h90"/></g>
 <path d="M0 492 C300 480 900 480 1200 492 V560 H0Z" fill="#F3E6D3"/>
</svg>"""

SITES.append(dict(
    slug="le-grain-de-sel", name="Le Grain de Sel", logo="Grain de Sel",
    title="Le Grain de Sel — Cuisine créole & poisson local à Saline, Saint-Barth",
    meta_desc="Le Grain de Sel, route de Saline : cuisine créole généreuse, poisson local et terrasse en bois face à l'étang, à deux pas de la plage de Saline.",
    theme_color="#253238", favicon=fav("G", "#E0735A", "#FBF7F2"),
    fonts=[("DM Serif Display", "dm-serif-display-latin-400-normal.woff2", 400), ("DM Serif Display", "dm-serif-display-latin-400-italic.woff2", 400, "italic"),
           ("DM Sans", "dm-sans-latin-400-normal.woff2", 400), ("DM Sans", "dm-sans-latin-700-normal.woff2", 700)],
    vars="--display:'DM Serif Display',Georgia,serif;--body:'DM Sans',system-ui,sans-serif;--bg:#FBF7F2;--ink:#253238;--accent:#E0735A;--onaccent:#fff;--accent2:#2A8C8C;--card:#fff;--line:rgba(37,50,56,.13);--navbg:rgba(251,247,242,.9);--radius:22px",
    css="""
.hero .sun{position:absolute;right:14%;top:150px;width:150px;height:150px;border-radius:50%;background:#F2A07B}
.hero{position:relative;min-height:800px;display:flex;align-items:flex-start;padding-top:60px;overflow:hidden;background:linear-gradient(180deg,#F7C9A9 0%,#FBE3CF 45%,#FBEFE4 70%)}
.hero .land{position:absolute;left:0;right:0;bottom:0;width:100%;height:330px}
.hero .wrap{position:relative;padding-top:20px;width:100%}
.hero h1{font-size:clamp(48px,8vw,96px)}
.hero h1 em{color:var(--accent)}
.hero p{font-size:20px;max-width:520px;margin:18px 0 28px}
.about .wrap{display:grid;grid-template-columns:1fr;max-width:860px}
.menu{background:#F4EEE6}
.menu .card .ico{color:var(--accent)}
@media (max-width:760px){.hero .sun{width:80px;height:80px;top:auto;bottom:170px;right:10%}.hero{min-height:660px}.hero .wrap{padding-top:40px}.hero .land{height:220px}}
""",
    hero=f"""<section class="hero"><div class="sun"></div>{saline_svg}<div class="wrap">
 <p class="kicker"><span lang="fr">Route de Saline · Saint-Barth</span><span lang="en">Saline road · St. Barth</span></p>
 <h1><span lang="fr">Le Grain <em>de Sel</em></span><span lang="en">Le Grain <em>de Sel</em></span></h1>
 <p><span lang="fr">Cuisine créole et poisson local, à deux pas de la plage de Saline.</span><span lang="en">Creole cooking and local fish, a short stroll from Saline beach.</span></p>
 <div class="actions">
  <a class="btn main" href="tel:+590590524605"><span lang="fr">Réserver · 05 90 52 46 05</span><span lang="en">Book · +590 590 52 46 05</span></a>
  <a class="btn ghost" href="#carte"><span lang="fr">La carte</span><span lang="en">The menu</span></a>
 </div>
</div></section>""",
    nav_menu=("La carte", "Menu"),
    about_kicker=("Avant ou après la plage", "Before or after the beach"),
    about_title=("Une terrasse face à l'étang salé", "A deck overlooking the salt pond"),
    about=("Sur la route de Saline, Grain de Sel célèbre une cuisine créole généreuse, inspirée par la pêche locale et les saveurs de la Caraïbe. "
           "On s'installe sur la terrasse en bois, face à l'étang, cheveux encore salés, pour un vrai déjeuner ou une pause gourmande — en famille, entre amis ou en habitué.",
           "On the road to Saline, Grain de Sel celebrates generous Creole cooking inspired by the local catch and Caribbean flavours. "
           "Settle on the wooden deck facing the salt pond, hair still salty from the sea, for a proper lunch or a treat — with family, friends, or as a regular."),
    menu_kicker=("À la carte", "On the menu"),
    menu_title=("La mer, le soleil, les épices", "Sea, sun and spices"),
    cards=[
        dict(fr="Poisson local", en="Local fish", dfr="Les prises de l'île, cuisinées à la créole.", den="The island's catch, cooked Creole-style.", ico=I_FISH),
        dict(fr="Cuisine créole", en="Creole cooking", dfr="Des plats parfumés et généreux, aux saveurs familières de la Caraïbe.", den="Fragrant, generous dishes with familiar Caribbean flavours.", ico=I_POT),
        dict(fr="Salades & burgers", en="Salads & burgers", dfr="Pour un déjeuner simple entre deux baignades.", den="For an easy lunch between two swims.", ico=I_LEAF),
        dict(fr="Cocktails", en="Cocktails", dfr="Piña colada et rafraîchissements, face au paysage.", den="Piña coladas and cool drinks, with a view.", ico=I_GLASS),
        dict(fr="Pour tous", en="For everyone", dfr="Des options végétariennes et sans gluten à la carte.", den="Vegetarian and gluten-free options on the menu.", ico=I_SUN),
        dict(fr="À emporter", en="Takeaway", dfr="Commandez et passez récupérer en allant à la plage.", den="Order ahead and pick up on your way to the beach.", ico=I_BAG),
    ],
    hours=[("Mardi – samedi", "Tuesday – Saturday", "Midi & soir", "Lunch & dinner"),
           ("Dimanche", "Sunday", "Midi", "Lunch"),
           ("Lundi", "Monday", "Fermé", "Closed")],
    hours_note=("Horaires de saison : appelez-nous pour réserver.", "Seasonal hours: call us to book a table."),
    address=("Route de Saline, Salines<br>97133 Saint-Barthélemy", "Route de Saline, Salines<br>97133 St. Barthélemy"),
    tel_e164="+590590524605", tel_display="05 90 52 46 05", email="graindeselsaline@gmail.com",
    maps="https://www.google.com/maps/search/?api=1&query=17.8979,-62.83277",
    cta_call=("Appeler", "Call"),
))

# ───────────────────────── 4. CARIBBEAN TO GO ─────────────────────────
madras = """<svg class="madras" viewBox="0 0 1200 60" preserveAspectRatio="none" aria-hidden="true">
 <defs><pattern id="md" width="60" height="60" patternUnits="userSpaceOnUse">
  <rect width="60" height="60" fill="#FFC72C"/>
  <rect x="0" width="22" height="60" fill="#E63A2E" opacity=".85"/><rect y="0" width="60" height="22" fill="#E63A2E" opacity=".55"/>
  <rect x="34" width="8" height="60" fill="#0E8A4B" opacity=".8"/><rect y="34" width="60" height="8" fill="#0E8A4B" opacity=".6"/>
  <rect x="48" width="3" height="60" fill="#1B1B1B" opacity=".5"/><rect y="48" width="60" height="3" fill="#1B1B1B" opacity=".4"/>
 </pattern></defs>
 <rect width="1200" height="60" fill="url(#md)"/></svg>"""

bokit_svg = """
<svg viewBox="0 0 420 320" role="img" aria-label="Bokit">
 <ellipse cx="210" cy="290" rx="170" ry="18" fill="#1B1B1B" opacity=".12"/>
 <path d="M50 172 C56 112 364 112 370 172 L370 180 C370 200 50 200 50 180Z" fill="#E3A44C"/>
 <path d="M66 152 C100 124 320 124 354 152" fill="none" stroke="#F3C77A" stroke-width="10" stroke-linecap="round" opacity=".7"/>
 <path d="M44 185 C80 165 120 200 160 180 S240 200 280 180 S350 198 376 184 L376 205 L44 205Z" fill="#0E8A4B"/>
 <path d="M48 200 C90 190 130 214 175 200 S260 214 300 200 S360 212 372 204 L372 222 L48 222Z" fill="#E63A2E"/>
 <rect x="52" y="214" width="316" height="26" rx="6" fill="#C98A3A"/>
 <path d="M52 236 C52 280 368 280 368 236Z" fill="#E3A44C"/>
 <g fill="#FFF3D6" opacity=".8"><circle cx="140" cy="125" r="3"/><circle cx="200" cy="112" r="3"/><circle cx="260" cy="122" r="3"/><circle cx="170" cy="140" r="2.5"/><circle cx="235" cy="138" r="2.5"/></g>
</svg>"""

SITES.append(dict(
    slug="caribbean-to-go", name="Caribbean To Go", logo="CARIBBEAN<span style='color:var(--accent)'> TO GO</span>",
    title="Caribbean To Go — Bokits, accras & street food antillais à Lorient, Saint-Barth",
    meta_desc="Caribbean To Go, centre L'Îlot à Lorient (face à L'Oasis) : bokits, accras, poulet boucané, wraps, bowls et shakes. Sur place ou à emporter.",
    theme_color="#E63A2E", favicon=fav("C", "#E63A2E", "#FFC72C"),
    fonts=[("Bebas Neue", "bebas-neue-latin-400-normal.woff2", 400),
           ("Poppins", "poppins-latin-400-normal.woff2", 400), ("Poppins", "poppins-latin-600-normal.woff2", 600)],
    vars="--display:'Bebas Neue',Impact,sans-serif;--body:'Poppins',system-ui,sans-serif;--bg:#FFF8E7;--ink:#1B1B1B;--accent:#E63A2E;--onaccent:#fff;--accent2:#0E8A4B;--card:#fff;--line:rgba(27,27,27,.14);--navbg:rgba(255,248,231,.94);--radius:16px",
    css="""
.logo{font-size:28px;letter-spacing:.02em}
.hero{background:#FFC72C;overflow:hidden}
.hero .wrap{display:grid;grid-template-columns:1.1fr 1fr;align-items:center;gap:24px;padding-top:50px;padding-bottom:40px}
.hero h1{font-size:clamp(64px,12vw,150px);line-height:.88;letter-spacing:.01em}
.hero h1 span.r{color:var(--accent)}
.hero p{font-size:19px;margin:18px 0 26px;max-width:470px;font-weight:600}
.hero .btn.ghost{border-color:#1B1B1B}
.madras{width:100%;height:46px}
h2{letter-spacing:.02em;font-size:clamp(40px,6vw,64px)}
.card h3{font-size:30px;letter-spacing:.02em}
.menu .card:nth-child(3n+1){border-top:6px solid #E63A2E}
.menu .card:nth-child(3n+2){border-top:6px solid #0E8A4B}
.menu .card:nth-child(3n){border-top:6px solid #FFC72C}
.box h3{font-size:30px}
@media (max-width:760px){.hero .wrap{grid-template-columns:1fr}.hero svg{max-width:360px;margin:0 auto}}
""",
    hero=f"""<section class="hero"><div class="wrap">
 <div>
  <p class="kicker" style="color:#1B1B1B"><span lang="fr">Lorient · centre L'Îlot</span><span lang="en">Lorient · L'Îlot centre</span></p>
  <h1>BOKIT,<br>ACCRAS <span class="r">&amp;</span><br>CO.</h1>
  <p><span lang="fr">La vraie street food des Antilles à Saint-Barth. Sur place, à emporter, ou direct à la plage.</span><span lang="en">Real French West Indies street food in St. Barth. Eat in, take away, or straight to the beach.</span></p>
  <div class="actions">
   <a class="btn main" href="tel:+590690315571"><span lang="fr">Commander · 06 90 31 55 71</span><span lang="en">Order · +590 690 31 55 71</span></a>
   <a class="btn ghost" href="#carte"><span lang="fr">Le menu</span><span lang="en">The menu</span></a>
  </div>
 </div>
 {bokit_svg}
</div>{madras}</section>""",
    nav_menu=("Le menu", "Menu"),
    about_kicker=("Saveurs des Antilles", "French Caribbean flavours"),
    about_title=("La Martinique et la Guadeloupe, à Lorient", "Martinique & Guadeloupe, in Lorient"),
    about=("Face au supermarché L'Oasis, Caribbean To Go sert les grands classiques de la street food antillaise : bokits, accras, poulet boucané. "
           "Une cuisine franche et colorée, rapide sans être pressée, à emporter pour un repas facile à la plage.",
           "Across from L'Oasis supermarket, Caribbean To Go serves the great classics of French West Indies street food: bokits, accras, poulet boucané. "
           "Bold, colourful food, quick but never rushed — perfect to take away for an easy meal on the beach."),
    menu_kicker=("Au menu", "On the menu"),
    menu_title=("Street food antillaise", "Caribbean street food"),
    cards=[
        dict(fr="Bokits", en="Bokits", dfr="Le sandwich star de la Guadeloupe. Le Crispy Mahi à la mayo colombo fait déjà parler de lui.", den="Guadeloupe's star sandwich. The Crispy Mahi with colombo mayo is already a favourite.", ico=I_STAR),
        dict(fr="Accras", en="Accras", dfr="Des beignets croustillants, dans une sélection qui change souvent.", den="Crispy fritters, in a selection that changes often.", ico=I_SUN),
        dict(fr="Poulet boucané", en="Poulet boucané", dfr="Le fumé à l'antillaise, une spécialité de Martinique.", den="Smoked the West Indies way, a Martinique speciality.", ico=I_FIRE),
        dict(fr="Travers & poisson local", en="Ribs & local fish", dfr="Travers de porc, poulet et poisson de l'île.", den="Pork ribs, chicken and fish from the island.", ico=I_FISH),
        dict(fr="Wraps & bowls", en="Wraps & bowls", dfr="Des options rapides et fraîches pour le midi.", den="Quick, fresh options for lunch.", ico=I_BOWL),
        dict(fr="Shakes", en="Shakes", dfr="Pour accompagner le tout, bien frais.", den="Ice-cold, to go with it all.", ico=I_GLASS),
    ],
    hours=[("Mardi – samedi", "Tuesday – Saturday", "12h – 14h · 19h – 22h30", "12 – 2 pm · 7 – 10:30 pm"),
           ("Dimanche", "Sunday", "12h – 15h", "12 – 3 pm"),
           ("Lundi", "Monday", "Fermé", "Closed")],
    address=("Centre L'Îlot, Lorient — face à L'Oasis<br>97133 Saint-Barthélemy", "L'Îlot centre, Lorient — across from L'Oasis<br>97133 St. Barthélemy"),
    tel_e164="+590690315571", tel_display="06 90 31 55 71", email="caribbeantasty.sbh@gmail.com",
    maps="https://www.google.com/maps/search/?api=1&query=" + quote("Caribbean To Go, Lorient, Saint-Barthélemy"),
    cta_call=("Appeler", "Call"),
))

# ───────────────────────── 5. TI SALON ─────────────────────────
salon_svg = """
<svg viewBox="0 0 480 520" role="img" aria-label="Chevelure stylisée">
 <defs><linearGradient id="hg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6B4433"/><stop offset=".6" stop-color="#B07A5F"/><stop offset="1" stop-color="#E2BFA3"/></linearGradient></defs>
 <circle cx="240" cy="250" r="210" fill="#EFE3D8"/>
 <g fill="none" stroke="url(#hg)" stroke-linecap="round">
  <path d="M150 60 C60 160 120 260 90 360 C70 430 120 480 170 490" stroke-width="16"/>
  <path d="M185 50 C110 160 170 270 140 370 C125 430 160 470 215 492" stroke-width="12"/>
  <path d="M220 46 C160 160 220 280 195 380 C185 430 215 470 260 488" stroke-width="10"/>
  <path d="M255 48 C215 170 270 285 250 385 C240 430 265 465 300 478" stroke-width="8"/>
  <path d="M290 56 C265 180 320 290 305 385 C298 425 318 455 340 462" stroke-width="6"/>
  <path d="M320 70 C310 190 360 290 352 380" stroke-width="4"/>
 </g>
</svg>"""

SITES.append(dict(
    slug="ti-salon", name="Ti Salon", logo="Ti Salon",
    title="Ti Salon — Coiffure à La Pointe, Gustavia, Saint-Barth",
    meta_desc="Ti Salon, 35 rue Victor Schoelcher, La Pointe, Gustavia : coupes, couleurs, balayages, lissage brésilien et soins profonds. Sur rendez-vous.",
    theme_color="#1F4A3A", favicon=fav("T", "#1F4A3A", "#E9D9B8"),
    fonts=[("Cormorant Garamond", "cormorant-garamond-latin-500-normal.woff2", 500), ("Cormorant Garamond", "cormorant-garamond-latin-600-normal.woff2", 600),
           ("Cormorant Garamond", "cormorant-garamond-latin-500-italic.woff2", 500, "italic"),
           ("Jost", "jost-latin-300-normal.woff2", 300), ("Jost", "jost-latin-400-normal.woff2", 400), ("Jost", "jost-latin-500-normal.woff2", 500)],
    vars="--display:'Cormorant Garamond',Georgia,serif;--body:'Jost',system-ui,sans-serif;--bg:#F6F1E8;--ink:#1E2B25;--accent:#1F4A3A;--onaccent:#F6F1E8;--accent2:#B8935A;--card:#FFFCF6;--line:rgba(30,43,37,.14);--navbg:rgba(246,241,232,.92);--radius:2px;--dw:500",
    css="""
body{font-weight:300}
.logo{font-style:italic;font-size:28px}
.hero .wrap{display:grid;grid-template-columns:1fr 1fr;gap:30px;align-items:center;padding-top:60px;padding-bottom:40px}
.hero h1{font-size:clamp(54px,8vw,100px);font-weight:500}
.hero h1 em{font-style:italic;color:var(--accent2)}
.hero p{font-size:19px;margin:18px 0 30px;max-width:440px}
.btn{text-transform:uppercase;letter-spacing:.12em;font-size:13px;font-weight:500}
.card{text-align:left}
.card h3{font-size:28px}
.kicker{font-weight:500}
.menu{background:#1F4A3A;color:#F6F1E8}.menu .card{background:#24533F;border-color:rgba(233,217,184,.18)}.menu .card .ico,.menu .kicker{color:#E2C48E}
.hero{background:linear-gradient(135deg,#F6F1E8 55%,#E9DFCB)}
.hero .kp-hphoto{aspect-ratio:4/5;max-height:620px;border:10px solid #fff;outline:1px solid #B8935A}
@media (max-width:760px){.hero .wrap{grid-template-columns:1fr}.hero svg{max-width:340px;margin:0 auto}}
""",
    hero=f"""<section class="hero"><div class="wrap">
 <div>
  <p class="kicker">La Pointe · Gustavia</p>
  <h1><span lang="fr">Vos cheveux, <em>au soleil de l'île</em></span><span lang="en">Your hair, <em>island-ready</em></span></h1>
  <p><span lang="fr">Coupes, couleurs et soins dans un salon intimiste, au cœur de La Pointe.</span><span lang="en">Cuts, colour and care in an intimate salon in the heart of La Pointe.</span></p>
  <div class="actions">
   <a class="btn main" href="tel:+590590520496"><span lang="fr">Prendre rendez-vous</span><span lang="en">Book an appointment</span></a>
   <a class="btn ghost" href="#carte"><span lang="fr">Prestations</span><span lang="en">Services</span></a>
  </div>
 </div>
 {salon_svg}
</div></section>""",
    nav_menu=("Prestations", "Services"),
    about_kicker=("Le salon", "The salon"),
    about_title=("Prendre soin, simplement", "Simply, beautifully cared for"),
    about=("Au 35 rue Victor Schoelcher, le Ti Salon vous accueille pour une coupe, une couleur ou un vrai moment de soin. "
           "Soleil, sel, baignades : l'équipe connaît ce que l'île fait subir aux cheveux, et vous propose les techniques pour les garder beaux et sains.",
           "At 35 rue Victor Schoelcher, Ti Salon welcomes you for a cut, a colour or a proper care treatment. "
           "Sun, salt, swims: the team knows what island life does to hair, and has the techniques to keep it healthy and beautiful."),
    menu_kicker=("Prestations", "Services"),
    menu_title=("Coupe, couleur & soins", "Cut, colour & care"),
    cards=[
        dict(fr="Coupe & brushing", en="Cut & blow-dry", dfr="Une coupe pensée pour vous et pour le climat de l'île.", den="A cut designed for you and for the island climate.", ico=I_SCIS),
        dict(fr="Couleur & balayage", en="Colour & balayage", dfr="Blonds lumineux, effet « sunkiss », reflets brownie.", den="Luminous blondes, sun-kissed effects, brownie tones.", ico=I_SUN),
        dict(fr="Lissage brésilien", en="Brazilian blowout", dfr="Des cheveux lisses et disciplinés, même avec l'humidité.", den="Smooth, frizz-free hair, even in the humidity.", ico=I_WAVE),
        dict(fr="Botox capillaire", en="Hair botox", dfr="Un soin profond qui redonne brillance et matière.", den="A deep treatment that restores shine and body.", ico=I_SPARK),
        dict(fr="Soins Olaplex", en="Olaplex treatments", dfr="Pour réparer la fibre après le soleil et la couleur.", den="To repair the hair fibre after sun and colour.", ico=I_DROP),
        dict(fr="Produits au salon", en="Products in salon", dfr="Les soins pour prolonger le résultat à la maison.", den="Care products to keep the results going at home.", ico=I_BAG),
    ],
    hours=[("Mardi – samedi", "Tuesday – Saturday", "Sur rendez-vous", "By appointment"),
           ("Dimanche & lundi", "Sunday & Monday", "Fermé", "Closed")],
    address=("35, rue Victor Schoelcher, La Pointe<br>Gustavia, 97133 Saint-Barthélemy", "35 rue Victor Schoelcher, La Pointe<br>Gustavia, 97133 St. Barthélemy"),
    tel_e164="+590590520496", tel_display="05 90 52 04 96", email="letisalon97133@gmail.com",
    maps="https://www.google.com/maps/search/?api=1&query=17.89641,-62.85193",
    cta_call=("Appeler", "Call"),
))

# ───────────────────────── 6. TI'CORAIL ─────────────────────────
corail_svg = """
<svg viewBox="0 0 560 420" role="img" aria-label="Cabane de plage sur le lagon">
 <defs><linearGradient id="lag" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5FD3C6"/><stop offset="1" stop-color="#1FA4A0"/></linearGradient>
 <linearGradient id="ciel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE3D3"/><stop offset="1" stop-color="#E9F8F5"/></linearGradient>
 <clipPath id="arr"><rect width="560" height="420" rx="32"/></clipPath></defs>
 <g clip-path="url(#arr)">
 <rect width="560" height="420" fill="url(#ciel)"/>
 <circle cx="420" cy="90" r="46" fill="#FFB38A"/>
 <path d="M0 250 C120 235 440 235 560 250 V420 H0Z" fill="url(#lag)"/>
 <g stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".6"><path d="M60 290h70"/><path d="M380 300h90"/><path d="M200 330h60"/><path d="M430 360h50"/></g>
 <path d="M0 330 C150 300 300 310 560 345 V420 H0Z" fill="#F4E3C3"/>
 <g transform="translate(150 150)">
  <rect x="0" y="70" width="170" height="90" fill="#E9C9A0" stroke="#0F3B44" stroke-width="4"/>
  <path d="M-25 75 L85 10 L195 75Z" fill="#FF6F59" stroke="#0F3B44" stroke-width="4" stroke-linejoin="round"/>
  <rect x="20" y="95" width="130" height="40" fill="#0F3B44" opacity=".85"/>
  <text x="85" y="122" text-anchor="middle" font-family="Caveat, cursive" font-size="24" fill="#fff">Ti'Corail</text>
  <g stroke="#0F3B44" stroke-width="4"><path d="M10 160v28"/><path d="M160 160v28"/></g>
  <rect x="-10" y="185" width="70" height="8" fill="#B88A5A"/><rect x="110" y="185" width="70" height="8" fill="#B88A5A"/>
 </g>
 <g transform="translate(470 330)">
  <path d="M0 0 C-6 -70 4 -140 26 -200" stroke="#7A5233" stroke-width="10" fill="none" stroke-linecap="round"/>
  <g fill="#2E8B57"><path d="M26 -200 C-20 -230 -70 -210 -90 -180 C-50 -200 -10 -195 26 -200Z"/><path d="M26 -200 C60 -240 110 -230 130 -200 C90 -215 55 -205 26 -200Z"/><path d="M26 -200 C0 -250 30 -280 60 -285 C40 -260 35 -230 26 -200Z"/><path d="M26 -200 C70 -200 100 -170 105 -140 C80 -170 50 -185 26 -200Z"/></g>
 </g>
 </g>
</svg>"""

SITES.append(dict(
    slug="ti-corail", name="Ti'Corail", logo="Ti'Corail",
    title="Ti'Corail — Cuisine de la pêche locale sur la plage de Grand Cul-de-Sac, Saint-Barth",
    meta_desc="Ti'Corail, sur la plage du lagon de Grand Cul-de-Sac : une ardoise du jour autour de la pêche locale et des épices caribéennes, les pieds dans le sable.",
    theme_color="#0F3B44", favicon=fav("T", "#FF6F59", "#F2FBF9"),
    fonts=[("Caveat", "caveat-latin-600-normal.woff2", 600),
           ("Poppins", "poppins-latin-400-normal.woff2", 400), ("Poppins", "poppins-latin-600-normal.woff2", 600)],
    vars="--display:'Poppins',system-ui,sans-serif;--body:'Poppins',system-ui,sans-serif;--bg:#F2FBF9;--ink:#0F3B44;--accent:#FF6F59;--onaccent:#fff;--accent2:#138A8A;--card:#fff;--line:rgba(15,59,68,.13);--navbg:rgba(242,251,249,.92);--radius:18px;--dw:600",
    css="""
.logo{font-family:'Caveat',cursive;font-size:32px}
.hero .wrap{display:grid;grid-template-columns:1fr 1.05fr;gap:24px;align-items:center;padding-top:50px;padding-bottom:30px}
.hero h1{font-size:clamp(40px,6vw,68px);letter-spacing:-.02em}
.hero h1 .hand{font-family:'Caveat',cursive;font-weight:600;color:var(--accent);font-size:1.15em}
.hero p{font-size:19px;margin:16px 0 26px;max-width:470px}
.ardoise{background:#123B3F;color:#F2FBF9;border-radius:var(--radius);padding:34px;margin-top:36px}
.ardoise h3{font-family:'Caveat',cursive;font-size:38px;font-weight:600;color:#FFB38A}
.ardoise p{opacity:.9}
.menu{background:#E3F4F1}
@media (max-width:760px){.hero .wrap{grid-template-columns:1fr}.hero svg{max-width:420px;margin:0 auto}}
""",
    hero=f"""<section class="hero"><div class="wrap">
 <div>
  <p class="kicker"><span lang="fr">Plage du lagon · Grand Cul-de-Sac</span><span lang="en">Lagoon beach · Grand Cul-de-Sac</span></p>
  <h1><span lang="fr">La pêche du jour, <span class="hand">les pieds dans le sable</span></span><span lang="en">Today's catch, <span class="hand">toes in the sand</span></span></h1>
  <p><span lang="fr">Un « food-truck sans roues » posé au bord du lagon, et une ardoise qui change chaque jour.</span><span lang="en">A "food truck without wheels" on the edge of the lagoon, with a menu board that changes every day.</span></p>
  <div class="actions">
   <a class="btn main" href="tel:+590690417859"><span lang="fr">Réserver · 06 90 41 78 59</span><span lang="en">Book · +590 690 41 78 59</span></a>
   <a class="btn ghost" href="#carte"><span lang="fr">L'ardoise</span><span lang="en">The menu</span></a>
  </div>
 </div>
 {corail_svg}
</div></section>""",
    nav_menu=("L'ardoise", "Menu"),
    about_kicker=("Simple et sincère", "Simple and honest"),
    about_title=("Une cabane, un lagon, un chef", "A shack, a lagoon, a chef"),
    about=("Sur la plage du lagon de Grand Cul-de-Sac, Ti'Corail cuisine en toute simplicité les produits de l'île : le poisson des pêcheurs locaux, les herbes et légumes des jardins d'ici, relevés d'épices caribéennes. "
           "Aux fourneaux, le chef Yann Vinsot, passé par les cuisines du Cheval Blanc et du Toiny. On déjeune sous les tables couvertes, face à l'eau turquoise.",
           "On the lagoon beach at Grand Cul-de-Sac, Ti'Corail keeps things simple with island produce: fish from local fishermen, herbs and greens from local gardens, lifted with Caribbean spices. "
           "In the kitchen is chef Yann Vinsot, formerly of Cheval Blanc and Le Toiny. Lunch is served at covered tables facing the turquoise water."),
    menu_kicker=("Au menu", "On the menu"),
    menu_title=("Ce que la mer et l'île donnent", "What the sea and the island provide"),
    cards=[
        dict(fr="La pêche du jour", en="Catch of the day", dfr="Servie crue, grillée ou frite, selon l'arrivage.", den="Served raw, grilled or fried, depending on the catch.", ico=I_FISH),
        dict(fr="Tartare de poisson", en="Fish tartare", dfr="Le classique de la maison, avec le poisson du jour.", den="The house classic, made with the catch of the day.", ico=I_STAR),
        dict(fr="Épices caribéennes", en="Caribbean spices", dfr="Une cuisine créole et parfumée, sans chichis.", den="Fragrant, Creole-inspired cooking, no fuss.", ico=I_FIRE),
        dict(fr="Légumes des jardins", en="Garden greens", dfr="Herbes et légumes cultivés sur l'île.", den="Herbs and greens grown on the island.", ico=I_LEAF),
        dict(fr="Options végétariennes", en="Vegetarian options", dfr="Il y en a pour tout le monde autour de la table.", den="Something for everyone at the table.", ico=I_BOWL),
        dict(fr="Vue sur le lagon", en="Lagoon views", dfr="Tables couvertes sur le sable, face à l'eau.", den="Covered tables on the sand, facing the water.", ico=I_WAVE),
    ],
    menu_note=("Places limitées : pensez à réserver.", "Seating is limited: booking is recommended."),
    hours=[("Mercredi & jeudi", "Wednesday & Thursday", "Déjeuner", "Lunch"),
           ("Vendredi & samedi", "Friday & Saturday", "Déjeuner & début de soirée", "Lunch & early evening")],
    hours_note=("Horaires de saison : appelez-nous pour réserver.", "Seasonal hours: call us to book."),
    address=("Plage du lagon, Grand Cul-de-Sac<br>97133 Saint-Barthélemy", "Lagoon beach, Grand Cul-de-Sac<br>97133 St. Barthélemy"),
    tel_e164="+590690417859", tel_display="06 90 41 78 59", email="ticorailsbh@gmail.com",
    maps="https://www.google.com/maps/search/?api=1&query=17.9096,-62.80335",
    cta_call=("Appeler", "Call"),
))

# ───────────────────────── 7. L'ESPRIT ─────────────────────────
esprit_svg = """
<svg class="jungle" viewBox="0 0 1200 600" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
 <defs><radialGradient id="glow" cx="50%" cy="55%" r="45%"><stop offset="0" stop-color="#C9A86A" stop-opacity=".28"/><stop offset="1" stop-color="#C9A86A" stop-opacity="0"/></radialGradient></defs>
 <rect width="1200" height="600" fill="url(#glow)"/>
 <g fill="#1F3329">
  <path d="M0 0 C120 60 160 160 140 260 C110 200 60 150 0 130Z"/>
  <path d="M0 220 C140 230 230 320 240 430 C190 370 110 330 0 330Z"/>
  <path d="M0 420 C110 440 170 520 180 600 H0Z"/>
  <path d="M1200 0 C1080 60 1040 160 1060 260 C1090 200 1140 150 1200 130Z"/>
  <path d="M1200 220 C1060 230 970 320 960 430 C1010 370 1090 330 1200 330Z"/>
  <path d="M1200 420 C1090 440 1030 520 1020 600 H1200Z"/>
 </g>
 <g fill="none" stroke="#2C4A3B" stroke-width="3">
  <path d="M0 130 C50 150 100 200 140 260"/><path d="M0 330 C90 340 170 380 240 430"/><path d="M1200 130 C1150 150 1100 200 1060 260"/><path d="M1200 330 C1110 340 1030 380 960 430"/>
 </g>
</svg>"""

SITES.append(dict(
    slug="l-esprit", name="L'Esprit Jean-Claude Dufour", logo="L'Esprit",
    title="L'Esprit Jean-Claude Dufour — Restaurant gastronomique à Saline, Saint-Barth",
    meta_desc="L'Esprit Jean-Claude Dufour, route de Saline : cuisine d'auteur, menus renouvelés selon la saison, dans un jardin tropical couvert. Dîner du mardi au samedi.",
    theme_color="#14201A", favicon=fav("E", "#14201A", "#C9A86A"),
    fonts=[("Cormorant Garamond", "cormorant-garamond-latin-500-normal.woff2", 500), ("Cormorant Garamond", "cormorant-garamond-latin-600-normal.woff2", 600),
           ("Cormorant Garamond", "cormorant-garamond-latin-500-italic.woff2", 500, "italic"),
           ("Jost", "jost-latin-300-normal.woff2", 300), ("Jost", "jost-latin-400-normal.woff2", 400), ("Jost", "jost-latin-500-normal.woff2", 500)],
    vars="--display:'Cormorant Garamond',Georgia,serif;--body:'Jost',system-ui,sans-serif;--bg:#14201A;--ink:#F1EADC;--accent:#C9A86A;--onaccent:#14201A;--accent2:#C9A86A;--card:#1B2A22;--line:rgba(241,234,220,.14);--navbg:rgba(20,32,26,.9);--radius:2px;--dw:500",
    css="""
body{font-weight:300}
.pilote{background:#C9A86A;color:#14201A}
.logo{font-style:italic;font-size:30px}
.hero{position:relative;min-height:640px;display:flex;align-items:center;text-align:center;overflow:hidden}
.hero .jungle{position:absolute;inset:0;width:100%;height:100%}
.hero .wrap{position:relative}
.hero .sig{font-family:var(--display);font-style:italic;font-size:26px;color:var(--accent)}
.hero h1{font-size:clamp(64px,11vw,140px);font-weight:500;line-height:.95;margin:6px 0 14px}
.hero p{font-size:19px;max-width:520px;margin:0 auto 30px;opacity:.85}
.hero .actions{justify-content:center}
.btn{text-transform:uppercase;letter-spacing:.14em;font-size:13px;font-weight:500}
.about{text-align:center}.about .lead{margin:0 auto}
.card h3{color:var(--accent)}
.contact-list a{border-bottom-color:var(--accent)}
.callbar .btn.ghost{color:var(--ink)}
@media (max-width:760px){.hero{min-height:560px}}
""",
    hero=f"""<section class="hero">{esprit_svg}<div class="wrap">
 <p class="sig">Jean-Claude Dufour</p>
 <h1>L'Esprit</h1>
 <p><span lang="fr">Une cuisine d'auteur, dans un jardin tropical à deux pas de la plage de Saline.</span><span lang="en">Chef-driven cuisine in a tropical garden, a short walk from Saline beach.</span></p>
 <div class="actions">
  <a class="btn main" href="tel:+590590524610"><span lang="fr">Réserver une table</span><span lang="en">Book a table</span></a>
  <a class="btn ghost" href="#carte"><span lang="fr">La cuisine</span><span lang="en">The cuisine</span></a>
 </div>
</div></section>""",
    nav_menu=("La cuisine", "Cuisine"),
    about_kicker=("Le restaurant", "The restaurant"),
    about_title=("Comme reçu à la maison", "Like being welcomed home"),
    about=("Jean-Claude Dufour cuisine à Saint-Barth depuis plus de vingt-cinq ans. Avec Sonia, il vous accueille sur la route de Saline, dans un jardin tropical couvert, "
           "pour une cuisine française personnelle et ouverte sur le monde, où chaque assiette porte sa signature.",
           "Jean-Claude Dufour has been cooking in St. Barth for more than twenty-five years. With Sonia, he welcomes you on the road to Saline, in a covered tropical garden, "
           "for personal French cuisine open to the world, where every plate carries his signature."),
    menu_kicker=("La cuisine", "The cuisine"),
    menu_title=("Chaque dîner, une découverte", "Every dinner, a discovery"),
    cards=[
        dict(fr="Une cuisine d'auteur", en="Chef-driven cuisine", dfr="Française, intuitive, nourrie par un parcours entre la France, le Sénégal et Saint-Barth.", den="French and intuitive, shaped by a journey from France to Senegal to St. Barth.", ico=I_STAR),
        dict(fr="Au fil des saisons", en="Seasonal menus", dfr="La carte se renouvelle selon les produits du moment et l'inspiration du chef.", den="The menu changes with the season, the best produce and the chef's inspiration.", ico=I_LEAF),
        dict(fr="Les sauces signature", en="Signature sauces", dfr="Le savoir-faire qui fait la réputation de la maison.", den="The craft the house is known for.", ico=I_DROP),
        dict(fr="La cave", en="The wine list", dfr="Une belle sélection de vins, à prix justes.", den="A fine selection of wines, fairly priced.", ico=I_GLASS),
        dict(fr="Pour chaque convive", en="For every guest", dfr="Des options végétariennes, vegan et sans gluten.", den="Vegetarian, vegan and gluten-free options.", ico=I_SPARK),
        dict(fr="Un jardin tropical", en="A tropical garden", dfr="Un cadre intime et verdoyant, à quelques minutes de la plage.", den="An intimate, leafy setting, minutes from the beach.", ico=I_SUN),
    ],
    hours=[("Mardi – samedi", "Tuesday – Saturday", "Dîner, dès 19h", "Dinner, from 7 pm"),
           ("Dimanche & lundi", "Sunday & Monday", "Fermé", "Closed")],
    hours_note=("Réservation recommandée.", "Reservations recommended."),
    address=("Route de Saline, Salines<br>97133 Saint-Barthélemy", "Route de Saline, Salines<br>97133 St. Barthélemy"),
    tel_e164="+590590524610", tel_display="05 90 52 46 10", email="espritsbh@gmail.com",
    maps="https://www.google.com/maps/search/?api=1&query=" + quote("L'Esprit Jean-Claude Dufour, Saline, Saint-Barthélemy"),
    cta_call=("Réserver", "Book"),
))

# ───────────────────────── 8. WE PLAY ─────────────────────────
play_svg = """
<svg viewBox="0 0 480 400" role="img" aria-label="Cubes, ballon et cerf-volant">
 <g transform="translate(330 30) rotate(12)">
  <path d="M60 0 L110 60 L60 130 L10 60Z" fill="#FFBE0B" stroke="#22223B" stroke-width="4" stroke-linejoin="round"/>
  <path d="M60 0 L60 130 M10 60 L110 60" stroke="#22223B" stroke-width="3"/>
  <path d="M60 130 C40 170 80 190 55 230 C35 260 70 280 50 310" fill="none" stroke="#22223B" stroke-width="3"/>
  <path d="M50 175 l-14 -8 l4 16Z M58 230 l-15 -6 l6 15Z" fill="#FF5A5F"/>
 </g>
 <g stroke="#22223B" stroke-width="4" stroke-linejoin="round">
  <rect x="40" y="250" width="100" height="100" rx="10" fill="#3A86FF"/>
  <rect x="140" y="250" width="100" height="100" rx="10" fill="#FF5A5F"/>
  <rect x="90" y="150" width="100" height="100" rx="10" fill="#8AC926"/>
 </g>
 <g font-family="Poppins, sans-serif" font-weight="600" font-size="58" fill="#fff" text-anchor="middle">
  <text x="90" y="320">W</text><text x="190" y="320">E</text><text x="140" y="220">!</text>
 </g>
 <circle cx="330" cy="300" r="55" fill="#fff" stroke="#22223B" stroke-width="4"/>
 <path d="M275 300 a55 55 0 0 1 110 0" fill="#FF5A5F" stroke="#22223B" stroke-width="4"/>
 <path d="M300 255 C320 290 340 290 360 255" fill="none" stroke="#22223B" stroke-width="4"/>
 <circle cx="330" cy="300" r="10" fill="#FFBE0B" stroke="#22223B" stroke-width="4"/>
 <ellipse cx="200" cy="372" rx="180" ry="10" fill="#22223B" opacity=".08"/>
</svg>"""

SITES.append(dict(
    slug="we-play", name="We Play", logo="We Play<span style='color:var(--accent)'>!</span>",
    title="We Play — Boutique de jouets et de jeux à Saint-Jean, Saint-Barth",
    meta_desc="We Play, centre Neptune à Saint-Jean : jeux de société, puzzles, flippers et arcades, baby-foot, jouets. Livraison, montage et SAV dans les îles du Nord.",
    theme_color="#22223B", favicon=fav("W", "#FF5A5F", "#FFFDF6"),
    fonts=[("Poppins", "poppins-latin-400-normal.woff2", 400), ("Poppins", "poppins-latin-600-normal.woff2", 600),
           ("Caveat", "caveat-latin-600-normal.woff2", 600)],
    vars="--display:'Poppins',system-ui,sans-serif;--body:'Poppins',system-ui,sans-serif;--bg:#FFFDF6;--ink:#22223B;--accent:#FF5A5F;--onaccent:#fff;--accent2:#3A86FF;--card:#fff;--line:rgba(34,34,59,.13);--navbg:rgba(255,253,246,.94);--radius:22px;--dw:600",
    css="""
.logo{font-weight:600;font-size:26px}
.hero{background:linear-gradient(180deg,#FFF3C4 0%,#FFFDF6 100%)}
.hero .wrap{display:grid;grid-template-columns:1fr 1fr;gap:24px;align-items:center;padding-top:50px;padding-bottom:50px}
.hero h1{font-size:clamp(42px,6.5vw,76px);letter-spacing:-.03em}
.hero h1 .s{font-family:'Caveat',cursive;color:var(--accent);font-size:1.1em}
.hero p{font-size:19px;margin:16px 0 26px;max-width:460px}
.menu .card:nth-child(4n+1) .ico{color:#FF5A5F}.menu .card:nth-child(4n+2) .ico{color:#3A86FF}
.menu .card:nth-child(4n+3) .ico{color:#8AC926}.menu .card:nth-child(4n) .ico{color:#FFBE0B}
.card{box-shadow:0 6px 0 rgba(34,34,59,.08)}
@media (max-width:760px){.hero .wrap{grid-template-columns:1fr}.hero svg{max-width:360px;margin:0 auto}}
""",
    hero=f"""<section class="hero"><div class="wrap">
 <div>
  <p class="kicker"><span lang="fr">Centre Neptune · Saint-Jean</span><span lang="en">Neptune centre · Saint-Jean</span></p>
  <h1><span lang="fr">Le jeu, <span class="s">pour tous !</span></span><span lang="en">Games, <span class="s">for everyone!</span></span></h1>
  <p><span lang="fr">Jeux de société, puzzles, flippers, baby-foot et jouets : We Play rend le jeu accessible à tous dans les îles du nord de la Caraïbe.</span><span lang="en">Board games, puzzles, pinball, table football and toys: We Play makes games accessible to everyone in the northern Caribbean islands.</span></p>
  <div class="actions">
   <a class="btn main" href="tel:+590690559268"><span lang="fr">Appeler · 06 90 55 92 68</span><span lang="en">Call · +590 690 55 92 68</span></a>
   <a class="btn ghost" href="#infos"><span lang="fr">Horaires</span><span lang="en">Opening hours</span></a>
  </div>
 </div>
 {play_svg}
</div></section>""",
    nav_menu=("La boutique", "The shop"),
    about_kicker=("La boutique", "The shop"),
    about_title=("Toute l'année, des arrivages", "New arrivals all year round"),
    about=("Au centre Neptune, à Saint-Jean, We Play réunit jeux et jouets pour tous les âges, des jeux de société aux flippers. "
           "On livre et on monte les gros jeux chez vous, et on assure le service après-vente et les réparations. On nous retrouve aussi sur les marchés et événements de l'île.",
           "At the Neptune centre in Saint-Jean, We Play brings together games and toys for all ages, from board games to pinball machines. "
           "We deliver and set up large games at your home, and provide after-sales service and repairs. You'll also find us at the island's markets and events."),
    menu_kicker=("Chez We Play", "At We Play"),
    menu_title=("De quoi jouer à tout âge", "Play at any age"),
    cards=[
        dict(fr="Jeux de société & puzzles", en="Board games & puzzles", dfr="Pour les soirées en famille ou entre amis, et les puzzles vintage.", den="For evenings with family or friends, plus vintage puzzles.", ico=I_SPARK),
        dict(fr="Flippers & arcades", en="Pinball & arcade", dfr="Des machines à installer chez soi, pour retrouver le plaisir des salles de jeux.", den="Machines for your home, with all the fun of the arcade.", ico=I_STAR),
        dict(fr="Baby-foot", en="Table football", dfr="Le classique des parties endiablées, pour la maison ou la villa.", den="The classic for heated matches, at home or in your villa.", ico=I_SUN),
        dict(fr="Jouets & construction", en="Toys & building sets", dfr="Pour les tout-petits comme pour les grands constructeurs.", den="For little ones and big builders alike.", ico=I_PIE),
        dict(fr="Livraison & montage", en="Delivery & set-up", dfr="On livre et on installe les gros jeux chez vous.", den="We deliver and set up large games at your place.", ico=I_BAG),
        dict(fr="SAV & réparation", en="Repairs & after-sales", dfr="Un souci avec un jeu ? On s'en occupe.", den="A problem with a game? We'll take care of it.", ico=I_DROP),
    ],
    hours=[("Lundi – samedi", "Monday – Saturday", "9h30 – 13h · 15h – 19h", "9:30 am – 1 pm · 3 – 7 pm"),
           ("Dimanche", "Sunday", "Fermé", "Closed")],
    address=("Centre Neptune, Saint-Jean<br>97133 Saint-Barthélemy", "Neptune centre, Saint-Jean<br>97133 St. Barthélemy"),
    tel_e164="+590690559268", tel_display="06 90 55 92 68", email="weplaysbh@gmail.com",
    maps="https://www.google.com/maps/search/?api=1&query=" + quote("Centre Neptune, Saint-Jean, Saint-Barthélemy"),
    cta_call=("Appeler", "Call"),
))

LOT = ["les-bananiers", "ti-salon", "ti-corail", "l-esprit", "we-play"]

# ───────────────────────── 9. BRIN D'ÎLE ─────────────────────────
brin_svg = """
<svg viewBox="0 0 480 420" role="img" aria-label="Sandales sur le sable">
 <defs><radialGradient id="sab" cx="50%" cy="55%" r="60%"><stop offset="0" stop-color="#F6E3C6"/><stop offset="1" stop-color="#EBCB9E"/></radialGradient></defs>
 <circle cx="240" cy="215" r="190" fill="url(#sab)"/>
 <g fill="#D9B07A" opacity=".55"><ellipse cx="110" cy="320" rx="16" ry="9"/><ellipse cx="135" cy="290" rx="14" ry="8"/><ellipse cx="375" cy="140" rx="16" ry="9"/><ellipse cx="350" cy="110" rx="14" ry="8"/></g>
 <g transform="translate(118 100) rotate(-12)">
  <path d="M40 0 C80 0 92 40 88 100 C85 160 80 220 46 230 C12 232 0 170 2 100 C4 40 10 0 40 0Z" fill="#B5532E"/>
  <path d="M40 8 C74 8 82 42 79 100 C76 158 72 214 46 221 C20 222 10 168 12 100 C14 44 18 8 40 8Z" fill="#F3D9B8"/>
  <path d="M10 70 C30 95 60 95 82 70" fill="none" stroke="#1F5F5B" stroke-width="16" stroke-linecap="round"/>
  <path d="M14 130 C34 150 58 150 78 130" fill="none" stroke="#1F5F5B" stroke-width="12" stroke-linecap="round"/>
 </g>
 <g transform="translate(275 105) rotate(10)">
  <path d="M40 0 C80 0 92 40 88 100 C85 160 80 220 46 230 C12 232 0 170 2 100 C4 40 10 0 40 0Z" fill="#B5532E"/>
  <path d="M40 8 C74 8 82 42 79 100 C76 158 72 214 46 221 C20 222 10 168 12 100 C14 44 18 8 40 8Z" fill="#F3D9B8"/>
  <path d="M10 70 C30 95 60 95 82 70" fill="none" stroke="#1F5F5B" stroke-width="16" stroke-linecap="round"/>
  <path d="M14 130 C34 150 58 150 78 130" fill="none" stroke="#1F5F5B" stroke-width="12" stroke-linecap="round"/>
 </g>
 <path d="M70 70 q10 -14 20 0 q10 -14 20 0" fill="none" stroke="#1F5F5B" stroke-width="3" stroke-linecap="round" opacity=".5"/>
</svg>"""

SITES.append(dict(
    slug="brin-d-ile", name="Brin d'Île", logo="Brin d'Île",
    title="Brin d'Île — Boutique de chaussures au centre L'Îlot, Lorient, Saint-Barth",
    meta_desc="Brin d'Île, boutique de chaussures au centre commercial L'Îlot à Lorient, Saint-Barthélemy. Ouvert du lundi au samedi.",
    theme_color="#1F5F5B", favicon=fav("B", "#B5532E", "#FBF5EC"),
    fonts=[("DM Serif Display", "dm-serif-display-latin-400-normal.woff2", 400), ("DM Serif Display", "dm-serif-display-latin-400-italic.woff2", 400, "italic"),
           ("DM Sans", "dm-sans-latin-400-normal.woff2", 400), ("DM Sans", "dm-sans-latin-700-normal.woff2", 700)],
    vars="--display:'DM Serif Display',Georgia,serif;--body:'DM Sans',system-ui,sans-serif;--bg:#FBF5EC;--ink:#23312F;--accent:#1F5F5B;--onaccent:#fff;--accent2:#B5532E;--card:#fff;--line:rgba(35,49,47,.13);--navbg:rgba(251,245,236,.92);--radius:16px",
    css="""
.hero .wrap{display:grid;grid-template-columns:1fr 1fr;gap:24px;align-items:center;padding-top:50px;padding-bottom:40px}
.hero h1{font-size:clamp(46px,7vw,86px)}
.hero h1 em{color:var(--accent2)}
.hero p{font-size:19px;margin:16px 0 26px;max-width:460px}
.menu{background:#F4EADB}
@media (max-width:760px){.hero .wrap{grid-template-columns:1fr}.hero svg{max-width:360px;margin:0 auto}}
""",
    hero=f"""<section class="hero"><div class="wrap">
 <div>
  <p class="kicker"><span lang="fr">Centre L'Îlot · Lorient</span><span lang="en">L'Îlot centre · Lorient</span></p>
  <h1><span lang="fr">Bien chaussé, <em>de la plage à la ville</em></span><span lang="en">Well shod, <em>from beach to town</em></span></h1>
  <p><span lang="fr">Votre boutique de chaussures à Lorient. Passez essayer, ou réservez en ligne et venez chercher.</span><span lang="en">Your shoe shop in Lorient. Drop in to try on, or reserve online and collect.</span></p>
  <div class="actions">
   <a class="btn main" href="tel:+590690754049"><span lang="fr">Appeler · 06 90 75 40 49</span><span lang="en">Call · +590 690 75 40 49</span></a>
   <a class="btn ghost" href="#infos"><span lang="fr">Horaires</span><span lang="en">Opening hours</span></a>
  </div>
 </div>
 {brin_svg}
</div></section>""",
    nav_menu=("La boutique", "The shop"),
    about_kicker=("La boutique", "The shop"),
    about_title=("Des chaussures pour la vie sur l'île", "Shoes for island life"),
    about=("Au centre commercial L'Îlot, à Lorient, Brin d'Île vous accueille du lundi au samedi. "
           "Prenez le temps d'essayer : on vous conseille pour trouver la bonne paire, pour la plage comme pour la ville.",
           "At L'Îlot shopping centre in Lorient, Brin d'Île welcomes you Monday to Saturday. "
           "Take your time trying on: we'll help you find the right pair, for the beach or for town."),
    menu_kicker=("Chez Brin d'Île", "At Brin d'Île"),
    menu_title=("Venez essayer", "Come and try on"),
    cards=[
        dict(fr="Conseil & essayage", en="Advice & fitting", dfr="On prend le temps de trouver la bonne pointure et le bon modèle.", den="We take the time to find the right size and style.", ico=I_STAR),
        dict(fr="Pour la plage", en="For the beach", dfr="De quoi marcher pieds au frais, du sable à la terrasse.", den="Cool footwear from the sand to the terrace.", ico=I_SUN),
        dict(fr="Pour la ville", en="For town", dfr="Des modèles pour tous les jours et les sorties.", den="Styles for every day and evenings out.", ico=I_LEAF),
        dict(fr="Nouveautés", en="New arrivals", dfr="Passez voir les derniers arrivages en boutique.", den="Drop by to see the latest arrivals.", ico=I_SPARK),
        dict(fr="Click & collect", en="Click & collect", dfr="Réservez en ligne, essayez et réglez en boutique.", den="Reserve online, try on and pay in store.", ico=I_BAG),
        dict(fr="Idées cadeaux", en="Gift ideas", dfr="Une paire à offrir ? On vous aide à choisir.", den="A pair as a gift? We'll help you choose.", ico=I_DROP),
    ],
    hours=[("Lundi – samedi", "Monday – Saturday", "9h30 – 13h · 15h – 18h30", "9:30 am – 1 pm · 3 – 6:30 pm"),
           ("Dimanche", "Sunday", "Fermé", "Closed")],
    address=("Centre commercial L'Îlot, Lorient<br>97133 Saint-Barthélemy", "L'Îlot shopping centre, Lorient<br>97133 St. Barthélemy"),
    tel_e164="+590690754049", tel_display="06 90 75 40 49", email="brindile.sbh@gmail.com",
    maps="https://www.google.com/maps/search/?api=1&query=" + quote("Centre commercial L'Îlot, Lorient, Saint-Barthélemy"),
    cta_call=("Appeler", "Call"),
))

# ───────────────────────── 10. LAPLACE SERVICES ─────────────────────────
laplace_svg = """
<svg viewBox="0 0 520 400" role="img" aria-label="Pelleteuse sur un chantier">
 <rect x="0" y="0" width="520" height="400" rx="28" fill="#2A2D33"/>
 <circle cx="420" cy="90" r="40" fill="#F2B705" opacity=".9"/>
 <path d="M0 300 C120 270 220 290 320 280 C400 272 460 285 520 290 V400 H0Z" fill="#8C6A4A"/>
 <path d="M0 330 C140 315 300 330 520 322 V400 H0Z" fill="#6E5238"/>
 <g transform="translate(70 170)">
  <rect x="0" y="90" width="210" height="34" rx="17" fill="#1B1D21"/>
  <g fill="#3A3D44"><circle cx="24" cy="107" r="11"/><circle cx="64" cy="107" r="11"/><circle cx="104" cy="107" r="11"/><circle cx="144" cy="107" r="11"/><circle cx="184" cy="107" r="11"/></g>
  <rect x="30" y="40" width="150" height="52" rx="8" fill="#F2B705"/>
  <path d="M110 40 V0 H170 L180 40Z" fill="#F2B705"/>
  <path d="M120 8 H162 L169 36 H120Z" fill="#9FD3E6" opacity=".85"/>
  <rect x="40" y="52" width="52" height="10" rx="4" fill="#1B1D21" opacity=".35"/>
  <path d="M175 55 L270 -10" stroke="#F2B705" stroke-width="18" stroke-linecap="round"/>
  <path d="M270 -10 L330 70" stroke="#F2B705" stroke-width="14" stroke-linecap="round"/>
  <path d="M312 60 L352 62 L346 104 L318 96Z" fill="#1B1D21"/>
  <circle cx="270" cy="-10" r="9" fill="#1B1D21"/><circle cx="175" cy="55" r="9" fill="#1B1D21"/>
 </g>
 <g fill="#B89571"><path d="M380 300 l40 -38 l44 38Z"/><path d="M420 300 l30 -26 l34 26Z" fill="#A3825F"/></g>
</svg>"""

SITES.append(dict(
    slug="laplace-services", name="Laplace Services", logo="LAPLACE<span style='color:var(--accent)'> SERVICES</span>",
    title="Laplace Services — Terrassement, maçonnerie, location de matériel et transport à Saint-Barth",
    meta_desc="Laplace Services, Grand Cul-de-Sac, Saint-Barthélemy : terrassement, maçonnerie et gros œuvre, location de matériel et transport de matériaux. Devis sur demande.",
    theme_color="#2A2D33", favicon=fav("L", "#F2B705", "#2A2D33"),
    fonts=[("Bebas Neue", "bebas-neue-latin-400-normal.woff2", 400),
           ("DM Sans", "dm-sans-latin-400-normal.woff2", 400), ("DM Sans", "dm-sans-latin-500-normal.woff2", 500), ("DM Sans", "dm-sans-latin-700-normal.woff2", 700)],
    vars="--display:'Bebas Neue',Impact,sans-serif;--body:'DM Sans',system-ui,sans-serif;--bg:#F4F2EE;--ink:#1F2228;--accent:#E0A100;--onaccent:#1F2228;--accent2:#B07A00;--card:#fff;--line:rgba(31,34,40,.13);--navbg:rgba(244,242,238,.94);--radius:6px",
    css="""
.logo{font-size:30px;letter-spacing:.03em}
.hero{background:#1F2228;color:#F4F2EE}
.hero .wrap{display:grid;grid-template-columns:1fr 1.05fr;gap:28px;align-items:center;padding-top:56px;padding-bottom:56px}
.hero h1{font-size:clamp(56px,9vw,112px);line-height:.9;letter-spacing:.01em}
.hero h1 span.j{color:#F2B705}
.hero p{font-size:19px;margin:18px 0 28px;max-width:480px;opacity:.9}
.hero .kicker{color:#F2B705}
.hero .btn.ghost{color:#F4F2EE}
h2{letter-spacing:.02em;font-size:clamp(40px,6vw,64px)}
.card h3{font-size:30px;letter-spacing:.02em}
.card{border-left:5px solid var(--accent)}
.cards{grid-template-columns:repeat(2,1fr)}
@media (max-width:760px){.cards{grid-template-columns:1fr}}
.box h3{font-size:30px}
.menu{background:#E9E6E0}
@media (max-width:760px){.hero .wrap{grid-template-columns:1fr}.hero svg{max-width:440px;margin:0 auto}}
""",
    hero=f"""<section class="hero"><div class="wrap">
 <div>
  <p class="kicker"><span lang="fr">Grand Cul-de-Sac · Saint-Barthélemy</span><span lang="en">Grand Cul-de-Sac · St. Barthélemy</span></p>
  <h1><span lang="fr">Vos chantiers,<br><span class="j">de A à Z.</span></span><span lang="en">Your build,<br><span class="j">start to finish.</span></span></h1>
  <p><span lang="fr">Terrassement, maçonnerie et gros œuvre, location de matériel et transport de matériaux sur toute l'île.</span><span lang="en">Earthworks, masonry and structural work, equipment rental and materials transport across the island.</span></p>
  <div class="actions">
   <a class="btn main" href="#reserver"><span lang="fr">Demander un devis</span><span lang="en">Request a quote</span></a>
   <a class="btn ghost" href="tel:+590690589985"><span lang="fr">06 90 58 99 85</span><span lang="en">+590 690 58 99 85</span></a>
  </div>
 </div>
 {laplace_svg}
</div></section>""",
    nav_menu=("Nos métiers", "What we do"),
    about_kicker=("L'entreprise", "The company"),
    about_title=("Une entreprise de Saint-Barth, pour les chantiers de Saint-Barth", "A St. Barth company, for St. Barth projects"),
    about=("Installée à Grand Cul-de-Sac et dirigée par Jérémy et Lionel Laplace, Laplace Services intervient sur les chantiers de l'île : préparation des terrains, maçonnerie et gros œuvre, "
           "mise à disposition de matériel et transport des matériaux jusqu'à votre chantier.",
           "Based in Grand Cul-de-Sac and run by Jérémy and Lionel Laplace, Laplace Services works on building sites across the island: site preparation, masonry and structural work, "
           "equipment hire and delivery of materials to your site."),
    menu_kicker=("Nos métiers", "What we do"),
    menu_title=("Du terrain nu au bâtiment", "From bare land to building"),
    cards=[
        dict(fr="Terrassement", en="Earthworks", dfr="Préparation des terrains, fouilles et plateformes avant construction.", den="Site preparation, excavation and platforms before building.", ico=I_WAVE),
        dict(fr="Maçonnerie & gros œuvre", en="Masonry & structural work", dfr="Fondations, murs, dalles : la structure de votre projet.", den="Foundations, walls and slabs: the backbone of your project.", ico=I_STAR),
        dict(fr="Location de matériel", en="Equipment rental", dfr="Du matériel de chantier à disposition, selon vos besoins.", den="Building equipment available to suit your needs.", ico=I_BAG),
        dict(fr="Transport de matériaux", en="Materials transport", dfr="Livraison des matériaux jusqu'à votre chantier, partout sur l'île.", den="Materials delivered to your site anywhere on the island.", ico=I_SUN),
    ],
    hours_title=("Nous joindre", "Get in touch"),
    hours=[("Bureau", "Office", "05 90 27 61 75", "+590 590 27 61 75"),
           ("Portable", "Mobile", "06 90 58 99 85", "+590 690 58 99 85"),
           ("Devis", "Quotes", "Sur demande", "On request")],
    address=("Grand Cul-de-Sac<br>97133 Saint-Barthélemy", "Grand Cul-de-Sac<br>97133 St. Barthélemy"),
    tel_e164="+590590276175", tel_display="05 90 27 61 75", email="contact@entrepriseslaplace.fr",
    maps="https://www.google.com/maps/search/?api=1&query=" + quote("Grand Cul-de-Sac, Saint-Barthélemy"),
    cta_call=("Appeler", "Call"),
))

# ───────────────────────── 11. CHANGE CARAÏBES ─────────────────────────
# Infos confirmées par M. Majorel par e-mail le 08/12/2026 (horaires, réseaux, métaux précieux, agence unique, plus de fax).
I_COIN = ico('<ellipse cx="12" cy="7" rx="8" ry="3"/><path d="M4 7v5c0 1.7 3.6 3 8 3s8-1.3 8-3V7"/><path d="M4 12v5c0 1.7 3.6 3 8 3s8-1.3 8-3v-5"/>')
I_SWAP = ico('<path d="M4 8h14l-4-4M20 16H6l4 4"/>')
I_GLOBE = ico('<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.2 3 14.8 0 18M12 3c-3 3.2-3 14.8 0 18"/>')
I_CAL = ico('<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>')

change_svg = """
<svg viewBox="0 0 520 420" role="img" aria-label="Billets et pièces d'or">
 <defs>
  <linearGradient id="ccor" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F3D77A"/><stop offset=".55" stop-color="#D4A62A"/><stop offset="1" stop-color="#A97C12"/></linearGradient>
  <linearGradient id="ccb1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2E6F5E"/><stop offset="1" stop-color="#1D4D41"/></linearGradient>
  <linearGradient id="ccb2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F4EEDC"/><stop offset="1" stop-color="#DCD2B5"/></linearGradient>
 </defs>
 <circle cx="270" cy="210" r="190" fill="#16324F"/>
 <circle cx="270" cy="210" r="190" fill="none" stroke="#D4A62A" stroke-opacity=".35" stroke-width="2" stroke-dasharray="4 10"/>
 <g transform="rotate(-12 250 200)">
  <rect x="110" y="120" width="290" height="150" rx="14" fill="url(#ccb1)"/>
  <rect x="124" y="134" width="262" height="122" rx="8" fill="none" stroke="#9FD1BF" stroke-opacity=".6" stroke-width="2"/>
  <circle cx="255" cy="195" r="38" fill="none" stroke="#9FD1BF" stroke-opacity=".7" stroke-width="3"/>
  <text x="255" y="210" font-family="Georgia,serif" font-size="44" text-anchor="middle" fill="#CFEADF">$</text>
 </g>
 <g transform="rotate(8 270 230)">
  <rect x="150" y="170" width="290" height="150" rx="14" fill="url(#ccb2)" stroke="#16324F" stroke-opacity=".15"/>
  <rect x="164" y="184" width="262" height="122" rx="8" fill="none" stroke="#16324F" stroke-opacity=".25" stroke-width="2"/>
  <circle cx="295" cy="245" r="38" fill="none" stroke="#16324F" stroke-opacity=".35" stroke-width="3"/>
  <text x="295" y="260" font-family="Georgia,serif" font-size="44" text-anchor="middle" fill="#16324F">£</text>
 </g>
 <g>
  <ellipse cx="140" cy="330" rx="62" ry="20" fill="#7A5A0C"/>
  <rect x="78" y="300" width="124" height="30" fill="#A97C12"/>
  <ellipse cx="140" cy="300" rx="62" ry="20" fill="url(#ccor)"/>
  <ellipse cx="140" cy="300" rx="44" ry="13" fill="none" stroke="#8C6610" stroke-width="2"/>
  <ellipse cx="178" cy="270" rx="56" ry="18" fill="#7A5A0C"/>
  <rect x="122" y="246" width="112" height="24" fill="#A97C12"/>
  <ellipse cx="178" cy="246" rx="56" ry="18" fill="url(#ccor)"/>
  <text x="178" y="253" font-family="Georgia,serif" font-size="20" text-anchor="middle" fill="#7A5A0C">€</text>
 </g>
 <g transform="translate(398 92)">
  <circle r="40" fill="#D4A62A"/>
  <path d="M-18 -6h30l-9-9M18 6h-30l9 9" fill="none" stroke="#16324F" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
 </g>
</svg>"""

SITES.append(dict(
    slug="change-caraibes", gabarit="change_caraibes", name="Change Caraïbes", logo="Change <span style='color:var(--accent2)'>Caraïbes</span>",
    title="Change Caraïbes — Bureau de change, Western Union et or à Gustavia, Saint-Barth",
    meta_desc="Change Caraïbes, 10 rue de la République à Gustavia : change de devises, transferts d'argent Western Union, MoneyGram et Global Transfert, achat et vente de métaux précieux.",
    theme_color="#16324F", favicon=fav("C", "#16324F", "#E2BC4A"),
    fonts=[("Playfair Display", "playfair-display-latin-400-normal.woff2", 400), ("Playfair Display", "playfair-display-latin-700-normal.woff2", 700),
           ("DM Sans", "dm-sans-latin-400-normal.woff2", 400), ("DM Sans", "dm-sans-latin-500-normal.woff2", 500), ("DM Sans", "dm-sans-latin-700-normal.woff2", 700)],
    vars="--display:'Playfair Display',Georgia,serif;--body:'DM Sans',system-ui,sans-serif;--bg:#F7F4EC;--ink:#14263D;--accent:#16324F;--onaccent:#F7F4EC;--accent2:#B8891A;--card:#fff;--line:rgba(20,38,61,.13);--navbg:rgba(247,244,236,.93);--radius:10px;--dw:700",
    css="""
.logo{font-weight:700}
.hero{background:#16324F;color:#F7F4EC}
.hero .wrap{display:grid;grid-template-columns:1.05fr 1fr;gap:30px;align-items:center;padding-top:60px;padding-bottom:60px}
.hero h1{font-size:clamp(46px,7vw,84px);letter-spacing:-.01em}
.hero h1 em{font-style:normal;color:#E2BC4A}
.hero p{font-size:19px;margin:18px 0 28px;max-width:480px;opacity:.92}
.hero .kicker{color:#E2BC4A}
.hero .btn.main{background:#E2BC4A;color:#16324F}
.hero .btn.ghost{color:#F7F4EC}
.reseaux{display:flex;flex-wrap:wrap;gap:8px;margin-top:22px}
.reseaux span{border:1px solid rgba(226,188,74,.55);color:#F3DFA2;border-radius:99px;padding:5px 12px;font-size:13px;font-weight:500;letter-spacing:.03em}
.cards{grid-template-columns:repeat(2,1fr)}
.card{border-top:4px solid var(--accent2)}
.menu{background:#EFEADC}
@media (max-width:760px){.cards{grid-template-columns:1fr}.hero .wrap{grid-template-columns:1fr}.hero svg{max-width:400px;margin:0 auto}}
""",
    hero=f"""<section class="hero"><div class="wrap">
 <div>
  <p class="kicker">Gustavia · Saint-Barthélemy</p>
  <h1><span lang="fr">Devises, transferts <em>&amp; or</em></span><span lang="en">Currency, transfers <em>&amp; gold</em></span></h1>
  <p><span lang="fr">Votre bureau de change au cœur de Gustavia : achat et vente de devises, envoi et réception d'argent, achat et vente de métaux précieux.</span><span lang="en">Your currency exchange in the heart of Gustavia: buy and sell currency, send and receive money, buy and sell precious metals.</span></p>
  <div class="actions">
   <a class="btn main" href="#commander"><span lang="fr">Réserver mes devises</span><span lang="en">Reserve my currency</span></a>
   <a class="btn ghost" href="tel:+590590275757"><span lang="fr">05 90 27 57 57</span><span lang="en">+590 590 27 57 57</span></a>
  </div>
  <div class="reseaux"><span>Western Union</span><span>MoneyGram</span><span>Global Transfert</span></div>
 </div>
 {change_svg}
</div></section>""",
    nav_menu=("Services", "Services"),
    about_kicker=("Le bureau", "The office"),
    about_title=("Une agence locale et indépendante", "A local, independent office"),
    about=("Change Caraïbes est une agence autonome installée au 10 rue de la République, à Gustavia. "
           "Résidents comme visiteurs y trouvent au même guichet le change de devises, les transferts d'argent avec Western Union, MoneyGram et Global Transfert, "
           "et l'achat-vente de métaux précieux.",
           "Change Caraïbes is an independent office at 10 rue de la République in Gustavia. "
           "Residents and visitors alike will find currency exchange, money transfers with Western Union, MoneyGram and Global Transfert, "
           "and the buying and selling of precious metals, all at the same counter."),
    menu_kicker=("Nos services", "Our services"),
    menu_title=("Tout au même guichet", "Everything at one counter"),
    cards=[
        dict(fr="Change de devises", en="Currency exchange", dfr="Achat et vente de devises : dollars, livres sterling…", den="Buying and selling currency: US dollars, pounds sterling…", ico=I_SWAP),
        dict(fr="Réservation de devises", en="Currency reservation", dfr="Réservez vos devises à l'avance et retirez-les au guichet.", den="Reserve your currency ahead and collect it at the counter.", ico=I_CAL),
        dict(fr="Transferts d'argent", en="Money transfers", dfr="Envoi et réception d'argent avec Western Union, MoneyGram et Global Transfert.", den="Send and receive money with Western Union, MoneyGram and Global Transfert.", ico=I_GLOBE),
        dict(fr="Métaux précieux", en="Precious metals", dfr="Achat et vente d'or et de métaux précieux.", den="Buying and selling gold and precious metals.", ico=I_COIN),
    ],
    hours=[("Lundi, mardi, jeudi, vendredi", "Mon, Tue, Thu, Fri", "8h – 13h · 15h – 17h", "8 am – 1 pm · 3 – 5 pm"),
           ("Mercredi", "Wednesday", "8h – 13h", "8 am – 1 pm"),
           ("Samedi", "Saturday", "8h – 12h", "8 am – 12 pm"),
           ("Dimanche", "Sunday", "Fermé", "Closed")],
    address=("10, rue de la République<br>Gustavia, 97133 Saint-Barthélemy", "10 rue de la République<br>Gustavia, 97133 St. Barthélemy"),
    tel_e164="+590590275757", tel_display="05 90 27 57 57", email="pmm@wanadoo.fr",
    maps="https://www.google.com/maps/search/?api=1&query=" + quote("Change Caraïbes, 10 rue de la République, Gustavia, Saint-Barthélemy"),
    cta_call=("Appeler", "Call"),
    textes_cc=dict(nav=("Réserver des devises", "Reserve currency"), kicker=("Réservation de devises", "Currency reservation"),
                   titre=("Réservez vos devises, retirez-les au guichet", "Reserve your currency, collect it at the counter"),
                   lead=("Choisissez les devises, indiquez le montant souhaité dans les précisions et l'heure de retrait : nous vous confirmons le taux, et vous réglez au guichet.",
                         "Choose the currencies, add the amount you need in the notes and pick a collection time: we'll confirm the rate, and you pay at the counter.")),
))

# ───────── Gabarit « atelier » (08/12/2026, DA Encárgalo / Kapicua ; « maison » reste disponible) : pilotes haut de gamme, 4 langues, même esprit que Change Caraïbes ─────────
# Seules les infos publiées (annuaire de l'île, fiches Assistant Rabe) ou confirmées par le commerce sont affirmées ;
# le reste (tarifs, horaires précis) passe par « sur réservation » / « sur devis ». Questions envoyées le 07-08/12.

def _maison(slug, name, title, meta, fav_, maison, services, tel_e164, tel_display, tel_intl, email, tels=None):
    return dict(
        slug=slug, gabarit="atelier", name=name, title=title, meta_desc=meta, favicon=fav_, maison=maison,
        tel_e164=tel_e164, tel_display=tel_display, tel_intl=tel_intl, email=email, tels=tels or [(tel_e164, tel_display)],
        theme_color=maison["palette"]["nuit"],
        hours=[("Disponibilités", "Availability", "Sur réservation", "By reservation")],
        cards=[dict(fr=s[0][0], en=s[0][1], dfr=s[1][0], den=s[1][1], ico=I_STAR) for s in services],
    )


_chef_serv = [
    (("Dîner en villa", "Dinner at your villa", "Cena en su villa", "Jantar na sua villa"),
     ("Le chef prépare et sert le dîner chez vous, pour vous et vos invités.",
      "The chef prepares and serves dinner at your villa, for you and your guests.",
      "El chef prepara y sirve la cena en su villa, para usted y sus invitados.",
      "O chef prepara e serve o jantar na sua villa, para si e para os seus convidados.")),
    (("Les repas de votre séjour", "Meals throughout your stay", "Las comidas de su estancia", "As refeições da sua estadia"),
     ("Un repas ou plusieurs jours : le chef s'organise selon vos dates.",
      "One meal or several days: the chef works around your dates.",
      "Una comida o varios días: el chef se organiza según sus fechas.",
      "Uma refeição ou vários dias: o chef organiza-se de acordo com as suas datas.")),
    (("Un menu à votre goût", "A menu to your taste", "Un menú a su gusto", "Um menu ao seu gosto"),
     ("Vos envies, vos invités, votre occasion : le menu se compose avec vous.",
      "Your tastes, your guests, your occasion: the menu is put together with you.",
      "Sus gustos, sus invitados, su ocasión: el menú se compone con usted.",
      "Os seus gostos, os seus convidados, a sua ocasião: o menu é feito consigo.")),
    (("Allergies & régimes", "Allergies & diets", "Alergias y dietas", "Alergias e dietas"),
     ("Signalez-les à la réservation : le menu en tient compte.",
      "Let us know when booking: the menu takes them into account.",
      "Indíquelas al reservar: el menú las tiene en cuenta.",
      "Indique-as na reserva: o menu tem-nas em conta.")),
]
SITES.append(_maison(
    "chef-carte-d-or", "Chef Carte d'Or",
    "Chef Carte d'Or — Chef privé à domicile à Saint-Barthélemy",
    "Chef Carte d'Or Villa St Barth : Patrice, chef privé basé à Saint-Jean, cuisine et sert vos repas dans votre villa à Saint-Barthélemy.",
    fav("C", "#141210", "#C9A24E"),
    dict(
        palette=dict(nuit="#141210", nuit2="#2B2419", fonce="#0B0A08", ivoire="#F7F3EC", sable="#EEE7DA", **{"or": "#C9A24E"}, or2="#E6CB8A", encre="#1A1612"),
        accent="#8A6A35", marque="Chef Carte d'Or", marque_long="Chef Carte d'Or Villa St Barth", sous="Chef privé · Saint-Barthélemy", mono="CO",
        adr_courte="Saint-Jean · Saint-Barthélemy", adresse="Saint-Jean<br>B.P. 457 · 97133 Gustavia, Saint-Barthélemy",
        statut=("Sur réservation", "By reservation", "Con reserva", "Mediante reserva"),
        sur_demande=("Le chef intervient sur réservation, selon vos dates de séjour. Appelez, écrivez sur WhatsApp ou envoyez votre demande ci-dessus.",
                     "The chef works by reservation, around your stay. Call, message on WhatsApp or send your request above.",
                     "El chef trabaja con reserva, según las fechas de su estancia. Llame, escriba por WhatsApp o envíe su solicitud arriba.",
                     "O chef trabalha mediante reserva, conforme as datas da sua estadia. Ligue, escreva por WhatsApp ou envie o seu pedido acima."),
        eyebrow=("Chef privé à domicile · Saint-Barth", "Private chef at home · St Barts", "Chef privado a domicilio · San Bartolomé", "Chef privado ao domicílio · São Bartolomeu"),
        h1=("Le restaurant <em>chez vous.</em>", "The restaurant <em>at your villa.</em>", "El restaurante <em>en su villa.</em>", "O restaurante <em>na sua villa.</em>"),
        intro=("Patrice, chef privé installé à Saint-Jean, cuisine et sert vos repas dans votre villa, le temps d'un dîner ou de tout votre séjour.",
               "Patrice, a private chef based in Saint-Jean, cooks and serves your meals at your villa, for one dinner or your whole stay.",
               "Patrice, chef privado instalado en Saint-Jean, cocina y sirve sus comidas en su villa, para una cena o toda su estancia.",
               "Patrice, chef privado instalado em Saint-Jean, cozinha e serve as suas refeições na sua villa, para um jantar ou toda a estadia."),
        cta=("Réserver le chef", "Book the chef", "Reservar al chef", "Reservar o chef"),
        bande=[(("Villa", "Villa", "Villa", "Villa"), ("Cuisiné & servi chez vous", "Cooked & served at your villa", "Cocinado y servido en su villa", "Cozinhado e servido na sua villa")),
               (("Sur mesure", "Made to measure", "A medida", "À medida"), ("Un menu composé avec vous", "A menu made with you", "Un menú hecho con usted", "Um menu feito consigo")),
               ("Saint-Jean", ("Basé à Saint-Barth", "Based in St Barts", "Con base en San Bartolomé", "Baseado em São Bartolomeu"))],
        maison_eyebrow=("Le chef", "The chef", "El chef", "O chef"),
        maison_h2=("Un chef <em>privé</em> à Saint-Barth", "A <em>private</em> chef in St Barts", "Un chef <em>privado</em> en San Bartolomé", "Um chef <em>privado</em> em São Bartolomeu"),
        maison_lead=("Le plaisir d'une grande table, sans quitter votre villa.", "The pleasure of fine dining, without leaving your villa.",
                     "El placer de una gran mesa, sin salir de su villa.", "O prazer de uma grande mesa, sem sair da sua villa."),
        maison_p=("Chef Carte d'Or, c'est Patrice : un chef privé installé à Saint-Jean, qui cuisine pour vous et vos invités, chez vous. Vous profitez de la soirée, il s'occupe du reste.",
                  "Chef Carte d'Or is Patrice: a private chef based in Saint-Jean who cooks for you and your guests, at your villa. You enjoy the evening; he takes care of the rest.",
                  "Chef Carte d'Or es Patrice: un chef privado instalado en Saint-Jean que cocina para usted y sus invitados, en su villa. Usted disfruta de la velada; él se ocupa del resto.",
                  "Chef Carte d'Or é o Patrice: um chef privado instalado em Saint-Jean que cozinha para si e para os seus convidados, na sua villa. Aproveite a noite; ele trata do resto."),
        services=[s for s in _chef_serv],
        services_h2=("Votre table, <em>à votre façon</em>", "Your table, <em>your way</em>", "Su mesa, <em>a su manera</em>", "A sua mesa, <em>à sua maneira</em>"),
        demande=dict(
            nav=("Réserver", "Book", "Reservar", "Reservar"),
            eyebrow=("Réserver le chef", "Book the chef", "Reservar al chef", "Reservar o chef"),
            h2=("Votre chef, <em>à votre table</em>", "Your chef, <em>at your table</em>", "Su chef, <em>en su mesa</em>", "O seu chef, <em>à sua mesa</em>"),
            p=("Indiquez la date, le nombre de convives et vos envies : Patrice vous recontacte pour composer le menu et vous faire un devis.",
               "Tell us the date, number of guests and what you'd like: Patrice gets back to you to put the menu together and send a quote.",
               "Indique la fecha, el número de comensales y sus deseos: Patrice le contacta para componer el menú y enviarle un presupuesto.",
               "Indique a data, o número de convidados e o que deseja: Patrice contacta-o para compor o menu e enviar um orçamento."),
            etapes=[("Vous envoyez votre demande", "You send your request", "Envía su solicitud", "Envia o seu pedido"),
                    ("Patrice compose le menu avec vous", "Patrice builds the menu with you", "Patrice compone el menú con usted", "Patrice compõe o menu consigo"),
                    ("Il cuisine et sert chez vous", "He cooks and serves at your villa", "Cocina y sirve en su villa", "Cozinha e serve na sua villa")],
            quoi=("Votre demande", "Your request", "Su solicitud", "O seu pedido"),
            prestations=[("Dîner en villa", "Dinner at the villa", "Cena en la villa", "Jantar na villa"),
                         ("Déjeuner en villa", "Lunch at the villa", "Almuerzo en la villa", "Almoço na villa"),
                         ("Plusieurs repas pendant le séjour", "Several meals during the stay", "Varias comidas durante la estancia", "Várias refeições durante a estadia"),
                         ("Autre demande", "Other request", "Otra solicitud", "Outro pedido")],
            personnes=("Nombre de convives", "Number of guests", "Número de comensales", "Número de convidados"), personnes_ex="6",
            lieu=("Villa / quartier", "Villa / area", "Villa / barrio", "Villa / bairro"), lieu_ex="Villa …, Saint-Jean",
            note=("Vos envies, allergies, occasion (facultatif)", "Your wishes, allergies, occasion (optional)", "Sus deseos, alergias, ocasión (opcional)", "Os seus desejos, alergias, ocasião (opcional)"),
            ok=("Patrice vous recontacte pour composer votre menu.", "Patrice will get back to you to put your menu together.",
                "Patrice le contactará para componer su menú.", "Patrice irá contactá-lo para compor o seu menu.")),
        acces_eyebrow=("Réservation", "Booking", "Reserva", "Reserva"),
        acces_h2=("Parlons de <em>votre séjour</em>", "Let's talk about <em>your stay</em>", "Hablemos de <em>su estancia</em>", "Falemos da <em>sua estadia</em>"),
    ),
    _chef_serv, "+590690534860", "06 90 53 48 60", "+590 690 53 48 60", "privategoldchef@gmail.com"))

_vms_serv = [
    (("Gestion de votre villa", "Managing your villa", "Gestión de su villa", "Gestão da sua villa"),
     ("Votre maison suivie sur place, à Saint-Barthélemy.", "Your home looked after on site, in St Barts.",
      "Su casa atendida en el lugar, en San Bartolomé.", "A sua casa acompanhada no local, em São Bartolomeu.")),
    (("En votre absence", "While you're away", "En su ausencia", "Na sua ausência"),
     ("Vous êtes loin : la villa a quelqu'un sur l'île.", "You're far away: your villa has someone on the island.",
      "Está lejos: su villa tiene a alguien en la isla.", "Está longe: a sua villa tem alguém na ilha.")),
    (("Un seul interlocuteur", "One point of contact", "Un único interlocutor", "Um único interlocutor"),
     ("Un contact direct à Gustavia, joignable par téléphone ou WhatsApp.", "A direct contact in Gustavia, reachable by phone or WhatsApp.",
      "Un contacto directo en Gustavia, por teléfono o WhatsApp.", "Um contacto direto em Gustavia, por telefone ou WhatsApp.")),
    (("Sur mesure", "Tailored", "A medida", "À medida"),
     ("Dites-nous ce dont votre villa a besoin : nous en parlons ensemble.", "Tell us what your villa needs: we'll talk it through together.",
      "Díganos qué necesita su villa: lo hablamos juntos.", "Diga-nos o que a sua villa precisa: falamos sobre isso juntos.")),
]
SITES.append(_maison(
    "villa-management-services", "Villa Management Services",
    "Villa Management Services — Gestion de villas à Saint-Barthélemy",
    "Villa Management Services, à Gustavia : gestion de villas à Saint-Barthélemy, un interlocuteur sur place pour les propriétaires.",
    fav("V", "#0E2A2E", "#C9A57A"),
    dict(
        palette={"nuit": "#0E2A2E", "nuit2": "#17434A", "fonce": "#081B1E", "ivoire": "#F5F1EA", "sable": "#ECE5D9", "or": "#C9A57A", "or2": "#E2CBA8", "encre": "#122326"},
        accent="#2F5D5A", marque="Villa Management", marque_long="Villa Management Services", sous="Gestion de villas · Saint-Barth", mono="VM",
        adr_courte="Gustavia · Saint-Barthélemy", adresse="B.P. 89<br>97133 Gustavia, Saint-Barthélemy",
        statut=("Sur rendez-vous", "By appointment", "Con cita previa", "Por marcação"),
        sur_demande=("Pour parler de votre villa, appelez le 06 90 31 81 81, écrivez sur WhatsApp ou envoyez votre demande ci-dessus.",
                     "To talk about your villa, call +590 690 31 81 81, message on WhatsApp or send your request above.",
                     "Para hablar de su villa, llame al +590 690 31 81 81, escriba por WhatsApp o envíe su solicitud arriba.",
                     "Para falar da sua villa, ligue para +590 690 31 81 81, escreva por WhatsApp ou envie o seu pedido acima."),
        eyebrow=("Gestion de villas · Gustavia", "Villa management · Gustavia", "Gestión de villas · Gustavia", "Gestão de villas · Gustavia"),
        h1=("Votre villa, <em>suivie de près.</em>", "Your villa, <em>closely looked after.</em>", "Su villa, <em>bien atendida.</em>", "A sua villa, <em>bem acompanhada.</em>"),
        intro=("Villa Management Services gère votre villa à Saint-Barthélemy, que vous soyez sur l'île ou à l'autre bout du monde.",
               "Villa Management Services manages your villa in St Barts, whether you're on the island or on the other side of the world.",
               "Villa Management Services gestiona su villa en San Bartolomé, esté usted en la isla o al otro lado del mundo.",
               "A Villa Management Services gere a sua villa em São Bartolomeu, esteja na ilha ou do outro lado do mundo."),
        cta=("Parler de ma villa", "Talk about my villa", "Hablar de mi villa", "Falar da minha villa"),
        bande=[("Gustavia", ("Basé à Saint-Barth", "Based in St Barts", "Con base en San Bartolomé", "Baseado em São Bartolomeu")),
               (("Propriétaires", "Owners", "Propietarios", "Proprietários"), ("Un contact sur place", "A contact on site", "Un contacto en el lugar", "Um contacto no local")),
               ("06 90 31 81 81", ("Téléphone & WhatsApp", "Phone & WhatsApp", "Teléfono y WhatsApp", "Telefone e WhatsApp"))],
        maison_eyebrow=("La maison", "The company", "La empresa", "A empresa"),
        maison_h2=("Quelqu'un sur <em>l'île</em>, pour votre villa", "Someone on <em>the island</em> for your villa", "Alguien en <em>la isla</em> para su villa", "Alguém na <em>ilha</em> para a sua villa"),
        maison_lead=("Une villa à Saint-Barth mérite un œil attentif, toute l'année.", "A villa in St Barts deserves a watchful eye, all year round.",
                     "Una villa en San Bartolomé merece una mirada atenta, todo el año.", "Uma villa em São Bartolomeu merece um olhar atento, todo o ano."),
        maison_p=("Villa Management Services est installé à Gustavia. Guillaume Arviset est votre interlocuteur direct pour la gestion de votre villa.",
                  "Villa Management Services is based in Gustavia. Guillaume Arviset is your direct contact for managing your villa.",
                  "Villa Management Services está en Gustavia. Guillaume Arviset es su interlocutor directo para la gestión de su villa.",
                  "A Villa Management Services está em Gustavia. Guillaume Arviset é o seu interlocutor direto para a gestão da sua villa."),
        services=_vms_serv,
        services_h2=("Votre villa, <em>en confiance</em>", "Your villa, <em>in safe hands</em>", "Su villa, <em>en buenas manos</em>", "A sua villa, <em>em boas mãos</em>"),
        demande=dict(
            nav=("Nous écrire", "Contact us", "Escríbanos", "Escreva-nos"),
            eyebrow=("Votre villa", "Your villa", "Su villa", "A sua villa"),
            h2=("Confiez-nous <em>votre villa</em>", "Entrust us with <em>your villa</em>", "Confíenos <em>su villa</em>", "Confie-nos <em>a sua villa</em>"),
            p=("Décrivez votre villa et ce dont vous avez besoin : nous vous recontactons pour en parler.",
               "Describe your villa and what you need: we'll get back to you to discuss it.",
               "Describa su villa y lo que necesita: le contactaremos para hablarlo.",
               "Descreva a sua villa e o que precisa: contactamo-lo para falarmos."),
            etapes=[("Vous décrivez votre villa", "You describe your villa", "Describe su villa", "Descreve a sua villa"),
                    ("Nous en parlons ensemble", "We talk it through", "Lo hablamos juntos", "Falamos juntos"),
                    ("Votre villa est suivie", "Your villa is looked after", "Su villa queda atendida", "A sua villa fica acompanhada")],
            quoi=("Votre besoin", "What you need", "Lo que necesita", "O que precisa"),
            prestations=[("Gestion de ma villa", "Managing my villa", "Gestión de mi villa", "Gestão da minha villa"),
                         ("Suivi pendant mon absence", "Looking after it while I'm away", "Seguimiento en mi ausencia", "Acompanhamento na minha ausência"),
                         ("Autre demande", "Other request", "Otra solicitud", "Outro pedido")],
            personnes=("Nombre de chambres", "Number of bedrooms", "Número de habitaciones", "Número de quartos"), personnes_ex="4",
            lieu=("Villa / quartier", "Villa / area", "Villa / barrio", "Villa / bairro"), lieu_ex="Villa …, Lurin",
            note=("Votre besoin en quelques mots (facultatif)", "Your needs in a few words (optional)", "Su necesidad en pocas palabras (opcional)", "A sua necessidade em poucas palavras (opcional)"),
            ok=("Nous vous recontactons pour parler de votre villa.", "We'll get back to you to talk about your villa.",
                "Le contactaremos para hablar de su villa.", "Vamos contactá-lo para falar da sua villa.")),
        acces_eyebrow=("Contact", "Contact", "Contacto", "Contacto"),
        acces_h2=("Parlons de <em>votre villa</em>", "Let's talk about <em>your villa</em>", "Hablemos de <em>su villa</em>", "Falemos da <em>sua villa</em>"),
    ),
    _vms_serv, "+590690318181", "06 90 31 81 81", "+590 690 31 81 81", "sbhvms@gmail.com",
    tels=[("+590690318181", "06 90 31 81 81"), ("+590590275195", "05 90 27 51 95")]))

_bb_serv = [
    (("Une soirée", "An evening out", "Una velada", "Uma noite"),
     ("Vous sortez dîner : vos enfants sont gardés.", "You go out for dinner: your children are looked after.",
      "Sale a cenar: sus hijos quedan cuidados.", "Sai para jantar: os seus filhos ficam bem cuidados.")),
    (("Une journée", "A day", "Un día", "Um dia"),
     ("Une sortie en bateau, une journée à la plage : Anne s'occupe des enfants.", "A boat trip, a beach day: Anne looks after the children.",
      "Un paseo en barco, un día de playa: Anne cuida de los niños.", "Um passeio de barco, um dia de praia: a Anne cuida das crianças.")),
    (("Pendant vos vacances", "During your holiday", "Durante sus vacaciones", "Durante as suas férias"),
     ("Plusieurs jours : on organise ensemble selon votre séjour.", "Several days: we plan it together around your stay.",
      "Varios días: lo organizamos juntos según su estancia.", "Vários dias: organizamos juntos conforme a sua estadia.")),
    (("Chez vous", "Where you're staying", "Donde se aloja", "Onde está alojado"),
     ("À la villa ou à l'hôtel, là où vous séjournez sur l'île.", "At your villa or hotel, wherever you're staying on the island.",
      "En la villa o el hotel, donde se aloje en la isla.", "Na villa ou no hotel, onde estiver alojado na ilha.")),
]
SITES.append(_maison(
    "saint-barth-baby-sitting", "Saint-Barth Baby-Sitting",
    "Saint-Barth Baby-Sitting — Garde d'enfants à Saint-Barthélemy",
    "Saint-Barth Baby-Sitting : Anne, basée à Lorient, garde vos enfants à Saint-Barthélemy, à la villa ou à l'hôtel.",
    fav("B", "#1F3B57", "#E8A87C"),
    dict(
        palette={"nuit": "#1F3B57", "nuit2": "#2E5A80", "fonce": "#152A40", "ivoire": "#FBF7F2", "sable": "#F3EAE0", "or": "#E8A87C", "or2": "#F5CBA7", "encre": "#1B2A3A"},
        accent="#B4683F", marque="Baby-Sitting", marque_long="Saint-Barth Baby-Sitting", sous="Saint-Barth · Garde d'enfants", mono="SB",
        adr_courte="Lorient · Saint-Barthélemy", adresse="Lorient<br>97133 Saint-Barthélemy",
        statut=("Sur réservation", "By reservation", "Con reserva", "Mediante reserva"),
        sur_demande=("Sur réservation, selon vos dates. Appelez, écrivez sur WhatsApp ou envoyez votre demande ci-dessus.",
                     "By reservation, around your dates. Call, message on WhatsApp or send your request above.",
                     "Con reserva, según sus fechas. Llame, escriba por WhatsApp o envíe su solicitud arriba.",
                     "Mediante reserva, conforme as suas datas. Ligue, escreva por WhatsApp ou envie o seu pedido acima."),
        eyebrow=("Baby-sitting · Saint-Barthélemy", "Babysitting · St Barts", "Canguro · San Bartolomé", "Babysitting · São Bartolomeu"),
        h1=("Sortez l'esprit <em>tranquille.</em>", "Go out with <em>peace of mind.</em>", "Salga <em>tranquilo.</em>", "Saia <em>descansado.</em>"),
        intro=("Anne, installée à Lorient, garde vos enfants à Saint-Barthélemy, pour que vous profitiez de l'île en toute sérénité.",
               "Anne, based in Lorient, looks after your children in St Barts, so you can enjoy the island with complete peace of mind.",
               "Anne, instalada en Lorient, cuida de sus hijos en San Bartolomé para que disfrute de la isla con total tranquilidad.",
               "A Anne, instalada em Lorient, cuida dos seus filhos em São Bartolomeu, para que aproveite a ilha com toda a tranquilidade."),
        cta=("Réserver une garde", "Book a sitter", "Reservar canguro", "Reservar babysitter"),
        bande=[("Lorient", ("Basée à Saint-Barth", "Based in St Barts", "Con base en San Bartolomé", "Baseada em São Bartolomeu")),
               (("Villa ou hôtel", "Villa or hotel", "Villa u hotel", "Villa ou hotel"), ("Là où vous séjournez", "Wherever you stay", "Donde se aloje", "Onde estiver alojado")),
               ("06 90 41 41 31", ("Téléphone & WhatsApp", "Phone & WhatsApp", "Teléfono y WhatsApp", "Telefone e WhatsApp"))],
        maison_eyebrow=("Anne", "Anne", "Anne", "Anne"),
        maison_h2=("Vos enfants, <em>en de bonnes mains</em>", "Your children, <em>in good hands</em>", "Sus hijos, <em>en buenas manos</em>", "Os seus filhos, <em>em boas mãos</em>"),
        maison_lead=("Des vacances aussi pour les parents.", "A holiday for the parents too.", "Vacaciones también para los padres.", "Férias também para os pais."),
        maison_p=("Saint-Barth Baby-Sitting, c'est Anne, installée à Lorient. Elle garde vos enfants pendant que vous dînez, sortez en mer ou profitez simplement d'un moment à deux.",
                  "Saint-Barth Baby-Sitting is Anne, based in Lorient. She looks after your children while you go out to dinner, head out to sea or simply enjoy some time together.",
                  "Saint-Barth Baby-Sitting es Anne, instalada en Lorient. Cuida de sus hijos mientras cena, sale al mar o simplemente disfruta de un momento en pareja.",
                  "A Saint-Barth Baby-Sitting é a Anne, instalada em Lorient. Cuida dos seus filhos enquanto janta, sai para o mar ou simplesmente aproveita um momento a dois."),
        services=_bb_serv,
        services_h2=("Une garde <em>à votre rythme</em>", "Childcare <em>at your pace</em>", "Un cuidado <em>a su ritmo</em>", "Um cuidado <em>ao seu ritmo</em>"),
        demande=dict(
            nav=("Réserver", "Book", "Reservar", "Reservar"),
            eyebrow=("Réserver une garde", "Book a sitter", "Reservar canguro", "Reservar babysitter"),
            h2=("Une garde, <em>simplement</em>", "Childcare, <em>made simple</em>", "Un cuidado, <em>sin complicaciones</em>", "Um cuidado, <em>simplesmente</em>"),
            p=("Indiquez la date, le nombre d'enfants et le lieu : Anne vous recontacte pour confirmer.",
               "Tell us the date, number of children and where you're staying: Anne will get back to you to confirm.",
               "Indique la fecha, el número de niños y el lugar: Anne le contactará para confirmar.",
               "Indique a data, o número de crianças e o local: a Anne contacta-o para confirmar."),
            etapes=[("Vous envoyez votre demande", "You send your request", "Envía su solicitud", "Envia o seu pedido"),
                    ("Anne vous confirme", "Anne confirms", "Anne le confirma", "A Anne confirma"),
                    ("Vous profitez de l'île", "You enjoy the island", "Disfruta de la isla", "Aproveita a ilha")],
            quoi=("Type de garde", "Type of childcare", "Tipo de cuidado", "Tipo de cuidado"),
            prestations=[("Une soirée", "An evening", "Una velada", "Uma noite"),
                         ("Une journée", "A day", "Un día", "Um dia"),
                         ("Plusieurs jours", "Several days", "Varios días", "Vários dias"),
                         ("Autre demande", "Other request", "Otra solicitud", "Outro pedido")],
            personnes=("Nombre d'enfants", "Number of children", "Número de niños", "Número de crianças"), personnes_ex="2",
            lieu=("Lieu de garde", "Where", "Lugar", "Local"), lieu_ex="Villa …, hôtel …",
            note=("Âges des enfants, horaires, précisions (facultatif)", "Children's ages, times, details (optional)", "Edades, horarios, detalles (opcional)", "Idades, horários, detalhes (opcional)"),
            ok=("Anne vous recontacte pour confirmer la garde.", "Anne will get back to you to confirm.",
                "Anne le contactará para confirmar.", "A Anne vai contactá-lo para confirmar.")),
        acces_eyebrow=("Réservation", "Booking", "Reserva", "Reserva"),
        acces_h2=("Une question ? <em>Écrivez-nous</em>", "A question? <em>Get in touch</em>", "¿Una pregunta? <em>Escríbanos</em>", "Uma pergunta? <em>Escreva-nos</em>"),
    ),
    _bb_serv, "+590690414131", "06 90 41 41 31", "+590 690 41 41 31", "annebabysitt@yahoo.fr"))


# ───────── 10/12/2026 : pilotes sans photo (décision de Cédric : d'abord le pilote sans photo, les visuels ensuite) ─────────
# LBP Charpente : infos publiées (directory-saintbarth.com : charpente en bois, construction en bois, Public, sur rendez-vous) + accord de M. Leclercq le 09/12.
_lbp_serv = [
    (("Charpente bois", "Timber framing", "Carpintería de armazón", "Carpintaria de telhados"),
     ("Conception et pose de charpentes en bois pour votre maison ou votre villa.", "Design and installation of timber roof frames for your home or villa.",
      "Diseño y montaje de armazones de madera para su casa o villa.", "Conceção e montagem de estruturas de madeira para a sua casa ou villa.")),
    (("Construction bois", "Timber construction", "Construcción en madera", "Construção em madeira"),
     ("Des ouvrages en bois pensés pour le climat de l'île.", "Timber structures designed for the island's climate.",
      "Obras de madera pensadas para el clima de la isla.", "Obras em madeira pensadas para o clima da ilha.")),
    (("Sur devis", "Quotes on request", "Presupuesto a medida", "Orçamento por pedido"),
     ("Décrivez votre projet : Marc-Henri vous rappelle pour en parler et chiffrer.", "Describe your project: Marc-Henri calls you back to discuss and quote.",
      "Describa su proyecto: Marc-Henri le llama para hablarlo y presupuestarlo.", "Descreva o seu projeto: Marc-Henri liga-lhe para falar e orçamentar.")),
    (("Sur rendez-vous", "By appointment", "Con cita previa", "Por marcação"),
     ("Une visite sur place pour voir votre chantier avant de commencer.", "A site visit to see your project before work begins.",
      "Una visita in situ para ver su obra antes de empezar.", "Uma visita ao local para ver a obra antes de começar.")),
]
SITES.append(_maison(
    "lbp-charpente", "LBP Charpente",
    "LBP Charpente — Charpente et construction bois à Saint-Barthélemy",
    "LBP Charpente, à Public (Saint-Barthélemy) : charpente en bois et construction bois. Marc-Henri Leclercq, sur rendez-vous, devis sur demande.",
    fav("L", "#2B2118", "#C08A4E"),
    dict(
        palette={"nuit": "#2B2118", "nuit2": "#4A3826", "fonce": "#1C150F", "ivoire": "#F7F2EA", "sable": "#EDE3D4", "or": "#C08A4E", "or2": "#DDB78A", "encre": "#241B14"},
        accent="#8A5A2B", marque="LBP Charpente", marque_long="LBP Charpente", sous="Charpente bois · Saint-Barth", mono="LB",
        adr_courte="Public · Saint-Barthélemy", adresse="Public<br>97133 Saint-Barthélemy",
        statut=("Sur rendez-vous", "By appointment", "Con cita previa", "Por marcação"),
        sur_demande=("Sur rendez-vous. Appelez le 06 90 27 72 65, écrivez sur WhatsApp ou envoyez votre demande ci-dessus.",
                     "By appointment. Call +590 690 27 72 65, message on WhatsApp or send your request above.",
                     "Con cita previa. Llame al +590 690 27 72 65, escriba por WhatsApp o envíe su solicitud arriba.",
                     "Por marcação. Ligue para +590 690 27 72 65, escreva por WhatsApp ou envie o seu pedido acima."),
        eyebrow=("Charpente & construction bois · Saint-Barth", "Timber framing & construction · St Barts", "Armazones y construcción en madera · San Bartolomé", "Telhados e construção em madeira · São Bartolomeu"),
        h1=("Le bois, <em>bien charpenté.</em>", "Timber, <em>well built.</em>", "La madera, <em>bien construida.</em>", "A madeira, <em>bem construída.</em>"),
        intro=("LBP Charpente réalise vos charpentes et ouvrages en bois à Saint-Barthélemy. Un projet ? Demandez votre devis.",
               "LBP Charpente builds your timber roof frames and wooden structures in St Barts. Got a project? Ask for a quote.",
               "LBP Charpente realiza sus armazones y obras de madera en San Bartolomé. ¿Un proyecto? Pida su presupuesto.",
               "A LBP Charpente faz as suas estruturas e obras em madeira em São Bartolomeu. Tem um projeto? Peça o seu orçamento."),
        cta=("Demander un devis", "Request a quote", "Pedir presupuesto", "Pedir orçamento"),
        bande=[("Public", ("Basé à Saint-Barth", "Based in St Barts", "Con base en San Bartolomé", "Baseado em São Bartolomeu")),
               (("Bois", "Timber", "Madera", "Madeira"), ("Charpente & construction", "Framing & construction", "Armazones y construcción", "Estruturas e construção")),
               ("06 90 27 72 65", ("Téléphone & WhatsApp", "Phone & WhatsApp", "Teléfono y WhatsApp", "Telefone e WhatsApp"))],
        maison_eyebrow=("L'entreprise", "The company", "La empresa", "A empresa"),
        maison_h2=("Un charpentier <em>sur l'île</em>", "A carpenter <em>on the island</em>", "Un carpintero <em>en la isla</em>", "Um carpinteiro <em>na ilha</em>"),
        maison_lead=("Une charpente se pense pour durer, au soleil comme sous les grains.", "A roof frame is built to last, in the sun and through the squalls.",
                     "Un armazón se piensa para durar, al sol y bajo los chubascos.", "Uma estrutura pensa-se para durar, ao sol e debaixo das chuvadas."),
        maison_p=("LBP Charpente est installée à Public. Marc-Henri Leclercq est votre interlocuteur direct, de la première visite à la pose.",
                  "LBP Charpente is based in Public. Marc-Henri Leclercq is your direct contact, from the first visit to installation.",
                  "LBP Charpente está en Public. Marc-Henri Leclercq es su interlocutor directo, desde la primera visita hasta el montaje.",
                  "A LBP Charpente está em Public. Marc-Henri Leclercq é o seu interlocutor direto, da primeira visita à montagem."),
        services=_lbp_serv,
        services_h2=("Votre projet, <em>en bois</em>", "Your project, <em>in timber</em>", "Su proyecto, <em>en madera</em>", "O seu projeto, <em>em madeira</em>"),
        demande=dict(
            nav=("Devis", "Quote", "Presupuesto", "Orçamento"),
            eyebrow=("Demande de devis", "Quote request", "Solicitud de presupuesto", "Pedido de orçamento"),
            h2=("Parlons de <em>votre chantier</em>", "Let's talk about <em>your project</em>", "Hablemos de <em>su obra</em>", "Falemos da <em>sua obra</em>"),
            p=("Décrivez votre projet et le lieu du chantier : Marc-Henri vous recontacte pour fixer un rendez-vous.",
               "Describe your project and where it is: Marc-Henri will get back to you to arrange a visit.",
               "Describa su proyecto y el lugar de la obra: Marc-Henri le contactará para fijar una cita.",
               "Descreva o seu projeto e o local da obra: Marc-Henri contacta-o para marcar uma visita."),
            etapes=[("Vous décrivez votre projet", "You describe your project", "Describe su proyecto", "Descreve o seu projeto"),
                    ("Visite sur place et devis", "Site visit and quote", "Visita y presupuesto", "Visita e orçamento"),
                    ("Réalisation", "The work is done", "Realización", "Execução")],
            quoi=("Votre projet", "Your project", "Su proyecto", "O seu projeto"),
            prestations=[("Charpente neuve", "New roof frame", "Armazón nuevo", "Estrutura nova"),
                         ("Rénovation de charpente", "Roof frame renovation", "Renovación de armazón", "Renovação de estrutura"),
                         ("Construction bois", "Timber construction", "Construcción en madera", "Construção em madeira"),
                         ("Autre demande", "Other request", "Otra solicitud", "Outro pedido")],
            lieu=("Lieu du chantier", "Site location", "Lugar de la obra", "Local da obra"), lieu_ex="Villa …, Lorient",
            note=("Votre projet en quelques mots (facultatif)", "Your project in a few words (optional)", "Su proyecto en pocas palabras (opcional)", "O seu projeto em poucas palavras (opcional)"),
            ok=("Marc-Henri vous recontacte pour fixer un rendez-vous.", "Marc-Henri will get back to you to arrange a visit.",
                "Marc-Henri le contactará para fijar una cita.", "Marc-Henri vai contactá-lo para marcar uma visita.")),
        acces_eyebrow=("Contact", "Contact", "Contacto", "Contacto"),
        acces_h2=("Un projet ? <em>Appelez-nous</em>", "A project? <em>Call us</em>", "¿Un proyecto? <em>Llámenos</em>", "Um projeto? <em>Ligue-nos</em>"),
    ),
    _lbp_serv, "+590690277265", "06 90 27 72 65", "+590 690 27 72 65", "marchenrileclercq@gmail.com"))

# S.P.I.M. Menuiserie & Négoce Bois : « oui » au pilote le 10/12/2026. Infos publiées : Route de Lurin (directory-saintbarth),
# BP 699 Gustavia, 06 90 54 65 92, 05 90 29 89 51, spimsbh@orange.fr ; activités : menuiserie, structures bois, cuisines (conception, fabrication, pose), négoce de bois.
_spim_serv = [
    (("Menuiserie sur mesure", "Bespoke joinery", "Carpintería a medida", "Marcenaria por medida"),
     ("Des ouvrages en bois fabriqués pour votre maison ou votre villa, à vos mesures.", "Woodwork made for your home or villa, to your measurements.",
      "Obras de madera fabricadas para su casa o villa, a su medida.", "Obras em madeira feitas para a sua casa ou villa, à sua medida.")),
    (("Cuisines", "Kitchens", "Cocinas", "Cozinhas"),
     ("Conception, fabrication et pose de votre cuisine.", "Design, manufacture and installation of your kitchen.",
      "Diseño, fabricación e instalación de su cocina.", "Conceção, fabrico e instalação da sua cozinha.")),
    (("Structures bois", "Timber structures", "Estructuras de madera", "Estruturas em madeira"),
     ("Des structures en bois pensées pour le climat de l'île.", "Timber structures designed for the island's climate.",
      "Estructuras de madera pensadas para el clima de la isla.", "Estruturas em madeira pensadas para o clima da ilha.")),
    (("Négoce de bois", "Timber supply", "Venta de madera", "Venda de madeira"),
     ("Du bois pour vos chantiers : dites-nous ce qu'il vous faut, on vous répond.", "Timber for your projects: tell us what you need and we'll get back to you.",
      "Madera para sus obras: díganos lo que necesita y le respondemos.", "Madeira para as suas obras: diga-nos do que precisa e respondemos.")),
]
SITES.append(_maison(
    "spim-menuiserie", "S.P.I.M. Menuiserie",
    "S.P.I.M. Menuiserie & Négoce Bois — Menuiserie, cuisines et bois à Saint-Barthélemy",
    "S.P.I.M., route de Lurin (Saint-Barthélemy) : menuiserie sur mesure, cuisines, structures bois et négoce de bois. Devis sur demande.",
    fav("S", "#1E2B25", "#C9A06A"),
    dict(
        palette={"nuit": "#1E2B25", "nuit2": "#2F4238", "fonce": "#141D19", "ivoire": "#F6F2EA", "sable": "#E9E1D3", "or": "#C9A06A", "or2": "#E0C49B", "encre": "#1C2420"},
        accent="#7A5A34", marque="S.P.I.M.", marque_long="S.P.I.M. Menuiserie & Négoce Bois", sous="Menuiserie · Négoce bois · Saint-Barth", mono="SP",
        adr_courte="Lurin · Saint-Barthélemy", adresse="Route de Lurin<br>97133 Saint-Barthélemy",
        statut=("Sur rendez-vous", "By appointment", "Con cita previa", "Por marcação"),
        sur_demande=("Sur rendez-vous. Appelez le 06 90 54 65 92 ou le 05 90 29 89 51, écrivez sur WhatsApp ou envoyez votre demande ci-dessus.",
                     "By appointment. Call +590 690 54 65 92 or +590 590 29 89 51, message on WhatsApp or send your request above.",
                     "Con cita previa. Llame al +590 690 54 65 92 o al +590 590 29 89 51, escriba por WhatsApp o envíe su solicitud arriba.",
                     "Por marcação. Ligue para +590 690 54 65 92 ou +590 590 29 89 51, escreva por WhatsApp ou envie o seu pedido acima."),
        eyebrow=("Menuiserie & négoce bois · Saint-Barth", "Joinery & timber supply · St Barts", "Carpintería y venta de madera · San Bartolomé", "Marcenaria e venda de madeira · São Bartolomeu"),
        h1=("Le bois, <em>travaillé sur l'île.</em>", "Timber, <em>crafted on the island.</em>", "La madera, <em>trabajada en la isla.</em>", "A madeira, <em>trabalhada na ilha.</em>"),
        intro=("Menuiserie sur mesure, cuisines, structures bois et négoce de bois : S.P.I.M. accompagne vos projets à Saint-Barthélemy. Demandez votre devis.",
               "Bespoke joinery, kitchens, timber structures and timber supply: S.P.I.M. brings your projects to life in St Barts. Ask for a quote.",
               "Carpintería a medida, cocinas, estructuras y venta de madera: S.P.I.M. acompaña sus proyectos en San Bartolomé. Pida su presupuesto.",
               "Marcenaria por medida, cozinhas, estruturas e venda de madeira: a S.P.I.M. acompanha os seus projetos em São Bartolomeu. Peça o seu orçamento."),
        cta=("Demander un devis", "Request a quote", "Pedir presupuesto", "Pedir orçamento"),
        bande=[("Lurin", ("Basé à Saint-Barth", "Based in St Barts", "Con base en San Bartolomé", "Baseado em São Bartolomeu")),
               (("Bois", "Timber", "Madera", "Madeira"), ("Menuiserie, cuisines & négoce", "Joinery, kitchens & supply", "Carpintería, cocinas y venta", "Marcenaria, cozinhas e venda")),
               ("06 90 54 65 92", ("Téléphone & WhatsApp", "Phone & WhatsApp", "Teléfono y WhatsApp", "Telefone e WhatsApp"))],
        maison_eyebrow=("L'entreprise", "The company", "La empresa", "A empresa"),
        maison_h2=("Un atelier <em>sur l'île</em>", "A workshop <em>on the island</em>", "Un taller <em>en la isla</em>", "Uma oficina <em>na ilha</em>"),
        maison_lead=("Le bois se choisit, se travaille et se pose pour durer, au soleil comme sous les grains.", "Timber is chosen, worked and fitted to last, in the sun and through the squalls.",
                     "La madera se elige, se trabaja y se coloca para durar, al sol y bajo los chubascos.", "A madeira escolhe-se, trabalha-se e instala-se para durar, ao sol e debaixo das chuvadas."),
        maison_p=("S.P.I.M. Menuiserie & Négoce Bois est installée route de Lurin. De la fourniture du bois à la pose de votre cuisine, un seul interlocuteur pour votre projet.",
                  "S.P.I.M. Menuiserie & Négoce Bois is based on the Lurin road. From supplying the timber to fitting your kitchen, one contact for your whole project.",
                  "S.P.I.M. Menuiserie & Négoce Bois está en la carretera de Lurin. Del suministro de madera a la instalación de su cocina, un solo interlocutor para su proyecto.",
                  "A S.P.I.M. Menuiserie & Négoce Bois está na estrada de Lurin. Do fornecimento da madeira à instalação da sua cozinha, um só interlocutor para o seu projeto."),
        services=_spim_serv,
        services_h2=("Votre projet, <em>en bois</em>", "Your project, <em>in timber</em>", "Su proyecto, <em>en madera</em>", "O seu projeto, <em>em madeira</em>"),
        demande=dict(
            nav=("Devis", "Quote", "Presupuesto", "Orçamento"),
            eyebrow=("Demande de devis", "Quote request", "Solicitud de presupuesto", "Pedido de orçamento"),
            h2=("Parlons de <em>votre projet</em>", "Let's talk about <em>your project</em>", "Hablemos de <em>su proyecto</em>", "Falemos do <em>seu projeto</em>"),
            p=("Décrivez votre projet ou le bois dont vous avez besoin : nous vous recontactons pour en parler et chiffrer.",
               "Describe your project or the timber you need: we'll get back to you to discuss and quote.",
               "Describa su proyecto o la madera que necesita: le contactamos para hablarlo y presupuestarlo.",
               "Descreva o seu projeto ou a madeira de que precisa: contactamo-lo para falar e orçamentar."),
            etapes=[("Vous décrivez votre projet", "You describe your project", "Describe su proyecto", "Descreve o seu projeto"),
                    ("Échange et devis", "Discussion and quote", "Conversación y presupuesto", "Conversa e orçamento"),
                    ("Fabrication et pose", "Making and fitting", "Fabricación e instalación", "Fabrico e instalação")],
            quoi=("Votre projet", "Your project", "Su proyecto", "O seu projeto"),
            prestations=[("Menuiserie sur mesure", "Bespoke joinery", "Carpintería a medida", "Marcenaria por medida"),
                         ("Cuisine", "Kitchen", "Cocina", "Cozinha"),
                         ("Structure bois", "Timber structure", "Estructura de madera", "Estrutura em madeira"),
                         ("Achat de bois", "Buying timber", "Compra de madera", "Compra de madeira"),
                         ("Autre demande", "Other request", "Otra solicitud", "Outro pedido")],
            lieu=("Lieu du chantier", "Site location", "Lugar de la obra", "Local da obra"), lieu_ex="Villa …, Lorient",
            note=("Votre projet en quelques mots (facultatif)", "Your project in a few words (optional)", "Su proyecto en pocas palabras (opcional)", "O seu projeto em poucas palavras (opcional)"),
            ok=("Nous vous recontactons très vite pour en parler.", "We'll get back to you shortly to discuss it.",
                "Le contactaremos muy pronto para hablarlo.", "Vamos contactá-lo muito em breve para falar.")),
        acces_eyebrow=("Contact", "Contact", "Contacto", "Contacto"),
        acces_h2=("Un projet ? <em>Appelez-nous</em>", "A project? <em>Call us</em>", "¿Un proyecto? <em>Llámenos</em>", "Um projeto? <em>Ligue-nos</em>"),
    ),
    _spim_serv, "+590690546592", "06 90 54 65 92", "+590 690 54 65 92", "spimsbh@orange.fr",
    tels=[("+590690546592", "06 90 54 65 92"), ("+590590298951", "05 90 29 89 51")]))

# Splash : club de plongée, quai de Gustavia (annuaires de l'île) ; signature de Stephan Poujol le 09/12 : « Splash Sea Shepherd Dive & Charter », « Abyss Images Photo Video ».
_splash_serv = [
    (("Plongée sous-marine", "Scuba diving", "Buceo", "Mergulho"),
     ("Des sorties plongée au départ de Gustavia, autour de Saint-Barth.", "Dive trips from Gustavia, around St Barts.",
      "Salidas de buceo desde Gustavia, alrededor de San Bartolomé.", "Saídas de mergulho a partir de Gustavia, à volta de São Bartolomeu.")),
    (("Snorkeling", "Snorkelling", "Snorkel", "Snorkeling"),
     ("Masque et tuba pour découvrir les fonds, à partir de la surface.", "Mask and snorkel to discover the reefs from the surface.",
      "Gafas y tubo para descubrir los fondos desde la superficie.", "Máscara e tubo para descobrir os fundos a partir da superfície.")),
    (("Sorties en mer & charter", "Boat trips & charter", "Salidas en barco y chárter", "Passeios de barco e charter"),
     ("Une sortie sur l'eau, pour vous et vos proches.", "A trip out on the water, for you and your group.",
      "Una salida en el mar, para usted y los suyos.", "Um passeio no mar, para si e para os seus.")),
    (("Photo & vidéo sous-marine", "Underwater photo & video", "Foto y vídeo submarino", "Foto e vídeo subaquático"),
     ("Gardez un souvenir de votre plongée, en images.", "Keep a memory of your dive, in pictures.",
      "Guarde un recuerdo de su inmersión, en imágenes.", "Guarde uma recordação do seu mergulho, em imagens.")),
]
SITES.append(_maison(
    "splash", "Splash",
    "Splash — Plongée, snorkeling et sorties en mer à Gustavia, Saint-Barth",
    "Splash, sur le quai de Gustavia : plongée sous-marine, snorkeling, sorties en mer et charter, photo et vidéo sous-marine à Saint-Barthélemy.",
    fav("S", "#0B2E3F", "#5FC4C9"),
    dict(
        palette={"nuit": "#0B2E3F", "nuit2": "#124A63", "fonce": "#071F2B", "ivoire": "#F3F7F7", "sable": "#E4EEEE", "or": "#5FC4C9", "or2": "#A6E0E2", "encre": "#0E2430"},
        accent="#137A86", marque="Splash", marque_long="Splash · Dive & Charter", sous="Plongée · Gustavia", mono="SP",
        adr_courte="Quai de Gustavia · Saint-Barthélemy", adresse="Quai de Gustavia<br>97133 Saint-Barthélemy",
        statut=("Sur réservation", "By reservation", "Con reserva", "Mediante reserva"),
        sur_demande=("Sorties sur réservation. Appelez le 06 90 56 90 24, écrivez sur WhatsApp ou envoyez votre demande ci-dessus.",
                     "Trips by reservation. Call +590 690 56 90 24, message on WhatsApp or send your request above.",
                     "Salidas con reserva. Llame al +590 690 56 90 24, escriba por WhatsApp o envíe su solicitud arriba.",
                     "Saídas mediante reserva. Ligue para +590 690 56 90 24, escreva por WhatsApp ou envie o seu pedido acima."),
        eyebrow=("Plongée & charter · Gustavia", "Diving & charter · Gustavia", "Buceo y chárter · Gustavia", "Mergulho e charter · Gustavia"),
        h1=("Saint-Barth, <em>vue d'en dessous.</em>", "St Barts, <em>from below.</em>", "San Bartolomé, <em>desde abajo.</em>", "São Bartolomeu, <em>vista de baixo.</em>"),
        intro=("Plongée, snorkeling et sorties en mer au départ du quai de Gustavia. Réservez votre sortie en direct.",
               "Diving, snorkelling and boat trips from Gustavia harbour. Book your trip direct.",
               "Buceo, snorkel y salidas en barco desde el muelle de Gustavia. Reserve su salida directamente.",
               "Mergulho, snorkeling e passeios de barco a partir do cais de Gustavia. Reserve a sua saída diretamente."),
        cta=("Réserver une sortie", "Book a trip", "Reservar una salida", "Reservar uma saída"),
        bande=[("Gustavia", ("Départ du quai", "From the harbour", "Salida del muelle", "Partida do cais")),
               (("Plongée", "Diving", "Buceo", "Mergulho"), ("Snorkeling & charter", "Snorkelling & charter", "Snorkel y chárter", "Snorkeling e charter")),
               ("06 90 56 90 24", ("Téléphone & WhatsApp", "Phone & WhatsApp", "Teléfono y WhatsApp", "Telefone e WhatsApp"))],
        maison_eyebrow=("Le club", "The club", "El club", "O clube"),
        maison_h2=("Plonger à <em>Saint-Barth</em>", "Diving in <em>St Barts</em>", "Bucear en <em>San Bartolomé</em>", "Mergulhar em <em>São Bartolomeu</em>"),
        maison_lead=("Des eaux claires, des fonds vivants, à quelques minutes du port.", "Clear water and living reefs, a few minutes from the harbour.",
                     "Aguas claras y fondos vivos, a pocos minutos del puerto.", "Águas claras e fundos vivos, a poucos minutos do porto."),
        maison_p=("Splash est installé sur le quai de Gustavia. Stephan Poujol vous emmène plonger, faire du snorkeling ou naviguer, et peut garder vos plus beaux moments en photo et en vidéo.",
                  "Splash is based on Gustavia harbour. Stephan Poujol takes you diving, snorkelling or sailing, and can capture your best moments in photo and video.",
                  "Splash está en el muelle de Gustavia. Stephan Poujol le lleva a bucear, hacer snorkel o navegar, y puede guardar sus mejores momentos en foto y vídeo.",
                  "A Splash está no cais de Gustavia. Stephan Poujol leva-o a mergulhar, fazer snorkeling ou navegar, e pode guardar os seus melhores momentos em foto e vídeo."),
        services=_splash_serv,
        services_h2=("Votre sortie, <em>à votre rythme</em>", "Your trip, <em>your pace</em>", "Su salida, <em>a su ritmo</em>", "A sua saída, <em>ao seu ritmo</em>"),
        demande=dict(
            nav=("Réserver", "Book", "Reservar", "Reservar"),
            eyebrow=("Réserver une sortie", "Book a trip", "Reservar una salida", "Reservar uma saída"),
            h2=("Votre sortie, <em>en direct</em>", "Your trip, <em>booked direct</em>", "Su salida, <em>directamente</em>", "A sua saída, <em>diretamente</em>"),
            p=("Indiquez la date, le nombre de personnes et l'activité : Splash vous recontacte pour confirmer.",
               "Tell us the date, number of people and activity: Splash will get back to you to confirm.",
               "Indique la fecha, el número de personas y la actividad: Splash le contactará para confirmar.",
               "Indique a data, o número de pessoas e a atividade: a Splash contacta-o para confirmar."),
            etapes=[("Vous envoyez votre demande", "You send your request", "Envía su solicitud", "Envia o seu pedido"),
                    ("Splash vous confirme", "Splash confirms", "Splash le confirma", "A Splash confirma"),
                    ("Rendez-vous au quai", "Meet at the harbour", "Cita en el muelle", "Encontro no cais")],
            quoi=("Activité", "Activity", "Actividad", "Atividade"),
            prestations=[("Plongée", "Diving", "Buceo", "Mergulho"),
                         ("Snorkeling", "Snorkelling", "Snorkel", "Snorkeling"),
                         ("Sortie en mer / charter", "Boat trip / charter", "Salida en barco / chárter", "Passeio de barco / charter"),
                         ("Autre demande", "Other request", "Otra solicitud", "Outro pedido")],
            personnes=("Nombre de personnes", "Number of people", "Número de personas", "Número de pessoas"), personnes_ex="2",
            note=("Niveau de plongée, envies, précisions (facultatif)", "Dive level, wishes, details (optional)", "Nivel de buceo, deseos, detalles (opcional)", "Nível de mergulho, desejos, detalhes (opcional)"),
            ok=("Splash vous recontacte pour confirmer votre sortie.", "Splash will get back to you to confirm your trip.",
                "Splash le contactará para confirmar su salida.", "A Splash vai contactá-lo para confirmar a sua saída.")),
        acces_eyebrow=("Réservation", "Booking", "Reserva", "Reserva"),
        acces_h2=("Une question ? <em>Écrivez-nous</em>", "A question? <em>Get in touch</em>", "¿Una pregunta? <em>Escríbanos</em>", "Uma pergunta? <em>Escreva-nos</em>"),
    ),
    _splash_serv, "+590690569024", "06 90 56 90 24", "+590 690 56 90 24", "splashfwi@gmail.com"))

# ───────── La Fayette Wine Shop (Gustavia) — caviste, catalogue + click & collect + livraison (10/12/2026) ─────────
# Coordonnées : carte de visite remise par Franck. Catalogue : bouteilles lisibles sur les photos de la boutique ;
# prix = étiquettes visibles (Querciabella), les autres « sur demande » (à compléter par Franck dans /gestion/).
SITES.append(dict(
    slug="la-fayette", gabarit="lafayette", name="La Fayette Wine Shop",
    title="La Fayette Wine Shop — Caviste à Gustavia, Saint-Barth · Click & collect et livraison",
    meta_desc="La Fayette Wine Shop, rue La Fayette à Gustavia : champagnes, bordeaux, bourgognes, vins d'Italie et spiritueux. Commande en ligne, retrait en boutique ou livraison sur l'île.",
    favicon=fav("F", "#7A1D2B", "#F5DDD1"),
    tel_e164="+590690548227", tel_display="06 90 54 82 27", tel_int="+590 690 54 82 27", email="franck@fp-wines.com",
    maps="https://www.google.com/maps/search/?api=1&query=" + quote("La Fayette Wine Shop, Rue La Fayette, Gustavia, Saint-Barthélemy"),
    hours=[], cards=[],
    livraison=True,
    categories=[["champagne", "Champagnes", "Champagne", "#D9B36A"], ["bordeaux", "Bordeaux", "Bordeaux", "#7A1D2B"],
                ["bourgogne", "Bourgogne", "Burgundy", "#A33A4A"], ["italie", "Italie", "Italy", "#B5533A"],
                ["spiritueux", "Spiritueux", "Spirits", "#C98A3B"], ["accessoires", "Accessoires", "Accessories", "#8FAECA"],
                ["epicerie", "Épicerie fine", "Fine foods", "#EE9C78"]],
    type="boutique", gestion_couleur="#7A1D2B",
    creneaux=dict(ouv="09:00", fer="19:00", pas=60, fermes=[]),
    exemples=dict(
        produits=[
            dict(nom="Champagne Frédéric Savart", desc="Champagne de vigneron · Écueil, Montagne de Reims", cat="champagne"),
            dict(nom="Champagne Laherte Frères", desc="Champagne de vigneron · Chavot, Coteaux Sud d'Épernay", cat="champagne"),
            dict(nom="Querciabella Palafreno 2019", desc="Toscana IGT · Agricola Querciabella", prix=165, cat="italie"),
            dict(nom="Querciabella Chianti Classico Riserva 2019", desc="Chianti Classico DOCG Riserva · Toscane", prix=49, cat="italie"),
            dict(nom="Querciabella 2016", desc="Toscane · Agricola Querciabella", prix=24, cat="italie"),
            dict(nom="Château Lynch-Bages", desc="Pauillac · Grand cru classé en 1855", cat="bordeaux"),
            dict(nom="Château Clinet", desc="Pomerol", cat="bordeaux"),
            dict(nom="Château Tertre Rôtebœuf", desc="Saint-Émilion Grand Cru", cat="bordeaux"),
            dict(nom="Volnay 1er Cru Clos des Ducs", desc="Domaine Marquis d'Angerville · Bourgogne", cat="bourgogne"),
            dict(nom="Rhum Bologne", desc="Rhum agricole · Guadeloupe", cat="spiritueux"),
            dict(nom="Grey Goose", desc="Vodka · France", cat="spiritueux"),
            dict(nom="818 Tequila", desc="Tequila · Mexique", cat="spiritueux"),
            dict(nom="Carafes Riedel", desc="Carafes à décanter et verres à vin Riedel, en boutique", cat="accessoires"),
            dict(nom="Accessoires Pulltex", desc="Tire-bouchons et accessoires de service", cat="accessoires"),
            dict(nom="Archer Bison Jerky", desc="Bison élevé en pâturage · Original", cat="epicerie"),
            dict(nom="Archer Grass-Fed Beef Jerky", desc="Bœuf nourri à l'herbe · Original", cat="epicerie"),
        ],
        # Quantités d'exemple (marquées « exemple ») pour montrer le suivi des bouteilles qui sortent et qui rentrent.
        stock=[["Champagne Frédéric Savart (quantité exemple)", 24, "bouteille(s)", 6],
               ["Champagne Laherte Frères (quantité exemple)", 18, "bouteille(s)", 6],
               ["Querciabella Palafreno 2019 (quantité exemple)", 4, "bouteille(s)", 2],
               ["Querciabella Chianti Classico Riserva 2019 (quantité exemple)", 12, "bouteille(s)", 4]]),
))


# ───────── Lot du 15/12/2026 : Malol (oui le 14/12), Black Swan, Gallery Modernisme — infos des fiches Assistant Rabe (annuaires publics) ─────────
_mode_serv_fr = None

def _demande_boutique(nom, ok_fr, ok_en, ok_es, ok_pt):
    return dict(
        nav=("Réserver", "Reserve", "Reservar", "Reservar"),
        eyebrow=("Réserver en boutique", "Reserve in store", "Reservar en tienda", "Reservar na loja"),
        h2=("Mettez une pièce <em>de côté</em>", "Have a piece <em>set aside</em>", "Aparte una prenda <em>para usted</em>", "Reserve uma peça <em>para si</em>"),
        p=(f"Vous avez repéré une pièce, ou vous voulez un moment d'essayage au calme ? Dites-le à {nom} : on vous la met de côté.",
           f"Spotted a piece, or want a quiet fitting? Let {nom} know: we'll set it aside for you.",
           f"¿Vio una prenda o quiere probarse con calma? Dígaselo a {nom}: se la apartamos.",
           f"Viu uma peça ou quer provar com calma? Diga à {nom}: guardamos para si."),
        etapes=[("Vous envoyez votre demande", "You send your request", "Envía su solicitud", "Envia o seu pedido"),
                ("La boutique vous confirme", "The boutique confirms", "La tienda le confirma", "A loja confirma"),
                ("Vous passez essayer", "You come and try it on", "Pasa a probárselo", "Vem experimentar")],
        quoi=("Votre demande", "Your request", "Su solicitud", "O seu pedido"),
        prestations=[("Mettre une pièce de côté", "Set a piece aside", "Apartar una prenda", "Reservar uma peça"),
                     ("Essayage privé", "Private fitting", "Prueba privada", "Prova privada"),
                     ("Idée cadeau", "Gift idea", "Idea de regalo", "Ideia de presente"),
                     ("Autre demande", "Other request", "Otra solicitud", "Outro pedido")],
        note=("La pièce, la taille, la couleur (facultatif)", "The piece, size, colour (optional)", "La prenda, la talla, el color (opcional)", "A peça, o tamanho, a cor (opcional)"),
        ok=(ok_fr, ok_en, ok_es, ok_pt))

_malol_serv = [
    (("Prêt-à-porter", "Ready-to-wear", "Prêt-à-porter", "Pronto-a-vestir"),
     ("Une sélection pensée pour la vie à Saint-Barth, du matin au soir.", "A selection made for island life, from morning to night.",
      "Una selección pensada para la vida en San Bartolomé, de la mañana a la noche.", "Uma seleção pensada para a vida em São Bartolomeu, da manhã à noite.")),
    (("Ouvert tard", "Open late", "Abierto hasta tarde", "Aberto até tarde"),
     ("La boutique rouvre en fin d'après-midi : idéal après la plage.", "The boutique reopens late afternoon: perfect after the beach.",
      "La tienda reabre por la tarde: ideal después de la playa.", "A loja reabre ao fim da tarde: ideal depois da praia.")),
    (("Mis de côté pour vous", "Set aside for you", "Apartado para usted", "Reservado para si"),
     ("Repérez une pièce en ligne, elle vous attend en boutique.", "Spot a piece online, it waits for you in store.",
      "Vea una prenda en línea, le espera en la tienda.", "Veja uma peça online, ela espera por si na loja.")),
    (("Conseil sur place", "Personal advice", "Asesoría en tienda", "Aconselhamento na loja"),
     ("Lola et son équipe vous aident à trouver la bonne pièce.", "Lola and her team help you find the right piece.",
      "Lola y su equipo le ayudan a encontrar la prenda ideal.", "A Lola e a sua equipa ajudam a encontrar a peça certa.")),
]
SITES.append(_maison(
    "malol", "Malol St Barth",
    "Malol St Barth — Boutique de prêt-à-porter à Gustavia, Saint-Barthélemy",
    "Malol St Barth, 14 rue Samuel Fahlberg à Gustavia : boutique de prêt-à-porter. Réservez une pièce ou un essayage en ligne.",
    fav("M", "#2A1E1A", "#E3B7A0"),
    dict(
        palette={"nuit": "#2A1E1A", "nuit2": "#4A3328", "fonce": "#1A120F", "ivoire": "#FBF6F1", "sable": "#F1E6DC", "or": "#E3B7A0", "or2": "#F2D6C6", "encre": "#231915"},
        accent="#A8644A", marque="Malol", marque_long="Malol St Barth", sous="Boutique · Gustavia", mono="ML",
        adr_courte="14 rue Samuel Fahlberg · Gustavia", adresse="14 rue Samuel Fahlberg<br>97133 Gustavia, Saint-Barthélemy",
        statut=("Du lundi au samedi", "Monday to Saturday", "De lunes a sábado", "De segunda a sábado"),
        sur_demande=("Ouvert du lundi au samedi, de 10h à 13h et à partir de 16h. Appelez le 05 90 27 18 20, écrivez sur WhatsApp ou envoyez votre demande ci-dessus.",
                     "Open Monday to Saturday, 10am–1pm and from 4pm. Call +590 590 27 18 20, message on WhatsApp or send your request above.",
                     "Abierto de lunes a sábado, de 10h a 13h y desde las 16h. Llame al +590 590 27 18 20, escriba por WhatsApp o envíe su solicitud arriba.",
                     "Aberto de segunda a sábado, das 10h às 13h e a partir das 16h. Ligue para +590 590 27 18 20, escreva por WhatsApp ou envie o seu pedido acima."),
        eyebrow=("Prêt-à-porter · Gustavia", "Ready-to-wear · Gustavia", "Prêt-à-porter · Gustavia", "Pronto-a-vestir · Gustavia"),
        h1=("L'élégance de Saint-Barth, <em>à votre façon.</em>", "St Barts elegance, <em>your way.</em>", "La elegancia de San Bartolomé, <em>a su manera.</em>", "A elegância de São Bartolomeu, <em>à sua maneira.</em>"),
        intro=("Au cœur de Gustavia, Malol habille vos journées au soleil et vos soirées sur l'île. Repérez votre pièce, on vous la garde.",
               "In the heart of Gustavia, Malol dresses your sunny days and island evenings. Spot your piece, we'll keep it for you.",
               "En el corazón de Gustavia, Malol viste sus días de sol y sus noches en la isla. Elija su prenda, se la guardamos.",
               "No coração de Gustavia, a Malol veste os seus dias de sol e as suas noites na ilha. Escolha a sua peça, guardamos para si."),
        cta=("Réserver une pièce", "Reserve a piece", "Reservar una prenda", "Reservar uma peça"),
        bande=[("Gustavia", ("Rue Samuel Fahlberg", "Rue Samuel Fahlberg", "Calle Samuel Fahlberg", "Rua Samuel Fahlberg")),
               (("Lun – sam", "Mon – Sat", "Lun – sáb", "Seg – sáb"), ("Ouvert jusqu'en soirée", "Open into the evening", "Abierto hasta la noche", "Aberto até à noite")),
               ("05 90 27 18 20", ("Téléphone & WhatsApp", "Phone & WhatsApp", "Teléfono y WhatsApp", "Telefone e WhatsApp"))],
        maison_eyebrow=("La boutique", "The boutique", "La tienda", "A loja"),
        maison_h2=("Une adresse <em>à Gustavia</em>", "An address <em>in Gustavia</em>", "Una dirección <em>en Gustavia</em>", "Um endereço <em>em Gustavia</em>"),
        maison_lead=("Le plaisir de trouver la pièce qui vous ressemble.", "The joy of finding the piece that feels like you.",
                     "El placer de encontrar la prenda que se le parece.", "O prazer de encontrar a peça que tem a ver consigo."),
        maison_p=("Malol St Barth, c'est la boutique de prêt-à-porter fondée par Lola, rue Samuel Fahlberg. On y vient pour une tenue de plage, une robe pour le dîner ou un cadeau à rapporter de l'île.",
                  "Malol St Barth is the ready-to-wear boutique founded by Lola on rue Samuel Fahlberg. Come for a beach outfit, a dress for dinner or a gift to take home from the island.",
                  "Malol St Barth es la tienda de prêt-à-porter fundada por Lola en la calle Samuel Fahlberg. Se viene por un conjunto de playa, un vestido para cenar o un regalo de la isla.",
                  "A Malol St Barth é a loja de pronto-a-vestir fundada pela Lola na rua Samuel Fahlberg. Vem-se por um look de praia, um vestido para jantar ou uma lembrança da ilha."),
        services=_malol_serv,
        services_h2=("Votre style, <em>sur l'île</em>", "Your style, <em>on the island</em>", "Su estilo, <em>en la isla</em>", "O seu estilo, <em>na ilha</em>"),
        demande=_demande_boutique("Malol", "La boutique vous recontacte pour confirmer.", "The boutique will get back to you to confirm.",
                                  "La tienda le contactará para confirmar.", "A loja irá contactá-lo para confirmar."),
        acces_eyebrow=("Nous trouver", "Find us", "Encuéntrenos", "Encontre-nos"),
        acces_h2=("Passez nous voir <em>à Gustavia</em>", "Come and see us <em>in Gustavia</em>", "Visítenos <em>en Gustavia</em>", "Visite-nos <em>em Gustavia</em>"),
    ),
    _malol_serv, "+590590271820", "05 90 27 18 20", "+590 590 27 18 20", "malol.stbarth@gmail.com",
    tels=[("+590590271820", "05 90 27 18 20"), ("+590690889089", "06 90 88 90 89")]))

_swan_serv = [
    (("Prêt-à-porter", "Ready-to-wear", "Prêt-à-porter", "Pronto-a-vestir"),
     ("Des pièces chic, avec du caractère, pour le jour comme pour le soir.", "Chic pieces with character, for day and night.",
      "Prendas chic, con carácter, para el día y la noche.", "Peças chiques, com personalidade, para o dia e a noite.")),
    (("Accessoires", "Accessories", "Accesorios", "Acessórios"),
     ("La touche qui termine une tenue.", "The touch that completes a look.", "El detalle que completa un look.", "O toque que completa um visual.")),
    (("Ouvert 7 jours sur 7", "Open 7 days a week", "Abierto 7 días", "Aberto 7 dias por semana"),
     ("Même le dimanche, à deux pas de l'aéroport.", "Even on Sundays, a stone's throw from the airport.",
      "Incluso el domingo, a dos pasos del aeropuerto.", "Mesmo ao domingo, a dois passos do aeroporto.")),
    (("Mis de côté pour vous", "Set aside for you", "Apartado para usted", "Reservado para si"),
     ("Réservez en ligne, la pièce vous attend à Saint-Jean.", "Reserve online, the piece waits for you in Saint-Jean.",
      "Reserve en línea, la prenda le espera en Saint-Jean.", "Reserve online, a peça espera por si em Saint-Jean.")),
]
SITES.append(_maison(
    "black-swan", "Black Swan St Barth",
    "Black Swan St Barth — Boutique de prêt-à-porter à Saint-Jean, Saint-Barthélemy",
    "Black Swan St Barth, Villa Créole à Saint-Jean : prêt-à-porter chic et accessoires, ouvert 7 jours sur 7. Réservez une pièce en ligne.",
    fav("B", "#0E0E0E", "#D9D9D9"),
    dict(
        palette={"nuit": "#0E0E0E", "nuit2": "#262626", "fonce": "#050505", "ivoire": "#F7F7F5", "sable": "#ECECE8", "or": "#C9C9C4", "or2": "#E8E8E4", "encre": "#121212"},
        accent="#4A4A4A", marque="Black Swan", marque_long="Black Swan St Barth", sous="Boutique · Saint-Jean", mono="BS",
        adr_courte="Villa Créole · Saint-Jean", adresse="Villa Créole, Saint-Jean<br>97133 Saint-Barthélemy",
        statut=("Ouvert 7 jours sur 7", "Open 7 days a week", "Abierto 7 días", "Aberto 7 dias por semana"),
        sur_demande=("Ouvert du lundi au samedi de 9h à 19h30, le dimanche de 9h30 à 19h30. Appelez le 05 90 87 44 60 ou envoyez votre demande ci-dessus.",
                     "Open Monday to Saturday 9am–7:30pm, Sunday 9:30am–7:30pm. Call +590 590 87 44 60 or send your request above.",
                     "Abierto de lunes a sábado de 9h a 19h30 y el domingo de 9h30 a 19h30. Llame al +590 590 87 44 60 o envíe su solicitud arriba.",
                     "Aberto de segunda a sábado das 9h às 19h30 e ao domingo das 9h30 às 19h30. Ligue para +590 590 87 44 60 ou envie o seu pedido acima."),
        eyebrow=("Prêt-à-porter · Saint-Jean", "Ready-to-wear · Saint-Jean", "Prêt-à-porter · Saint-Jean", "Pronto-a-vestir · Saint-Jean"),
        h1=("Le chic, <em>avec du caractère.</em>", "Chic, <em>with an edge.</em>", "Lo chic, <em>con carácter.</em>", "O chique, <em>com personalidade.</em>"),
        intro=("À la Villa Créole, Black Swan réunit des pièces élégantes et affirmées, en noir et blanc. Repérez la vôtre, on vous la garde.",
               "At Villa Créole, Black Swan brings together elegant, bold pieces in black and white. Spot yours, we'll keep it for you.",
               "En la Villa Créole, Black Swan reúne prendas elegantes y atrevidas, en blanco y negro. Elija la suya, se la guardamos.",
               "Na Villa Créole, a Black Swan reúne peças elegantes e marcantes, a preto e branco. Escolha a sua, guardamos para si."),
        cta=("Réserver une pièce", "Reserve a piece", "Reservar una prenda", "Reservar uma peça"),
        bande=[("Saint-Jean", ("Villa Créole", "Villa Créole", "Villa Créole", "Villa Créole")),
               (("7 j / 7", "7 days", "7 días", "7 dias"), ("Même le dimanche", "Even on Sundays", "Incluso el domingo", "Mesmo ao domingo")),
               ("05 90 87 44 60", ("Téléphone", "Phone", "Teléfono", "Telefone"))],
        maison_eyebrow=("La boutique", "The boutique", "La tienda", "A loja"),
        maison_h2=("Noir, blanc, <em>et audace</em>", "Black, white, <em>and bold</em>", "Negro, blanco <em>y audacia</em>", "Preto, branco <em>e ousadia</em>"),
        maison_lead=("Une élégance qui ne passe pas inaperçue.", "An elegance that doesn't go unnoticed.",
                     "Una elegancia que no pasa desapercibida.", "Uma elegância que não passa despercebida."),
        maison_p=("Black Swan, c'est la boutique de Saint-Jean pour celles et ceux qui aiment le chic avec une touche rebelle : prêt-à-porter et accessoires choisis, dans un univers noir et blanc.",
                  "Black Swan is the Saint-Jean boutique for those who like chic with a rebellious touch: curated ready-to-wear and accessories, in a black and white world.",
                  "Black Swan es la tienda de Saint-Jean para quienes aman lo chic con un toque rebelde: prêt-à-porter y accesorios seleccionados, en un universo blanco y negro.",
                  "A Black Swan é a loja de Saint-Jean para quem gosta do chique com um toque rebelde: pronto-a-vestir e acessórios escolhidos, num universo a preto e branco."),
        services=_swan_serv,
        services_h2=("Votre allure, <em>votre signature</em>", "Your look, <em>your signature</em>", "Su estilo, <em>su firma</em>", "O seu estilo, <em>a sua assinatura</em>"),
        demande=_demande_boutique("Black Swan", "La boutique vous recontacte pour confirmer.", "The boutique will get back to you to confirm.",
                                  "La tienda le contactará para confirmar.", "A loja irá contactá-lo para confirmar."),
        acces_eyebrow=("Nous trouver", "Find us", "Encuéntrenos", "Encontre-nos"),
        acces_h2=("Passez nous voir <em>à Saint-Jean</em>", "Come and see us <em>in Saint-Jean</em>", "Visítenos <em>en Saint-Jean</em>", "Visite-nos <em>em Saint-Jean</em>"),
    ),
    _swan_serv, "+590590874460", "05 90 87 44 60", "+590 590 87 44 60", "blackswansbh@gmail.com",
    tels=[("+590590874460", "05 90 87 44 60"), ("+590590276834", "05 90 27 68 34")]))

_mod_serv = [
    (("Art & design", "Art & design", "Arte y diseño", "Arte e design"),
     ("Des œuvres et des objets choisis, pour une maison qui a une âme.", "Selected works and objects, for a home with soul.",
      "Obras y objetos seleccionados, para una casa con alma.", "Obras e objetos escolhidos, para uma casa com alma.")),
    (("Antiquités", "Antiques", "Antigüedades", "Antiguidades"),
     ("Des pièces qui ont une histoire à raconter.", "Pieces with a story to tell.", "Piezas con una historia que contar.", "Peças com uma história para contar.")),
    (("Pour votre villa", "For your villa", "Para su villa", "Para a sua villa"),
     ("Conseil pour habiller une maison, à Saint-Barth ou ailleurs.", "Advice to furnish a home, in St Barts or elsewhere.",
      "Asesoría para vestir una casa, en San Bartolomé o en otro lugar.", "Aconselhamento para decorar uma casa, em São Bartolomeu ou noutro lugar.")),
    (("Sur rendez-vous", "By appointment", "Con cita", "Com marcação"),
     ("Visite privée ou échange à distance, selon votre agenda.", "Private viewing or remote call, at your convenience.",
      "Visita privada o conversación a distancia, según su agenda.", "Visita privada ou conversa à distância, conforme a sua agenda.")),
]
SITES.append(_maison(
    "modernisme", "Modernisme",
    "Modernisme — Galerie d'art, design et antiquités · Saint-Barthélemy",
    "Modernisme, Montée de Camaruche à Lorient (Saint-Barthélemy) : galerie d'art, design et antiquités, sur rendez-vous et à distance.",
    fav("M", "#1C2024", "#C8A46B"),
    dict(
        palette={"nuit": "#1C2024", "nuit2": "#30363C", "fonce": "#111417", "ivoire": "#F6F4EF", "sable": "#EAE5DB", "or": "#C8A46B", "or2": "#E4CFA6", "encre": "#16191C"},
        accent="#8C6A36", marque="Modernisme", marque_long="Gallery Modernisme", sous="Art · design · antiquités", mono="MO",
        adr_courte="Camaruche · Lorient · Saint-Barthélemy", adresse="Montée de Camaruche, Lorient<br>97133 Saint-Barthélemy",
        statut=("Sur rendez-vous", "By appointment", "Con cita", "Com marcação"),
        sur_demande=("Visites sur rendez-vous et échanges à distance. Écrivez-nous ou envoyez votre demande ci-dessus.",
                     "Viewings by appointment and remote calls. Write to us or send your request above.",
                     "Visitas con cita y conversaciones a distancia. Escríbanos o envíe su solicitud arriba.",
                     "Visitas com marcação e conversas à distância. Escreva-nos ou envie o seu pedido acima."),
        eyebrow=("Galerie · art, design & antiquités", "Gallery · art, design & antiques", "Galería · arte, diseño y antigüedades", "Galeria · arte, design e antiguidades"),
        h1=("Des pièces <em>qui ont une âme.</em>", "Pieces <em>with a soul.</em>", "Piezas <em>con alma.</em>", "Peças <em>com alma.</em>"),
        intro=("Art, design et antiquités, choisis avec l'œil de Saint-Barth. Pour habiller une villa ou trouver la pièce qui manquait.",
               "Art, design and antiques, chosen with a St Barts eye. To furnish a villa or find the missing piece.",
               "Arte, diseño y antigüedades, elegidos con mirada de San Bartolomé. Para vestir una villa o encontrar la pieza que faltaba.",
               "Arte, design e antiguidades, escolhidos com olhar de São Bartolomeu. Para decorar uma villa ou encontrar a peça que faltava."),
        cta=("Prendre rendez-vous", "Book a viewing", "Pedir una cita", "Marcar uma visita"),
        bande=[("Camaruche", ("Lorient · Saint-Barth", "Lorient · St Barts", "Lorient · San Bartolomé", "Lorient · São Bartolomeu")),
               (("Art & design", "Art & design", "Arte y diseño", "Arte e design"), ("Antiquités choisies", "Curated antiques", "Antigüedades selectas", "Antiguidades escolhidas")),
               (("À distance", "Remote", "A distancia", "À distância"), ("Où que vous soyez", "Wherever you are", "Donde esté", "Onde quer que esteja"))],
        maison_eyebrow=("La galerie", "The gallery", "La galería", "A galeria"),
        maison_h2=("L'œil <em>de Philippe</em>", "<em>Philippe's</em> eye", "La mirada <em>de Philippe</em>", "O olhar <em>de Philippe</em>"),
        maison_lead=("Chaque pièce est choisie pour l'émotion qu'elle donne à une maison.", "Each piece is chosen for the feeling it brings to a home.",
                     "Cada pieza se elige por la emoción que da a una casa.", "Cada peça é escolhida pela emoção que dá a uma casa."),
        maison_p=("Modernisme, c'est la galerie de Philippe Bosio, née à Camaruche : art, design et antiquités. Aujourd'hui, la galerie vous accompagne aussi à distance, pour une villa à Saint-Barth comme pour une maison à l'autre bout du monde.",
                  "Modernisme is Philippe Bosio's gallery, born in Camaruche: art, design and antiques. Today the gallery also works with you remotely, for a villa in St Barts or a home on the other side of the world.",
                  "Modernisme es la galería de Philippe Bosio, nacida en Camaruche: arte, diseño y antigüedades. Hoy la galería también le acompaña a distancia, para una villa en San Bartolomé o una casa al otro lado del mundo.",
                  "A Modernisme é a galeria de Philippe Bosio, nascida em Camaruche: arte, design e antiguidades. Hoje a galeria também o acompanha à distância, para uma villa em São Bartolomeu ou uma casa do outro lado do mundo."),
        services=_mod_serv,
        services_h2=("Votre maison, <em>votre histoire</em>", "Your home, <em>your story</em>", "Su casa, <em>su historia</em>", "A sua casa, <em>a sua história</em>"),
        demande=dict(
            nav=("Rendez-vous", "Viewing", "Cita", "Visita"),
            eyebrow=("Prendre rendez-vous", "Book a viewing", "Pedir una cita", "Marcar uma visita"),
            h2=("Parlons de <em>votre projet</em>", "Let's talk about <em>your project</em>", "Hablemos de <em>su proyecto</em>", "Falemos do <em>seu projeto</em>"),
            p=("Une pièce vous intéresse, ou une maison à habiller ? Laissez votre demande : Philippe vous recontacte, sur place ou à distance.",
               "Interested in a piece, or a home to furnish? Leave your request: Philippe gets back to you, in person or remotely.",
               "¿Le interesa una pieza o tiene una casa que decorar? Deje su solicitud: Philippe le contacta, en persona o a distancia.",
               "Interessa-lhe uma peça ou tem uma casa para decorar? Deixe o seu pedido: o Philippe contacta-o, pessoalmente ou à distância."),
            etapes=[("Vous envoyez votre demande", "You send your request", "Envía su solicitud", "Envia o seu pedido"),
                    ("Philippe vous recontacte", "Philippe gets back to you", "Philippe le contacta", "O Philippe contacta-o"),
                    ("Visite ou appel vidéo", "Viewing or video call", "Visita o videollamada", "Visita ou videochamada")],
            quoi=("Votre demande", "Your request", "Su solicitud", "O seu pedido"),
            prestations=[("Une œuvre ou un objet", "A work or an object", "Una obra o un objeto", "Uma obra ou um objeto"),
                         ("Habiller une villa", "Furnishing a villa", "Decorar una villa", "Decorar uma villa"),
                         ("Antiquités", "Antiques", "Antigüedades", "Antiguidades"),
                         ("Autre demande", "Other request", "Otra solicitud", "Outro pedido")],
            lieu=("Où êtes-vous ?", "Where are you?", "¿Dónde está?", "Onde está?"), lieu_ex="Saint-Barth, Paris, Bangkok…",
            note=("Ce que vous cherchez (facultatif)", "What you're looking for (optional)", "Lo que busca (opcional)", "O que procura (opcional)"),
            ok=("Philippe vous recontacte très vite.", "Philippe will get back to you shortly.", "Philippe le contactará muy pronto.", "O Philippe irá contactá-lo em breve.")),
        acces_eyebrow=("Contact", "Contact", "Contacto", "Contacto"),
        acces_h2=("Une question ? <em>Écrivez-nous</em>", "A question? <em>Get in touch</em>", "¿Una pregunta? <em>Escríbanos</em>", "Uma pergunta? <em>Escreva-nos</em>"),
    ),
    _mod_serv, "+590690777227", "06 90 77 72 27", "+590 690 77 72 27", "philbosio@gmail.com"))

_mc_serv = [
    (("Coaching individuel", "Personal training", "Entrenamiento personal", "Treino personalizado"),
     ("Une séance pensée pour vous seul, votre niveau et votre objectif.", "A session built for you alone, your level and your goal.",
      "Una sesión pensada solo para usted, su nivel y su objetivo.", "Uma sessão pensada só para si, o seu nível e o seu objetivo.")),
    (("Remise en forme", "Getting back in shape", "Volver a ponerse en forma", "Voltar à forma"),
     ("Reprendre en douceur, puis progresser semaine après semaine.", "Start again gently, then progress week after week.",
      "Retomar con suavidad y progresar semana tras semana.", "Recomeçar com calma e progredir semana após semana.")),
    (("Renforcement musculaire", "Strength training", "Fortalecimiento muscular", "Reforço muscular"),
     ("Gainage, force, mobilité : un corps solide pour la vie sur l'île.", "Core, strength, mobility: a strong body for island life.",
      "Core, fuerza, movilidad: un cuerpo sólido para la vida en la isla.", "Core, força, mobilidade: um corpo sólido para a vida na ilha.")),
    (("Préparation sportive", "Competition prep", "Preparación deportiva", "Preparação desportiva"),
     ("Un objectif, une compétition : un programme d'ancienne athlète de haut niveau.", "A goal, a competition: a programme from a former high-level athlete.",
      "Un objetivo, una competición: un programa de una ex atleta de alto nivel.", "Um objetivo, uma competição: um programa de uma ex-atleta de alto nível.")),
    (("Cours en petit groupe", "Small group classes", "Clases en grupo reducido", "Aulas em pequeno grupo"),
     ("Entre amis, en famille ou entre collègues : la motivation à plusieurs.", "With friends, family or colleagues: motivation together.",
      "Con amigos, en familia o entre colegas: la motivación en grupo.", "Com amigos, em família ou entre colegas: a motivação em grupo.")),
    (("À domicile ou en plein air", "At home or outdoors", "A domicilio o al aire libre", "Em casa ou ao ar livre"),
     ("Chez vous, dans votre villa ou face à la mer : le coaching vient à vous.", "At your home, your villa or by the sea: the coaching comes to you.",
      "En su casa, su villa o frente al mar: el entrenamiento va a usted.", "Em sua casa, na sua villa ou frente ao mar: o treino vai até si.")),
]
SITES.append(_maison(
    "mc-coaching", "MC Coaching",
    "MC Coaching — Coach sportive à Saint-Barthélemy",
    "MC Coaching, coaching sportif à Saint-Barthélemy avec Marine : séances individuelles ou en petit groupe, à domicile ou en plein air, 7 jours sur 7. Réservez votre séance en ligne.",
    fav("MC", "#0F2A2E", "#F2A27E"),
    dict(
        palette={"nuit": "#0F2A2E", "nuit2": "#1C4148", "fonce": "#08191C", "ivoire": "#F8F5F1", "sable": "#EEE6DD", "or": "#F2A27E", "or2": "#F7C9B2", "encre": "#10201F"},
        accent="#C8643F", marque="MC Coaching", marque_long="MC Coaching St Barth", sous="Coach sportive · Saint-Barth", mono="MC",
        adr_courte="Marigot · Saint-Barthélemy", adresse="Marigot<br>97133 Saint-Barthélemy",
        statut=("7 jours sur 7, de 6h à 20h", "7 days a week, 6am to 8pm", "7 días, de 6h a 20h", "7 dias por semana, das 6h às 20h"),
        sur_demande=("Séances tous les jours de 6h à 20h, chez vous, en extérieur ou en salle. Appelez le 07 83 51 14 42 ou envoyez votre demande ci-dessus.",
                     "Sessions every day from 6am to 8pm, at your home, outdoors or at the gym. Call +33 7 83 51 14 42 or send your request above.",
                     "Sesiones todos los días de 6h a 20h, en su casa, al aire libre o en el gimnasio. Llame al +33 7 83 51 14 42 o envíe su solicitud arriba.",
                     "Sessões todos os dias das 6h às 20h, em sua casa, ao ar livre ou no ginásio. Ligue para +33 7 83 51 14 42 ou envie o seu pedido acima."),
        eyebrow=("Coach sportive · Saint-Barthélemy", "Personal trainer · St Barts", "Entrenadora personal · San Bartolomé", "Personal trainer · São Bartolomeu"),
        h1=("Votre meilleure forme, <em>sur l'île.</em>", "Your best shape, <em>on the island.</em>", "Su mejor forma, <em>en la isla.</em>", "A sua melhor forma, <em>na ilha.</em>"),
        intro=("Avec Marine, enfant de l'île et ancienne athlète de haut niveau, chaque séance est pensée pour vous : remise en forme, renforcement ou objectif précis. Réservez en deux minutes.",
               "With Marine, born on the island and a former high-level athlete, every session is built for you: getting back in shape, strength or a specific goal. Book in two minutes.",
               "Con Marine, hija de la isla y ex atleta de alto nivel, cada sesión está pensada para usted: volver a la forma, fortalecimiento o un objetivo concreto. Reserve en dos minutos.",
               "Com a Marine, filha da ilha e ex-atleta de alto nível, cada sessão é pensada para si: voltar à forma, reforço ou um objetivo concreto. Reserve em dois minutos."),
        cta=("Réserver une séance", "Book a session", "Reservar una sesión", "Reservar uma sessão"),
        bande=[("Saint-Barth", ("Chez vous ou en plein air", "At home or outdoors", "En casa o al aire libre", "Em casa ou ao ar livre")),
               (("7 j / 7", "7 days", "7 días", "7 dias"), ("De 6h à 20h", "6am to 8pm", "De 6h a 20h", "Das 6h às 20h")),
               ("07 83 51 14 42", ("Téléphone & WhatsApp", "Phone & WhatsApp", "Teléfono y WhatsApp", "Telefone e WhatsApp"))],
        maison_eyebrow=("La coach", "Your coach", "La entrenadora", "A treinadora"),
        maison_h2=("L'énergie <em>de Marine</em>", "<em>Marine's</em> energy", "La energía <em>de Marine</em>", "A energia <em>da Marine</em>"),
        maison_lead=("La rigueur d'une sportive de haut niveau, la bienveillance de quelqu'un d'ici.", "The discipline of a high-level athlete, the warmth of a local.",
                     "El rigor de una deportista de alto nivel, la calidez de alguien de aquí.", "O rigor de uma atleta de alto nível, o carinho de alguém da terra."),
        maison_p=("Née à Saint-Barth, Marine a été experte nationale de taekwondo avant de devenir coach. Elle accompagne résidents et visiteurs de tous niveaux, en individuel ou en petit groupe, avec un seul objectif : que vous vous sentiez mieux, séance après séance.",
                  "Born in St Barts, Marine was a national-level taekwondo expert before becoming a coach. She trains residents and visitors of every level, one-to-one or in small groups, with one goal: that you feel better, session after session.",
                  "Nacida en San Bartolomé, Marine fue experta nacional de taekwondo antes de ser entrenadora. Acompaña a residentes y visitantes de todos los niveles, en individual o en grupo reducido, con un solo objetivo: que se sienta mejor, sesión tras sesión.",
                  "Nascida em São Bartolomeu, a Marine foi especialista nacional de taekwondo antes de se tornar treinadora. Acompanha residentes e visitantes de todos os níveis, individualmente ou em pequeno grupo, com um só objetivo: que se sinta melhor, sessão após sessão."),
        services=_mc_serv,
        services_h2=("Des séances <em>à votre mesure</em>", "Sessions <em>made for you</em>", "Sesiones <em>a su medida</em>", "Sessões <em>à sua medida</em>"),
        demande=dict(
            nav=("Réserver", "Book", "Reservar", "Reservar"),
            eyebrow=("Réserver une séance", "Book a session", "Reservar una sesión", "Reservar uma sessão"),
            h2=("Votre séance, <em>en deux minutes</em>", "Your session, <em>in two minutes</em>", "Su sesión, <em>en dos minutos</em>", "A sua sessão, <em>em dois minutos</em>"),
            p=("Choisissez le type de séance et le moment qui vous arrange : Marine vous confirme le créneau rapidement.",
               "Choose the type of session and the time that suits you: Marine confirms your slot quickly.",
               "Elija el tipo de sesión y el momento que le convenga: Marine le confirma rápidamente.",
               "Escolha o tipo de sessão e o momento que lhe convém: a Marine confirma rapidamente."),
            etapes=[("Vous choisissez votre séance", "You choose your session", "Elige su sesión", "Escolhe a sua sessão"),
                    ("Marine vous confirme", "Marine confirms", "Marine le confirma", "A Marine confirma"),
                    ("On s'entraîne", "Let's train", "A entrenar", "Vamos treinar")],
            quoi=("Type de séance", "Type of session", "Tipo de sesión", "Tipo de sessão"),
            prestations=[("Coaching individuel", "Personal training", "Entrenamiento personal", "Treino personalizado"),
                         ("Séance à deux", "Session for two", "Sesión para dos", "Sessão a dois"),
                         ("Petit groupe", "Small group", "Grupo reducido", "Pequeno grupo"),
                         ("Préparation sportive", "Competition prep", "Preparación deportiva", "Preparação desportiva")],
            lieu=("Où souhaitez-vous la séance ?", "Where would you like the session?", "¿Dónde desea la sesión?", "Onde deseja a sessão?"), lieu_ex="Chez moi, à la plage, en salle…",
            note=("Votre objectif, votre niveau (facultatif)", "Your goal, your level (optional)", "Su objetivo, su nivel (opcional)", "O seu objetivo, o seu nível (opcional)"),
            ok=("Marine vous recontacte très vite pour confirmer.", "Marine will get back to you shortly to confirm.", "Marine le contactará muy pronto para confirmar.", "A Marine irá contactá-lo em breve para confirmar.")),
        acces_eyebrow=("Contact", "Contact", "Contacto", "Contacto"),
        acces_h2=("Une question ? <em>Parlons-en</em>", "A question? <em>Let's talk</em>", "¿Una pregunta? <em>Hablemos</em>", "Uma pergunta? <em>Vamos falar</em>"),
    ),
    _mc_serv, "+33783511442", "07 83 51 14 42", "+33 7 83 51 14 42", "cantatore.marine@gmail.com"))

# ───────── Paramètres de l'espace de gestion (type, créneaux, exemples) ─────────
GESTION = {
    "les-bananiers": dict(type="restaurant", gestion_couleur="#2F6B45",
        creneaux=dict(ouv="11:30", fer="21:30", pas=30, fermes=[0, 1]),
        exemples=dict(produits=[["Pizza de Luigi", "Pâte fine, à emporter."], ["Plat du jour à emporter", "Selon les suggestions du chef."]],
                      stock=[["Farine (exemple)", 3, "sac(s)", 2], ["Mozzarella (exemple)", 4, "kg", 5], ["Vin rouge (exemple)", 24, "bouteille(s)", 12], ["Boîtes à pizza (exemple)", 60, "pièce(s)", 50]])),
    "ti-salon": dict(type="salon", gestion_couleur="#1F4A3A", galerie_titre=("Nos réalisations", "Our work"),
        creneaux=dict(ouv="10:00", fer="18:00", pas=30, fermes=[0, 1]),
        exemples=dict(produits=[["Soin Olaplex", "Disponible au salon, pour prolonger le soin à la maison."], ["Soin réparateur", "Pour cheveux exposés au soleil et au sel."]],
                      stock=[["Soin réparateur (exemple)", 6, "flacon(s)", 3], ["Shampooing doux (exemple)", 2, "flacon(s)", 3], ["Coloration (exemple)", 12, "tube(s)", 5]])),
    "ti-corail": dict(type="restaurant", gestion_couleur="#138A8A", galerie_titre=("Sur la plage", "On the beach"),
        creneaux=dict(ouv="12:00", fer="14:30", pas=30, fermes=[0, 1, 2]),
        exemples=dict(produits=[["Plat du jour à emporter", "Selon la pêche du jour."], ["Tartare de poisson", "Avec le poisson du jour, à emporter."]],
                      stock=[["Poisson du jour (exemple)", 6, "kg", 3], ["Barquettes à emporter (exemple)", 30, "pièce(s)", 40], ["Citrons verts (exemple)", 50, "pièce(s)", 20]])),
    "we-play": dict(type="boutique", gestion_couleur="#3A86FF", galerie_titre=("En boutique", "In store"),
        creneaux=dict(ouv="09:30", fer="18:30", pas=30, fermes=[0]),
        exemples=dict(produits=[["Jeux de société", "Pour jouer en famille."], ["Jouets d'éveil", "Pour les tout-petits."], ["Jeux de plage", "Pour s'amuser au bord de l'eau."]],
                      stock=[["Jeu de société (exemple)", 5, "pièce(s)", 2], ["Jouet d'éveil (exemple)", 1, "pièce(s)", 2], ["Jeu de plage (exemple)", 12, "pièce(s)", 4]])),
    "brin-d-ile": dict(type="boutique", gestion_couleur="#1F5F5B",
        creneaux=dict(ouv="09:30", fer="18:00", pas=30, fermes=[0]),
        exemples=dict(produits=[["Sandales", "Légères, pour la plage et la ville."], ["Baskets", "Pour tous les jours."]],
                      stock=[["Sandales — pointure 38 (exemple)", 3, "paire(s)", 2], ["Sandales — pointure 40 (exemple)", 1, "paire(s)", 2], ["Baskets — pointure 42 (exemple)", 4, "paire(s)", 2]])),
    "laplace-services": dict(type="btp", gestion_couleur="#B07A00",
        creneaux=dict(ouv="07:00", fer="16:00", pas=60, fermes=[0, 6]),
        exemples=dict(produits=[["Matériel de chantier", "À la journée ou à la semaine, selon disponibilité."], ["Transport de matériaux", "Livraison sur votre chantier."]],
                      stock=[["Ciment (exemple)", 40, "sac(s)", 30], ["Parpaings (exemple)", 300, "pièce(s)", 200], ["Gravier (exemple)", 6, "m³", 4]])),
    "change-caraibes": dict(type="boutique", gestion_couleur="#16324F", galerie_titre=("Au guichet", "At the counter"),
        creneaux=dict(ouv="08:00", fer="16:30", pas=30, fermes=[0], pause=["13:00", "15:00"], jours={"3": ["08:00", "12:30"], "6": ["08:00", "11:30"]}),
        exemples=dict(produits=[["Dollars US (USD)", "Indiquez le montant souhaité dans les précisions."], ["Livres sterling (GBP)", "Indiquez le montant souhaité dans les précisions."], ["Autres devises", "Précisez la devise et le montant : nous vous confirmons la disponibilité."]],
                      stock=[["Dollars US (exemple)", 5000, "USD", 2000], ["Livres sterling (exemple)", 1500, "GBP", 500]])),
    "chef-carte-d-or": dict(type="restaurant", gestion_couleur="#8A6A24",
        creneaux=dict(ouv="10:00", fer="22:00", pas=60, fermes=[]),
        exemples=dict(produits=[["Dîner en villa", "Menu composé avec le client, sur devis."], ["Déjeuner en villa", "Sur devis."]],
                      stock=[["Huile d'olive (exemple)", 3, "bouteille(s)", 2], ["Épices (exemple)", 10, "pot(s)", 5]])),
    "villa-management-services": dict(type="btp", gestion_couleur="#17434A",
        creneaux=dict(ouv="08:00", fer="17:00", pas=60, fermes=[0]),
        exemples=dict(produits=[["Gestion de villa", "Sur devis, selon la villa."], ["Suivi en l'absence du propriétaire", "Sur devis."]],
                      stock=[["Produits d'entretien (exemple)", 12, "pièce(s)", 6], ["Ampoules (exemple)", 20, "pièce(s)", 10]])),
    "saint-barth-baby-sitting": dict(type="salon", gestion_couleur="#2E5A80",
        creneaux=dict(ouv="08:00", fer="23:00", pas=60, fermes=[]),
        exemples=dict(produits=[["Garde en soirée", "Sur réservation."], ["Garde à la journée", "Sur réservation."]],
                      stock=[["Jeux et livres (exemple)", 15, "pièce(s)", 5]])),
    "lbp-charpente": dict(type="btp", gestion_couleur="#8A5A2B",
        creneaux=dict(ouv="07:00", fer="16:00", pas=60, fermes=[0]),
        exemples=dict(produits=[["Charpente bois", "Sur devis."], ["Construction bois", "Sur devis."]],
                      stock=[["Bois de charpente (exemple)", 20, "m", 10], ["Visserie inox (exemple)", 5, "boîte(s)", 2]])),
    "spim-menuiserie": dict(type="btp", gestion_couleur="#7A5A34",
        creneaux=dict(ouv="07:00", fer="16:00", pas=60, fermes=[0]),
        exemples=dict(produits=[["Menuiserie sur mesure", "Sur devis."], ["Cuisine", "Sur devis."], ["Bois (négoce)", "Sur demande."]],
                      stock=[["Bois de menuiserie (exemple)", 30, "m", 10], ["Panneaux (exemple)", 12, "pièce(s)", 4]])),
    "splash": dict(type="salon", gestion_couleur="#137A86",
        creneaux=dict(ouv="08:00", fer="17:00", pas=60, fermes=[]),
        exemples=dict(produits=[["Sortie plongée", "Sur réservation."], ["Sortie snorkeling", "Sur réservation."]],
                      stock=[["Blocs de plongée (exemple)", 12, "pièce(s)", 6], ["Masques et tubas (exemple)", 10, "pièce(s)", 4]])),
    "malol": dict(type="boutique", gestion_couleur="#A8644A", galerie_titre=("En boutique", "In store"),
        creneaux=dict(ouv="10:00", fer="20:00", pas=30, fermes=[0], pause=["13:00", "16:00"]),
        exemples=dict(produits=[["Robe d'été", "Disponible en boutique, plusieurs tailles."], ["Tenue de plage", "Disponible en boutique."]],
                      stock=[["Robe (exemple) — taille S", 3, "pièce(s)", 2], ["Robe (exemple) — taille M", 1, "pièce(s)", 2]])),
    "black-swan": dict(type="boutique", gestion_couleur="#262626", galerie_titre=("En boutique", "In store"),
        creneaux=dict(ouv="09:30", fer="19:00", pas=30, fermes=[]),
        exemples=dict(produits=[["Pièce de la collection", "Disponible en boutique."], ["Accessoire", "Disponible en boutique."]],
                      stock=[["Pièce (exemple) — taille S", 2, "pièce(s)", 2], ["Accessoire (exemple)", 6, "pièce(s)", 3]])),
    "mc-coaching": dict(type="salon", gestion_couleur="#C8643F",
        creneaux=dict(ouv="06:00", fer="20:00", pas=60, fermes=[]),
        exemples=dict(produits=[["Séance individuelle", "Sur réservation."], ["Petit groupe", "Sur réservation."]],
                      stock=[["Élastiques (exemple)", 8, "pièce(s)", 3], ["Kettlebells (exemple)", 4, "pièce(s)", 2]])),
    "modernisme": dict(type="salon", gestion_couleur="#8C6A36",
        creneaux=dict(ouv="09:00", fer="18:00", pas=60, fermes=[0]),
        exemples=dict(produits=[["Œuvre d'art", "Sur demande."], ["Objet de design", "Sur demande."]],
                      stock=[["Œuvre (exemple)", 1, "pièce(s)", 1], ["Objet de design (exemple)", 3, "pièce(s)", 1]])),
}
for _s in SITES:
    if _s["slug"] in GESTION:
        _s.update(GESTION[_s["slug"]])

LOT = ["les-bananiers", "ti-salon", "ti-corail", "we-play", "brin-d-ile", "laplace-services", "change-caraibes",
       "chef-carte-d-or", "villa-management-services", "saint-barth-baby-sitting", "lbp-charpente", "splash", "la-fayette", "spim-menuiserie", "malol", "black-swan", "modernisme", "mc-coaching"]

# ───────── WAFLA — oasis de Siwa, Égypte (20/12/2026) — gabarit « wafla », FR / EN / AR (droite à gauche) ─────────
# Contact : Valérie Cadet (doublesbh@gmail.com). Infos confirmées par elle : 2 bungalows identiques + 1 maison d'une
# chambre, indépendants, piscine commune ; coordonnées 29.2066, 25.4994 ; FR/EN/AR ; pas de logo ; PayPal (pas de Stripe).
# Confirmé par Valérie (WhatsApp, reçu le 25/12/2026) : tarifs par nuit selon le nombre de personnes, capacités, arrivée 14 h /
# départ 12 h, annulation, paiement par virement, WhatsApp et e-mail. Reste à recevoir : liens de calendrier Booking et Airbnb.
_wafla_svg = ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><rect width='64' height='64' rx='14' fill='%23F5EFE6'/>"
              "<g fill='none' stroke='%23A8643A' stroke-width='3'><path d='M17 52V30a15 15 0 0 1 30 0v22'/><circle cx='32' cy='31' r='5.5'/>"
              "<path d='M17 46c5-3.5 10-3.5 15-1s10 2.5 15-1'/><path d='M11 52h42'/></g></svg>")
_wafla_logts = [
    dict(nom=("Bungalow I", "Bungalow I", "البنغالو الأول"), photo="https://cf.bstatic.com/xdata/images/hotel/max1280x900/729312496.jpg?k=5e7fdd81cb0ac46758651373d44ed236f4800a879200b4bc301e5d98aff699a2",
         desc=("Un bungalow indépendant sous sa coupole, avec balcon sur le jardin, climatisation et salle de bain privée.",
               "A self-contained domed bungalow with a balcony over the garden, air conditioning and a private bathroom.",
               "بنغالو مستقل بسقفه المقبّب، مع شرفة تطل على الحديقة وتكييف وحمّام خاص."),
         prix=[40, 47, 54],
         detail=("20 m² · jusqu'à 3 personnes · un lit double et un lit simple", "20 m² · up to 3 guests · one double and one single bed", "20 م² · حتى 3 أشخاص · سرير مزدوج وسرير مفرد")),
    dict(nom=("Bungalow II", "Bungalow II", "البنغالو الثاني"), photo="https://cf.bstatic.com/xdata/images/hotel/max1280x900/728911477.jpg?k=61257836aaafa106ace0efc5c2c82f9377548b9b5a68e8996b7c9b59295255e8",
         desc=("Le jumeau du premier : le même confort, le même calme, à quelques pas de l'eau.",
               "The twin of the first: the same comfort, the same calm, a few steps from the water.",
               "توأم الأول: الراحة نفسها والهدوء نفسه، على بُعد خطوات من الماء."),
         prix=[40, 47, 54],
         detail=("20 m² · jusqu'à 3 personnes · un lit double et un lit simple", "20 m² · up to 3 guests · one double and one single bed", "20 م² · حتى 3 أشخاص · سرير مزدوج وسرير مفرد")),
    dict(nom=("La Maison", "The House", "البيت"), photo="https://cf.bstatic.com/xdata/images/hotel/max1280x900/947082741.jpg?k=a8e5df69f99dd5f886e28438b322e1e8adb7d1a8d724ba51762837035d279f54",
         desc=("Une maison indépendante d'une chambre, la plus spacieuse, avec balcon sur le jardin, climatisation et salle de bain privée.",
               "A self-contained one-bedroom house, the most spacious, with a balcony over the garden, air conditioning and a private bathroom.",
               "بيت مستقل بغرفة نوم واحدة، الأوسع بينها، مع شرفة تطل على الحديقة وتكييف وحمّام خاص."),
         prix=[40, 47],
         detail=("38 m² · 2 personnes maximum · un grand lit double", "38 m² · 2 guests maximum · one king-size bed", "38 م² · شخصان كحد أقصى · سرير مزدوج كبير")),
]
SITES.append(dict(
    slug="wafla", gabarit="wafla", name="WAFLA",
    title="WAFLA — Bungalows et maison à Siwa, Égypte · Réservation en direct",
    meta_desc="WAFLA, dans l'oasis de Siwa (Égypte) : deux bungalows et une maison d'une chambre, indépendants, autour d'une piscine commune. Réservez en direct.",
    favicon=quote(_wafla_svg.replace("%23", "#")),
    tel_display="+590 690 36 03 30", tel_e164="+590690360330", email="valeriecadet@yahoo.fr",
    type="hebergement", gestion_couleur="#A8643A",
    hours=[], creneaux=dict(ouv="14:00", fer="12:00", pas=60, fermes=[]),
    cards=[dict(fr=L["nom"][0], en=L["nom"][1], dfr=L["desc"][0], den=L["desc"][1], ico="") for L in _wafla_logts],
    exemples=dict(produits=[["Transfert depuis Marsa Matrouh (exemple)", "Service à proposer, sur demande."], ["Excursion dans le désert (exemple)", "Service à proposer, sur demande."]],
                  stock=[["Serviettes de piscine (exemple)", 12, "pièce(s)", 6], ["Draps (exemple)", 9, "jeu(x)", 4]]),
    wafla=dict(
        accent="#A8643A", lat=29.2066, lon=25.4994,
        # Photos : celles de l'annonce Booking de WAFLA (photos de Valérie), affichées depuis Booking en attendant ses fichiers
        photo_ouv="https://cf.bstatic.com/xdata/images/hotel/max1280x900/729312733.jpg?k=b6f8adcc0717482927a6c6b0d5325803c32ac700f013f3982219c036e641f4bb", photo_oasis="https://cf.bstatic.com/xdata/images/hotel/max1280x900/611544339.jpg?k=735c1a66c66d0d776034226d01687be1f24875ea56737a6cfb40ed85d1d26478",
        galerie=['https://cf.bstatic.com/xdata/images/hotel/max1280x900/728911883.jpg?k=19f41eadac931d091e2c410f2905284d99a798c2a7ba7144d871e19ddef1071a', 'https://cf.bstatic.com/xdata/images/hotel/max1280x900/611544399.jpg?k=7f4dc3c0ba4efb78ff1bbdac284c6d363338473fd776d9194e7b9f0b6452d80a', 'https://cf.bstatic.com/xdata/images/hotel/max1280x900/728911307.jpg?k=aedf81f8ea765320eb601c75bc4b9b4adf3bd4c883f8b0a88e5d525f0893caa6', 'https://cf.bstatic.com/xdata/images/hotel/max1280x900/728910909.jpg?k=72ab57f0be12a6f6517abd43c257dd670ac2ae701c23951354e546d8a61d7b59', 'https://cf.bstatic.com/xdata/images/hotel/max1280x900/729311845.jpg?k=6de33f266abd75161fbec63709e4b6a123f189c6722fc967536af7015c69ece4', 'https://cf.bstatic.com/xdata/images/hotel/max1280x900/611544381.jpg?k=56c216bf99988ace5b7b8ee35330c35588a80d5e9916d8c00fd109deb2e66cf8', 'https://cf.bstatic.com/xdata/images/hotel/max1280x900/947075455.jpg?k=0e6a8de02512077c1e39f4175e78ca1e5aa2bf7fe904df27c0a2ccb089ae9b21', 'https://cf.bstatic.com/xdata/images/hotel/max1280x900/729312914.jpg?k=9cee09b0530c51cfc07df69199b25187ed8d31cc5e7715ad4d028f8a396ef8e4', 'https://cf.bstatic.com/xdata/images/hotel/max1280x900/611544287.jpg?k=b95b13c01dc07a609c26783b7cac4ad01ff263d2c758b52d9432ce38d2a9bcb9', 'https://cf.bstatic.com/xdata/images/hotel/max1280x900/611544389.jpg?k=c94d1b9816285ee8d165572b32e19580fa64b8b2180195eeaeef7e36fcedd120'],
        sous=("Siwa · Égypte", "Siwa · Egypt", "سيوة · مصر"),
        strip=("Oasis de Siwa · réservation en direct", "Siwa Oasis · book direct", "واحة سيوة · حجز مباشر"),
        eyebrow=("Oasis de Siwa · Désert occidental, Égypte", "Siwa Oasis · Western Desert, Egypt", "واحة سيوة · الصحراء الغربية، مصر"),
        h1=("Le calme de l'oasis, <em>à votre porte.</em>", "The quiet of the oasis, <em>at your door.</em>", "هدوء الواحة <em>على عتبة بابكم.</em>"),
        intro=("Deux bungalows et une maison, indépendants, réunis autour d'une piscine commune au cœur de l'oasis de Siwa. Vous réservez en direct, sans intermédiaire.",
               "Two bungalows and a house, each self-contained, set around a shared pool in the heart of Siwa Oasis. You book direct, with no middleman.",
               "بنغالوهان وبيت، كلٌّ منها مستقل، حول مسبح مشترك في قلب واحة سيوة. تحجزون مباشرةً، دون وسيط."),
        faits=[(("Logements", "Stays", "الإقامات"), ("Deux bungalows et une maison", "Two bungalows and a house", "بنغالوهان وبيت")),
               (("Avis des voyageurs", "Guest reviews", "تقييم الضيوف"), ("9,8 / 10 · 134 avis", "9.8 / 10 · 134 reviews", "9.8 / 10 · 134 تقييمًا")),
               (("Réservation", "Booking", "الحجز"), ("En direct, sans commission", "Direct, no commission", "مباشر، بلا عمولة"))],
        lieu_h2=("Une adresse <em>à part</em> dans l'oasis", "A place <em>apart</em> in the oasis", "عنوان <em>مختلف</em> في الواحة"),
        lieu_lead=("Ici, le temps ralentit, et l'on garde son intimité.", "Here, time slows down, and your privacy stays your own.",
                   "هنا يتمهّل الوقت، وتبقى خصوصيتكم محفوظة."),
        lieu_p=("WAFLA, ce sont trois logements indépendants : deux bungalows identiques et une maison d'une chambre. Chacun a son espace, tous se retrouvent autour de la même piscine, sous la lumière de Siwa. Le petit-déjeuner est compris ; vélos, massages, transferts et excursions s'organisent sur place.",
                "WAFLA is three self-contained stays: two identical bungalows and a one-bedroom house. Each has its own space; all gather around the same pool, under the light of Siwa. Breakfast is included; bikes, massages, transfers and excursions are arranged on site.",
                "WAFLA ثلاث إقامات مستقلة: بنغالوهان متطابقان وبيت بغرفة نوم واحدة. لكلٍّ منها مساحته الخاصة، ويلتقي الجميع حول المسبح نفسه، تحت ضوء سيوة. الإفطار مشمول، ويمكن ترتيب الدراجات والتدليك والتنقلات والرحلات في المكان."),
        logts_h2=("Trois logements, <em>une piscine</em>", "Three stays, <em>one pool</em>", "ثلاث إقامات <em>ومسبح واحد</em>"),
        logements=_wafla_logts,
        note_tarif=("Petit-déjeuner compris · wifi et parking gratuits · animaux acceptés. Arrivée à partir de 14 h, départ avant 12 h. Annulation gratuite jusqu'à une semaine avant l'arrivée ; passé ce délai, le séjour n'est pas remboursable.",
                    "Breakfast included · free wifi and parking · pets welcome. Check-in from 2 pm, check-out by noon. Free cancellation up to one week before arrival; after that, the stay is non-refundable.",
                    "الإفطار مشمول · واي فاي وموقف سيارات مجانًا · يُسمح بالحيوانات الأليفة. الوصول ابتداءً من الساعة 2 بعد الظهر، والمغادرة قبل الساعة 12 ظهرًا. الإلغاء مجاني حتى أسبوع واحد قبل تاريخ الوصول، وبعد ذلك لا يُسترد المبلغ."),
        # Avis Booking.com relevés le 20/12/2026 (note, sous-notes, extraits fidèles, coupés en fin de phrase)
        avis=dict(
            note="9,8",
            h2=("Ils en <em>parlent mieux</em> que nous", "Our guests <em>say it best</em>", "ضيوفنا <em>يصفونها أفضل منا</em>"),
            sous=("sur 10 · « Exceptionnel »<br>134 avis vérifiés sur Booking.com", "out of 10 · “Exceptional”<br>134 verified reviews on Booking.com",
                  "من 10 · «استثنائي»<br>134 تقييمًا موثقًا على Booking.com"),
            scores=[(("Personnel", "Staff", "الطاقم"), "10"), (("Rapport qualité-prix", "Value for money", "القيمة مقابل السعر"), "10"),
                    (("Propreté", "Cleanliness", "النظافة"), "9,9"), (("Confort", "Comfort", "الراحة"), "9,8"),
                    (("Équipements", "Facilities", "المرافق"), "9,7"), (("Emplacement", "Location", "الموقع"), "9,3")],
            citations=[
                dict(lang="en", nom="Andrea", pays=("Royaume-Uni", "United Kingdom", "المملكة المتحدة"), date=("avril 2026", "April 2026", "أبريل 2026"),
                     texte="Mr. Ahmed has created something truly exceptional. From the time we arrived we were so well looked after and cared for, we felt right at home. Do not miss this oasis within an oasis. It’s unforgettable.", tr=("M. Ahmed a créé quelque chose de vraiment exceptionnel. Dès notre arrivée, on a pris soin de nous avec tant d'attention que nous nous sommes sentis comme chez nous. Ne manquez pas cette oasis dans l'oasis. Inoubliable.", 'Mr. Ahmed has created something truly exceptional. From the time we arrived we were so well looked after and cared for, we felt right at home. Do not miss this oasis within an oasis. It’s unforgettable.', 'لقد أنشأ السيد أحمد شيئًا استثنائيًا حقًا. منذ لحظة وصولنا حظينا برعاية واهتمام كبيرين حتى شعرنا وكأننا في بيتنا. لا تفوّتوا هذه الواحة داخل الواحة. تجربة لا تُنسى.')),
                dict(lang="es", nom="Daniel", pays=("Colombie", "Colombia", "كولومبيا"), date=("janvier 2026", "January 2026", "يناير 2026"),
                     texte="Sin duda, el mejor alojamiento para hospedarse en Siwa. La habitación es acogedora, muy limpia y hermosa.", tr=('Sans aucun doute le meilleur hébergement de Siwa. La chambre est accueillante, très propre et magnifique.', 'Without a doubt the best place to stay in Siwa. The room is cosy, very clean and beautiful.', 'بلا شك أفضل مكان للإقامة في سيوة. الغرفة دافئة ونظيفة جدًا وجميلة.')),
                dict(lang="en", nom="Heidy", pays=("Pays-Bas", "Netherlands", "هولندا"), date=("avril 2026", "April 2026", "أبريل 2026"),
                     texte="Amazing spacious clean and serene place. Quiet and breathtaking of nature. Staff are super kind and friendly.", tr=("Un endroit incroyable, spacieux, propre et serein. Calme, au milieu d'une nature à couper le souffle. Le personnel est d'une grande gentillesse.", 'Amazing spacious clean and serene place. Quiet and breathtaking of nature. Staff are super kind and friendly.', 'مكان رائع وواسع ونظيف وهادئ. سكينة وطبيعة تخطف الأنفاس. الطاقم لطيف وودود للغاية.')),
                dict(lang="en", nom="Priya", pays=("Inde", "India", "الهند"), date=("octobre 2025", "October 2025", "أكتوبر 2025"),
                     texte="A small private property located away from the hustle and bustle of the downtown. Extremely helpful and friendly owner Ahmed, he helps with practically everything you need.", tr=("Un petit établissement privé, à l'écart de l'agitation du centre-ville. Ahmed, le propriétaire, est extrêmement serviable et sympathique : il vous aide pour à peu près tout.", 'A small private property located away from the hustle and bustle of the downtown. Extremely helpful and friendly owner Ahmed, he helps with practically everything you need.', 'مكان خاص صغير بعيد عن صخب وسط المدينة. المالك أحمد متعاون وودود للغاية، ويساعدك في كل ما تحتاجه تقريبًا.')),
                dict(lang="en", nom="Laura", pays=("Suisse", "Switzerland", "سويسرا"), date=("février 2026", "February 2026", "فبراير 2026"),
                     texte="The hotel’s atmosphere and maintenance were top-notch, but it was the manager’s dedicated, personalized help with trip planning that made the short stay truly special.", tr=("L'ambiance et l'entretien de l'hôtel étaient irréprochables, mais c'est l'aide attentive et personnalisée du gérant pour organiser notre voyage qui a rendu ce court séjour vraiment spécial.", 'The hotel’s atmosphere and maintenance were top-notch, but it was the manager’s dedicated, personalized help with trip planning that made the short stay truly special.', 'كانت أجواء الفندق وصيانته على أعلى مستوى، لكن مساعدة المدير المخلصة والشخصية في تخطيط رحلتنا هي ما جعل إقامتنا القصيرة مميزة حقًا.')),
                dict(lang="en", nom="Vlasta", pays=("Slovénie", "Slovenia", "سلوفينيا"), date=("décembre 2026", "December 2026", "ديسمبر 2026"),
                     texte="Quiet, in a beautiful setting; a place for relaxation; close enough to the city; bicycle rental available; friendly hosts; option to arrange excursions.", tr=("Calme, dans un cadre magnifique ; un lieu pour se détendre ; assez proche de la ville ; location de vélos ; hôtes chaleureux ; possibilité d'organiser des excursions.", 'Quiet, in a beautiful setting; a place for relaxation; close enough to the city; bicycle rental available; friendly hosts; option to arrange excursions.', 'هادئ وفي محيط جميل؛ مكان للاسترخاء؛ قريب بما يكفي من المدينة؛ تأجير دراجات متاح؛ مضيفون ودودون؛ وإمكانية ترتيب رحلات.')),
            ],
            source=("Avis laissés par des voyageurs sur Booking.com, cités dans leur langue d'origine ; « Traduire » les affiche dans votre langue.",
                    "Reviews left by guests on Booking.com, quoted in their original language; tap “Translate” to read them in yours.",
                    "تقييمات تركها ضيوف على Booking.com، منقولة بلغتها الأصلية؛ اضغطوا «ترجمة» لقراءتها بلغتكم."),
        ),
        oasis_h2=("Siwa, <em>à quelques pas</em>", "Siwa, <em>close at hand</em>", "سيوة <em>على بُعد خطوات</em>"),
        oasis=[(("La forteresse de Shali", "Shali Fortress", "قلعة شالي"),
                ("La vieille ville en terre salée, au centre de l'oasis : le plus beau point de vue au coucher du soleil.",
                 "The old town built of salt-mud, in the middle of the oasis: the finest viewpoint at sunset.",
                 "البلدة القديمة المبنية من الكرشيف وسط الواحة، وأجمل إطلالة عند الغروب.")),
               (("Les sources", "The springs", "العيون"),
                ("Dont la célèbre source de Cléopâtre, pour une baignade au milieu des palmiers.",
                 "Including the famous Cleopatra's Spring, for a swim among the palm trees.",
                 "ومنها عين كليوباترا الشهيرة، للسباحة بين أشجار النخيل.")),
               (("Les lacs salés", "The salt lakes", "البحيرات المالحة"),
                ("Une eau turquoise où l'on flotte sans effort, entourée de blanc.",
                 "Turquoise water where you float effortlessly, framed in white.",
                 "مياه فيروزية تطفون فيها دون عناء، تحيط بها الملوحة البيضاء.")),
               (("La Grande Mer de Sable", "The Great Sand Sea", "بحر الرمال الأعظم"),
                ("Les dunes commencent aux portes de l'oasis : sorties en 4x4 et nuits sous les étoiles.",
                 "The dunes begin at the edge of the oasis: 4x4 trips and nights under the stars.",
                 "تبدأ الكثبان عند أطراف الواحة: رحلات بسيارات الدفع الرباعي وليالٍ تحت النجوم."))],
        resa_h2=("Vos dates, <em>en direct</em>", "Your dates, <em>direct</em>", "مواعيدكم <em>مباشرةً</em>"),
        resa_p=("Choisissez votre logement et vos dates : le montant du séjour s'affiche tout de suite. Nous vous confirmons la disponibilité, puis vous réglez par virement.",
                "Choose your stay and your dates: the total appears straight away. We confirm availability, then you pay by bank transfer.",
                "اختاروا الإقامة والتواريخ، ويظهر المبلغ الإجمالي فورًا. نؤكد لكم التوفر، ثم تدفعون بتحويل مصرفي."),
        etapes=[("Vous choisissez le logement et les dates", "You choose the stay and the dates", "تختارون الإقامة والتواريخ"),
                ("Nous confirmons la disponibilité", "We confirm availability", "نؤكد لكم التوفر"),
                ("Vous réglez par virement, c'est réservé", "You pay by bank transfer, and it's booked", "تدفعون بتحويل مصرفي، ويتم الحجز")],
        mention=("Aucun paiement à cette étape. Les coordonnées pour le virement vous sont envoyées après confirmation. Vos coordonnées servent uniquement à votre réservation.",
                 "No payment at this stage. Bank transfer details are sent after confirmation. Your details are only used for your booking.",
                 "لا دفع في هذه المرحلة. تُرسل بيانات التحويل المصرفي بعد التأكيد. تُستخدم بياناتكم لحجزكم فقط."),
        venir_h2=("Au cœur de <em>l'oasis</em>", "In the heart of <em>the oasis</em>", "في قلب <em>الواحة</em>"),
        venir_p=("WAFLA se trouve dans l'oasis de Siwa, dans le désert occidental égyptien. Le point exact est sur la carte : ouvrez l'itinéraire depuis votre téléphone.",
                 "WAFLA is in Siwa Oasis, in Egypt's Western Desert. The exact spot is on the map: open directions from your phone.",
                 "تقع WAFLA في واحة سيوة بالصحراء الغربية المصرية. الموقع الدقيق على الخريطة: افتحوا الاتجاهات من هاتفكم."),
        adresse=("Oasis de Siwa<br>Gouvernorat de Matrouh, Égypte", "Siwa Oasis<br>Matrouh Governorate, Egypt", "واحة سيوة<br>محافظة مطروح، مصر"),
            ),
))
LOT = LOT + ["wafla"]

# ───────── LEO ESTATE GROUP — agence immobilière, Las Terrenas (RD) (21/12/2026) — gabarit « leoestate », ES / EN / FR ─────────
# Refonte complète de leo.estate proposée en site pilote. Contact : Leo Faboux (broker owner), +1 829 707 0999, faboux@leo.estate.
# Contenus relevés sur leo.estate le 20/12/2026 (278 biens en vente, 86 avis à 5,0, 11 conseillers) ; photos affichées
# depuis leur hébergement AlterEstate en attendant leurs fichiers.
_leo_svg = ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><rect width='64' height='64' rx='14' fill='%23F4EFE8'/>"
            "<g fill='%2315212C'><path d='M32 22c-3-8-11-12-20-10 6 1 11 4 14 9-6-3-13-2-18 3 7-2 13-1 18 2-4 2-7 6-8 11 4-5 9-8 14-9z'/>"
            "<path d='M32 22c3-8 11-12 20-10-6 1-11 4-14 9 6-3 13-2 18 3-7-2-13-1-18 2 4 2 7 6 8 11-4-5-9-8-14-9z'/></g>"
            "<path fill='%23A4573F' d='M30 24h4l1 25h-6zM20 52h24v3H20z'/></svg>")
SITES.append(dict(
    slug="leo-estate", gabarit="leoestate", name="Leo Estate Group",
    title="Leo Estate Group — Inmobiliaria en Las Terrenas · Villas, apartamentos y terrenos",
    meta_desc="Leo Estate Group, inmobiliaria en Las Terrenas (Samaná, República Dominicana): villas frente al mar, apartamentos y terrenos. Un equipo local en español, inglés y francés.",
    favicon=quote(_leo_svg.replace("%23", "#")),
    tel_display="+1 829 707 0999", tel_e164="+18297070999", email="faboux@leo.estate",
    type="salon", gestion_couleur="#15212C",
    hours=[], creneaux=dict(ouv="09:00", fer="18:00", pas=60, fermes=[]),
    cards=[dict(fr="Villas", en="Villas", dfr="Front de mer, vue mer ou près de la plage.", den="Beachfront, sea-view or near the beach.", ico=""),
           dict(fr="Appartements", en="Apartments", dfr="Du studio au penthouse.", den="From studios to penthouses.", ico=""),
           dict(fr="Terrains", en="Land", dfr="Parcelles résidentielles et projets.", den="Residential plots and projects.", ico="")],
    exemples=dict(produits=[["Visite d'une villa (exemple)", "Sur rendez-vous."], ["Estimation d'un bien (exemple)", "Sur demande."]],
                  stock=[["Panneaux « En venta » (exemple)", 10, "pièce(s)", 4], ["Brochures (exemple)", 50, "pièce(s)", 20]]),
))
LOT = LOT + ["leo-estate"]
