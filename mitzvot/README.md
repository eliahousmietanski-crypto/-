# Louah HaMitsvot

Calendrier des 613 mitsvot (Rambam) et des mitsvot de nos Sages pour chaque jour de l'année : mitsvot du jour, horaires, paracha, références du Choul'han Aroukh (avec traduction), Michné Torah et Séfer Ha'Hinoukh.

- `index.html` : l'application (calcul et interface), écrite pour être publiée telle quelle comme page Claude.
- `textes/` : les textes du Choul'han Aroukh, du Michné Torah et du Séfer Ha'Hinoukh avec leur traduction, découpés en petits fichiers chargés à la demande (`sNN.json` : références et Rambam ; `hNN.json` : Hinoukh). L'index `TX_META` dans `index.html` indique le fichier de chaque mitsva.
- `tests/verifier.js` : vérifie que, chaque jour et pour chaque réglage, les 613 mitsvot sont toutes classées, et que chaque fichier de textes existe avec la bonne empreinte.
- `tests/hebcal.mjs` : compare le calcul à la bibliothèque de référence Hebcal : dates hébraïques (1950-2100), fêtes, jeûnes, Roch ‘Hodech, ‘Hol HaMoed, Pourim, paracha et Chabbatot particuliers (2024-2035, diaspora et Israël), horaires de toutes les villes (à 5 secondes près). Lancer `cd mitzvot/tests && npm ci && npm test`.
- `outils/empreintes_textes.py` : à relancer après toute modification d'un texte ; met l'empreinte du contenu dans le nom des fichiers de `textes/` et met à jour l'index de la page.
- `pwa/` : la version installable et utilisable hors connexion (manifest, service worker, icônes) et `build.sh`, qui l'assemble dans `_site/`.
- `.github/workflows/mitzvot-pages.yml` : publie la version installable sur GitHub Pages.

## Mettre en ligne sur GitHub Pages

1. Dans le dépôt GitHub : **Settings → Pages → Build and deployment → Source : GitHub Actions**.
2. Dans **Settings → Environments → github-pages**, autoriser la branche de travail (ou fusionner sur la branche par défaut).
3. Relancer le workflow « Louah HaMitsvot (GitHub Pages) » depuis l'onglet **Actions**.
4. Ouvrir l'adresse affichée sur le téléphone, puis « Ajouter à l'écran d'accueil ».

Textes hébreux : Sefaria (Wikisource, domaine public / CC-BY-SA). L'application ne remplace pas l'avis d'un rav.

## Versions hors connexion

`python3 mitzvot/outils/construire_hors_ligne.py` produit, dans `mitzvot/dist/` :

- `Louah-HaMitsvot.html` : un seul fichier (textes et polices compris) qui s'ouvre dans n'importe quel navigateur, sur ordinateur ou téléphone, sans connexion. Il peut s'envoyer par mail.
- `www/` : la page complète, copiée dans `android/app/src/main/assets/www` pour l'application Android.

Application Android (`mitzvot/android`) : `./gradlew -p mitzvot/android assembleRelease`. Elle lit tout dans l'APK, sans connexion. La clé de signature `louah.keystore` est rangée dans le dépôt pour que chaque version s'installe sur la précédente sans perdre les mitsvot cochées.

Le workflow « Louah HaMitsvot (application Android et fichier hors connexion) » vérifie le calcul, puis fournit l'APK et le fichier unique dans l'onglet Actions (artefact `louah-hamitsvot`).

Polices : l'hébreu est écrit en Stam Ashkenaz CLM (écriture du Séfer Torah, projet Culmus, GPL) ; voir `polices/OFL.txt`.
