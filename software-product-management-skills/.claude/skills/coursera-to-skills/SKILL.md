---
name: coursera-to-skills
description: Intégrer une leçon Coursera au laboratoire et décider quel TP ou composant en tirer, avec reprise d'un traitement interrompu.
disable-model-invocation: true
argument-hint: "<ID de leçon, ex. C1-M1-L04> [reprendre]"
---

Méta-skill d'intégration. Il n'a pas de procédure propre : il pilote [le processus d'intégration](../../../docs/PROCESS_INTEGRATION_CONNAISSANCES.md) selon le cycle en six phases de [la méthodologie](../../../docs/METHODOLOGIE_APPRENTISSAGE.md) (section 3), et s'arrête aux points de validation humaine. Rédige en français.

Leçon visée : `$ARGUMENTS`.

## 0. Situer le traitement

Lis l'entrée de la leçon dans `learning/PROGRESS.yaml` et le fichier `knowledge/<cours>/<module>/<leçon>/INTEGRATION.md` s'il existe. Ce fichier journalise les phases terminées ; s'il indique une phase en cours, **reprends à cette phase** sans refaire les précédentes. Sinon, crée-le avec les six phases à l'état « à faire ».

## Phases

| Phase | Action | Point d'arrêt 👤 |
|---|---|---|
| 1. Comprendre | Localise la source sous `../Ressources/`. **Sans source fournie, arrête-toi** et demande-la : n'invente jamais le contenu d'un cours. Applique les étapes 1 à 5 du processus (support, registre, divergences). Étiquette tout complément IA. | Présenter concepts, méthodes, règles, exemples, limites et prérequis repérés ; l'apprenant confirme la compréhension. |
| 2. Appliquer | Cherche d'abord un TP existant ou une étape d'un projet fil rouge (`projects/`) que la leçon enrichit. Ne crée un nouveau TP que si aucun ne convient. Pas d'exercices théoriques ni de QCM par défaut. | Proposer le TP (contexte, objectifs, livrables, critères) ; l'apprenant choisit. |
| 3. Comparer | Lis les SKILL.md réellement installés (`sandbox/.claude/skills/`, `skills/`, `.claude/skills/`) et leurs ressources. Ne juge jamais sur le nom. Un skill non accessible = couverture non vérifiée. | — |
| 4. Décider | Propose une décision (REUSE, COMPOSE, EXTEND, CREATE, TEMPLATE, SCRIPT, WORKFLOW, KNOWLEDGE_ONLY, DEFER) justifiée par l'écart constaté. La plupart des leçons aboutissent à REUSE, KNOWLEDGE_ONLY ou un enrichissement de TP. Préfère SCRIPT quand la vérification est déterministe. | L'apprenant approuve la décision avant toute création. |
| 5. Construire et expérimenter | Pour un composant approuvé : spécifier responsabilité, entrées, sorties, exclusions, cas limites et tests avant d'écrire. Placer le composant en statut `experimental`. Préparer son expérimentation sur un TP ; ne rien déclarer validé sans preuve. | Revue du composant par l'apprenant. |
| 6. Capitaliser | Mettre à jour : registre et traçabilité, matrice `compatibility/matt-pocock.md`, `learning/PROGRESS.yaml` (leçon `integree`, nouveaux TP, compétences), `docs/PLAN_DE_TRAVAIL.md`, `ROADMAP.md`, `CHANGELOG.md`. Régénérer le portail (`python scripts/build_portal.py`) puis lancer `python scripts/validate.py` et `python scripts/learning_status.py check`. | Présenter le diff et les résultats de validation. |

Après chaque phase, inscris-la comme terminée dans `INTEGRATION.md`, avec la date et les fichiers produits.

## Limites

Ne crée pas de skill à chaque exécution. Ne modifie pas les fichiers Matt Pocock. Ne fais ni commit ni push. Les états de l'apprenant ne changent pas pendant l'intégration : une leçon intégrée n'est pas une leçon étudiée.
