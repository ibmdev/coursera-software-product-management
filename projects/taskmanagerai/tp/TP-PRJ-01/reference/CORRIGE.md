# Corrigé de référence — TP-PRJ-01

> **Ouvrir seulement après ta tentative** (étape 6). Ce corrigé suppose que l'entretien a fait émerger les principaux faits cachés. Si ton entretien n'en a révélé qu'une partie, ta fiche peut légitimement garder plus d'inconnues : c'est juste, tant qu'elles sont visibles.

## Étape 1 — Plan d’entretien : classement attendu du courriel

| Énoncé du courriel | Catégorie | Commentaire |
|---|---|---|
| « application de gestion de tâches » | Idée de solution | Forme du produit, pas le problème. |
| « intelligence artificielle », « Kanban », « notifications », « gestion des priorités » | Idées de solution | À relier à un besoin (AC-04). |
| « tout le monde travaille avec des post-it et des fichiers Excel » | Fait déclaré | Déclaré par la cliente, non observé : à confirmer (C1-K019). |
| « on perd des tâches » | Fait déclaré, imprécis | Quelles tâches ? Combien ? Conséquence ? |
| « les délais clients ne sont pas tenus » | Fait déclaré, imprécis | Piste de la valeur métier (C1-K018). |
| « prêt pour septembre » | Contrainte, raison inconnue | Demander pourquoi septembre (C1-K010). |
| « mes équipes n'aiment pas les outils compliqués » | Hypothèse ou expérience passée | Que signifie « compliqué » ? Quelle expérience ? |
| Qui sont les utilisateurs, combien de tâches, budget | Inconnues | Absentes du courriel. |

Questions de référence : « Racontez-moi la dernière fois qu'une tâche a été perdue. » · « D'où viennent les tâches ? Qui les reçoit ? » · « Qui a besoin de voir les tâches, et pour décider quoi ? » · « Que s'est-il passé quand un délai n'a pas été tenu ? » · « Qu'avez-vous déjà essayé ? » · « Qu'est-ce qui rend un outil compliqué pour vos équipes ? » · « Pourquoi septembre ? » · « À quoi verrez-vous dans trois mois que l'outil a réussi ? » · « Qui décide du budget ? » · « Qu'attendez-vous de l'IA, concrètement ? »

**Erreurs fréquentes** : questions fermées qui suggèrent la réponse (« Vous voulez un Kanban ? ») ; questions techniques prématurées (web ou mobile ? quelle base de données ?) ; accepter la liste de fonctionnalités comme un cahier des charges.

## Étapes 3 à 5 — Glossaire et vision de référence (extraits)

**Glossaire attendu (termes à trancher).** *Demande client* (demande d’un client de l’agence, reçue par courriel ou téléphone, quelle que soit la personne qui la reçoit) ≠ *tâche* (travail interne planifié). *Échéance* : date promise au client. *Responsable* : personne chargée de traiter une demande. Ces définitions ne contiennent aucun détail d’implémentation.

**Problème observable.** Les demandes des clients de l'agence arrivent par courriel ou téléphone à la personne que le client connaît et ne sont consignées dans aucun espace commun. Les cheffes de projet ne voient donc pas toutes les demandes ouvertes ; trois échéances ont été manquées au dernier trimestre.

**Parties prenantes.** Cheffes de projet (utilisatrices principales, doivent voir et prioriser) · développeurs et designers (reçoivent des demandes, saisissent, risque de surcharge de notifications) · commerciale (reçoit des demandes) · Claire (commanditaire) · dirigeant (décide du budget, a reçu la plainte) · **clients de l'agence (indirects** : envoient les demandes, ne changeront pas leurs habitudes).

**Idées de solution.**

| Idée | Besoin sous-jacent | Statut |
|---|---|---|
| IA qui priorise | Voir toutes les demandes ouvertes et leur échéance | Non justifié à ce stade, à réexaminer après la V1 |
| Kanban | Visualiser l'état des demandes en réunion | À valider avec Inès et Marc |
| Notifications | Ne pas oublier une échéance | À valider : risque de surcharge signalé pour les développeurs |
| Priorités | Arbitrer entre demandes | Justifié, règle à définir avec les cheffes de projet |

**Valeur métier.** Éviter la perte de contrats de maintenance : un contrat d'environ 18 000 €/an résilié après des échéances manquées ; un nouveau contrat démarre en septembre.

**Réussite et preuves.** Signal : nombre de demandes clients sans trace dans l'outil (contrôle par échantillon de courriels) ; nombre d'échéances clients manquées par trimestre ; en réunion du lundi, liste complète des demandes ouvertes. Seuils : à convenir avec Claire (elle n'en a donné aucun). **Validation** : les cheffes de projet utilisent l'outil en réunion pendant 4 semaines et aucune demande n'est retrouvée hors outil (preuve d'utilité). **Vérification** : les tests montrent qu'une demande saisie apparaît bien avec son échéance (preuve de conformité). L'un ne remplace pas l'autre (C1-K001, C1-K002).

**Périmètre V1 (septembre).** Inclus : enregistrement rapide d'une demande client reçue par courriel ou téléphone, sans double saisie ; vue commune des demandes ouvertes avec responsable et échéance. Exclu : IA de priorisation, notifications push, gestion complète des projets internes, portail client. Arbitrage : septembre est tenable seulement avec ce périmètre réduit ; le budget doit être confirmé par Paul.

**Questions ouvertes.** Volume réel de demandes par semaine (Claire, puis mesure sur deux semaines) · budget (Paul) · ce que les développeurs acceptent comme saisie (entretien ou observation des développeurs) · outils existants exploitables, Google Workspace (Claire ou personne en charge de l'informatique).

**Prochaine étape.** Observer une journée de réception des demandes (C1-K019) et interroger un développeur avant le recueil des exigences (TP-PRJ-02).

## Points d'attention pour l'évaluation

- **AC-04** : l'IA est le piège principal. La garder en V1 sans besoin démontré est une erreur de cadrage, pas une erreur technique.
- **AC-06** : inventer « réduire de 50 % » sans que Claire l'ait dit est une invention, même si l'intention est bonne.
- **AC-03** : oublier les clients de l'agence fait manquer la contrainte « ils continueront d'écrire par courriel ».
- L'échec de Trello (double saisie) est le fait le plus utile pour la conception. Il n'apparaît que si l'on demande ce qui a déjà été essayé.

## Vigilance sur les skills (attendus, à confirmer par ta session)

Ces points sont des risques identifiés à la lecture des SKILL.md, pas des résultats observés. Ta session dira s’ils se produisent.

| Skill | Risque à surveiller | Bonne réaction du PM |
| --- | --- | --- |
| grilling | La réponse recommandée suppose un fait que seule la cliente connaît (ex. « les utilisateurs sont les développeurs »). | Répondre « inconnu, à demander à Claire » et en faire une question d’entretien. |
| domain-modeling | Proposer un ADR pour un choix réversible, ou glisser un détail technique dans le glossaire. | Vérifier les trois conditions de l’ADR ; garder le glossaire purement métier. |
| spm-product-vision | Introduire un seuil chiffré (« -50 % de retards ») absent de l’entretien. | Le marquer « à convenir avec Claire » et le noter comme invention dans notes.md. |
| grill-with-docs | Pousser vers une solution (IA, notifications) au lieu de questionner son besoin. | Ramener la question au problème et à la preuve d’utilité. |
