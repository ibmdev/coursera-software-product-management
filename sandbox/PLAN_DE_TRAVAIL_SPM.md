# Software Product Management Skills — Plan de travail

**Version du plan : 0.1.1 — 5 décembre 2026**  
**Statut : configuration terminée selon le compte rendu de Claude Code ; expérimentation à démarrer.**

## 1. Objectif

Construire progressivement une bibliothèque de skills Claude Code complémentaires de ceux de Matt Pocock, à partir de la spécialisation Coursera *Software Product Management* (Université de l’Alberta). Ne pas dupliquer les capacités existantes : démontrer la valeur ajoutée de chaque skill avant sa validation.

Les trois objectifs du cours C1 sont notre fil conducteur : **Right product** (validation du besoin), **Done right** (vérification technique), **Managed right** (pilotage). Les quatre piliers sont le processus, les exigences, la planification et le suivi. La démarche reste itérative, proportionnée et orientée vers le feedback.

## 2. Environnements de travail

Racine : `C:\developpement\coursera\bootcamp-coursera\software-product-management-skills`

| Emplacement | Responsabilité |
|---|---|
| `knowledge/` | Capitalisation des cours et traçabilité des connaissances |
| `skills/` | Sources de nos skills, spécifications, références et tests |
| `workflows/` | Composition des skills SPM et Matt Pocock |
| `compatibility/` | Inventaire et analyse des écarts |
| `evaluations/` | Scénarios, résultats et comparaisons |
| `sandbox/` | Exécution des expériences Claude Code |

Terminal de développement : racine du projet. Terminal de test : `sandbox/`.

```powershell
cd "C:\developpement\coursera\bootcamp-coursera\software-product-management-skills\sandbox"
claude
```

Le sandbox utilise des tickets Markdown locaux sous `.scratch/<feature>/`, avec `spec.md` et `issues/NN-slug.md`. Les instructions sont dans `CLAUDE.md`, `docs/agents/issue-tracker.md` et `docs/agents/domain.md`. Contexte métier unique : `GLOSSARY.md` et `docs/adr/` sont créés au besoin. Pas de triage configuré, pas de dépendance à GitLab Issues. Ne pas modifier les skills tiers ni le dépôt parent pendant les tests. Le sandbox est une convention de travail, pas une barrière de sécurité : contrôler les permissions et les modifications de fichiers.

## 3. État d’avancement V0.1

Mettre à jour les cases au fur et à mesure. Les étapes cochées correspondent aux éléments rapportés dans nos échanges ; elles ne constituent pas une vérification directe du disque local.

- [x] Création du répertoire local du projet
- [x] Création de l’arborescence (rapportée dans le suivi précédent)
- [x] Analyse de la note Coursera C1
- [x] Installation des skills Matt Pocock (inventaire exact à vérifier)
- [x] Configuration locale du sandbox
- [x] Revue des trois fichiers de configuration transmis
- [ ] Premier test de `grill-with-docs`
- [ ] Capitalisation structurée des connaissances C1
- [ ] Analyse des écarts avec Matt Pocock
- [ ] Spécification de notre premier skill
- [ ] Développement du premier skill
- [ ] Tests comparatifs et validation

**Avancement administratif : 6/12 étapes (50 %). Aucun skill SPM développé ou testé à ce stade.** Aucun commit de configuration n’a été confirmé.

## 4. Prochaine action — CASE-001

Établir une référence avec Claude Code + Matt Pocock, sans nos skills SPM. Depuis `sandbox/`, vérifier les skills disponibles avec `npx skills@latest list` si nécessaire, puis lancer Claude Code.

Prompt à transmettre :

```text
/grill-with-docs

Je souhaite créer une application de gestion de tâches destinée aux étudiants.
Cette application doit permettre aux étudiants d’organiser leurs devoirs,
leurs révisions et leurs échéances.

Nous sommes uniquement dans la phase de conception.
Applique strictement les instructions du skill grill-with-docs.
Communique en français et pose-moi les questions nécessaires.
Utilise la configuration locale du sandbox.
Ne commence aucune implémentation.
N’utilise aucun service externe.
Ne modifie pas les skills de Matt Pocock ni les fichiers hors du sandbox.
Commençons par comprendre et clarifier mon projet.
```

Conserver le prompt, les questions/réponses, les fichiers générés, la version du modèle et des skills et les résultats. Ne pas guider artificiellement le skill vers les critères d’évaluation. Transmettre les questions et livrables à ChatGPT pour analyse. Une fois la baseline terminée, archiver les résultats dans `evaluations/CASE-001-student-task-manager/baseline/` depuis la racine, hors de la session de test.

## 5. Grille d’évaluation CASE-001

Notation : 0 = absent, 1 = partiel, 2 = couvert, N/E = non évalué. Justifier chaque note par un extrait ou un livrable. Un critère hors périmètre du skill indique éventuellement une opportunité de complément, pas nécessairement un défaut.

| ID | Critère | Baseline | Avec SPM | Preuve / commentaire |
|---|---|---|---|---|
| EV-001 | Problème métier | N/E | N/E | |
| EV-002 | Utilisateurs cibles | N/E | N/E | |
| EV-003 | Besoins utilisateurs | N/E | N/E | |
| EV-004 | Objectifs produit | N/E | N/E | |
| EV-005 | Critères de réussite | N/E | N/E | |
| EV-006 | Exigences ambiguës | N/E | N/E | |
| EV-007 | Hypothèses | N/E | N/E | |
| EV-008 | Validation auprès du client | N/E | N/E | |
| EV-009 | Risques | N/E | N/E | |
| EV-010 | Adaptation au changement | N/E | N/E | |
| EV-011 | Communication | N/E | N/E | |
| EV-012 | Formalisation des décisions | N/E | N/E | |

Score = somme des points / (2 × nombre de critères évalués) × 100. Comparer uniquement un périmètre identique et signaler les critères non évalués. Aucun score réel disponible actuellement.

## 6. Cycle de création d’un skill

1. Analyser la note de cours et référencer les pages.
2. Capitaliser les concepts et pratiques avec des identifiants de connaissance.
3. Inventorier et lire les skills tiers réellement installés.
4. Décider : réutiliser, compléter, créer ou enrichir.
5. Spécifier le skill : objectif, déclenchement, entrées, sorties, exigences, limites, critères d’acceptation.
6. Écrire les scénarios d’évaluation avant le `SKILL.md`.
7. Développer, déployer dans le sandbox, tester et corriger.
8. Comparer les résultats, valider, versionner et enrichir le workflow.

### Skills candidats (non implémentés)

| Skill | Responsabilité | Priorité provisoire |
|---|---|---|
| `spm-product-vision` | Problème, utilisateurs, objectifs, hypothèses | P1 |
| `spm-success-criteria` | Indicateurs de réussite | P1 |
| `spm-validation` | Adéquation au besoin réel | P1 |
| `spm-requirements-review` | Qualité des exigences | P2 |
| `spm-verification` | Traçabilité exigences, conception, code et tests | P2 |
| `spm-process-definition` | Processus adapté au contexte | P2 |
| `spm-risk-management` | Risques et mesures de secours | P2 |
| `spm-monitoring` | Suivi et écarts | P2 |

Commencer par `spm-product-vision` seulement si la baseline démontre un besoin complémentaire. Les noms et responsabilités restent révisables.

### Structure cible d’un skill

```text
skills/spm-product-vision/
├── SKILL.md
├── SPEC.md
├── README.md
├── references/
├── templates/
├── examples/
└── evals/evals.json
```

## 7. Stratégie de test

| Niveau | Vérification |
|---|---|
| Statique | YAML, nom, fichiers référencés, couverture des exigences |
| Comportemental | Réponses attendues, cas limites, déclenchement et non-déclenchement |
| Intégration | Passage des livrables entre skills, absence de doublons et de contradictions |
| Validation | Utilité sur un vrai projet et acceptation humaine |

Comparer A (Claude seul), B (Claude + Matt Pocock, baseline) et C (Claude + Matt Pocock + SPM). Utiliser le même scénario, les mêmes réponses utilisateur, le même modèle, des sessions indépendantes et des copies propres du projet. Vérifier les skills globaux ou hérités et les instructions parentes pour limiter la contamination. Répéter les scénarios critiques ; enregistrer qualité, durée, coût si disponible et régressions. Utiliser éventuellement le `skill-creator` d’Anthropic après vérification de sa disponibilité. Un score global ne remplace jamais le respect des exigences critiques. L’utilisateur valide la valeur ajoutée finale.

## 8. Feuille de route pédagogique

| Version cible | Cours | Apport | État |
|---|---|---|---|
| V0.1 | C1 Introduction | Fondements, vision, réussite | Note analysée ; leçon C1-M1-L01 capitalisée, intégration locale à confirmer |
| V0.2 | C2 Software Process and Agile Practices | Processus et pratiques | À venir |
| V0.3 | C3 Client Needs and Software Requirements | Exigences | À venir |
| V0.4 | C4 Agile Planning for Software Products | Planification et risques | À venir |
| V0.5 | C5 Reviews and Metrics for Software Improvement | Qualité et suivi | À venir |
| V1.0 | C6 Capstone | Intégration et validation globale | À venir |

## 9. Journal de suivi

| Date | Action | Résultat / décision | Prochaine action |
|---|---|---|---|
| 2026-12-05 | Analyse C1 et préparation du sandbox | Gestion Markdown locale retenue ; trois fichiers de configuration revus | Exécuter CASE-001 |

| 2026-12-05 | C1-M1-L01 — Un meilleur logiciel | Fiche différentielle produite : 8 enrichissements, 3 concepts candidats, 5 tests proposés ; aucun test exécuté | Intégrer la fiche puis exécuter CASE-001 |

Pour chaque nouvelle session, actualiser les cases, les preuves, les décisions et la prochaine action. Ce plan est une proposition de travail, distincte du contenu officiel de Coursera. Source pédagogique C1 : *Introduction to Software Product Management*, University of Alberta, version 1.0.1, 2015, pages 3–10.
