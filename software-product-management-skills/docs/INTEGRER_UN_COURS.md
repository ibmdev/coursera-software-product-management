# Intégrer un cours Coursera — mémo

Résumé opérationnel du [processus d'intégration](PROCESS_INTEGRATION_CONNAISSANCES.md) et de la [méthodologie](METHODOLOGIE_APPRENTISSAGE.md). Une leçon intégrée n'est pas une leçon apprise : elle sert à alimenter un TP dans Claude Code.

## En bref

| Étape | Qui | Action |
| --- | --- | --- |
| 1 | Toi | Déposer la transcription dans Ressources/ |
| 2 | Toi | Lancer /coursera-to-skills avec l'identifiant de la leçon |
| 3 | Claude | Phases 1 à 6, avec un arrêt à chaque point de validation 👤 |
| 4 | Toi | Valider la compréhension, le TP, la décision sur les skills et le diff |
| 5 | Toi | Réaliser le TP enrichi : /spm-learning practice |

## Déposer les sources

Un dossier par leçon. lesson-0N correspond à la leçon X.Y.N de la carte du cours. Une vidéo découpée en A, B, C donne un fichier par partie.

```text
Ressources/
├── C1/module-02/lesson-01/subtitle.txt
├── C1/module-02/lesson-02/subtitle_A.txt   (puis _B, _C)
└── C3/module-01/lesson-01/subtitle.txt
```

Ajouter si possible les **Course Notes** et le **Glossary** du cours (PDF) dans Ressources/<cours>/. Ces sources restent privées et ne sont jamais publiées. **Sans source, rien n'est intégré** : Claude n'invente pas le contenu d'un cours.

## Lancer l'intégration

Depuis la racine du laboratoire :

    Set-Location -LiteralPath 'C:/developpement/coursera/bootcamp-coursera/software-product-management-skills'
    claude

Puis dans Claude Code :

```text
/coursera-to-skills C3-M1-L01
```

Si la session est interrompue, relancer la même commande : la reprise se fait à la dernière phase notée dans INTEGRATION.md, dans le dossier de la leçon.

## Les six phases

| Phase | Ce qui est produit | Point de validation 👤 |
| --- | --- | --- |
| 1. Comprendre | Cours en français fidèle à la transcription. Les ajouts de l'IA sont étiquetés. Identifiants Cx-Kxxx stables. | Tu confirmes que la lecture du cours est juste. |
| 2. Appliquer | Enrichissement d'un TP existant, de préférence sur un projet fil rouge. Nouveau TP seulement si aucun ne convient. Jamais d'exercice ni de QCM. | Tu choisis le TP. |
| 3. Comparer | Lecture des SKILL.md réellement installés (Matt Pocock et SPM). Un skill non lu est noté « couverture non vérifiée ». | — |
| 4. Décider | Une décision justifiée par l'écart constaté (voir le vocabulaire plus bas). | **Tu approuves avant toute création.** |
| 5. Construire | Le composant éventuel, au statut experimental, à éprouver dans un TP. Aucun résultat inventé. | Tu relis le composant. |
| 6. Capitaliser | Suivi, portail et journal mis à jour, puis validations. | Tu examines le diff et les validations. |

## Fichiers mis à jour

| Dossier ou fichier | Contenu |
| --- | --- |
| knowledge/<cours>/<module>/<leçon>/ | COURS.md et COURS.html, KNOWLEDGE.md, SOURCES.md (avec l'empreinte SHA-256 de la transcription), TRACEABILITY.md, INTEGRATION.md |
| knowledge/KNOWLEDGE_REGISTRY.md, GLOSSARY.md | Identifiants stables, termes français et anglais |
| projects/<projet>/tp/ ou training/<cours>/<module>/<leçon>/TP/ | Énoncé du TP ; corrigé dans un dossier reference/ séparé |
| TRAVAUX_PRATIQUES.md | Le TP ajouté au parcours |
| compatibility/matt-pocock.md | Décision de benchmark |
| learning/PROGRESS.yaml | Leçon « integree », TP et compétences visées. L'état de l'apprenant ne change pas. |
| docs/PLAN_DE_TRAVAIL.md, ROADMAP.md, CHANGELOG.md | Avancement, jalons, journal |

## Décider : réutiliser avant de créer

| Décision | Quand |
| --- | --- |
| REUSE | Un skill existant couvre déjà la méthode. |
| COMPOSE | Enchaîner plusieurs skills existants suffit. |
| EXTEND | Compléter un composant SPM (jamais les fichiers Matt Pocock). |
| CREATE | Écart réel, constaté, et récurrent. |
| TEMPLATE | Un modèle de document suffit. |
| SCRIPT | La vérification est déterministe : pas besoin d'un LLM. |
| WORKFLOW | L'enchaînement des étapes change. |
| KNOWLEDGE_ONLY | Connaissance utile sans TP ni outil (ex. leçons 1.1.4 à 1.1.6). |
| DEFER | Pas assez de preuves pour décider. |

La plupart des leçons aboutissent à REUSE, KNOWLEDGE_ONLY ou à l'enrichissement d'un TP.

## Valider

    python scripts/build_portal.py
    python scripts/validate.py
    python scripts/learning_status.py check

**Terminé quand** les trois commandes passent, le TP enrichi figure dans le parcours et tu as validé le diff. Aucun commit sans ton accord.

## Règles à ne jamais oublier

- Ne jamais inventer le contenu d'un cours ni un résultat de test.
- Distinguer ce que dit le cours et ce que propose l'IA.
- Ne pas créer un skill à chaque leçon ; ne jamais modifier les skills Matt Pocock.
- Une compétence passe à « applique_tp » seulement avec un livrable de TP conservé.

## Limite actuelle

Le générateur du portail ne connaît que **C1, module 1**. Pour une leçon du module 2 ou d'un autre cours, les fichiers Markdown fonctionnent, mais la vue HTML demande d'abord d'étendre scripts/build_portal.py. Ce sera fait lors de la première intégration concernée.
