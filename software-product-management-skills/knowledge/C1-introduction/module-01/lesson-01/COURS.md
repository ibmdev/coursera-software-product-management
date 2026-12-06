# C1-M1-L01 — Un meilleur logiciel (Better Software)

**Sources consultées.** Transcription française de la leçon 1.1.1 de Ken Wong, Université de l’Alberta. Les apports complémentaires du cours général sont indiqués séparément. [Références et empreintes](SOURCES.md).

## Objectifs pédagogiques

- Expliquer les trois objectifs de qualité avec les termes français et anglais.
- Distinguer une preuve d’usage d’une preuve de conformité.
- Décrire le rôle du Software Product Manager et la place du client auprès de l’équipe.
- Relier un changement de périmètre à une décision et à une boucle de feedback.

[Exercices](../../../../training/C1-introduction/module-01/lesson-01/EXERCICES.md) · [Connaissances](KNOWLEDGE.md) · [Traçabilité](TRACEABILITY.md)

## Synthèse pédagogique

La leçon introduit la gestion de produits logiciels comme une discipline qui organise les personnes et les processus, au-delà des compétences techniques. Une équipe de développement comprend généralement développeurs, spécialistes UI/graphistes et QA. Le client collabore avec elle sans en être normalement membre. Le Product Manager travaille avec les clients et l’équipe, suit les progrès et veille à la qualité ; il favorise la communication directe plutôt que de servir de messager obligatoire.

Les trois perspectives sont complémentaires :

- **Right product — validation :** répondre aux besoins, faciliter l’apprentissage et l’usage, ne pas faire perdre de temps, proposer un produit esthétique et satisfaisant.
- **Done right — vérification :** faire correspondre exigences, conception et implémentation ; revues et tests détectent les défauts tôt.
- **Managed right — gestion :** adopter juste assez de processus et de pratiques pour faciliter coordination, communication, feedback et compréhension des prochaines étapes.

La leçon pose les problèmes de coordination, de nombreuses fonctionnalités, des projets longs, du périmètre, des ressources limitées, de besoins évolutifs et de productivité variable. Elle annonce les pratiques Agile, exigences, estimation, planification, suivi, revues et rétrospectives sans encore enseigner leurs méthodes détaillées.

| Acteur | Contribution typique dans la leçon |
| --- | --- |
| Développeurs | Construire le logiciel et vérifier sa réalisation |
| UI et graphisme | Concevoir l’interface et ses aspects visuels |
| QA et tests | Examiner la qualité et rechercher les défauts |
| Client | Exprimer besoins et retours, en collaboration avec l’équipe |
| Product Manager | Faciliter la collaboration, assurer le suivi et veiller à la qualité et au besoin |

## Chaînes de preuve

**Validation.** Besoin réel → tâche utilisateur → observation → décision produit. Chercher à savoir si une personne trouve de la valeur et peut accomplir sa tâche avec le produit.

**Vérification.** Exigence → conception → implémentation → revue ou test. Conserver un lien explicite entre la règle attendue et le résultat observé.

**Pilotage.** Organiser → démontrer → recueillir le feedback → arbitrer → annoncer la prochaine étape. Le processus doit rester proportionné à l’équipe et à la durée du projet.

## Apports des notes générales C1 V2.2

Les notes confirment les trois objectifs en p. 3–4. La p. 6 élargit la réussite à la satisfaction, aux défauts après livraison et à d’autres dimensions produit et projet. La p. 6 présente également les quatre valeurs Agile. Les p. 8–10 introduisent les phases de processus, les exigences claires, la planification sous contraintes, la gestion des risques et la transparence du suivi. Ces développements viennent des notes générales du cours, au-delà de l’introduction donnée dans la transcription.

## Applications professionnelles proposées

| Situation | Perspective | Travail et preuve |
| --- | --- | --- |
| Des étudiants confondent les dates de révision et de remise. | Right product | Leur faire chercher une échéance dans une situation réelle, observer où ils hésitent, puis décider ce qui doit changer. |
| Le système doit enregistrer une date identique à celle choisie. | Done right | Relier la règle de persistance à un test et vérifier la valeur obtenue après relecture. |
| Le client demande un calendrier partagé avant une démonstration datée. | Managed right | Estimer l’impact, ouvrir les options de périmètre et consigner la décision et la prochaine vérification. |

**Erreurs fréquentes.** Prendre les tests réussis pour une preuve de satisfaction. Traiter un nom de fonctionnalité comme un besoin établi. Faire du Product Manager un passage obligé pour tous les retours. Ajouter du processus sans identifier la coordination qu’il améliore.

## Quiz de la leçon

1. Membres typiques de l’équipe de développement : A, C, D (développeurs, UI/graphistes, QA).
2. Responsabilités du Product Manager : A, B, C, E (interaction client, suivi, collaboration équipe, qualité) ; le rôle de messager obligatoire est exclu.

## À retenir

Une équipe peut livrer une solution conforme qui répond mal au besoin. Elle peut aussi répondre à un besoin sans avoir de processus capable de soutenir les changements. Examiner les trois perspectives et demander la preuve propre à chacune. Les exemples, pratiques et scénarios proposés sont des adaptations du laboratoire.

[Sources consultées](SOURCES.md) · [Parcours pratique](../../../../training/C1-introduction/module-01/lesson-01/EXERCICES.md)
