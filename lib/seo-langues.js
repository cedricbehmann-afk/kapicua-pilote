// Une adresse par langue pour Google : /offre/en/, /encargalo/fr/, /conciergerie/es/…
// La page reste unique (public/<page>/index.html) : seul l'en-tête change selon l'adresse,
// donc rien à regénérer quand on modifie la page.
const SITE = "https://kapicua.company";
export const PAGES = {
  "/offre/": {
    base: "fr",
    og: { fr: "fr_FR", en: "en_US", es: "es_ES", pt: "pt_PT", it: "it_IT", de: "de_DE" },
    meta: {
      en: ["Website design in St Barts and the Caribbean · Kapicua", "Websites for shops, restaurants and tradespeople in St Barts and the Caribbean: bookings, orders and customers in one place. Free pilot site before you decide."],
      es: ["Páginas web para negocios en el Caribe y RD · Kapicua", "Creación de páginas web para comercios, restaurantes y servicios: reservas, pedidos y clientes en un solo lugar. Sitio piloto gratis antes de decidir."],
      pt: ["Criação de sites para empresas · Kapicua", "Sites para lojas, restaurantes e serviços: reservas, encomendas e clientes num só lugar. Site piloto gratuito antes de decidir."],
      it: ["Creazione di siti web per aziende · Kapicua", "Siti web per negozi, ristoranti e servizi: prenotazioni, ordini e clienti in un unico posto. Sito pilota gratuito prima di decidere."],
      de: ["Websites für Unternehmen · Kapicua", "Websites für Geschäfte, Restaurants und Dienstleister: Buchungen, Bestellungen und Kunden an einem Ort. Kostenlose Pilot-Website vor der Entscheidung."],
    },
  },
  "/encargalo/": {
    base: "es",
    og: { es: "es_DO", fr: "fr_FR", en: "en_US" },
    meta: {
      fr: ["Acheter aux États-Unis, livré en République dominicaine · Encárgalo", "Amazon, SHEIN et les boutiques américaines, livrés partout en République dominicaine. Un seul prix en pesos, tout compris, sans casier ni carte internationale."],
      en: ["Shop in the US, delivered in the Dominican Republic · Encárgalo", "Amazon, SHEIN and US stores delivered anywhere in the Dominican Republic. One all-inclusive price in pesos, no PO box, no international card."],
    },
  },
  "/conciergerie/": {
    base: "en",
    og: { en: "en_US", fr: "fr_FR", es: "es_DO" },
    meta: {
      fr: ["Conciergerie de luxe en République dominicaine · Kapicua", "Conciergerie privée pour villas à Casa de Campo, Cap Cana, Punta Cana et Las Terrenas : accueil à l'aéroport, chauffeurs, chef, yacht, séjour organisé de A à Z."],
      es: ["Conserjería de lujo en República Dominicana · Kapicua", "Conserjería privada para villas en Casa de Campo, Cap Cana, Punta Cana y Las Terrenas: recibimiento en el aeropuerto, choferes, chef, yate y estancia organizada."],
    },
  },
};

// Renvoie { page, langue, dossier } si le chemin est une adresse de langue, sinon null.
export function adresseLangue(chemin) {
  const m = chemin.match(/^(\/[a-z]+\/)([a-z]{2})(\/?)$/);
  const p = m && PAGES[m[1]];
  if (!p || !p.meta[m[2]]) return null;
  return { page: m[1], langue: m[2], complet: m[3] === "/" };
}

export function traduireEntete(reponse, page, langue) {
  const p = PAGES[page], [titre, desc] = p.meta[langue], adresse = SITE + page + langue + "/";
  const contenu = (v) => ({ element(e) { e.setAttribute("content", v); } });
  return new HTMLRewriter()
    .on("html", { element(e) { e.setAttribute("lang", langue); } })
    .on("head > title", { element(e) { e.setInnerContent(titre); } })
    .on('meta[name="description"]', contenu(desc))
    .on('meta[property="og:title"]', contenu(titre))
    .on('meta[property="og:description"]', contenu(desc))
    .on('meta[property="og:url"]', contenu(adresse))
    .on('meta[property="og:locale"]', contenu(p.og[langue]))
    .on('link[rel="canonical"]', { element(e) { e.setAttribute("href", adresse); } })
    .transform(reponse);
}
