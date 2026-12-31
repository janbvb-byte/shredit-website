# ShredIt Website

Startseite, Datenschutzerklärung und Downloads von ShredIt unter https://shredit.waldgefluester.com.

Texte und Aufbau stehen in `gen.py`. `python3 gen.py` schreibt die vier Seiten und `stil.css` neu.
Schrift: Geist (SIL Open Font License, siehe `f/OFL.txt`).

Neue Versionen bringt der Build von ShredIt selbst hierher (Job `website` in `bauen.yml`): Er hängt die Programme an einen
Release dieses Repositorys, legt `updates.json` ab und ruft `gen.py` auf. An `updates.json` erkennen die Apps ab 3.14, dass es
ein Update gibt.

`version.json` und `download/` bleiben auf 3.14 stehen und dürfen nicht weg: Die Apps 3.11 bis 3.13 kennen nur diese
Adressen und kommen so erst auf 3.14 und von dort weiter.
