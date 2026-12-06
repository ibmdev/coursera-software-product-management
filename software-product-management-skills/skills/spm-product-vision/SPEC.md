# Spécification expérimentale — Vision produit V0.2 consolidée

**Statut.** Prototype local consolidé à partir de V0.2 et de la leçon. Aucun résultat comportemental n’a été produit. L’écart mesuré dans CASE-001 décidera de sa place dans le workflow.

| ID | Critère d’acceptation conservé ou ajouté |
|---|---|
| PV-001 | Problème métier explicite ou marqué inconnu |
| PV-002 | Utilisateurs identifiés ou inconnus |
| PV-003 | Besoins distincts des solutions |
| PV-004 | Objectifs et signes d’utilité observables, sans seuil inventé |
| PV-005 | Faits déclarés, hypothèses et inconnues distingués |
| PV-006 | Preuves utilisateur manquantes identifiées |
| PV-007 | Approbation explicite avant tout statut Approuvée |
| PV-008 | Conception seulement. Aucun code, architecture, ticket ou affirmation de produit validé sans preuve. |
| PV-009 | Réutilise les réponses existantes et produit un seul document proportionné |
| PV-010 | Expose l’impact et l’arbitrage d’un changement de périmètre. Préserve la décision antérieure jusqu’à arbitrage. |

**Entrées.** Brief, réponses de l’entretien, contraintes, éventuels termes et décisions existants. **Sortie.** Vision selon le modèle, affichée par défaut, avec statut et provenance des faits, axes de mesure et prochaines décisions.

**Complémentarité à vérifier.** grilling explore les décisions, domain-modeling consigne le vocabulaire et les ADR, grill-with-docs combine les deux et to-spec synthétise vers le tracker. Le prototype structure les faits et hypothèses de validation. CASE-001 doit établir si cette sortie apporte un bénéfice observable.

Les cas de comportement portent sur des demandes explicites. Le front matter limite l’invocation au mode volontaire pendant le prototype. Consulter [les assertions](evals/ASSERTIONS.md).
