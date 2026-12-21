# Gabarit « leoestate » (21/12/2026) — Leo Estate Group, agence immobilière à Las Terrenas (Samaná, RD).
# Refonte complète proposée en site pilote. Direction artistique « atelier » (Kapicua / Encárgalo), aux couleurs
# du logo Leo Estate : bleu nuit du palmier et terre cuite de « GROUP ». Trois langues : espagnol (par défaut),
# anglais, français. Rien d'inventé : biens, prix, équipe, avis et coordonnées viennent de leo.estate (relevés le
# 20/12/2026). Les fiches renvoient vers leur fiche en ligne (AlterEstate) ; chaque demande de visite arrive dans
# « Réservations / RDV » de l'espace de gestion.
import html
import json
import re

LANGS = ("es", "en", "fr")
NOMS = (("ES", "Español"), ("EN", "English"), ("FR", "Français"))
SITE = "https://leo.estate"
WA = "18297070999"


def fr_typo(x):
    return re.sub(r" ([:;?!»])", "\u202f\\1", x).replace("« ", "«\u202f")


def apos(x):
    return re.sub(r"'(?![^<]*>)", "\u2019", x)


def t(*v):
    if len(v) == 1:
        v = v[0]
    assert len(v) == 3, v
    v = (v[0], apos(v[1]), fr_typo(apos(v[2])))
    return "".join(f'<span lang="{l}">{x}</span>' for l, x in zip(LANGS, v))


def palmier(cls="signe"):
    """Le palmier du logo Leo Estate : palmes bleu nuit, tronc terre cuite sur son socle."""
    return (f'<svg class="{cls}" viewBox="0 0 64 64" aria-hidden="true">'
            '<g fill="var(--ink)"><path d="M32 22c-3-8-11-12-20-10 6 1 11 4 14 9-6-3-13-2-18 3 7-2 13-1 18 2-4 2-7 6-8 11 4-5 9-8 14-9z"/>'
            '<path d="M32 22c3-8 11-12 20-10-6 1-11 4-14 9 6-3 13-2 18 3-7-2-13-1-18 2 4 2 7 6 8 11-4-5-9-8-14-9z"/>'
            '<path d="M32 23c-1-6 0-11 2-15-1 5-1 10 0 15z"/></g>'
            '<path fill="var(--acc)" d="M30 24h4l1 25h-6zM29 49h6l2 3H27zM20 52h24v3H20z"/></svg>')


def ae(code):
    return f"https://assets.alterestate.com/fit-in/1280x960/filters:quality(70)/static/properties/9TXI8O96MH/{code}/photo.jpeg"


CF = "https://d2p0bx8wfdkjkb.cloudfront.net/static/properties/9TXI8O96MH/"

# Sélection relevée sur leo.estate le 20/12/2026 (prix de vente en USD, surfaces construites)
BIENS = [
    dict(code=1568, fotos=[ae("TKOMGJH816/YZ9zcu7Xpx"), ae("QOGXD0HP92/ZpL56o45zC"), ae("K93970C7PD/UFm9pFX6qg"), ae("I00IIHZEHE/5jcLQY8yi7")],
         beats=[('En la arena de El Portillo', 'On the sand at El Portillo', "Sur le sable d'El Portillo"), ('Cuatro habitaciones, 276 m²', 'Four bedrooms, 276 m²', 'Quatre chambres, 276 m²'), ('Piscina, gimnasio y restaurante', 'Pool, gym and restaurant', 'Piscine, salle de sport et restaurant'), ('Un lago donde viven tortugas', 'A lake where turtles live', 'Un lac où vivent des tortues')],
         url="/propiedad/apartamento-frente-a-la-playa-portillo-beach-residence-1568", prix="US$ 800,000",
         photo=ae("TKOMGJH816/YZ9zcu7Xpx"), lieu="El Portillo",
         nom=("Frente al mar, Portillo Exclusive Residences", "Beachfront at Portillo Exclusive Residences", "Les pieds dans l'eau, Portillo Exclusive Residences"),
         desc=("Sobre la playa El Portillo, en una residencia con piscina, gimnasio, canchas, restaurante y un lago natural con tortugas.",
               "On El Portillo beach, in a residence with a pool, gym, courts, a restaurant and a natural lake with turtles.",
               "Sur la plage d'El Portillo, dans une résidence avec piscine, salle de sport, terrains, restaurant et un lac naturel où vivent des tortues."),
         spec=("4 hab. · 4 baños · 276 m² · amueblado", "4 bed · 4 bath · 276 m² · furnished", "4 ch. · 4 sdb · 276 m² · meublé")),
    dict(code=1558, fotos=[ae("3JA0K2EA4J/PUEU8FbD8o"), ae("JYS9G88MWR/u6JHRaX5vS"), ae("DDK8F6VUVX/yEj8vWmGpR"), ae("7RIAY8F0CJ/6vmwaFFCh7")],
         beats=[('A tres minutos de la playa', 'Three minutes from the beach', 'À trois minutes de la plage'), ('Tres suites, cada una con su baño', 'Three suites, each with its own bath', 'Trois suites, chacune sa salle de bain'), ('Piscina privada y gazebo para veinte', 'A private pool and a gazebo for twenty', 'Piscine privée et gazebo pour vingt'), ('920 m² en un residencial vigilado', '920 m² in a guarded estate', '920 m² dans une résidence gardée')],
         url="/propiedad/villa-a-pocos-pasos-de-la-playa-1558", prix="US$ 750,000",
         photo=ae("3JA0K2EA4J/PUEU8FbD8o"), lieu="La Bonita",
         nom=("Villa a pocos pasos de la playa", "Villa a few steps from the beach", "Villa à quelques pas de la plage"),
         desc=("A unos tres minutos a pie de la playa, en un residencial cerrado y vigilado 24 h: tres suites, piscina privada y gazebo.",
               "About a three-minute walk to the beach, in a gated estate guarded 24/7: three suites, a private pool and a gazebo.",
               "À trois minutes à pied de la plage, dans une résidence fermée et gardée 24 h/24 : trois suites, piscine privée et gazebo."),
         spec=("3 hab. · 3 baños · 250 m² · terreno de 920 m²", "3 bed · 3 bath · 250 m² · 920 m² plot", "3 ch. · 3 sdb · 250 m² · terrain de 920 m²")),
    dict(code=1574, fotos=[ae("DJFJHMW9LW/mjhAdCVAFN"), ae("31XB1VNI5P/HCuabBDo9J"), ae("9VNEIEOT3S/q3swhYugJ6"), ae("55QOA313YD/tU33GiQ7fZ")],
         beats=[('Remodelado, listo para vivir', 'Remodelled, ready to live in', 'Rénové, prêt à vivre'), ('45 m² de terraza privada', '45 m² of private terrace', '45 m² de terrasse privée'), ('Un jacuzzi bajo el cielo del Caribe', 'A jacuzzi under the Caribbean sky', 'Un jacuzzi sous le ciel des Caraïbes'), ('Piscinas, beach club y conserjería 24/7', 'Pools, beach club and 24/7 concierge', 'Piscines, beach club et conciergerie 24 h/24')],
         url="/propiedad/apartamento-de-prestigio-3-hab-terraza-jacuzzi-y-alta-rentabilidad-1574", prix="US$ 339,000",
         photo=ae("DJFJHMW9LW/mjhAdCVAFN"), lieu="El Portillo",
         nom=("Terraza con jacuzzi, Spirit of Terrenas", "Jacuzzi terrace, Spirit of Terrenas", "Terrasse et jacuzzi, Spirit of Terrenas"),
         desc=("Remodelado, amueblado y equipado, listo para entrar: 45 m² de terraza privada con jacuzzi, piscinas, beach club y conserjería 24/7.",
               "Remodelled, furnished and equipped, ready to move in: a 45 m² private terrace with jacuzzi, pools, a beach club and 24/7 concierge.",
               "Rénové, meublé et équipé, prêt à vivre : 45 m² de terrasse privée avec jacuzzi, piscines, beach club et conciergerie 24 h/24."),
         spec=("3 hab. · 3 baños · 131 m² · amueblado", "3 bed · 3 bath · 131 m² · furnished", "3 ch. · 3 sdb · 131 m² · meublé")),
    dict(code=1567, fotos=[ae("87XWF5VMFI/y5bNmwFB9W"), ae("0H1CXI5L0I/p93L6eAdVh"), ae("UATL1AXMUQ/8LPKBcK2Gx"), ae("PWM8HDRA4J/pUd4rguxhV")],
         beats=[('Un hotel que ya funciona', 'A hotel already running', 'Un hôtel qui tourne déjà'), ('Acceso directo a playa Las Ballenas', 'Direct access to Las Ballenas beach', 'Accès direct à la plage Las Ballenas'), ('Diez habitaciones, 2.700 m² de terreno', 'Ten bedrooms, a 2,700 m² plot', 'Dix chambres, 2 700 m² de terrain'), ('Seguridad 24 h y planta eléctrica', '24/7 security and a backup generator', 'Sécurité 24 h/24 et groupe électrogène')],
         url="/propiedad/hotel-condo-frente-a-playa-ballenas-1567", prix="US$ 2,400,000",
         photo=ae("87XWF5VMFI/y5bNmwFB9W"), lieu="Las Ballenas",
         nom=("Hotel boutique frente a playa Las Ballenas", "Boutique hotel on Las Ballenas beach", "Hôtel de charme face à la plage Las Ballenas"),
         desc=("Un complejo ya en funcionamiento, con unidades independientes, acceso directo a la playa, seguridad 24 h y planta eléctrica.",
               "A complex already in operation, with independent units, direct beach access, 24/7 security and a backup generator.",
               "Un ensemble déjà en activité, aux unités indépendantes, avec accès direct à la plage, sécurité 24 h/24 et groupe électrogène."),
         spec=("10 hab. · 677 m² · terreno de 2.700 m²", "10 bed · 677 m² · 2,700 m² plot", "10 ch. · 677 m² · terrain de 2 700 m²")),
    dict(code=1571, fotos=[ae("ZLIVS1UMEQ/82mcSYTvuC"), ae("1N0KGZAQ6J/pRHPCqzBNE"), ae("ZF2S7DRJX3/Mr4os2BZYu"), ae("GRY0DBXRMD/HEzufaqfP3")],
         beats=[('A 300 metros de la playa', '300 metres from the beach', 'À 300 mètres de la plage'), ('Un jardín privado', 'A private garden', 'Un jardin privatif'), ('Piscina compartida en un residencial privado', 'A shared pool in a private community', 'Piscine partagée dans une résidence privée'), ('Para vivir o para alquilar', 'To live in or to rent out', 'Pour y vivre ou pour louer')],
         url="/propiedad/villa-de-3-habitaciones-a-300-metros-de-la-playa-1571", prix="US$ 265,000",
         photo=ae("ZLIVS1UMEQ/82mcSYTvuC"), lieu="Las Ballenas",
         nom=("Villa a 300 metros de la playa", "Villa 300 metres from the beach", "Villa à 300 mètres de la plage"),
         desc=("Jardín privado y piscina compartida en un residencial privado: para vivir en el Caribe o para alquilar.",
               "A private garden and a shared pool in a private community: to live in the Caribbean or to rent out.",
               "Jardin privatif et piscine partagée dans une résidence privée : pour vivre aux Caraïbes ou pour louer."),
         spec=("3 hab. · 2 baños · 113 m² · amueblado", "3 bed · 2 bath · 113 m² · furnished", "3 ch. · 2 sdb · 113 m² · meublé")),
    dict(code=1557, fotos=[ae("V8ZQ349G46/9h9XbNtpnA"), ae("T45V8X32HX/hM4Hyhxg9L"), ae("OAMP9AZOGC/JsQpxazfQG"), ae("T66MCX66RS/TADBcVeTht")],
         beats=[('5.000 m² a pasos de playa Cosón', '5,000 m² steps from Cosón beach', '5 000 m² à deux pas de la plage Cosón'), ('Un terreno plano, con acceso directo', 'Flat land with direct access', 'Un terrain plat, accès direct'), ('Agua y electricidad disponibles', 'Water and power available', 'Eau et électricité disponibles'), ('Para un proyecto turístico o residencial', 'For a tourism or residential project', 'Pour un projet touristique ou résidentiel')],
         url="/propiedad/terreno-frente-a-playa-coson-desarrollo-proyecto-1557", prix="US$ 1,500,000",
         photo=ae("V8ZQ349G46/9h9XbNtpnA"), lieu="El Cosón",
         nom=("Terreno a pasos de playa Cosón", "Land steps from Cosón beach", "Terrain à deux pas de la plage Cosón"),
         desc=("5.000 m² planos en segunda línea de playa, con acceso directo, agua y electricidad: para un proyecto turístico o residencial.",
               "5,000 flat m² on the second row from the beach, with direct access, water and power: for a tourism or residential project.",
               "5 000 m² plats en deuxième ligne de plage, avec accès direct, eau et électricité : pour un projet touristique ou résidentiel."),
         spec=("Terreno · 5.000 m²", "Land · 5,000 m²", "Terrain · 5 000 m²")),
]

CATS = [
    (("Villas", "Villas", "Villas"), "/propiedades?category=13&country=149&currency=USD&listing_type=1&page=1&value_max=&value_min=0",
     ("Frente al mar, con vista o a pocos pasos de la playa.", "Beachfront, sea-view or a short walk to the sand.", "Front de mer, vue mer ou à quelques pas du sable."),
     CF + "VORIKD0IXM/qxTmnQsy2R/las-terrenas-real-estate-propertys-for-sale-80.webp"),
    (("Apartamentos", "Apartments", "Appartements"), "/propiedades?category=1&country=149&currency=USD&listing_type=1&page=1&value_max=&value_min=0",
     ("Del estudio al penthouse, también en planos.", "From studios to penthouses, off-plan too.", "Du studio au penthouse, sur plan aussi."),
     CF + "4UBO0TCJ0M/b63ymdes6f/close-to-the-beach.webp"),
    (("Terrenos", "Land", "Terrains"), "/propiedades?category=12&country=149&currency=USD&listing_type=1&page=1&value_max=&value_min=0",
     ("Solares para construir su casa o un proyecto.", "Plots to build your home or a project.", "Des parcelles pour bâtir votre maison ou un projet."),
     CF + "6COLGMGBWH/naKPsJYMkH/las-terrenas-paradise-the-diamond-of-dominican-republic-80.webp"),
]

BARRIOS = [
    ("El Portillo", ("Al este del pueblo: una playa larga y tranquila, y las residencias con más servicios.",
                     "East of town: a long, quiet beach and the residences with the most amenities.",
                     "À l'est du village : une longue plage paisible et les résidences les plus équipées.")),
    ("Punta Popy", ("La playa del centro hacia el este, la de los kitesurfistas, a un paseo de los restaurantes.",
                    "The beach running east from the centre, the kitesurfers' beach, a stroll from the restaurants.",
                    "La plage qui part du centre vers l'est, celle des kitesurfeurs, à deux pas des restaurants.")),
    ("Las Ballenas", ("Al oeste, frente a los islotes que le dan su nombre: arena fina y aguas calmas.",
                      "To the west, facing the islets that give it its name: fine sand and calm water.",
                      "À l'ouest, face aux îlots qui lui donnent son nom : sable fin et eau calme.")),
    ("La Bonita", ("Entre Las Ballenas y Cosón, un sector residencial sereno; aquí está nuestra oficina.",
                   "Between Las Ballenas and Cosón, a serene residential area; our office is here.",
                   "Entre Las Ballenas et Cosón, un secteur résidentiel serein ; notre bureau y est installé.")),
    ("El Cosón", ("Kilómetros de playa casi salvaje, palmeras y grandes terrenos.",
                  "Miles of almost wild beach, palm trees and large plots.",
                  "Des kilomètres de plage presque sauvage, des cocotiers et de grands terrains.")),
    ("Centro", ("El corazón del pueblo: todo a pie, ideal para el alquiler y para vivir todo el año.",
                "The heart of town: everything on foot, ideal for rentals and for living year-round.",
                "Le cœur du village : tout à pied, idéal pour la location et pour vivre à l'année.")),
]

U = "https://d2p0bx8wfdkjkb.cloudfront.net/static/"
# Équipe relevée sur leo.estate/agentes le 20/12/2026, regroupée par rôle ; photos de leurs fiches agents
EQUIPE = [
    (("Dirección", "Leadership", "Direction"), [
        ("Leo Faboux", ("Broker propietario", "Broker owner", "Fondateur, broker"), "18297070999", U + "user-304712/xkJtF847yV-DSC03042.jpg"),
        ("Sasha Telloli", ("Agente fundador", "Founding agent", "Agent fondateur"), "18098206528", U + "user-306022/a2goWkrcmM-sasha-telloli-agente-v2.jpg"),
        ("Maya Boomstra", ("Agente fundadora", "Founding agent", "Agente fondatrice"), "18293340494", U + "user-305583/K8VsTTqimR-685902.jpeg")]),
    (("Asesores inmobiliarios", "Real estate advisors", "Conseillers immobiliers"), [
        ("Thomas Carlotti", ("Asesor inmobiliario", "Real estate advisor", "Conseiller immobilier"), "18498791205", U + "user-312203/jNUirnfCgd-Carlotti_Thomas_foto_perfil_FINAL.jpg"),
        ("Sandra Kublik", ("Asesora inmobiliaria", "Real estate advisor", "Conseillère immobilière"), "18297756673", U + "user-317990/it9dtRPVuJ-DSC03009.jpg"),
        ("Iloe Charlier", ("Asesor inmobiliario", "Real estate advisor", "Conseiller immobilier"), "18298615305", U + "user-321353/fzUEQTgYPU-DSC02963.jpg"),
        ("Louis Garcia", ("Asesor inmobiliario", "Real estate advisor", "Conseiller immobilier"), "18494515422", U + "user-321269/kY9UdDt5bt-WhatsApp_Image_2026-09-28_at_12.28.41.jpeg"),
        ("Karen Lopez", ("Asesora inmobiliaria", "Real estate advisor", "Conseillère immobilière"), "18493544658", U + "user-321270/F6wfG6UDgU-WhatsApp_Image_2026-09-30_at_11.22.12.jpeg")]),
    (("Leo Estate Management", "Leo Estate Management", "Leo Estate Management"), [
        ("Alan Davenport", ("Leo Estate Management", "Leo Estate Management", "Leo Estate Management"), "18168532526", U + "user-318001/yk5NB2oQHQ-Screenshot_2026-04-26_at_4.22.24PM.png"),
        ("James Trey Knecht", ("Leo Estate Management", "Leo Estate Management", "Leo Estate Management"), "15132270381", U + "user-317969/dwwUQgJ4wg-ChatGPT_Image_17_ago_2026_03_33_19_p.m..png")]),
    (("Socia en Estados Unidos · Compass", "US partner · Compass", "Partenaire aux États-Unis · Compass"), [
        ("Megan Probst", ("Luxury Global Partner", "Luxury Global Partner", "Luxury Global Partner"), "19549992875", U + "user-317024/9C5f86Czn3-DSC03020.jpg")]),
]

ETAPES = [
    (("Su búsqueda", "Your search", "Votre recherche"),
     ("Nos cuenta lo que busca —vivir, invertir, alquilar— y le enviamos una selección de 278 propiedades y de las que no están publicadas.",
      "Tell us what you're after — to live, invest or rent out — and we send a selection from 278 listings and from those that aren't published.",
      "Vous nous dites ce que vous cherchez — vivre, investir, louer — et nous vous envoyons une sélection parmi 278 biens et ceux qui ne sont pas publiés.")),
    (("Las visitas", "Viewings", "Les visites"),
     ("En persona en Las Terrenas o en video si aún está lejos, en español, inglés o francés.",
      "In person in Las Terrenas, or by video if you're still far away, in Spanish, English or French.",
      "Sur place à Las Terrenas, ou en vidéo si vous êtes encore loin, en espagnol, anglais ou français.")),
    (("La oferta y el cierre", "Offer and closing", "L'offre et la signature"),
     ("Negociamos por usted y le acompañamos hasta la firma, con un equipo local que conoce el terreno.",
      "We negotiate on your behalf and stay with you until signing, with a local team that knows the ground.",
      "Nous négocions pour vous et vous accompagnons jusqu'à la signature, avec une équipe locale qui connaît le terrain.")),
    (("Después", "Afterwards", "Après"),
     ("Seguimos aquí: permisos de construcción, impuestos, la vida en Las Terrenas.",
      "We're still here: building permits, taxes, life in Las Terrenas.",
      "Nous restons là : permis de construire, impôts, la vie à Las Terrenas.")),
]


def page(s):
    acc, ink = "#A4573F", "#15212C"
    lat, lon = 19.3176, -69.5590
    gmaps = "https://www.google.com/maps/search/?api=1&query=" + "Leo+Estate+Group+Las+Terrenas"
    d = 0.010
    osm = (f"https://www.openstreetmap.org/export/embed.html?bbox={lon - d * 1.6:.4f}%2C{lat - d:.4f}%2C{lon + d * 1.6:.4f}%2C{lat + d:.4f}"
           f"&layer=mapnik&marker={lat}%2C{lon}")
    langs = "".join(f'<button type="button" data-l="{l}" aria-label="{n}">{c}</button>' for l, (c, n) in zip(LANGS, NOMS))
    wa = lambda msg="": f"https://wa.me/{WA}" + (f"?text={msg}" if msg else "")

    biens = "".join(f"""<li class="bien" data-rv>
  <button type="button" class="ph-bien" data-tour="{i}" aria-label="Visita"><img src="{b['photo']}" alt="" loading="lazy" referrerpolicy="no-referrer"><span class="lieu-b caps">{b['lieu']}</span><span class="jouer caps"><i></i>{t("Visita inmersiva", "Immersive tour", "Visite immersive")}</span></button>
  <div class="bien-c">
   <p class="prix">{b['prix']}</p>
   <h3>{t(b['nom'])}</h3>
   <p class="desc">{t(b['desc'])}</p>
   <p class="caps muet spec">{t(b['spec'])}</p>
   <div class="bien-pied">
    <a class="lien caps" href="{SITE}{b['url']}" target="_blank" rel="noopener">{t("Ver la ficha", "See the listing", "Voir la fiche")} #{b['code']}</a>
    <a class="btn vide petit" href="#visita" data-bien="{i}">{t("Visitar", "View it", "Visiter")}<span class="fl"></span></a>
   </div>
  </div>
 </li>""" for i, b in enumerate(BIENS))

    cats = "".join(f"""<a class="cat" href="{SITE}{u}" target="_blank" rel="noopener" data-rv>
  <figure><img src="{img}" alt="" loading="lazy" referrerpolicy="no-referrer"></figure>
  <span class="cat-t"><b>{t(n)}</b><span>{t(x)}</span></span><span class="fl"></span></a>""" for n, u, x, img in CATS)

    barrios = "".join(f'<li class="ligne" data-rv><h3>{n}</h3><p>{t(x)}</p></li>' for n, x in BARRIOS)
    visages = "".join(f'<li><img src="{ph}" alt="" loading="lazy" referrerpolicy="no-referrer"></li>' for g, ms in EQUIPE for n, r, tel, ph in ms)
    equipe = "".join(f"""<div class="groupe">
  <div class="groupe-t" data-rv><span class="caps">{t(g)}</span><span class="nb">{len(ms):02d}</span></div>
  <ul class="portraits">{"".join(f'<li><a href="https://wa.me/{tel}" target="_blank" rel="noopener"><figure><img src="{ph}" alt="{html.escape(n)}" loading="lazy" referrerpolicy="no-referrer"></figure><b>{html.escape(n)}</b><span class="caps muet">{t(r)}</span><span class="wa caps">WhatsApp</span></a></li>' for n, r, tel, ph in ms)}</ul>
 </div>""" for g, ms in EQUIPE)
    romains = ("I", "II", "III", "IV")
    etapes = "".join(f'<li data-rv><span class="rom">{romains[i]}</span><div><h3>{t(h)}</h3><p>{t(x)}</p></div></li>' for i, (h, x) in enumerate(ETAPES))
    TOURS = [dict(code=b["code"], prix=b["prix"], lieu=b["lieu"], nom=list(b["nom"]), spec=list(b["spec"]), url=SITE + b["url"], fotos=b["fotos"], beats=[list(x) for x in b["beats"]]) for b in BIENS]
    BIENS_JS = [[b["nom"][k] + f" (#{b['code']})" for k in range(3)] for b in BIENS]

    TX = {
        "ok_t": ["Solicitud enviada.", "Request sent.", "Demande envoyée."],
        "ok_p": ["Un asesor le escribe por WhatsApp o por e-mail para proponerle una selección y fechas de visita.",
                 "An advisor will write to you by WhatsApp or email with a selection and viewing dates.",
                 "Un conseiller vous écrit par WhatsApp ou par e-mail pour vous proposer une sélection et des dates de visite."],
        "err": ["No se pudo enviar. Inténtelo de nuevo en un momento.", "Couldn't send right now. Please try again in a moment.",
                "Envoi impossible pour le moment. Réessayez dans un instant."],
        "manque": ["Indíquenos su nombre y un teléfono o WhatsApp.", "Please give us your name and a phone or WhatsApp number.",
                   "Indiquez-nous votre nom et un téléphone ou WhatsApp."],
        "proj": [["Comprar una villa", "Comprar un apartamento", "Comprar un terreno", "Invertir para alquilar", "Vender mi propiedad", "Otra cosa"],
                 ["Buy a villa", "Buy an apartment", "Buy land", "Invest for rental income", "Sell my property", "Something else"],
                 ["Acheter une villa", "Acheter un appartement", "Acheter un terrain", "Investir pour louer", "Vendre mon bien", "Autre chose"]],
        "budg": [["Presupuesto, opcional", "Menos de US$ 200,000", "US$ 200,000 – 400,000", "US$ 400,000 – 800,000", "Más de US$ 800,000"],
                 ["Budget, optional", "Under US$ 200,000", "US$ 200,000 – 400,000", "US$ 400,000 – 800,000", "Over US$ 800,000"],
                 ["Budget, facultatif", "Moins de 200 000 US$", "200 000 – 400 000 US$", "400 000 – 800 000 US$", "Plus de 800 000 US$"]],
        "aucun": ["Ninguna propiedad en particular", "No particular property", "Aucun bien en particulier"],
    }
    msg_wa = "Hola%20Leo%20Estate%2C%20quisiera%20informaci%C3%B3n%20sobre%20una%20propiedad%20en%20Las%20Terrenas."

    return f"""<!DOCTYPE html>
<html lang="es" dir="ltr">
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
:root{{--ink:{ink};--soft:#4f5a64;--mute:#87909a;--line:#e3dfd8;--sable:#f4efe8;--paper:#fff;--acc:{acc};
--serif:"Cormorant Garamond",Georgia,serif;--sans:Inter,"Helvetica Neue",Arial,sans-serif;--ease:cubic-bezier(.2,.7,.2,1)}}
*{{box-sizing:border-box;min-width:0}}
html{{scroll-behavior:smooth;scroll-padding-top:96px;-webkit-text-size-adjust:100%}}
{" ".join(f"html[lang={l}] body [lang]:not([lang={l}])" + "{display:none!important}" for l in LANGS)}
body{{margin:0;background:var(--paper);color:var(--ink);font:300 16px/1.75 var(--sans);-webkit-font-smoothing:antialiased;overflow-x:clip}}
::selection{{background:var(--ink);color:#fff}}
a{{color:inherit;text-decoration:none}}
p,h1,h2,h3,ul,ol,figure{{margin:0;padding:0}}
ul,ol{{list-style:none}}
button{{font:inherit;color:inherit;cursor:pointer}}
:focus-visible{{outline:1px solid currentColor;outline-offset:4px}}
h1,h2,h3{{font-family:var(--serif);font-weight:500;letter-spacing:-.005em;line-height:1.04;text-wrap:balance}}
h1 em,h2 em{{font-style:italic;color:var(--acc)}}
.w{{max-width:1280px;margin:0 auto;padding:0 44px}}
.caps{{font:400 10.5px/1.5 var(--sans);letter-spacing:.22em;text-transform:uppercase}}
.muet{{color:var(--mute)}}

.strip{{background:var(--ink);color:#fff}}
.strip .w{{display:flex;justify-content:space-between;align-items:center;min-height:38px;gap:16px}}
.dispo{{display:inline-flex;align-items:center;gap:10px;color:#c9cfd5}}
.dispo i{{width:6px;height:6px;border-radius:50%;background:{acc};box-shadow:0 0 0 3px rgba(164,87,63,.3)}}
.langs{{display:flex;gap:18px}}
.langs button{{background:none;border:0;color:#8f99a3;font:400 10.5px var(--sans);letter-spacing:.2em;padding:8px 0;border-bottom:1px solid transparent;transition:color .3s}}
.langs button:hover{{color:#fff}}
.langs button[aria-pressed=true]{{color:#fff;border-bottom-color:#fff}}

header.tete{{position:sticky;top:0;z-index:30;background:rgba(255,255,255,.96);backdrop-filter:saturate(1.4) blur(10px);-webkit-backdrop-filter:saturate(1.4) blur(10px);border-bottom:1px solid var(--line);transition:box-shadow .4s}}
header.tete.bas{{box-shadow:0 1px 0 var(--line),0 10px 30px -24px rgba(0,0,0,.35)}}
.barre{{display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr);align-items:center;height:88px;transition:height .4s var(--ease)}}
header.tete.bas .barre{{height:70px}}
.nav{{display:flex;gap:28px}}
.nav a,.act a{{padding:6px 0;border-bottom:1px solid transparent;transition:border-color .3s}}
.nav a:hover,.act a:hover{{border-bottom-color:var(--ink)}}
.mark{{display:flex;align-items:center;gap:14px;line-height:1}}
.mark .signe{{width:36px;height:36px;flex:none}}
.mark span{{display:flex;flex-direction:column;align-items:center}}
.mark b{{font:400 17px/1 var(--sans);letter-spacing:.42em;text-transform:uppercase;white-space:nowrap;margin-right:-.42em}}
.mark small{{font:500 9px/1 var(--sans);letter-spacing:.38em;text-transform:uppercase;color:var(--acc);margin-top:8px;margin-right:-.38em}}
.act{{display:flex;justify-content:flex-end;align-items:center;gap:26px;white-space:nowrap}}

.btn{{display:inline-flex;align-items:center;justify-content:center;gap:12px;height:52px;padding:0 30px;border:1px solid var(--ink);font:400 10.5px/1 var(--sans);letter-spacing:.24em;text-transform:uppercase;transition:background .35s var(--ease),color .35s var(--ease),border-color .35s;background:none}}
.btn.petit{{height:44px;padding:0 20px}}
.btn.noir{{background:var(--ink);color:#fff}}
.btn.noir:hover{{background:#24333f}}
.btn.terre{{background:var(--acc);border-color:var(--acc);color:#fff}}
.btn.terre:hover{{background:#8e4834;border-color:#8e4834}}
.btn.vide:hover{{background:var(--ink);color:#fff}}
.fl{{display:inline-block;width:18px;height:1px;background:currentColor;position:relative;transition:width .35s var(--ease);flex:none}}
.fl::after{{content:"";position:absolute;right:0;top:-3px;width:7px;height:7px;border-top:1px solid currentColor;border-right:1px solid currentColor;transform:rotate(45deg)}}
.btn:hover .fl,.cat:hover .fl{{width:26px}}
.lien{{border-bottom:1px solid currentColor;padding-bottom:3px;color:var(--soft)}}
.lien:hover{{color:var(--ink)}}

/* Ouverture */
.ouv{{position:relative;min-height:min(88vh,860px);display:flex;align-items:flex-end;color:#fff;overflow:hidden;background:var(--ink)}}
.ouv>img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 55%;transform:scale(1.04);animation:respire 14s var(--ease) forwards}}
@keyframes respire{{to{{transform:scale(1)}}}}
.ouv::after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(21,33,44,.30) 0%,rgba(21,33,44,.22) 38%,rgba(21,33,44,.86) 100%),linear-gradient(90deg,rgba(21,33,44,.45),rgba(21,33,44,0) 65%)}}
.ouv .w{{position:relative;z-index:1;width:100%;padding-bottom:64px;padding-top:120px}}
.ouv .caps{{color:#e6dccf}}
.ouv h1{{font-size:clamp(50px,7vw,108px);margin:22px 0 0;max-width:11em;text-shadow:0 2px 30px rgba(10,18,26,.35)}}
.ouv h1 em{{color:#f0c7b3}}
.ouv-bas{{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:50px;align-items:end;margin-top:34px}}
.ouv-bas p{{font-size:clamp(17px,1.5vw,19px);line-height:1.65;color:#e9eef2;max-width:32em}}
.ouv .actions{{display:flex;gap:12px;flex-wrap:wrap}}
.ouv .btn{{border-color:#fff}}
.ouv .btn.blanc{{background:#fff;color:var(--ink)}}
.ouv .btn.blanc:hover{{background:#ebe6df}}
.ouv .btn.vide{{color:#fff}}
.ouv .btn.vide:hover{{background:#fff;color:var(--ink)}}
.faits{{display:grid;grid-template-columns:repeat(4,1fr);border-bottom:1px solid var(--line)}}
.fait{{padding:30px 0 32px}}
.fait+.fait{{padding-left:32px;border-left:1px solid var(--line)}}
.fait .caps{{display:block;color:var(--mute)}}
.fait b{{display:block;font:500 28px/1.2 var(--serif);margin-top:8px}}

section.s{{padding:140px 0}}
.sable{{background:var(--sable)}}
.deux{{display:grid;grid-template-columns:5fr 7fr;gap:90px;align-items:start}}
.titre .caps{{color:var(--mute)}}
.titre h2{{font-size:clamp(40px,4.8vw,66px);margin-top:20px}}
.titre .trait{{width:40px;height:1px;background:var(--acc);margin-top:30px}}
.tete-s{{display:flex;justify-content:space-between;align-items:flex-end;gap:40px;flex-wrap:wrap}}
.lead{{font:italic 500 clamp(25px,2.4vw,33px)/1.38 var(--serif);text-wrap:pretty}}
.txt p+p{{margin-top:22px;color:var(--soft);max-width:34em}}
.signature{{margin-top:34px;display:flex;align-items:center;gap:16px}}
.signature .signe{{width:30px;height:30px}}
.presse{{margin-top:40px;border-top:1px solid var(--line);padding-top:22px;display:grid;gap:12px}}
.presse a{{display:flex;justify-content:space-between;gap:20px;align-items:center;color:var(--soft)}}
.presse a:hover{{color:var(--ink)}}

/* Biens */
.biens{{display:grid;grid-template-columns:repeat(3,1fr);gap:56px 34px;margin-top:70px}}
.ph-bien{{display:block;position:relative;aspect-ratio:4/3;overflow:hidden;background:#e7e1d8}}
.ph-bien img{{width:100%;height:100%;object-fit:cover;display:block;transition:transform 1.2s var(--ease)}}
.bien:hover .ph-bien img{{transform:scale(1.045)}}
.lieu-b{{position:absolute;left:14px;top:14px;background:rgba(255,255,255,.94);padding:6px 11px 5px;color:var(--ink)}}
.bien{{display:flex;flex-direction:column}}
.bien-c{{padding-top:24px;display:flex;flex-direction:column;flex:1}}
.prix{{font:500 26px/1 var(--serif);color:var(--acc);font-variant-numeric:lining-nums}}
.bien h3{{font-size:clamp(25px,2vw,29px);margin-top:12px}}
.bien .desc{{color:var(--soft);margin-top:12px;font-size:15px;line-height:1.7}}
.spec{{margin:16px 0 22px}}
.bien-pied{{display:flex;justify-content:space-between;align-items:center;gap:14px;margin-top:auto;padding-top:18px;border-top:1px solid var(--line)}}
.tout{{margin-top:64px;display:flex;justify-content:center}}

/* Catégories */
.cats{{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:70px}}
.cat{{position:relative;display:block;aspect-ratio:3/4;overflow:hidden;color:#fff;background:var(--ink)}}
.cat figure,.cat img{{position:absolute;inset:0;width:100%;height:100%}}
.cat img{{object-fit:cover;transition:transform 1.4s var(--ease)}}
.cat:hover img{{transform:scale(1.05)}}
.cat::after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(21,33,44,0) 40%,rgba(21,33,44,.82))}}
.cat-t{{position:absolute;left:30px;right:30px;bottom:30px;z-index:1;display:flex;flex-direction:column;gap:8px}}
.cat-t b{{font:500 40px/1 var(--serif)}}
.cat-t>span{{color:#dfe5ea;font-size:15px}}
.cat>.fl{{position:absolute;right:30px;top:30px;z-index:1;color:#fff}}

/* Las Terrenas */
.ph-large{{margin:60px 0 0;aspect-ratio:21/8;overflow:hidden;background:var(--sable)}}
.ph-large img{{width:100%;height:100%;object-fit:cover;display:block}}
.liste{{margin-top:60px;border-top:1px solid var(--ink);display:grid;grid-template-columns:1fr 1fr;column-gap:70px}}
.ligne{{padding:30px 0 32px;border-bottom:1px solid var(--line)}}
.ligne h3{{font-size:clamp(26px,2.2vw,31px)}}
.ligne p{{color:var(--soft);margin-top:8px;max-width:30em}}

/* Accompagnement */
.etapes{{border-top:1px solid var(--ink)}}
.etapes li{{display:grid;grid-template-columns:70px 1fr;padding:28px 0 30px;border-bottom:1px solid var(--line)}}
.etapes h3{{font-size:28px}}
.etapes p{{color:var(--soft);margin-top:8px;max-width:34em}}
.rom{{font:italic 500 22px/1.3 var(--serif);color:var(--acc)}}
.guides{{margin-top:34px;display:flex;gap:26px;flex-wrap:wrap}}

/* Équipe */
.equipe{{margin-top:50px}}
.groupe+.groupe{{margin-top:64px}}
.groupe-t{{display:flex;justify-content:space-between;align-items:baseline;border-top:1px solid var(--ink);padding-top:16px}}
.groupe-t .caps{{color:var(--ink)}}
.groupe-t .nb{{font:italic 500 20px/1 var(--serif);color:var(--acc)}}
.portraits{{display:grid;grid-template-columns:repeat(4,1fr);gap:34px 26px;margin-top:28px}}
.portraits a{{display:flex;flex-direction:column;gap:6px}}
.portraits figure{{aspect-ratio:4/5;overflow:hidden;background:#e7e1d8;margin-bottom:14px}}
.portraits img{{width:100%;height:100%;object-fit:cover;object-position:50% 22%;display:block;filter:saturate(.92);transition:transform 1.2s var(--ease),filter .6s}}
.portraits a:hover img{{transform:scale(1.04);filter:none}}
.portraits b{{font:500 25px/1.15 var(--serif)}}
.portraits .wa{{color:var(--acc);margin-top:4px}}
/* Visages */
.visages{{display:grid;grid-template-columns:repeat(11,1fr);gap:6px;margin-top:50px}}
.visages li{{aspect-ratio:3/5;overflow:hidden;background:#e7e1d8}}
.visages img{{width:100%;height:100%;object-fit:cover;object-position:50% 20%;display:block;filter:grayscale(1) contrast(1.05);transition:filter .6s}}
.visages li:hover img{{filter:none}}
/* Visite immersive */
button.ph-bien{{border:0;padding:0;width:100%;cursor:pointer;text-align:left}}
.jouer{{position:absolute;left:14px;bottom:14px;display:inline-flex;align-items:center;gap:10px;background:rgba(21,33,44,.82);color:#fff;padding:9px 14px 8px;backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px);transition:background .3s}}
.jouer i{{width:0;height:0;border-left:7px solid #fff;border-top:4.5px solid transparent;border-bottom:4.5px solid transparent}}
.bien:hover .jouer{{background:var(--acc)}}
.tour{{position:fixed;inset:0;z-index:100;background:#0d151c;color:#fff}}
.tour[hidden]{{display:none}}
.tour-defile{{position:absolute;inset:0;overflow-y:auto;scroll-snap-type:y mandatory;overscroll-behavior:contain;-webkit-overflow-scrolling:touch}}
.plan{{position:relative;height:100vh;height:100svh;scroll-snap-align:start;overflow:hidden}}
.plan img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transform:scale(1.16);transition:transform 7s cubic-bezier(.2,.6,.25,1),opacity 1.2s;opacity:.35}}
.plan.on img{{transform:scale(1);opacity:1}}
.plan::after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(13,21,28,.35),rgba(13,21,28,0) 30%,rgba(13,21,28,0) 55%,rgba(13,21,28,.7))}}
.legende{{position:absolute;left:0;right:0;bottom:12vh;z-index:1;text-align:center;padding:0 24px}}
.legende .caps{{color:#e9d3c7;opacity:0;transform:translateY(10px);transition:opacity 1s .4s,transform 1s .4s}}
.legende h3{{font:300 clamp(30px,5.6vw,78px)/1.04 var(--sans);text-transform:uppercase;letter-spacing:.04em;margin:16px auto 0;max-width:14em;opacity:0;transform:translateY(24px);transition:opacity 1.2s .7s,transform 1.4s .7s var(--ease),letter-spacing 2.4s .7s var(--ease);text-shadow:0 2px 30px rgba(0,0,0,.35)}}
.plan.on .legende .caps,.plan.on .legende h3{{opacity:1;transform:none}}
.plan.on .legende h3{{letter-spacing:.01em}}
.plan.fin{{display:flex;align-items:center;justify-content:center;background:#0d151c}}
.plan.fin::after{{display:none}}
.fin-c{{position:relative;z-index:1;text-align:center;padding:0 24px;max-width:720px;opacity:0;transform:translateY(20px);transition:opacity 1s .3s,transform 1s .3s var(--ease)}}
.plan.on .fin-c{{opacity:1;transform:none}}
.fin-c .prix{{color:#f0c7b3;font-size:34px}}
.fin-c h3{{font-size:clamp(36px,4.6vw,60px);margin-top:16px}}
.fin-c .caps{{color:#9aa4ad;display:block;margin-top:18px}}
.fin-c .actions{{display:flex;gap:12px;justify-content:center;flex-wrap:wrap;margin-top:38px}}
.fin-c .btn{{border-color:#fff;color:#fff}}
.fin-c .btn.blanc{{background:#fff;color:var(--ink)}}
.tour-haut{{position:absolute;top:0;left:0;right:0;z-index:3;display:flex;justify-content:space-between;align-items:center;padding:18px 24px;pointer-events:none}}
.tour-haut>*{{pointer-events:auto}}
.tour-titre{{display:flex;align-items:center;gap:12px;color:#fff}}
.tour-titre .signe{{width:26px;height:26px;--ink:#fff}}
.fermer{{background:rgba(13,21,28,.55);border:1px solid rgba(255,255,255,.5);color:#fff;width:46px;height:46px;border-radius:50%;font:300 24px/1 var(--sans);backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px)}}
.points{{position:absolute;right:22px;top:50%;transform:translateY(-50%);z-index:3;display:grid;gap:10px}}
.points i{{display:block;width:2px;height:22px;background:rgba(255,255,255,.3);transition:background .4s,height .4s}}
.points i.on{{background:#fff;height:38px}}
.defiler{{position:absolute;left:50%;bottom:22px;transform:translateX(-50%);z-index:3;color:#d9dee2;display:flex;flex-direction:column;align-items:center;gap:8px;transition:opacity .5s}}
.defiler i{{width:1px;height:30px;background:linear-gradient(#fff,transparent);animation:descend 1.8s infinite}}
@keyframes descend{{0%{{transform:scaleY(0);transform-origin:top}}50%{{transform:scaleY(1);transform-origin:top}}51%{{transform-origin:bottom}}100%{{transform:scaleY(0);transform-origin:bottom}}}}
@media (prefers-reduced-motion:reduce){{.plan img{{transition:none;transform:none;opacity:1}}}}
@media (max-width:700px){{.visages{{grid-template-columns:repeat(6,1fr);gap:4px;margin-top:36px}}.legende{{bottom:15vh}}.points{{right:12px}}.tour-haut{{padding:14px 16px}}}}
/* Avis */
.avis{{display:grid;grid-template-columns:5fr 7fr;gap:90px;align-items:center}}
.note-g{{display:flex;align-items:baseline;gap:18px}}
.note-g b{{font:500 clamp(90px,10vw,140px)/.9 var(--serif);color:var(--acc);font-variant-numeric:lining-nums}}
.etoiles{{color:var(--acc);letter-spacing:.3em;font-size:15px;margin-top:14px}}
.citations{{display:grid;grid-template-columns:1fr 1fr;border-top:1px solid var(--line)}}
.citation{{padding:34px 30px 34px 0;border-bottom:1px solid var(--line)}}
.citation+.citation{{padding-left:30px;border-left:1px solid var(--line)}}
.citation blockquote{{margin:0;font:italic 500 26px/1.35 var(--serif)}}
.citation blockquote::before{{content:"“";display:block;font:500 54px/.6 var(--serif);color:var(--acc);margin-bottom:12px;font-style:normal}}
.citation p{{margin-top:18px}}

/* Visite */
.dem{{display:grid;grid-template-columns:5fr 7fr;gap:90px;align-items:start}}
.dem .txt>p{{color:var(--soft);margin-top:26px;max-width:28em}}
.direct{{margin-top:34px;display:grid;gap:0;border-top:1px solid var(--line)}}
.direct a{{display:flex;justify-content:space-between;align-items:center;padding:18px 0;border-bottom:1px solid var(--line);font:500 22px/1.3 var(--serif)}}
.direct a .caps{{color:var(--mute)}}
.direct a:hover{{color:var(--acc)}}
form.f{{background:#fff;border:1px solid var(--line);padding:50px 54px 54px;display:grid;grid-template-columns:1fr 1fr;gap:30px 36px}}
.champ{{display:flex;flex-direction:column;gap:6px}}
.champ .caps{{color:var(--mute)}}
.large{{grid-column:1/-1}}
.f input,.f select,.f textarea{{font:300 16px/1.5 var(--sans);color:var(--ink);background:transparent;border:0;border-bottom:1px solid #cfd3d7;border-radius:0;padding:10px 0 11px;outline:none;width:100%;transition:border-color .3s;-webkit-appearance:none;appearance:none}}
.f input[type=date]{{min-height:46px}}
.f textarea{{resize:vertical;min-height:84px}}
.f select{{background-image:linear-gradient(45deg,transparent 50%,var(--ink) 50%),linear-gradient(135deg,var(--ink) 50%,transparent 50%);background-position:calc(100% - 9px) 55%,calc(100% - 4px) 55%;background-size:5px 5px;background-repeat:no-repeat;padding-right:24px}}
.f input:focus,.f select:focus,.f textarea:focus{{border-bottom-color:var(--ink)}}
.f input::placeholder,.f textarea::placeholder{{color:#adb4ba}}
.f .pied{{grid-column:1/-1;display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap;padding-top:6px}}
.f .mention{{font-size:12.5px;color:var(--mute);max-width:27em;line-height:1.6}}
.f .err{{grid-column:1/-1;color:#9b2c2c;font-size:14px;display:none}}
.merci{{background:#fff;border:1px solid var(--line);padding:56px}}
.merci h3{{font-size:44px}}
.merci p{{margin-top:14px;color:var(--soft)}}

/* Venir */
.noir{{background:var(--ink);color:#fff}}
.noir .caps{{color:#8f99a3}}
.noir .titre .trait{{background:var(--acc)}}
.venir p.note{{color:#c3cad1;margin-top:28px;max-width:28em}}
.coord{{border-top:1px solid #2f3e4b}}
.coord>div{{display:grid;grid-template-columns:150px 1fr;padding:22px 0;border-bottom:1px solid #2f3e4b;align-items:baseline;gap:20px}}
.coord address,.coord .v{{font:500 22px/1.4 var(--serif);font-style:normal}}
.coord a:hover{{color:#f0c7b3}}
.carte{{margin-top:34px;border:1px solid #2f3e4b;aspect-ratio:16/10;background:#1c2a36;overflow:hidden}}
.carte iframe{{width:100%;height:100%;border:0;filter:grayscale(.7) contrast(1.05)}}
.venir .actions{{display:flex;gap:12px;margin-top:28px;flex-wrap:wrap}}
.noir .btn{{border-color:#fff}}
.noir .btn.blanc{{background:#fff;color:var(--ink)}}
.noir .btn.blanc:hover{{background:#ebe6df}}
.noir .btn.vide:hover{{background:#fff;color:var(--ink)}}

footer{{background:var(--ink);color:#8f99a3;border-top:1px solid #2a3946;padding:60px 0 64px;font-size:13px}}
footer .w{{display:flex;justify-content:space-between;align-items:flex-end;gap:30px;flex-wrap:wrap}}
footer .mark{{color:#fff}}
footer .mark .signe{{--ink:#fff}}
footer .liens{{display:flex;gap:24px;flex-wrap:wrap}}
footer a:hover{{color:#fff}}

.annonce{{background:var(--acc);color:#fff;text-align:center;padding:10px 20px;font-size:13.5px}}
.annonce.ferme{{background:#7a2323}}
.appel{{display:none}}
.js [data-rv]{{opacity:0;transform:translateY(18px);transition:opacity 1s var(--ease),transform 1s var(--ease)}}
.js [data-rv].in{{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}.js [data-rv]{{opacity:1;transform:none;transition:none}}.ouv>img{{animation:none;transform:none}}}}

@media (max-width:1100px){{.biens{{grid-template-columns:1fr 1fr}}.portraits{{grid-template-columns:repeat(3,1fr)}}}}
@media (max-width:1000px){{
 .nav{{display:none}}
 .barre{{grid-template-columns:auto 1fr;height:74px}}
 .deux,.dem,.avis{{grid-template-columns:1fr;gap:34px}}
 .ouv-bas{{grid-template-columns:1fr;gap:30px}}
 .faits{{grid-template-columns:1fr 1fr}}
 .fait:nth-child(3){{padding-left:0;border-left:0}}
 .fait:nth-child(n+3){{border-top:1px solid var(--line)}}
 .liste{{grid-template-columns:1fr}}
 .cats{{grid-template-columns:1fr 1fr 1fr}}
 .cat-t{{left:18px;right:18px;bottom:20px}}.cat-t b{{font-size:30px}}.cat>.fl{{right:18px;top:20px}}
}}
@media (max-width:700px){{
 body{{font-size:15.5px}}
 .w{{padding:0 20px}}
 .strip .dispo span{{font-size:9.5px;letter-spacing:.16em}}
 .langs{{gap:12px}}
 .barre,header.tete.bas .barre{{height:66px}}
 .mark{{gap:10px}}
 .mark .signe{{width:28px;height:28px}}
 .mark b{{font-size:13px;letter-spacing:.34em}}
 .mark small{{font-size:7.5px;margin-top:6px}}
 .act .tel-l{{display:none}}
 .act{{font-size:9.5px;letter-spacing:.16em}}
 .ouv{{min-height:86vh}}
 .ouv .w{{padding-bottom:40px}}
 .ouv h1{{font-size:clamp(42px,12vw,58px)}}
 .ouv .actions .btn{{flex:1 1 100%}}
 .fait{{padding:20px 0}}
 .fait+.fait{{padding-left:20px}}
 .fait:nth-child(3){{padding-left:0}}
 .fait b{{font-size:22px}}
 section.s{{padding:90px 0}}
 .biens{{grid-template-columns:1fr;gap:48px;margin-top:46px}}
 .cats{{grid-template-columns:1fr;margin-top:46px}}
 .cat{{aspect-ratio:16/11}}
 .ph-large{{aspect-ratio:4/3;margin-top:40px}}
 .liste{{margin-top:40px}}
 .etapes li{{grid-template-columns:48px 1fr}}
 .portraits{{grid-template-columns:1fr 1fr;gap:26px 14px}}
 .portraits b{{font-size:20px}}
 .groupe+.groupe{{margin-top:48px}}
 .citations{{grid-template-columns:1fr}}
 .citation+.citation{{padding-left:0;border-left:0}}
 form.f{{grid-template-columns:1fr;padding:30px 22px 34px;gap:24px}}
 .f .pied .btn{{width:100%}}
 .coord>div{{grid-template-columns:1fr;gap:6px}}
 footer{{padding-bottom:110px}}
 .appel{{display:grid;grid-template-columns:1fr 1fr;gap:8px;position:fixed;left:0;right:0;bottom:0;z-index:40;background:#fff;border-top:1px solid var(--line);padding:10px 12px calc(10px + env(safe-area-inset-bottom));transform:translateY(110%);transition:transform .45s var(--ease)}}
 .appel.on{{transform:none}}
 .appel .btn{{height:48px;padding:0 10px}}
}}
</style>
</head>
<body>
<div class="strip"><div class="w">
 <span class="dispo caps"><i></i><span>{t("Las Terrenas · Samaná · República Dominicana", "Las Terrenas · Samaná · Dominican Republic", "Las Terrenas · Samaná · République dominicaine")}</span></span>
 <div class="langs" id="langs" role="group" aria-label="Idioma / Language / Langue">{langs}</div>
</div></div>
<header class="tete" id="tete"><div class="w barre">
 <nav class="nav caps" aria-label="Menu">
  <a href="#propiedades">{t("Propiedades", "Properties", "Biens")}</a>
  <a href="#las-terrenas">Las Terrenas</a>
  <a href="#equipo">{t("Equipo", "Team", "Équipe")}</a>
  <a href="#visita">{t("Contacto", "Contact", "Contact")}</a>
 </nav>
 <a class="mark" href="#contenido" aria-label="Leo Estate Group">{palmier()}<span><b>Leo Estate</b><small>Group</small></span></a>
 <div class="act caps"><a class="tel-l" href="tel:+{WA}">+1 829 707 0999</a><a href="{wa(msg_wa)}" target="_blank" rel="noopener">WhatsApp</a></div>
</div></header>

<main id="contenido">
<section class="ouv">
 <img src="{CF}LSI1EZ50JG/joN56bQgCz/las-terrenas-beach-front-80.webp" alt="Las Terrenas" referrerpolicy="no-referrer" fetchpriority="high">
 <div class="w">
  <p class="caps" data-rv>{t("Inmobiliaria en Las Terrenas", "Real estate in Las Terrenas", "Agence immobilière à Las Terrenas")}</p>
  <h1 data-rv>{t("Su casa en el Caribe, <em>elegida con quien conoce cada playa.</em>", "Your home in the Caribbean, <em>chosen with those who know every beach.</em>", "Votre maison aux Caraïbes, <em>choisie avec ceux qui connaissent chaque plage.</em>")}</h1>
  <div class="ouv-bas">
   <p data-rv>{t("Villas, apartamentos y terrenos en Las Terrenas y la península de Samaná. Un equipo local que le acompaña desde la primera visita hasta la firma, en español, inglés o francés.",
                 "Villas, apartments and land in Las Terrenas and across the Samaná peninsula. A local team with you from the first viewing to the signing, in Spanish, English or French.",
                 "Villas, appartements et terrains à Las Terrenas et dans la péninsule de Samaná. Une équipe locale à vos côtés de la première visite à la signature, en espagnol, anglais ou français.")}</p>
   <div class="actions" data-rv>
    <a class="btn blanc" href="#propiedades">{t("Ver las propiedades", "See the properties", "Voir les biens")}<span class="fl"></span></a>
    <a class="btn vide" href="#visita">{t("Pedir una visita", "Book a viewing", "Demander une visite")}</a>
   </div>
  </div>
 </div>
</section>
<div class="w"><div class="faits" data-rv>
 <div class="fait"><span class="caps">{t("En venta", "For sale", "À vendre")}</span><b>{t("278 propiedades", "278 properties", "278 biens")}</b></div>
 <div class="fait"><span class="caps">{t("Opiniones de clientes", "Client reviews", "Avis clients")}</span><b>5,0 / 5 · 86</b></div>
 <div class="fait"><span class="caps">{t("Asesores", "Advisors", "Conseillers")}</span><b>{t("11 en Las Terrenas", "11 in Las Terrenas", "11 à Las Terrenas")}</b></div>
 <div class="fait"><span class="caps">{t("Idiomas", "Languages", "Langues")}</span><b>ES · EN · FR</b></div>
</div></div>

<section class="s"><div class="w deux">
 <div class="titre" data-rv><p class="caps">Leo Estate Group</p><h2>{t("Una agencia <em>de aquí</em>", "An agency <em>from here</em>", "Une agence <em>d'ici</em>")}</h2><div class="trait"></div></div>
 <div class="txt" data-rv>
  <p class="lead">{t("Comprar en Las Terrenas es elegir una playa, un barrio, una forma de vivir. Ese conocimiento no está en los portales: está en el terreno.",
                     "Buying in Las Terrenas means choosing a beach, a neighbourhood, a way of life. That knowledge isn't on the portals: it's on the ground.",
                     "Acheter à Las Terrenas, c'est choisir une plage, un quartier, une façon de vivre. Ce savoir n'est pas sur les portails : il est sur le terrain.")}</p>
  <p>{t("Leo Faboux fundó Leo Estate Group apoyándose en años de experiencia en la hotelería. Hoy, once asesores presentan villas frente al mar, apartamentos con servicios, terrenos para construir y oportunidades fuera de mercado, con una disponibilidad que no se mide en horarios de oficina.",
        "Leo Faboux founded Leo Estate Group on years of experience in hospitality. Today, eleven advisors present beachfront villas, serviced apartments, building plots and off-market opportunities, with an availability that isn't measured in office hours.",
        "Leo Faboux a fondé Leo Estate Group en s'appuyant sur des années d'expérience dans l'hôtellerie. Aujourd'hui, onze conseillers présentent villas en front de mer, appartements avec services, terrains à bâtir et opportunités hors marché, avec une disponibilité qui ne se compte pas en heures de bureau.")}</p>
  <div class="presse">
   <a href="{SITE}/post/leo-estate-with-compass-1-brokerage-in-the-us" target="_blank" rel="noopener"><span>{t("Socio de Compass en Estados Unidos", "Partner of Compass in the United States", "Partenaire de Compass aux États-Unis")}</span><span class="fl"></span></a>
   <a href="https://leo-estate-group.alterestate.com/post/descubre-la-revista-bo-en-las-terrenas-el-referente-de-estilo-de-vida-y-lujo-en-la-costa-dominicana" target="_blank" rel="noopener"><span>{t("En las páginas de BO Magazine", "Featured in BO Magazine", "Dans les pages de BO Magazine")}</span><span class="fl"></span></a>
  </div>
 </div>
</div></section>

<section class="s sable" id="propiedades"><div class="w">
 <div class="tete-s">
  <div class="titre" data-rv><p class="caps">{t("Selección del momento", "Current selection", "Sélection du moment")}</p><h2>{t("Seis propiedades, <em>seis maneras de vivir</em>", "Six properties, <em>six ways to live</em>", "Six biens, <em>six façons de vivre</em>")}</h2></div>
  <a class="lien caps" data-rv href="{SITE}/propiedades?listing_type=1&currency=USD&page=1" target="_blank" rel="noopener">{t("Las 278 propiedades", "All 278 properties", "Les 278 biens")}</a>
 </div>
 <ul class="biens">{biens}</ul>
 <p class="caps muet" style="margin-top:40px" data-rv>{t("Precios de venta en dólares, publicados por Leo Estate en diciembre de 2026.", "Sale prices in US dollars, as published by Leo Estate in December 2026.", "Prix de vente en dollars, tels que publiés par Leo Estate en décembre 2026.")}</p>
</div></section>

<section class="s"><div class="w">
 <div class="titre" data-rv><p class="caps">{t("Buscar por tipo", "Browse by type", "Chercher par type")}</p><h2>{t("Villa, apartamento <em>o terreno</em>", "Villa, apartment <em>or land</em>", "Villa, appartement <em>ou terrain</em>")}</h2></div>
 <div class="cats">{cats}</div>
</div></section>

<section class="s sable" id="las-terrenas"><div class="w">
 <div class="titre" data-rv><p class="caps">Las Terrenas</p><h2>{t("Cada playa, <em>un barrio distinto</em>", "Every beach, <em>a different neighbourhood</em>", "Chaque plage, <em>un quartier différent</em>")}</h2></div>
 <figure class="ph-large" data-rv><img src="{CF}YP9SWHEP6F/cvSpnQXGri/water-sport-at-las-terrenas-80.webp" alt="" loading="lazy" referrerpolicy="no-referrer"></figure>
 <ul class="liste">{barrios}</ul>
</div></section>

<section class="s"><div class="w deux">
 <div data-rv>
  <div class="titre"><p class="caps">{t("Comprar en República Dominicana", "Buying in the Dominican Republic", "Acheter en République dominicaine")}</p><h2>{t("A su lado, <em>de principio a fin</em>", "By your side, <em>start to finish</em>", "À vos côtés, <em>du début à la fin</em>")}</h2><div class="trait"></div></div>
  <div class="guides">
   <a class="lien caps" href="{SITE}/post/permisos-de-construccion-en-republica-dominicana-lo-que-necesitas-saber" target="_blank" rel="noopener">{t("Guía · permisos de construcción", "Guide · building permits", "Guide · permis de construire")}</a>
   <a class="lien caps" href="{SITE}/post/impuestos-y-beneficios-en-republica-dominicana-guia-completa-para-inversores" target="_blank" rel="noopener">{t("Guía · impuestos y beneficios", "Guide · taxes and incentives", "Guide · impôts et avantages")}</a>
  </div>
 </div>
 <ol class="etapes">{etapes}</ol>
</div></section>

<section class="s sable" id="equipo"><div class="w">
 <div class="tete-s">
  <div class="titre" data-rv><p class="caps">{t("El equipo", "The team", "L'équipe")}</p><h2>{t("Once asesores, <em>un solo número a marcar</em>", "Eleven advisors, <em>one number to call</em>", "Onze conseillers, <em>un seul numéro à composer</em>")}</h2></div>
  <a class="btn noir" data-rv href="{wa(msg_wa)}" target="_blank" rel="noopener">{t("Escribir a Leo", "Message Leo", "Écrire à Leo")}<span class="fl"></span></a>
 </div>
 <ul class="visages" data-rv aria-hidden="true">{visages}</ul>
 <div class="equipe">{equipe}</div>
</div></section>

<section class="s"><div class="w avis">
 <div data-rv>
  <div class="titre"><p class="caps">{t("Opiniones", "Reviews", "Avis")}</p><h2>{t("Ellos lo cuentan <em>mejor que nosotros</em>", "Our clients <em>say it best</em>", "Ils en parlent <em>mieux que nous</em>")}</h2><div class="trait"></div></div>
 </div>
 <div data-rv>
  <div class="note-g"><b>5,0</b><span class="muet">{t("sobre 5<br>86 opiniones de clientes", "out of 5<br>86 client reviews", "sur 5<br>86 avis clients")}</span></div>
  <p class="etoiles">★★★★★</p>
  <div class="citations" style="margin-top:40px">
   <figure class="citation"><blockquote>100% recommend Sasha and Leo!</blockquote><p class="caps muet">Scarlet Camacho</p></figure>
   <figure class="citation"><blockquote>Very professional.</blockquote><p class="caps muet">Olivier Taquin</p></figure>
  </div>
  <p style="margin-top:26px"><a class="lien caps" href="{SITE}/testimonios" target="_blank" rel="noopener">{t("Leer las 86 opiniones", "Read all 86 reviews", "Lire les 86 avis")}</a></p>
 </div>
</div></section>

<section class="s sable" id="visita"><div class="w dem">
 <div class="txt" data-rv>
  <div class="titre"><p class="caps">{t("Visitas y contacto", "Viewings and contact", "Visites et contact")}</p><h2>{t("Cuéntenos <em>su proyecto</em>", "Tell us <em>about your project</em>", "Parlez-nous <em>de votre projet</em>")}</h2><div class="trait"></div></div>
  <p>{t("Comprar, invertir o vender: deje su solicitud y un asesor le responde con una selección a su medida y fechas de visita, en persona o en video.",
        "Buying, investing or selling: leave your request and an advisor will reply with a tailored selection and viewing dates, in person or by video.",
        "Acheter, investir ou vendre : laissez votre demande, un conseiller vous répond avec une sélection sur mesure et des dates de visite, sur place ou en vidéo.")}</p>
  <div class="direct">
   <a href="{wa(msg_wa)}" target="_blank" rel="noopener"><span>WhatsApp</span><span class="caps">+1 829 707 0999</span></a>
   <a href="mailto:faboux@leo.estate"><span>faboux@leo.estate</span><span class="caps">E-mail</span></a>
  </div>
 </div>
 <form class="f" id="visite" data-rv novalidate>
  <label class="champ"><span class="caps">{t("Su proyecto", "Your project", "Votre projet")}</span><select name="projet"></select></label>
  <label class="champ"><span class="caps">{t("Presupuesto", "Budget", "Budget")}</span><select name="budget"></select></label>
  <label class="champ large"><span class="caps">{t("Una propiedad en particular", "A specific property", "Un bien en particulier")}</span><select name="bien"></select></label>
  <label class="champ"><span class="caps">{t("Fecha de visita deseada", "Preferred viewing date", "Date de visite souhaitée")}</span><input name="date" type="date"></label>
  <label class="champ"><span class="caps">{t("Nombre", "Name", "Nom")}</span><input name="nom" autocomplete="name" required></label>
  <label class="champ"><span class="caps">{t("Teléfono o WhatsApp", "Phone or WhatsApp", "Téléphone ou WhatsApp")}</span><input name="tel" type="tel" autocomplete="tel" required></label>
  <label class="champ"><span class="caps">E-mail</span><input name="email" type="email" autocomplete="email"></label>
  <label class="champ large"><span class="caps">{t("Un mensaje, opcional", "A message, optional", "Un message, facultatif")}</span><textarea name="note" rows="3"></textarea></label>
  <p class="err" id="err"></p>
  <div class="pied">
   <p class="mention">{t("Sin compromiso. Sus datos solo sirven para responder a su solicitud.", "No commitment. Your details are only used to answer your request.", "Sans engagement. Vos coordonnées servent uniquement à répondre à votre demande.")}</p>
   <button class="btn terre">{t("Enviar", "Send", "Envoyer")}<span class="fl"></span></button>
  </div>
 </form>
</div></section>

<section class="s noir venir" id="oficina"><div class="w deux">
 <div data-rv>
  <div class="titre"><p class="caps">{t("La oficina", "The office", "Le bureau")}</p><h2>{t("Pase <em>a vernos</em>", "Come and <em>see us</em>", "Passez <em>nous voir</em>")}</h2><div class="trait"></div></div>
  <p class="note">{t("En La Bonita, al lado del Edificio Lorena Apart, entre el Mosquito Boutique Hotel y el restaurante Cayuco.",
                     "In La Bonita, next to the Lorena Apart building, between Mosquito Boutique Hotel and Cayuco restaurant.",
                     "À La Bonita, à côté de l'immeuble Lorena Apart, entre le Mosquito Boutique Hotel et le restaurant Cayuco.")}</p>
 </div>
 <div data-rv>
  <div class="coord">
   <div><span class="caps">{t("Dirección", "Address", "Adresse")}</span><address>Calle José Antonio Martínez<br>Sector La Bonita, Las Terrenas 32000</address></div>
   <div><span class="caps">{t("Teléfono", "Phone", "Téléphone")}</span><a class="v" href="tel:+{WA}">+1 829 707 0999</a></div>
   <div><span class="caps">E-mail</span><a class="v" href="mailto:faboux@leo.estate">faboux@leo.estate</a></div>
  </div>
  <div class="carte"><iframe title="Mapa · Map · Carte" loading="lazy" src="{osm}"></iframe></div>
  <div class="actions">
   <a class="btn blanc" href="{gmaps}" target="_blank" rel="noopener">{t("Cómo llegar", "Directions", "Itinéraire")}<span class="fl"></span></a>
   <a class="btn vide" href="{wa(msg_wa)}" target="_blank" rel="noopener">WhatsApp</a>
  </div>
 </div>
</div></section>
</main>

<footer><div class="w">
 <div><a class="mark" href="#contenido">{palmier()}<span><b>Leo Estate</b><small>Group</small></span></a>
  <p style="margin-top:24px">© 2026 Leo Estate Group · Las Terrenas</p></div>
 <div class="liens caps">
  <a href="https://www.instagram.com/leo.estate/" target="_blank" rel="noopener">Instagram</a>
  <a href="https://www.facebook.com/LeoEstateGroup" target="_blank" rel="noopener">Facebook</a>
  <a href="https://www.youtube.com/@LeoEstateGroup" target="_blank" rel="noopener">YouTube</a>
  <a href="https://www.tiktok.com/@leoestategroup" target="_blank" rel="noopener">TikTok</a>
  <span>{t("Sitio piloto · Kapicua", "Pilot site · Kapicua", "Site pilote · Kapicua")}</span>
  <a href="gestion/">{t("Gestión", "Back office", "Gestion")}</a>
 </div>
</div></footer>
<div class="appel" id="appel">
 <a class="btn vide" href="{wa(msg_wa)}" target="_blank" rel="noopener">WhatsApp</a>
 <a class="btn noir" href="#visita">{t("Visitar", "Viewing", "Visiter")}</a>
</div>

<div class="tour" id="tour" hidden role="dialog" aria-modal="true" aria-label="Visita">
 <div class="tour-haut"><span class="tour-titre caps">{palmier()}<span id="tour-nom"></span></span><button type="button" class="fermer" id="tour-x" aria-label="Cerrar">×</button></div>
 <div class="tour-defile" id="tour-d"></div>
 <div class="points" id="tour-p"></div>
 <div class="defiler caps" id="tour-s"><span>{t("Desliza", "Scroll", "Faites défiler")}</span><i></i></div>
</div>
<script>document.documentElement.classList.add("js");</script>
<script src="config.js"></script>
<script src="../kp-app/store.js"></script>
<script>
(function () {{
 var H = document.documentElement, LG = {json.dumps(list(LANGS))}, TX = {json.dumps(TX, ensure_ascii=False)}, BIENS = {json.dumps(BIENS_JS, ensure_ascii=False)};
 function $(s) {{ return document.querySelector(s); }}
 function esc(s) {{ return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {{ return {{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}}[c]; }}); }}
 function li() {{ return Math.max(0, LG.indexOf(H.lang)); }}
 function trois(a) {{ return LG.map(function (l, i) {{ return '<span lang="' + l + '">' + esc(a[i]) + "</span>"; }}).join(""); }}
 var cle = "leoestate-lang", f = $("#visite");

 function opts(sel, liste, vide) {{
  var g = sel.value;
  sel.innerHTML = liste.map(function (x, i) {{ return '<option value="' + (vide && i === 0 ? "" : i) + '">' + esc(x) + "</option>"; }}).join("");
  sel.value = g || sel.options[0].value;
 }}
 function remplir() {{
  opts(f.projet, TX.proj[li()]);
  opts(f.budget, TX.budg[li()], true);
  opts(f.bien, [TX.aucun[li()]].concat(BIENS.map(function (b) {{ return b[li()]; }})), true);
 }}
 function choisir(l) {{
  H.lang = l;
  document.querySelectorAll("#langs button").forEach(function (b) {{ b.setAttribute("aria-pressed", b.dataset.l === l); }});
  try {{ localStorage.setItem(cle, l); }} catch (e) {{}}
  remplir();
 }}
 document.querySelectorAll("#langs button").forEach(function (b) {{ b.onclick = function () {{ choisir(b.dataset.l); }}; }});


 /* Visite immersive d'un bien : plein écran, une photo par plan, légende qui se pose, fin avec le prix */
 var TOURS = {json.dumps(TOURS, ensure_ascii=False)}, tour = $("#tour"), td = $("#tour-d"), tp = $("#tour-p"), ts = $("#tour-s"), tio = null, ouvert = false;
 var TT = {{ deman: ["Pedir una visita", "Book a viewing", "Demander une visite"], fiche: ["Ver la ficha completa", "See the full listing", "Voir la fiche complète"], plan: ["Plano", "Shot", "Plan"] }};
 function ouvrir(k) {{
  var b = TOURS[k], L = li(), h = "";
  b.fotos.forEach(function (f, n) {{
   h += '<section class="plan"><img src="' + f + '" alt="" referrerpolicy="no-referrer"' + (n ? ' loading="lazy"' : "") + '><div class="legende"><p class="caps">' + esc(b.lieu) + " · " + String(n + 1).padStart(2, "0") + " / " + String(b.fotos.length).padStart(2, "0") + "</p><h3>" + trois(b.beats[n]) + "</h3></div></section>";
  }});
  h += '<section class="plan fin"><div class="fin-c"><p class="prix">' + esc(b.prix) + "</p><h3>" + trois(b.nom) + '</h3><span class="caps">' + trois(b.spec) + '</span><div class="actions"><a class="btn blanc" href="#visita" data-pedir="' + k + '">' + trois(TT.deman) + '<span class="fl"></span></a><a class="btn" href="' + b.url + '" target="_blank" rel="noopener">' + trois(TT.fiche) + "</a></div></div></section>";
  td.innerHTML = h; td.scrollTop = 0;
  $("#tour-nom").innerHTML = trois(b.nom);
  tp.innerHTML = Array(b.fotos.length + 2).join("<i></i>");
  tour.hidden = false; document.body.style.overflow = "hidden"; ts.style.opacity = 1;
  if (!ouvert) {{ ouvert = true; try {{ history.pushState({{ tour: 1 }}, ""); }} catch (e) {{}} }}
  var plans = td.querySelectorAll(".plan"), pts = tp.querySelectorAll("i");
  if (tio) tio.disconnect();
  tio = new IntersectionObserver(function (es) {{
   es.forEach(function (e) {{
    if (e.isIntersecting) {{
     e.target.classList.add("on");
     var n = Array.prototype.indexOf.call(plans, e.target);
     pts.forEach(function (p, j) {{ p.classList.toggle("on", j === n); }});
     ts.style.opacity = n === 0 ? 1 : 0;
    }}
   }});
  }}, {{ root: td, threshold: .55 }});
  plans.forEach(function (p, j) {{ tio.observe(p); var im = p.querySelector("img"); if (im) im.onerror = function () {{ p.remove(); if (pts[j]) pts[j].remove(); }}; }});
  td.querySelector("[data-pedir]").addEventListener("click", function (ev) {{ ev.preventDefault(); fermer(); f.bien.value = String(k + 1); setTimeout(function () {{ $("#visita").scrollIntoView({{ behavior: "smooth" }}); }}, 260); }});
  $("#tour-x").focus();
 }}
 function cacher() {{ tour.hidden = true; document.body.style.overflow = ""; ouvert = false; if (tio) tio.disconnect(); td.innerHTML = ""; }}
 function fermer() {{ if (!ouvert) return; cacher(); try {{ history.back(); }} catch (e) {{}} }}
 try {{ history.scrollRestoration = "manual"; }} catch (e) {{}}
 addEventListener("popstate", function () {{ if (ouvert) cacher(); }});
 $("#tour-x").onclick = fermer;
 addEventListener("keydown", function (e) {{ if (e.key === "Escape") fermer(); }});
 document.querySelectorAll("[data-tour]").forEach(function (x) {{ x.onclick = function () {{ ouvrir(+x.dataset.tour); }}; }});

 /* « Visitar » sur un bien : il est présélectionné dans le formulaire */
 document.querySelectorAll("[data-bien]").forEach(function (a) {{ a.addEventListener("click", function () {{ f.bien.value = String(+a.dataset.bien + 1); }}); }});

 function iso(d) {{ return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); }}
 f.date.min = iso(new Date());

 f.onsubmit = async function (ev) {{
  ev.preventDefault();
  var err = $("#err"); err.style.display = "none";
  var manque = [f.nom, f.tel].filter(function (x) {{ return !x.value.trim(); }});
  manque.forEach(function (x) {{ x.style.borderBottomColor = "#9b2c2c"; }});
  if (manque.length) {{ err.textContent = TX.manque[li()]; err.style.display = "block"; manque[0].focus(); return; }}
  var projet = TX.proj[0][+f.projet.value] || TX.proj[0][0];
  var ex = [];
  if (f.bien.value) ex.push("Propiedad: " + BIENS[+f.bien.value - 1][0]);
  if (f.budget.value) ex.push("Presupuesto: " + TX.budg[0][+f.budget.value]);
  if (f.note.value.trim()) ex.push(f.note.value.trim());
  ex.push("idioma del cliente: " + H.lang.toUpperCase());
  try {{
   await KPStore.demande({{ genre: "rdv", date: f.date.value || "", heure: "", personnes: "", prestation: projet,
     nom: f.nom.value.trim(), tel: f.tel.value.trim(), email: f.email.value.trim(), note: ex.join(" — ") }});
   var box = document.createElement("div"); box.className = "merci";
   box.innerHTML = "<h3>" + trois(TX.ok_t) + "</h3><p>" + trois(TX.ok_p) + "</p>";
   f.replaceWith(box);
  }} catch (e) {{ err.textContent = TX.err[li()]; err.style.display = "block"; }}
 }};

 KPStore.publique().then(function (p) {{
  var s = p.site || {{}}, st = $(".strip");
  if (s.ferme) st.insertAdjacentHTML("beforebegin", '<div class="annonce ferme">' + esc(s.ferme_msg || "Oficina cerrada · Office closed · Bureau fermé") + "</div>");
  else if (s.annonce) st.insertAdjacentHTML("beforebegin", '<div class="annonce"><span lang="es">' + esc(s.annonce) + '</span><span lang="en">' + esc(s.annonce_en || s.annonce) + '</span><span lang="fr">' + esc(s.annonce) + "</span></div>");
 }}).catch(function () {{}});

 var tete = $("#tete"), appel = $("#appel");
 function defile() {{ var y = scrollY; tete.classList.toggle("bas", y > 40); appel.classList.toggle("on", y > 520); }}
 addEventListener("scroll", defile, {{ passive: true }}); defile();

 var cibles = document.querySelectorAll("[data-rv]");
 if ("IntersectionObserver" in window) {{
  var io = new IntersectionObserver(function (es) {{ es.forEach(function (e) {{ if (e.isIntersecting) {{ e.target.classList.add("in"); io.unobserve(e.target); }} }}); }}, {{ rootMargin: "0px 0px -6% 0px" }});
  cibles.forEach(function (c) {{ io.observe(c); }});
 }} else cibles.forEach(function (c) {{ c.classList.add("in"); }});
 /* Filet de sécurité : si un navigateur ne déclenche pas l'apparition, tout s'affiche après 2,5 s */
 setTimeout(function () {{ cibles.forEach(function (c) {{ c.classList.add("in"); }}); }}, 2500);

 var l; try {{ l = localStorage.getItem(cle); }} catch (e) {{}}
 if (LG.indexOf(l) < 0) {{ var nv = (navigator.language || "es").slice(0, 2); l = LG.indexOf(nv) >= 0 ? nv : "es"; }}
 choisir(l);
}})();
</script>
</body>
</html>
"""
