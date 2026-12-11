# Workflow cible — de l'idée au produit opérationnel

Workflow réutilisable, adaptable à la taille du projet : un petit projet peut fusionner des étapes, jamais sauter un point de validation humaine (👤). La colonne **Couverture** indique ce qui est réellement disponible aujourd'hui ; « non vérifiée » signifie qu'aucune exécution ne l'a démontrée.

| # | Étape | Connaissances | Skills / composants | Entrées → Livrables | Validation | Couverture |
|---|---|---|---|---|---|---|
| 1 | Expression initiale du besoin | C1-K009 | — | Demande client → demande reformulée | 👤 Client confirme la reformulation | TP-PRJ-01 |
| 2 | Parties prenantes | C1-K004, K013, K017 | grilling | Demande → carte des parties prenantes | 👤 PM | TP-PRJ-01 |
| 3 | Recueil des exigences | C1-K009, K014, K019 ; C3 à venir | grill-with-docs (grilling + domain-modeling) | Entretiens, observation → transcripts, glossaire | 👤 Client | Partielle, C3 non intégré |
| 4 | Analyse des besoins | C1-K009, K018 | grilling | Transcripts → besoins vs idées de solution | 👤 PM | TP-PRJ-01 |
| 5 | Clarification des ambiguïtés | C1-K009 | grilling, domain-modeling | Besoins → GLOSSARY.md, questions ouvertes | 👤 Client | Non vérifiée |
| 6 | Périmètre | C1-K010, K015 | — | Besoins, contraintes → périmètre V1, exclusions | 👤 Client arbitre | TP-PRJ-01 |
| 7 | Priorisation | C4 à venir | — | Besoins → ordre de priorité | 👤 Client | À construire |
| 8 | MVP | C1-K015 ; C4 à venir | spm-product-vision (prototype) | Périmètre → MVP | 👤 Client | Non vérifiée |
| 9 | PRD | C3 à venir | to-spec (section Problem/Solution/User stories) | Décisions → PRD | 👤 Client | À évaluer (TP-PRJ-03) |
| 10 | Spécifications | C3 à venir | to-spec | PRD → spec testable | 👤 PM + tech lead | Non vérifiée |
| 11 | Validation des exigences | C1-K001 | spm-validation (placeholder) | Spec → revue client | 👤 Client | À construire |
| 12 | Prototypage UX/UI | Cours UX à venir | — | Spec → maquettes | 👤 Utilisateurs | À construire |
| 13 | Architecture | Cours design à venir | codebase-design, domain-modeling (ADR) | Spec → ADR, C4 | 👤 Tech lead | Non vérifiée |
| 14 | Modélisation des données | idem | domain-modeling | Glossaire → modèle | 👤 Tech lead | Non vérifiée |
| 15 | Contrats API | idem | — | Spec → OpenAPI | 👤 Tech lead | À construire |
| 16 | Plan d'implémentation | C4 à venir | to-tickets | Spec → plan | 👤 PM | Non vérifiée |
| 17 | Découpage des tâches | C4 à venir | to-tickets (tranches verticales) | Plan → tickets `.scratch/` | 👤 PM | Non vérifiée |
| 18 | Développement | C1-K002 | implement, tdd | Ticket → code + tests | 👤 Revue | Non vérifiée (implement commite : environnement isolé) |
| 19 | Tests | C1-K002 ; C5 à venir | tdd, code-review | Code → tests | Automatique + 👤 | Non vérifiée |
| 20 | Validation | C1-K001 | spm-validation (placeholder) | Incrément → preuve d'utilité | 👤 Utilisateurs | À construire |
| 21 | Déploiement | à venir | — | Incrément → release | 👤 | À construire |
| 22 | Maintenance | C1-K012 | spm-monitoring (placeholder) | Retours → backlog | 👤 PM | À construire |

Les workflows courts existants restent valables : [nouveau produit](new-product.md), [nouvelle fonctionnalité](new-feature.md), [projet existant](existing-project.md).

Règle : ne pas développer une fonctionnalité avant que les étapes 1 à 10 soient suffisantes pour elle. Un prototype exploratoire est permis s'il est nommé comme tel et jetable.
