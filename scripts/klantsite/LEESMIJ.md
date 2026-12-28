# Mijn site: klanten passen zelf hun website aan

Klant: toolmatch.nl/mijn-site/ (EN: /en/my-site/). Inloggen met een link per mail, klikken op een tekst of foto of in gewone taal typen wat er anders moet, en online zetten. Uitproberen zonder inloggen: /mijn-site/#proef en /en/my-site/#demo.

## Hoe het werkt
- De klantsite staat op Cloudflare Pages. `maak_bewerkbaar.py` geeft elke tekst en foto een kenmerk en legt `_worker.js` erbij.
- Aanpassingen staan in D1 `mijnsite` (tabel `site`, kolom `live`). `_worker.js` zet ze bij elk bezoek in de pagina, ook in de schema.org-gegevens en de bellink. Valt de worker weg, dan blijft de site gewoon werken.
- Worker `tm-mijnsite` (scripts/workers/tm-mijnsite.js) doet inloggen, controleren, opslaan, foto's en de invoerbalk.
- Wat niet kan: menu, formulier, kleuren, nieuwe pagina's of blokken. Dat mailt de klant en doen wij.

## Nieuwe klant
1. Site bouwen (websitemaker-straat, `maak-site.mjs`), dan `python3 scripts/klantsite/maak_bewerkbaar.py <map> <slug>`.
2. Online zetten met `bundel.mjs` en `deploy-sjabloon.js` uit de straat. Die koppelt het Pages-project aan de worker (binding `MIJN`).
3. Rij in D1 `mijnsite`: `INSERT INTO site (slug, naam, email, url, basis, taal, sinds) VALUES ('<slug>', '<naam>', '<mail van de klant, kleine letters>', 'https://www.domein.nl/', 'https://<slug>.pages.dev', 'nl', '<datum>')`.
4. Controleren: tekst aanpassen, op de site kijken, terugzetten.

## Bediening
- Eerst goedkeuren: `UPDATE site SET goedkeuren = 1 WHERE slug = '<slug>'`. De klant ziet dan "Verstuur ter goedkeuring" en ToolMatch krijgt een mail met de knop "Bekijk en keur goed".
- Standaard (0) staat een aanpassing direct online en krijgt info@toolmatch.nl een mail met een knop om hem terug te zetten.
- Klant weg: `UPDATE site SET actief = 0`. De site zelf gaat apart offline.
- Site opnieuw bouwen kan: aanpassingen blijven staan zolang de oorspronkelijke tekst hetzelfde is. Is die veranderd, dan geldt de nieuwe tekst.

## Testen
`node scripts/klantsite/test.mjs` (zie bovenin dat bestand). Testsite: groenhof-test.pages.dev, inloggen met info@toolmatch.nl.
Pagina's en voorbeeldsite opnieuw maken: `python3 scripts/klantsite/mijnsite_pagina.py`, daarna `python3 scripts/schil.py`.
