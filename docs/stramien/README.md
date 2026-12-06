# Stramien wijzigen en publiceren (VOORSTEL, 6 december 2026)

Status: **voorstel, niet actief.** Niets in deze map draait. Workflows staan hier als `*.yml.voorstel`
zodat GitHub ze niet uitvoert. Pas na Pauls akkoord worden ze naar `.github/workflows/` verplaatst.

Volledige uitleg (NL, stap voor stap): Memex
`Outputs/Projects/DeNode New Collaborative AI Website/STRAMIEN — wijzigen en publiceren (voorstel 2026-12-06).md`.

Kort:
1. Eén bron: `main` van deze repo (`static/`) is wat op www.denode.be staat.
2. Elke wijziging via een branch + pull request, met een regel in `CHANGELOG-site.md`.
3. Eén deploypad: GitHub Actions. Merge naar `main` → automatisch staging → productie pas na goedkeuring (GitHub Environment `production`, reviewer Paul).
4. Vóór elke deploy controleert `scripts/stramien-guard.mjs` dat productie nog exact gelijk is aan de laatst gepubliceerde commit (laatste tag `live-*`). Wijkt ze af (iemand deployde buiten het stramien), dan stopt de deploy.
5. Geen lokale deploys meer (`denode-*.sh`, files-only, `juno` vanaf een laptop). Noodgreep = dezelfde workflow, handmatig gestart.

Bestanden:
- `deploy.yml.voorstel` — vervangt `.github/workflows/deploy.yml` (staging → goedkeuring → productie → tag `live`).
- `instagram-feed.yml.voorstel` — zelfde guard vóór de 8-uurlijkse feed-deploy.
- `scripts/stramien-guard.mjs` — drift-controle (`drift`) en inhoudscontrole (`lint`).
- `pull_request_template.md.voorstel` — checklist per wijziging.
- `CHANGELOG-site.md` — startversie van het wijzigingslog.
