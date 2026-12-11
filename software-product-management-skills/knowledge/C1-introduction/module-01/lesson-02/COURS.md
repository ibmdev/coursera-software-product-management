# C1-M1-L02 — Pourquoi la gestion de produits logiciels ?

**Why Software Product Management?** · Université de l’Alberta, Coursera. Cette leçon suit [Un meilleur logiciel](../lesson-01/COURS.html) et montre ce qui arrive quand les trois objectifs de qualité sont négligés. [Transcription et références](SOURCES.md).

## Objectifs pédagogiques

- Reconstituer la chronologie d’un projet qui dérive et distinguer un symptôme d’une cause probable.
- Expliquer la différence entre activité individuelle, progression vérifiable et adéquation au besoin.
- Relier un signal précoce à une vérification, une décision et un responsable.
- Identifier la valeur d’un produit logiciel pour les opérations internes et les clients externes.

## Le récit de la leçon

| Moment du projet fictif | Faits racontés | Ce que ces faits permettent de questionner |
| --- | --- | --- |
| Départ, échéance à six mois | Une seule réunion donne une liste rapide d’idées. Les développeurs se répartissent les fonctionnalités et travaillent chacun de leur côté. | Quels besoins et priorités ont réellement été compris et partagés ? |
| Trois mois plus tard | Le client demande une démonstration. La progression d’ensemble est inconnue. Les fonctionnalités sont encore séparées. | Quelle preuve permet de dire que le produit avance comme un tout ? |
| À quatre semaines de la livraison | Un développeur est absent depuis deux semaines. La partie dont il s’occupait devient un blocage et le code est difficile à reprendre. | Quelles dépendances et connaissances critiques auraient dû être rendues visibles ? |
| Dernière ligne droite | L’équipe travaille la nuit et renonce à certaines pratiques de qualité. Des défauts subsistent et un délai supplémentaire est demandé. | Quelles options de périmètre et de délai ont été discutées avant l’urgence ? |
| Première démonstration | Le client conteste plusieurs choix et estime que le résultat ne peut être présenté à ses propres clients. | Quels retours précoces auraient permis d’ajuster le produit ? |

La leçon montre une accumulation de signaux suivis trop tard. Des équipiers peuvent être occupés et confiants sur leurs propres tâches alors que personne ne peut montrer un parcours utilisable. La demande du client rend ce problème visible. Le récit présente des écarts de coordination, d’intégration et de validation qui se renforcent au fil du projet.

## Les trois objectifs en cause

**Right product — bon produit.** Une liste d’idées issue d’un entretien est un point de départ. Le rejet lors de la démonstration révèle un décalage entre le résultat et les attentes. La leçon ne permet pas de trancher si chaque attente était mal comprise, mal exprimée ou a changé depuis le départ.

**Done right — produit bien réalisé.** Des fonctions isolées peuvent avancer sans que leurs interfaces fonctionnent ensemble. Une vérification doit relier le résultat attendu à une preuve observable. Ici, l’absence d’intégration empêche une démonstration, puis la pression du délai réduit le temps consacré à la qualité.

**Managed right — projet bien géré.** L’équipe découvre tard la demande de démonstration et la dépendance à une personne. La coordination doit rendre visibles le travail d’ensemble, les blocages et les décisions. L’objectif est de pouvoir agir quand il reste plusieurs options.

## Pourquoi cette discipline compte pour l’entreprise

Le logiciel soutient les opérations internes et les interactions avec les clients, par exemple via un site ou une application mobile. Le Product Manager relie le besoin et l’objectif de l’organisation à un résultat que l’équipe peut vérifier. Un produit peut être techniquement livré et encore échouer à soutenir l’activité attendue.

| Terme | Sens retenu |
| --- | --- |
| Avancement observable · Observable progress | Ce que l’on peut montrer ou vérifier, avec une date et une preuve identifiables. |
| Intégration · Integration | Assemblage des fonctions de manière à vérifier un comportement d’ensemble. |
| Goulot d’étranglement · Bottleneck | Dépendance ou capacité limitée qui bloque le flux de travail. |
| Boucle de retour · Feedback loop | Montrer, obtenir un retour, prendre une décision puis vérifier son effet. |

## Application du laboratoire — Student Task Manager

Imagine une date de démonstration inchangée. Les écrans de saisie et de consultation existent séparément. Personne n’a démontré qu’un étudiant peut saisir un devoir puis retrouver sa prochaine échéance. Le connecteur est connu d’une seule personne.

1. Définir un premier parcours de bout en bout avec une finalité utilisateur et une preuve visible.
2. Prévoir une revue technique de l’assemblage et une observation auprès d’étudiants. Noter les preuves séparément.
3. Identifier la dépendance au connecteur, convenir d’un relais et rendre le prochain contrôle visible à l’équipe.
4. Si le parcours est trop large pour la date de démonstration, soumettre des options au décideur et consigner son arbitrage.

Ces étapes sont des pratiques proposées pour appliquer la leçon. La transcription raconte un échec et annonce les sujets de la spécialisation. Elle ne prescrit ni cadence fixe, ni méthode précise d’intégration ou d’estimation.

## Erreurs fréquentes

- Additionner des tâches terminées pour conclure qu’un parcours est prêt.
- Utiliser la première démonstration tardive comme premier contrôle des attentes.
- Attendre une absence ou un retard pour parler d’une dépendance connue.
- Présenter la suppression de tests ou le travail de nuit comme un arbitrage implicite.
- Transformer une hypothèse sur le client ou un seuil de réussite en fait établi.

## À retenir

Un suivi utile permet de répondre à trois questions. Que peut-on montrer aujourd’hui ? Qu’a-t-on appris sur le besoin ? Quelle décision reste possible avant l’échéance ? La leçon donne un exemple de l’effet cumulé d’une intégration et d’un feedback tardifs.

[Travaux pratiques](../../../../TRAVAUX_PRATIQUES.html) · [Connaissances](KNOWLEDGE.md) · [Traçabilité](TRACEABILITY.md)
