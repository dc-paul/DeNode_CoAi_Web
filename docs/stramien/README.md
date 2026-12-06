# Stramien wijzigen en publiceren (ACTIEF sinds 6 december 2026)

Akkoord Paul: t1168u (stramien goedgekeurd), t1171u (Paul gaat zelf niet in GitHub; hij vraagt alles in de chat aan de bot).

Volledige uitleg (NL, stap voor stap): Memex
`Outputs/Projects/DeNode New Collaborative AI Website/STRAMIEN — wijzigen en publiceren (voorstel 2026-12-06).md` (bestandsnaam behouden voor de links; inhoud = actieve werkwijze).

Kort:
1. Eén bron: `main` van deze repo (`static/`). De laatste tag `live-*` = wat op www.denode.be staat.
2. Elke wijziging via een branch + pull request, NL/FR/EN samen, met een regel in `CHANGELOG-site.md`. Daarna ook in de vault-bron (`content/`, `content/_vast/`).
3. Merge naar `main` → `.github/workflows/deploy.yml` controleert (wijzigingslog, inhoud, drift) en zet het **automatisch op staging**. Nooit automatisch op productie.
4. De bot toont Paul staging (screenshots desktop + mobiel) en vraagt in de chat: "mag dit live?".
5. Pas na Pauls uitdrukkelijke OK in de chat start de bot dezelfde workflow handmatig met `doel=productie` en `akkoord=<referentie naar Pauls bericht>`. Paul hoeft nooit zelf in GitHub.
6. Die run controleert dat staging exact deze versie toont en dat productie nog gelijk is aan de laatste `live-*`-tag, deployt (alleen gewijzigde bestanden), controleert productie == main en zet een nieuwe tag `live-JJJJMMDDTHHMMZ` met het akkoord erin.
7. Wijkt productie af van de laatste `live-*`-tag (iemand deployde buiten het stramien), dan stopt elke deploy.
8. Nooit: `juno hosting prune`/`--clear`, `deploy*.sh`, `rsync --delete` naar de site, force-push, lokale deploys vanaf een laptop. De Instagram-cron publiceert alleen `static/assets/ig/`.

Bekende baseline-uitzondering: de verborgen controlebalk (`id="dn-ctl"`, 453 pagina's) en `static/_controle/` (7 bestanden)
stonden op 6/12/2026 al live. De guard waarschuwt erover maar blokkeert niet, tot Paul over verwijderen beslist.

Bestanden:
- `.github/workflows/deploy.yml` — main → staging; productie via workflow_dispatch met akkoord; tag `live-*`.
- `.github/workflows/instagram-feed.yml` — feed elke 8 u, deployt alleen `assets/ig/`.
- `scripts/stramien-guard.mjs` — drift-controle (`drift`) en inhoudscontrole (`lint`).
- `.github/pull_request_template.md` — checklist per wijziging.
- `CHANGELOG-site.md` — wijzigingslog.
