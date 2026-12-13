# Feuille de route

L'état détaillé des leçons et des cas est dans [le plan de travail](docs/PLAN_DE_TRAVAIL.md) ; l'état de l'apprenant dans [learning/PROGRESS.yaml](learning/PROGRESS.yaml). Ce fichier fixe les jalons du framework.

| Jalon | Contenu | Critère de sortie | État |
|---|---|---|---|
| J0 — Socle | Registre, portail, validations, protocoles A/B/C, L01–L03 intégrées (L04 ajoutée le 2026-12-11) | Validations au vert | Fait (Codex) |
| J1 — Pilotage | `spm-learning`, `coursera-to-skills`, PROGRESS.yaml, méthodologie, projets fil rouge | `learning_status.py check` au vert, commandes visibles dans une session lancée depuis le laboratoire | Expérimental |
| J2 — Premier TP pratiqué | TP-PRJ-01 réalisé par l'apprenant | Livrables conservés, bilan, compétences CMP-001 à CMP-006 en `applique_tp` | À faire |
| J3 — Première mesure | CASE-001 (config. B) exécuté, puis CASE-002/003 | Fiches de preuves remplies, décision sur `spm-product-vision` | À faire |
| J4 — Exigences | Intégration de C3 *Client Needs and Software Requirements* ; TP-PRJ-02 (exigences, user stories, critères d'acceptation) | Sources fournies ; décision sur `spm-requirements-review` | Attente des sources |
| J5 — Spécification | TP-PRJ-03 : PRD, spec (to-spec), tickets (to-tickets) sur TaskManagerAI | Spec revue par l'apprenant | Planifié |
| J6 — MessengerAI | Analyse de faisabilité Android, exigences non fonctionnelles | Contraintes SMS vérifiées | Planifié |
| J7 — SmartMaintenanceAI | Parties prenantes multiples, DDD, architecture | — | Planifié |
| Option | Leçon C1-M1-L04 (vidéos 1.1.4–1.1.6) | Décision KNOWLEDGE_ONLY confirmée | Fait (2026-12-11), sans TP ni skill |

Pour Codex : appeler `learning_status.py check` et `setup_workspace.py --check` depuis `validate.py` ; décider avec l'apprenant du sort des exercices sous training/ (conservés, retirés du parcours).
