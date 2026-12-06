# Couverture locale Matt Pocock

Inventaire statique de la révision f72828b indiquée par [le verrouillage](../sandbox/skills-lock.json). Le [guide](../sandbox/GUIDE_MATT_POCOCK_SKILLS.html) couvre également des skills proposés en amont et absents localement.

| Skill | Responsabilité et dépendances constatées | Implication SPM |
|---|---|---|
| setup-matt-pocock-skills | Configure tracker et conventions métier | Configuration locale déjà rédigée |
| grill-me | Délègue à grilling | Réutilisable pour l’entretien |
| grilling | Explore les décisions par tours | Couverture besoin et objectifs à mesurer |
| grill-with-docs | Délègue à grilling et domain-modeling | Référence CASE-001 |
| domain-modeling | Formalise vocabulaire et ADR métier | Réutiliser les termes dans la vision |
| to-spec | Synthétise la discussion et publie vers le tracker | Mesurer la frontière vision et spécification |
| to-tickets | Produit des tickets et leurs dépendances | Enchaînement après décision produit |
| codebase-design | Vocabulaire de conception et testabilité | Spécifique à la conception technique |
| tdd | Boucle test-first, peut solliciter codebase-design | Vérification technique |
| implement | Implémente avec tdd si possible et code-review. Prévoit des commits. | Réservé à une extension explicitement autorisée et isolée |
| code-review | Examine conformité à la spécification et standards | Vérification, complément d’une validation utilisateur |
| writing-for-agents | Guide la rédaction de documents d’instructions | Réutiliser pour rédiger les skills et conventions |

Écarts à observer sur les trois cas. Les critères de réussite, la validation utilisateur et le suivi peuvent être déjà couverts en pratique. Une observation précède toute décision définitive de créer ou étendre un skill.
