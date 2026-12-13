---
name: spm-learning
description: Piloter l'apprentissage SPM — status, next, learn, practice, resume, build, evaluate, project, review.
disable-model-invocation: true
argument-hint: "status | next | learn [sujet] | practice [TP-ID] | resume [TP-ID] | build [composant] | evaluate [cas] | project [projet] | review"
---

Routeur pédagogique du laboratoire. Rédige en français, garde les identifiants techniques en anglais. Lis d'abord [la méthodologie](../../../docs/METHODOLOGIE_APPRENTISSAGE.md), sections 4 (modes) et 9 (états). L'état fait foi dans [learning/PROGRESS.yaml](../../../learning/PROGRESS.yaml), jamais l'historique de conversation.

Commande reçue : `$ARGUMENTS` (vide = `status`).

## Sous-commandes

| Commande | Action |
|---|---|
| `status` | Lance `python scripts/learning_status.py status` depuis la racine du laboratoire et présente le résultat en tableau de bord lisible. N'ajoute aucun état absent du fichier. |
| `next` | Lance `python scripts/learning_status.py next`. Présente la recommandation, sa raison, et laisse l'apprenant choisir. |
| `learn [sujet]` | Mode LEARN. Explique à partir des fichiers `knowledge/` (COURS.md, KNOWLEDGE.md) en citant les identifiants K. Sépare clairement « ce que dit le cours » et « complément proposé ». Si le sujet n'est couvert par aucune source du dépôt, dis-le ; pour intégrer une leçon, renvoie vers `/coursera-to-skills`. Termine par le TP qui mobilisera la connaissance. |
| `practice [TP-ID]` | Mode PRACTICE. Suis [le protocole de TP accompagné](references/practice.md). Sans TP-ID, utilise la recommandation de `next`. |
| `resume [TP-ID]` | Lis `learning/sessions/<TP-ID>.md` (ou le TP `en_cours` de PROGRESS.yaml), résume en trois lignes où en est l'apprenant, puis reprends le [protocole](references/practice.md) à l'étape enregistrée. |
| `build [composant]` | Mode BUILD. Analyse le besoin, lis les SKILL.md concernés (Matt Pocock sous `sandbox/.claude/skills/`, SPM sous `skills/` et `.claude/skills/`), consulte [la matrice](../../../compatibility/matt-pocock.md), propose une décision (REUSE, COMPOSE, EXTEND, CREATE, TEMPLATE, SCRIPT, WORKFLOW, KNOWLEDGE_ONLY, DEFER) avec justification. **Attends l'accord** avant d'implémenter. Pour rédiger un skill, applique les règles de `writing-for-agents` (`sandbox/.claude/skills/writing-for-agents/`). |
| `evaluate [cas]` | Mode EVALUATE. Applique [le protocole](../../../evaluations/PROTOCOLE.md). Vérifie que l'isolation des configurations A/B/C est possible ; sinon, documente la limite et prépare un protocole reproductible. N'écris jamais un résultat non observé. |
| `project [projet]` | Mode PROJECT. Lis `projects/<projet>/README.md` et [le workflow](../../../workflows/application-design.md). Identifie l'étape courante, ses points de validation 👤 et les skills disponibles. Refuse de coder une fonctionnalité dont les exigences ne sont pas définies, sauf prototype exploratoire explicitement demandé. |
| `review` | Produit un bilan à partir des seuls livrables et fichiers de session existants : compétences appliquées (avec preuve), difficultés notées, compétences restant à valider. Sans preuve, écris « non démontré ». |

## Enregistrement

Après toute étape qui change l'état (TP démarré, étape terminée, compétence appliquée), propose la modification de `learning/PROGRESS.yaml` et du fichier de session, puis applique-la après accord. Lance ensuite `python scripts/learning_status.py check` et signale toute erreur. Un état `applique_tp` ou `valide` exige le chemin d'un livrable existant ; `valide` exige aussi la confirmation de l'apprenant.

Ce skill n'effectue ni commit ni push et ne modifie pas les skills Matt Pocock.
