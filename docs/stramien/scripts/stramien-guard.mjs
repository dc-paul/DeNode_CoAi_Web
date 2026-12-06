#!/usr/bin/env node
// stramien-guard.mjs — ACTIEF sinds 6/12/2026 (DeNode-website, stramien wijzigen en publiceren)
//
//   node stramien-guard.mjs drift <basis-url> <map> [--negeer prefix ...]
//       Vergelijkt elk tekstbestand (html/css/js/json/xml/txt/ics) en elk beeld uit <map> met wat
//       <basis-url> serveert. Exit 1 bij één afwijking: dan deployde iemand buiten het stramien,
//       of is de vorige publicatie niet volledig. Altijd negeren: assets/ig/ (Instagram-Action).
//   node stramien-guard.mjs lint <map>
//       Weigert (exit 1): interne notities (waakhond), "Collect" in de navigatie.
//       Waarschuwt (exit 0): huisstijlpunten die Paul vastlegde, en de BEKENDE BASELINE-UITZONDERING
//       controlebalk (id="dn-ctl") + map /_controle/ (stond al live op 6/12/2026; Paul besliste
//       nog niet over verwijderen). Zodra Paul beslist: naar WEIGER verplaatsen.
//
// Geen afhankelijkheden; Node 18+ (fetch). Leest alleen, schrijft niets.
import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";

const [, , modus, ...args] = process.argv;
const lijst = (dir) => {
  const uit = [];
  (function rec(d) {
    for (const e of fs.readdirSync(d, { withFileTypes: true })) {
      if (e.name.startsWith(".")) continue;
      const p = path.join(d, e.name);
      e.isDirectory() ? rec(p) : uit.push(path.relative(dir, p).split(path.sep).join("/"));
    }
  })(dir);
  return uit.sort();
};
const md5 = (b) => crypto.createHash("md5").update(b).digest("hex");

async function drift(basis, dir, negeer) {
  const alles = lijst(dir).filter((p) => !negeer.some((n) => p.startsWith(n)));
  const teCheck = alles.filter((p) => !/\.(mp4|mov|webm|zip|pdf|woff2?)$/i.test(p)); // grote binaire bestanden: niet ophalen
  const fouten = [];
  let i = 0;
  async function werker() {
    while (i < teCheck.length) {
      const p = teCheck[i++];
      const url = `${basis.replace(/\/$/, "")}/${p.split("/").map(encodeURIComponent).join("/")}`;
      try {
        const r = await fetch(url, { headers: { "cache-control": "no-cache" } });
        if (!r.ok) { fouten.push(`${p}: HTTP ${r.status}`); continue; }
        const live = Buffer.from(await r.arrayBuffer());
        if (md5(live) !== md5(fs.readFileSync(path.join(dir, p)))) fouten.push(`${p}: inhoud verschilt`);
      } catch (e) { fouten.push(`${p}: ${e.message}`); }
    }
  }
  await Promise.all(Array.from({ length: 8 }, werker));
  console.log(`drift-controle ${basis}: ${teCheck.length} bestanden vergeleken, ${fouten.length} afwijkingen`);
  if (fouten.length) {
    for (const f of fouten.slice(0, 50)) console.log("  ✗ " + f);
    console.log("⛔ Productie wijkt af van de laatst gepubliceerde versie. Niet deployen: eerst uitzoeken wie/wat buiten het stramien publiceerde en dat via een PR in main opnemen.");
    process.exit(1);
  }
}

function lint(dir) {
  const WEIGER = [
    [/\[!(question|info|important)|Aanname \(|confidence:|Paul-(aanlevering|bevestiging|instructie|go)|Memex|_niet-publiceren|NEVER SEND|vertaal-content\.mjs/, "interne notitie (publicatie-waakhond)"],
    [/<li><a href="[^"]*shop\.html">Collect<\/a><\/li>/, "menu-item 'Collect' (sinds 29/10/2026: Edities/Éditions/Editions)"],
  ];
  // Bekende baseline-uitzondering (6/12/2026): waarschuwen, niet blokkeren.
  const BASELINE = [
    [/id="dn-ctl"/, "BASELINE-UITZONDERING controlebalk-element (Paul 15/9/2026: hoort niet op www.denode.be; beslissing verwijderen open)"],
    [/\/_controle\//, "BASELINE-UITZONDERING verwijzing naar /_controle/"],
  ];
  const WAARSCHUW = [
    [/\bGanda\b|\bGANDA\b|G\.A\.N\.D\.A/, "schrijfwijze G.AN.D.A."],
    [/\b\d{1,2}u\d{2}\b/, "tijd als 19u30 (huisstijl: 19:30u)"],
    [/\b\d{1,2}(:\d{2})?\s?(am|pm)\b/i, "am/pm (huisstijl: 24-uursnotatie)"],
    [/href="https?:\/\/denode\.be/, "link zonder www (huisstijl: www.denode.be)"],
    [/€\s?\d/, "prijs als '€ N' (huisstijl: 'N EUR (btw incl.)') — te bevestigen door Paul"],
    [/[a-z] Curator\b/, "'Curator' midden in een zin (huisstijl: curator)"],
  ];
  const fouten = [], waarsch = new Map();
  for (const p of lijst(dir)) {
    if (p.startsWith("_controle/")) { waarsch.set("BASELINE-UITZONDERING map /_controle/ (bestanden)", (waarsch.get("BASELINE-UITZONDERING map /_controle/ (bestanden)") || 0) + 1); continue; }
    if (!/\.(html|json|xml|ics|txt)$/.test(p) || p.startsWith("assets/ig/")) continue;
    const ruw = fs.readFileSync(path.join(dir, p), "utf8");
    for (const [re, why] of BASELINE) if (re.test(ruw)) waarsch.set(why, (waarsch.get(why) || 0) + 1);
    const t = ruw.replace(/<style>[\s\S]*?<\/style>/g, "").replace(/<script[\s\S]*?<\/script>/g, "");
    for (const [re, why] of WEIGER) if (re.test(t)) fouten.push(`${p}: ${why}`);
    for (const [re, why] of WAARSCHUW) if (re.test(t)) waarsch.set(why, (waarsch.get(why) || 0) + 1);
  }
  for (const [why, n] of waarsch) console.log(`  ⚠ ${why}: ${n} bestanden`);
  if (fouten.length) {
    for (const f of fouten.slice(0, 50)) console.log("  ✗ " + f);
    console.log(`⛔ ${fouten.length} blokkerende punten — niet deployen.`);
    process.exit(1);
  }
  console.log("inhoudscontrole: geen blokkerende punten");
}

if (modus === "drift") {
  const [basis, dir, ...rest] = args;
  const negeer = ["assets/ig/", "serve.json"];
  for (let k = 0; k < rest.length; k++) if (rest[k] === "--negeer" && rest[k + 1]) negeer.push(rest[++k]);
  await drift(basis, dir, negeer);
} else if (modus === "lint") {
  lint(args[0]);
} else {
  console.log("gebruik: stramien-guard.mjs drift <basis-url> <map> [--negeer prefix] | lint <map>");
  process.exit(2);
}
