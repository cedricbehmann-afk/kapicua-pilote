// Régénère lib/encargalo-catalog.js à partir des packs et de « Notre sélection » de public/encargalo/index.html.
// À relancer après chaque changement de prix : node scripts/catalogue-encargalo.js
// Un article du catalogue (même lien, même prix) se paie tout de suite ; tout le reste attend la confirmation du prix.
const fs = require("fs"), path = require("path");
const root = path.join(__dirname, "..");
const html = fs.readFileSync(path.join(root, "public/encargalo/index.html"), "utf8");
const packs = new Function("PX", "return " + html.match(/const PACKS = (\[[\s\S]*?\n  \]);/)[1])("pexels:");
const items = new Function("U", "return " + html.match(/const items = (\[[\s\S]*?\n  \]);/)[1])(() => "");
const AZ = (q) => "https://www.amazon.com/s?k=" + encodeURIComponent(q);
const cat = {};
for (const p of packs) for (const it of p.it) cat[AZ(it[2])] = { price: it[1], lb: Math.round(p.lb / p.it.length * 10) / 10 };
for (const it of items) if (it.url) cat[it.url] = { price: it.p, lb: it.lb };
const out = "// Généré par scripts/catalogue-encargalo.js — ne pas modifier à la main.\nexport const CATALOG = " + JSON.stringify(cat, null, 1) + ";\n";
fs.writeFileSync(path.join(root, "lib/encargalo-catalog.js"), out);
console.log(Object.keys(cat).length + " articles au catalogue");
