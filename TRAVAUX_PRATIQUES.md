# Travaux pratiques avec Claude Code

Tous les TP se réalisent **dans Claude Code**, avec les skills Matt Pocock et les skills SPM du laboratoire. Il n'y a ni exercice papier ni QCM : tu pratiques en pilotant les skills, en jugeant leurs sorties à partir du cours, et en prenant les décisions produit. Méthode : [méthodologie](docs/METHODOLOGIE_APPRENTISSAGE.md). Suivi et reprise : /spm-learning status, /spm-learning resume.

## Avant de commencer

| Espace | Skills chargés | Configuration | Préparation |
| --- | --- | --- | --- |
| projects/taskmanagerai | Matt Pocock (f72828b) + spm-product-vision | C | python scripts/setup_workspace.py projects/taskmanagerai |
| sandbox | Matt Pocock uniquement | B, référence | Aucune, déjà installé |
| Racine du laboratoire | spm-learning, coursera-to-skills | Pilotage | Aucune |

Relis le cours correspondant avant chaque TP : [L01](knowledge/C1-introduction/module-01/lesson-01/COURS.html), [L02](knowledge/C1-introduction/module-01/lesson-02/COURS.html), [L03](knowledge/C1-introduction/module-01/lesson-03/COURS.html). La leçon [L04](knowledge/C1-introduction/module-01/lesson-04/COURS.html) n'a pas de TP.

## Parcours recommandé — C1, module 1

| Ordre | TP | Skills | Ce que tu pratiques |
| --- | --- | --- | --- |
| 1 | [TP-PRJ-01 — TaskManagerAI : cadrer le besoin](projects/taskmanagerai/tp/TP-PRJ-01/ENONCE.md) | setup-matt-pocock-skills, grill-me, domain-modeling, spm-product-vision, grill-with-docs, spm-learning | Piloter une chaîne de skills, de la demande client à la vision produit. TP principal. |
| 2 | [CASE-001 — Entretien de référence](training/C1-introduction/module-01/lesson-01/TP/TP-01-MATT-POCOCK.md) | grill-with-docs (configuration B) | Jouer le commanditaire et conserver une référence Matt Pocock. |
| 3 | [CASE-002 — Éprouver spm-product-vision](training/C1-introduction/module-01/lesson-01/TP/TP-02-SPM.md) | spm-product-vision seul | Évaluer notre prototype selon les critères PV-001 à PV-010. |
| 4 | [CASE-003 — Comparer B et C](training/C1-introduction/module-01/lesson-01/TP/TP-03-INTEGRATION.md) | grill-with-docs, puis spm-product-vision | Mesurer la valeur ajoutée du framework sur un même entretien. |

## TP complémentaires — portail de demandes d'intervention

| TP | Skills | Ce que tu pratiques |
| --- | --- | --- |
| [L03-TP01 — Clarifier une demande de rappels](training/C1-introduction/module-01/lesson-03/TP/TP-01-MATT-POCOCK.md) | grill-with-docs | Distinguer observation, hypothèse et suggestion ; adapter le message au public. |
| [L03-TP02 — Proposer un essai](training/C1-introduction/module-01/lesson-03/TP/TP-02-SPM.md) | spm-product-vision | Relier valeur métier et observation avant de promettre une fonctionnalité. |
| [L03-TP03 — Comparer deux propositions](training/C1-introduction/module-01/lesson-03/TP/TP-03-INTEGRATION.md) | grill-with-docs, spm-product-vision | Choisir la note qui prépare le mieux une exigence testable. |
| [L02-TP01 — Préparer une démonstration](training/C1-introduction/module-01/lesson-02/TP/TP-01-MATT-POCOCK.md) | grill-with-docs | Rendre visibles le parcours démontrable et les dépendances. |
| [L02-TP02 — Ce que la démonstration doit prouver](training/C1-introduction/module-01/lesson-02/TP/TP-02-SPM.md) | spm-product-vision | Distinguer test du système et essai utilisateur. |
| [L02-TP03 — Comparer deux comptes rendus](training/C1-introduction/module-01/lesson-02/TP/TP-03-INTEGRATION.md) | grill-with-docs, spm-product-vision | Comparer les synthèses B et C. |

## TP à venir

| TP | Skills prévus | Condition de démarrage |
| --- | --- | --- |
| TP-PRJ-02 — TaskManagerAI : exigences, user stories, critères d'acceptation | grill-with-docs, to-spec | Intégration du cours C3 Client Needs and Software Requirements (transcriptions à fournir). |
| TP-PRJ-03 — TaskManagerAI : spécification et découpage | to-spec, to-tickets | TP-PRJ-02 terminé. |
| TP-PRJ-04 — TaskManagerAI : premier incrément testé | tdd, implement, code-review | Spécification validée ; espace isolé du dépôt parent, car implement prévoit des commits. |

Les corrigés sont toujours dans un dossier séparé (reference/ ou la grille du protocole) et ne s'ouvrent qu'après ta tentative.
