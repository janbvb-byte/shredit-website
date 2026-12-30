# ShredIt Website

Startseite, Datenschutzerklärung und Downloads von ShredIt unter https://shredit.waldgefluester.com.

Texte und Aufbau stehen in `gen.py`. `python3 gen.py` schreibt die vier Seiten und `stil.css` neu.
Installer und APK liegen in `download/`. Schrift: Geist (SIL Open Font License, siehe `f/OFL.txt`).

Bei jeder neuen Version kommen vier Programme aus dem Release nach `download/` und `version.json` aus demselben Release
neben diese Datei, immer zusammen in einem Commit. An `version.json` erkennen die Apps, dass es ein Update gibt.
