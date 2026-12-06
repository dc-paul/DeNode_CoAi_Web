# Archief: nalees-interface (controlebalk) — van de site gehaald op 6/12/2026

Paul, 6/12/2026 20:54 (antwoord t1172s6514): «Ja, haal /_controle/ en de controlebalk van de live site (wissen mag)».

Deze map staat bewust **buiten `static/`**: niets hiervan wordt gepubliceerd. Het zijn de 7 bestanden die tot 6/12/2026
op `/_controle/` stonden (byte-gelijk aan live, staging en `main` vóór PR "controlebalk van de site"):

- `balk.js`, `balk.css` — de grijze nalees-balk (toonde zich alleen op staging, localhost of met `?controle`)
- `handleiding.html` — uitleg voor wie naleest
- `leeslijst.json` — nalees-status per pagina (154 per taal; 1 goedgekeurd)
- `overige-{nl,fr,en}.html` — menu-, knop- en footerteksten met goedkeurknoppen

Op elke pagina stond daarnaast één regel vlak vóór de footer-scripts:

    <div id="dn-ctl" hidden data-sleutel="<taal>/<type>/<slug>" data-hash="<10 tekens>"></div><script src="/_controle/balk.js" defer></script>

De bron in de vault: `tools/controle.mjs` (maakt balk, leeslijst en overige-pagina's) en `content/_controle/register.json`.

## Terugzetten — alleen op staging, nooit op www.denode.be

1. Branch maken; de 7 bestanden naar `static/_controle/` kopiëren **in een aparte staging-only branch**.
2. Met de vault-tool (`tools/controle.mjs`) de regel per pagina opnieuw laten genereren, of hem met de hand toevoegen.
3. Deployen naar **staging alleen**, met de hand: `deploy.yml` via "Run workflow" op die branch met `doel=staging`
   (de inhoudscontrole blokkeert dit, dus tijdelijk overslaan kan alleen met Pauls ja).
4. Nooit naar `main` mergen: de poortwachter (`stramien-guard.mjs lint`) weigert `id="dn-ctl"` en `/_controle/` op productie.
