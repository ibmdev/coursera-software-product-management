# Construire le portail local

Depuis la racine, lancer python scripts/build_portal.py pour régénérer les vues et python scripts/build_portal.py --check pour vérifier qu’elles correspondent aux sources. Python 3 suffit pour cette étape. Pour le contrôle complet, lancer python scripts/validate.py avec PyYAML et Node.js disponibles. Le contrôle vérifie la copie initiale, les liens locaux, les syntaxes et les identifiants. Il n’exécute pas Claude Code.

Le générateur lit le [catalogue](portal/catalogue.json), les tables Markdown du registre, du glossaire et du suivi, ainsi que le prompt canonique CASE-001. Le cours HTML contient le texte complet de COURS.md et les schémas et mises en situation du gabarit visuel. Le sommaire est généré depuis les titres du cours. EXERCICES.html et CORRIGES.html reprennent l’intégralité de leurs sources Markdown. Les corrigés ont leur propre page pour laisser les énoncés accessibles seuls. La feuille de style et les scripts sont intégrés aux fichiers générés. Les pages se lisent sans serveur ni réseau.

Les anciens tableaux de bord sont conservés aux chemins d’origine pour la [récupération des exports](../docs/MIGRATION.md). La vue de suivi générée depuis le plan est la vue active.

Les trois TP sont générés depuis leurs fichiers Markdown. Les commandes et les prompts disposent d’un bouton de copie. Si le navigateur refuse l’accès au presse-papiers, le bouton sélectionne le texte pour permettre la copie au clavier.
