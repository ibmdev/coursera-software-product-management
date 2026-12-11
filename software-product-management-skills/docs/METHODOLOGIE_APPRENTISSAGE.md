# Méthodologie d'apprentissage pratique

Référence détaillée pour Claude Code et Codex. Les règles permanentes sont résumées dans [AGENTS.md](../AGENTS.md). L'état courant de l'apprenant est dans [learning/PROGRESS.yaml](../learning/PROGRESS.yaml).

## 1. Principes

- **Learning by doing.** Environ 30 % d'acquisition, 70 % de pratique. Repère, pas contrainte.
- **Projet fil rouge** plutôt qu'exemples isolés : [projects/](../projects/README.md).
- **Uniquement des TP dans Claude Code.** Pas d'exercice papier, de QCM ni de questionnaire. Chaque TP fait piloter des skills Matt Pocock et SPM : l'apprenant leur donne les entrées, répond à leurs questions, juge leurs sorties au regard du cours et décide. Les exercices de L01 à L03 sont conservés sous training/ mais retirés du parcours. Parcours : [TRAVAUX_PRATIQUES.md](../TRAVAUX_PRATIQUES.md).
- **Une compétence n'est acquise que par la pratique.** Une synthèse ou un skill généré ne prouve rien sur l'apprenant.
- **Pratiquer avant d'accumuler.** Une compétence étudiée mais non appliquée passe avant l'intégration d'une nouvelle leçon.
- **L'apprenant décide.** Décisions produit, arbitrages, validation des spécifications : Claude propose, l'apprenant tranche.

## 2. Répartition des outils

| Outil | Responsabilité |
|---|---|
| Coursera | Source des connaissances (transcriptions sous `../Ressources/`, privées). |
| ChatGPT | Explications, synthèses, aide à la réflexion, hors dépôt. |
| Codex | Maintenance du framework : portail, scripts, validations, intégration des leçons. |
| Claude Code | Usage des skills, réalisation des TP, conception, expérimentation, mesure, projets fil rouge. |
| Git | Source de vérité des versions. Aucun commit ni push sans accord. |

## 3. Cycle d'une nouvelle connaissance

Piloté par le skill `coursera-to-skills`, qui applique [le processus d'intégration](PROCESS_INTEGRATION_CONNAISSANCES.md).

| Phase | Question | Sortie |
|---|---|---|
| 1. Comprendre | Que dit réellement la source ? | COURS.md, KNOWLEDGE.md, registre. Distinguer cours et compléments IA. |
| 2. Appliquer | Quel TP existant enrichir, ou quel nouveau TP ? | Étape ajoutée au projet fil rouge de préférence. |
| 3. Comparer | Un skill existant couvre-t-il déjà la méthode ? | Ligne dans la [matrice comparative](../compatibility/matt-pocock.md) après lecture des SKILL.md. |
| 4. Construire | Quel composant manque ? | Skill, template, checklist, script, agent ou workflow, justifié par l'écart. |
| 5. Expérimenter | Le composant apporte-t-il quelque chose ? | Exécution sur un TP, preuves sous `evaluations/`. |
| 6. Capitaliser | Qu'a-t-on appris ? | PROGRESS.yaml, registre, traçabilité, matrice, ROADMAP, CHANGELOG. |

Toutes les leçons ne justifient pas un TP ou un skill. Plusieurs leçons peuvent alimenter le même TP.

## 4. Modes pédagogiques

Activés par `/spm-learning <mode>`.

| Mode | But | Comportement attendu de Claude |
|---|---|---|
| LEARN | Comprendre | Expliquer en français avec exemples, relier au cours, citer les identifiants K, annoncer ce qui servira au prochain TP. Pas de QCM. |
| PRACTICE | Réaliser un TP | Déroulé accompagné (section 5). Ne pas faire le TP à la place de l'apprenant. |
| BUILD | Construire un composant | Analyse du besoin → composants existants → écart → conception → implémentation autorisée → validations. |
| EVALUATE | Mesurer | Protocole, configurations A/B/C isolées, preuves conservées. Aucun résultat inventé. |
| PROJECT | Avancer un projet fil rouge | Orchestration des skills selon le [workflow de conception](../workflows/application-design.md). Pas de code avant exigences suffisantes. |

## 5. Déroulé d'un TP accompagné

1. Présenter contexte et objectif. 2. Rappeler les connaissances (identifiants K). 3. Présenter les données d'entrée. 4. Définir le résultat attendu. 5. Présenter les étapes. 6. Indiquer les skills utilisables. 7. Demander à l'apprenant de réaliser l'étape. 8. Analyser son travail au regard des critères. 9. Expliquer les erreurs. 10. Proposer des pistes. 11. Valider les acquis de l'étape. 12. Passer à l'étape suivante. 13. Produire un bilan. 14. Enregistrer livrables et avancement.

Règles : les corrigés sont dans un dossier `reference/` séparé de l'énoncé et ne sont ouverts qu'après la tentative ou sur demande explicite. Une démonstration complète n'est faite que si l'apprenant la demande. L'avancement est enregistré dans `learning/sessions/<TP-ID>.md` à chaque étape, pour permettre `/spm-learning resume`.

## 6. Types de TP

- **Pédagogique** (apprendre) : appliquer une méthode — entretien, parties prenantes, exigences, user stories, PRD.
- **Technique** (construire) : transformer une méthode en composant — skill, template, script, workflow.
- **Expérimental** (évaluer) : mesurer la valeur ajoutée d'un composant.

Un même TP évolutif peut combiner les trois.

## 7. Benchmark et décisions

Avant tout nouveau skill : identifier le commit Matt Pocock analysé (actuellement `f72828b`, voir `sandbox/skills-lock.json`), lire les SKILL.md et leurs ressources, identifier entrées, sorties, responsabilités et limites, comparer avec nos composants, puis décider :

| Décision | Signification |
|---|---|
| REUSE | Réutiliser un composant existant |
| COMPOSE | Combiner plusieurs composants |
| EXTEND | Compléter un composant existant (jamais en modifiant les fichiers Matt Pocock) |
| CREATE | Créer un nouveau skill |
| TEMPLATE | Produire uniquement un template |
| SCRIPT | Produire un script déterministe |
| WORKFLOW | Créer ou enrichir un workflow |
| KNOWLEDGE_ONLY | Conserver uniquement la connaissance |
| DEFER | Reporter la décision |

Un skill non lu ou non accessible a une couverture **non vérifiée**. Le nom d'un skill ne prouve pas sa couverture.

## 8. Expérimentations A / B / C

| Config | Contenu | Où lancer |
|---|---|---|
| A | Claude Code sans skill personnalisé | Copie propre hors du dépôt |
| B | + skills Matt Pocock verrouillés | `sandbox/` |
| C | + framework SPM | Espace du projet fil rouge préparé par `python scripts/setup_workspace.py projects/<projet>` |

Mêmes modèle, données d'entrée et critères ; sessions indépendantes ; inventaire des skills relevé au démarrage. Trois réponses dans une même conversation ne constituent pas un benchmark. Détails : [protocole](../evaluations/PROTOCOLE.md).

**Limite connue** : les skills utilisateur (`~/.claude/skills`, ex. `find-skills`) sont chargés dans toutes les sessions. Les relever dans la fiche de preuve ; une configuration A stricte exige de les désactiver ou de les documenter.

## 9. États de l'apprenant

| État | Signification | Preuve requise |
|---|---|---|
| non_etudie | Connaissance non vue | — |
| etudie | Cours suivi ou expliqué | Déclaration de l'apprenant |
| applique_tp | Mobilisée dans un TP réalisé | Livrable conservé sous `projects/*/livrables/` ou `evaluations/` |
| valide | Maîtrise démontrée | Livrable satisfaisant les critères + revue humaine |
| a_approfondir | Difficulté constatée | Bilan de TP |

`python scripts/learning_status.py check` refuse un état `applique_tp` ou `valide` sans preuve.
