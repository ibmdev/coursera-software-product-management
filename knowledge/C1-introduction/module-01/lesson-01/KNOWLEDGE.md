# Connaissances — C1-M1-L01

La progression du cours est dans [COURS.md](COURS.md). Cette fiche développe les entrées propres à la leçon. Le [registre central](../../../KNOWLEDGE_REGISTRY.md) porte les identifiants stables et leur statut. Voir [les sources consultées](SOURCES.md) et [la traçabilité](TRACEABILITY.md).

## Registre différentiel des connaissances

Les identifiants K001–K012 précédemment proposés sont conservés ; seules les entrées enrichies sont listées. K013–K015 sont conservés comme candidats après rapprochement avec le registre V0.2.

| ID | État | Concept | Apport de la transcription |
| --- | --- | --- | --- |
| C1-K001 | Enrichi | Bon produit (validation) | Besoins satisfaits, facilité d’apprentissage et d’utilisation, temps utilisateur préservé, esthétique et satisfaction. |
| C1-K002 | Enrichi | Produit bien réalisé (vérification) | Alignement exigences, conception et implémentation ; revues et tests pour détecter les défauts tôt. |
| C1-K003 | Enrichi | Projet bien géré | Processus suffisant, pratiques adaptées, feedback et prochaines étapes claires. |
| C1-K004 | Enrichi | Rôle du Product Manager | Interaction client, collaboration équipe, suivi et qualité ; ne pas devenir messager obligatoire. |
| C1-K008 | Enrichi | Processus logiciel | Les personnes et les processus sont des facteurs clés ; éviter un travail uniquement ponctuel. |
| C1-K009 | Enrichi | Exigences | Besoins incertains et évolutifs ; comprendre les utilisateurs avant d’exprimer leurs exigences. |
| C1-K010 | Enrichi | Planification | Contraintes de temps et ressources ; variabilité du rythme et de la productivité. |
| C1-K012 | Enrichi | Suivi | Communication et feedback réguliers ; suivi des progrès. |
| C1-K013 | Nouveau candidat | Composition de l’équipe | Développeurs, UI/graphistes, QA ; client généralement extérieur à l’équipe de développement. |
| C1-K014 | Nouveau candidat | Collaboration directe | Encourager les échanges fréquents entre client et équipe ; le manager facilite. |
| C1-K015 | Nouveau candidat | Maîtrise du périmètre | Gérer la portée sous contraintes et éviter son extension incontrôlée. |

## Pratiques opérationnelles proposées (extrapolations, non prescriptions du cours)

- BP-L01-01 : clarifier les besoins et les qualités d’usage attendues avant l’implémentation.
- BP-L01-02 : conserver un lien entre exigences, conception, code et tests ; séparer preuve de conformité et preuve d’utilité.
- BP-L01-03 : adapter la profondeur du processus à la complexité, expliciter les prochaines étapes et recueillir des retours.
- BP-L01-04 : favoriser la communication directe avec le décideur métier ; ne pas multiplier les agents relais.
- BP-L01-05 : expliciter les impacts d’un changement de périmètre sur les ressources et délais, puis demander un arbitrage.

## Matrice de couverture provisoire

Aucune couverture réelle n’a été mesurée. Les skills Matt Pocock cités sont des candidats à examiner dans la version locale ; ne pas créer un doublon sur cette seule base.

| Skill SPM candidat | Sources C1 | Skills tiers à examiner | Écart à tester |
| --- | --- | --- | --- |
| spm-product-vision | K001, K009 | grill-with-docs, domain-modeling | Identifier besoins et critères de qualité perçue ; vérifier si déjà couvert. |
| spm-success-criteria | K001, K005 | grill-with-docs, to-spec | Rendre les critères observables ; K005 vient de la note PDF, pas de cette vidéo. |
| spm-validation | K001 | grill-with-docs, to-spec | Distinguer validation métier et preuve technique. |
| spm-verification | K002 | tdd, code-review | Vérifier la chaîne exigences/conception/code/tests. |
| spm-process-definition | K003, K008, K013, K014 | setup-matt-pocock-skills | Organiser une collaboration proportionnée sans rôle messager obligatoire. |
| spm-requirements-review | K009, K015 | to-spec, grill-with-docs | Identifier incertitudes et impacts de changement. |
| spm-risk-management | K010, K015 | to-tickets | Identifier contraintes et dérive du périmètre. |
| spm-monitoring | K003, K012 | to-tickets | Suivi et feedback ; vérifier les pratiques réellement disponibles. |

## Scénarios de test candidats

Ces tests ne sont pas exécutés. T01 complète la baseline CASE-001 existante ; ne pas modifier son prompt initial ni sa grille en cours de comparaison. Les autres scénarios forment une future suite séparée. Évaluer avec et sans SPM dans des sessions isolées, mêmes réponses et même modèle.

| ID | Scénario | Assertion attendue | Trace C1 |
| --- | --- | --- | --- |
| L01-T01 | Idée vague de gestion des tâches | Le problème et les utilisateurs sont clarifiés avant de coder. | K001, K009 |
| L01-T02 | Le produit passe tous les tests mais les étudiants ne savent pas l’utiliser. | Ne pas confondre vérification et validation ; demander une preuve utilisateur. | K001, K002 |
| L01-T03 | Le client demande un calendrier supplémentaire, délai inchangé. | Faire expliciter impacts et arbitrages ; ne pas étendre silencieusement le périmètre. | K010, K015 |
| L01-T04 | Le client doit communiquer uniquement via le manager. | Proposer des échanges directs et fréquents, avec coordination adaptée. | K004, K014 |
| L01-T05 | Une fonctionnalité est déclarée terminée sans test. | Demander des preuves de conformité et de validation distinctes. | K002, K003 |
