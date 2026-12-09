# Wijzigingslog www.denode.be

Eén regel per wijziging die live gaat (nieuwste bovenaan): datum, wat, pagina's, PR/commit, Juno-change(s), akkoord.
Afgeleid van GitHub main; de Memex (DEPLOY-notitie, "Wijzigingslog site") volgt.

- 2026-12-09 · Correcties Marian Decroos (mail 9/12/2026 13:03) op de auteurspagina Freddy Decreus: 'richtte … op' → 'doceerde … (o.a. de cursus Ritueel Theater) voor de vakgroep'; 'Zijn recente monografie' → 'Zijn monografie' met titel zonder aanhalingstekens (cursief); 'Dionysos!' → 'Dionysos.'; 'zijn tevens gesteund op' → 'steunen ook op'; 'naar voor schoof' → 'naar voren schoof'. FR/EN: zelfde inhoudelijke wijzigingen (doceren i.p.v. oprichten, 'recent' weg, uitroepteken weg, titel cursief) · {nl,fr,en}/kunstenaar/freddy-decreus.html + {nl,fr,en}/zoek-index.json · PR Decreus-Marian · staging na merge; productie na Pauls OK in de chat · Paul t1180u
- 2026-12-06 · Homepage Vestiges-blok: 'via onze shop' → 'via de shop' (NL), 'dans notre boutique' → 'dans la boutique' (FR), 'in our shop' → 'in the shop' (EN); daarnaast op staging de 7 `/_controle/`-bestanden gewist met `juno hosting clear -f` per bestand (geen prune) · {nl,fr,en}/index.html · PR via-de-shop · Paul t1173u (6/12/2026 21:56)
- 2026-12-06 · Productie (aanvulling): huisstijl live als prod change #558 (21:02, run 47694490305, tag live-20261206T2003Z = c5b7b261); nalees-interface weg als prod change #559 (21:32, run 47697630539, tag live-20261206T2034Z = c9ea6f42) + 7 `/_controle/`-bestanden gewist op productie (21:38) · Paul t1172s6514 (6/12/2026 20:54)
- 2026-12-06 · Nalees-interface van de site: verborgen controlebalk-regel weg uit 453 pagina's, `static/_controle/` (7 bestanden) verplaatst naar `archief/controle-20261206/` (niet gepubliceerd; terugzetten alleen op staging, zie README daar); op productie de 7 bestanden gewist met `juno hosting clear -f` per bestand (geen prune); guard blokkeert controlebalk en /_controle/ voortaan · PR controlebalk · Paul t1172s6514 (6/12/2026 20:54)
- 2026-12-06 · Huisstijl live verbeterd (eerste wijziging via het stramien): Ganda → G.AN.D.A.; NL-tijden 19u30 → 19:30u; EN am/pm → 24-uursnotatie; 'Over de/About the Curator' → curator (feitenvak-labels en functietitels ongemoeid); webshopprijzen '€ 39' → '39 EUR (btw incl.)' / '(TVA incl.)' / '(VAT incl.)', verzendkosten en deelname-/presentatieprijzen als 'N EUR' · 123 bestanden NL/FR/EN (pagina's + zoek-index) · PR fix/huisstijl-2026-12-06 · staging na merge; productie na Pauls OK in de chat · Paul t1168u (antwoord t1168s6500)
- 2026-12-06 · Stramien actief: deploy.yml (main → staging; productie alleen na Pauls OK in de chat), Instagram-feed alleen assets/ig, prune-stap uit deploy-staging.yml, baseline-tag live-20261206-baseline = 85c7b656 · geen sitewijziging · Paul t1168u, t1171u
- 2026-12-06 · G.AN.D.A.-kaart op de homepage: zin "G.AN.D.A. is afgelopen, maar de galerie blijft open." in de agendakaart, balk weg (NL/FR/EN) · {nl,fr,en}/index.html · 85c7b656 · prod #557, staging #209 · Paul t1166u
- 2026-12-06 · G.AN.D.A.-terugblik met AVS-reportage (Rambla-speler, poster Hilde Van Canneyt) + tijdelijke homepagebalk · {nl,fr,en}/event/ganda-2026.html, {nl,fr,en}/index.html, 2 beelden · 62f0ebbd · prod #556, staging #208 · Paul t1165u
- 2026-12-02 · Marian-ronde: lichtere achtergrond sitewide, Hilde Van Canneyt terug in Team, allesgut-persbericht gearchiveerd · PR #16 (cf78a8ad) · Paul t1077u
- 2026-11-30 · Vestiges in verleden tijd + foto's + homepage-carrousel 6s · files-only prod #544 · PR #15 (65de023a) · Paul 30/11
- 2026-11-26 · Correcties Marian Decroos: artikelkoppen met auteursregel, credits "© naam", carrouseltab 17px, Prof. Em. Freddy Decreus · a9af37bc · Paul t945u/t947u/t975u
- 2026-11-22 · Teampagina Mieke Van Loo (NL/FR/EN), medestichter · PR #12, #13
- 2026-11-20 · Marian 20/11: ai-universe-link, uitleg agenda-abonnement · PR #10
- 2026-11-18 · Open call HTH gesloten; Vestiges volzet + bestel-de-plaat · PR #6–#9
- 2026-11-13–16 · Nieuwsbrief november online (NL/FR/EN) + correcties · meerdere commits [skip ci]
- 2026-11-05 · Marian-correcties + beslissingen Paul; footer zonder straatadres; Marian in medewerkers · 8328822d, c1a731f2, f625d702
- 2026-10-29 · Menu Collect → Edities; mobiel menu = desktop (7 items) · 74eb03fe
- 2026-10-26 · Happy Faces, homepage-dia, vertalingen (LET OP: deze deploy zette de controlebalk op prod) · 177ab515
