# TP-PRJ-01 — Étape 1 : séance de grilling en cours

**Statut** : terminé. Le livrable est [01-plan-entretien.md](01-plan-entretien.md). **Dernière séance** : 2026-12-12.
**Skill** : `/grill-me` → `grilling` (Matt Pocock f72828b).
**Reprise** : demander à Claude de relire ce fichier et de reprendre la série 2, puis répondre par numéro.

Ce fichier enregistre l'échange : les questions et recommandations viennent de Claude, les décisions viennent de l'apprenant. Ce n'est pas encore le livrable `01-plan-entretien.md` demandé par l'énoncé.

## Demande d'entrée

> « Nous voudrions une application de gestion de tâches avec de l'intelligence artificielle, un tableau Kanban, des notifications et la gestion des priorités. Aujourd'hui tout le monde travaille avec des post-it et des fichiers Excel : on perd des tâches et les délais clients ne sont pas tenus. Il faudrait que ce soit prêt pour septembre. Surtout, il faut que ce soit simple, mes équipes n'aiment pas les outils compliqués. »
> — Claire Morel, directrice des opérations, Studio Kerlan

Objectif fixé par l'apprenant : préparer l'entretien avec la cliente ; rester en conception.

## Série 1 — tranchée

| # | Question | Recommandation de Claude | Décision de l'apprenant |
|---|---|---|---|
| Q1 | Statut des quatre fonctionnalités (IA, Kanban, notifications, priorités) | Ce sont des idées de solution. Ne pas les aborder soi-même en entretien ; si Claire en parle, demander « qu'est-ce que ça vous permettrait de faire ? ». L'IA ne répond à aucun problème cité. | Oui |
| Q2 | Deux symptômes, un seul problème ? | Traiter « tâches perdues » et « délais non tenus » séparément ; leur lien est une hypothèse. Pour chacun : un exemple récent et concret, un ordre de grandeur s'il existe, sans en inventer. | Oui |
| Q3 | Claire représente-t-elle les utilisateurs ? | Claire est la commanditaire, pas une utilisatrice représentative. Cartographier les parties prenantes et obtenir un accès direct à deux ou trois membres des équipes. Ce qu'elle rapporte des besoins des équipes reste à confirmer. | Oui |
| Q4 | « Prêt pour septembre » : contrainte ou souhait ? | Souhait tant que la raison est inconnue. Demander pourquoi septembre et ce qui se passe si c'est plus tard. Aucun engagement de contenu en entretien ; l'échéance servira à délimiter la V1. | Oui |
| Q5 | Que veut dire « simple » ? | Le rendre observable : un outil rejeté par les équipes et pourquoi, ce qui fait que les post-it fonctionnent encore. Noter la tension entre « simple » et quatre fonctionnalités dont l'IA, sans la trancher. | Oui |
| Q6 | Ce que l'entretien doit produire | Comprendre le problème et le fonctionnement actuel. En sortie : fonctionnement décrit par des exemples, parties prenantes et accès, raison de l'échéance, définition observable de « simple », inconnues restantes. Aucune proposition de solution. | Oui |

## Série 2 — tranchée

| # | Question | Recommandation de Claude | Décision de l'apprenant |
|---|---|---|---|
| Q1 | D'où viennent les tâches ? | Cœur de l'entretien : faire raconter le trajet d'une demande client récente, de l'arrivée à la livraison, puis celui d'une tâche perdue. Noter où la perte s'est produite (entrée, transmission, suivi) sans conclure sur un seul exemple. | Oui |
| Q2 | Qui fixe les priorités aujourd'hui ? | Question d'organisation avant d'être une question d'outil : qui arbitre, comment l'arbitrage se communique, un exemple récent de conflit de priorités. | Oui |
| Q3 | À quoi Claire verra-t-elle que le problème est réglé ? | Lui demander ce qui lui ferait dire en décembre que ça a marché et ce qu'elle mesure aujourd'hui. Noter ses mots, ne proposer aucun seuil. L'absence de mesure est une information. | Oui |
| Q4 | Ne rien développer est-il une issue possible ? | Garder l'issue ouverte : demander quels outils ont été essayés et pourquoi ils ont été abandonnés. « Faut-il développer ? » se décide après, avec les faits. | **Refusée** : « c'est une exigence cliente et le cœur du sujet » |
| Q5 | Qui décide et avec quel budget ? | En fin d'entretien : qui valide la décision finale, existe-t-il une enveloppe ou un ordre de grandeur. Sans réponse, noter une inconnue. | **Refusée** : « point hors scope de l'entretien » |
| Q6 | Les clients du studio sont-ils concernés ? | Parties prenantes indirectes : comment sont-ils informés des délais et retards, se plaignent-ils. Ne pas proposer de leur ouvrir l'outil. | Inconnu, à demander à Claire |
| Q7 | Comment conduire et conclure l'entretien ? | Environ 45 min : 1. contexte et équipes ; 2. récits d'exemples concrets ; 3. simplicité et outils essayés ; 4. échéance, signal de réussite, décision et budget. Conclure en demandant l'accès à deux ou trois membres des équipes et en promettant un compte rendu écrit à faire corriger par Claire. | Oui (le budget est retiré du bloc 4 du fait du refus de Q5 ; à confirmer) |

## Série 3 — clarifications, tranchée

| # | Question | Recommandation de Claude | Décision de l'apprenant |
|---|---|---|---|
| C1 | Le refus de S2-Q4 (« une application » est une exigence) contredit S1-Q1 (les fonctionnalités sont des idées de solution). Laquelle prévaut ? | Option (a) : garder le refus de Q4 (le développement est acquis) et garder S1-Q1 (le contenu reste à questionner). Continuer à demander quels outils ont été essayés, pour comprendre ce que « simple » veut dire. | Oui. Raison de l'apprenant : savoir ce qui a déjà été essayé puis abandonné indique les solutions à ne pas proposer. |
| C2 | Le décideur et le budget sont hors entretien : où les obtenir ? | Les noter comme inconnues déclarées, à traiter dans un échange séparé avec Claire. Retirer « décision et budget » du bloc 4. | Oui |
| C3 | Faut-il délimiter le périmètre de la V1 face à septembre pendant l'entretien ? | Non : l'entretien recueille la raison de l'échéance et le signal de réussite ; la V1 se délimite après, sans engagement de contenu en séance. | Oui |

Bloc 4 de l'entretien, mis à jour : échéance et signal de réussite.

## Branches

Toutes visitées : la frontière est vide.

- Construire, acheter ou réorganiser : fermée. Le développement est acquis (S2-Q4, C1).
- Périmètre de la V1 : délimité après l'entretien (C3).
- Décideur et budget : inconnues déclarées, hors entretien (C2).

## Étape suivante : classement du courriel par l'apprenant

Propositions du courriel : 1. « Nous voudrions une application de gestion de tâches » ; 2. « avec de l'IA, un Kanban, des notifications et la gestion des priorités » ; 3. « tout le monde travaille avec des post-it et des fichiers Excel » ; 4. « on perd des tâches » ; 5. « les délais clients ne sont pas tenus » ; 6. « prêt pour septembre » ; 7. « il faut que ce soit simple » ; 8. « mes équipes n'aiment pas les outils compliqués ».

**Première version de l'apprenant** : besoin : 1 ; fait déclaré : 3, 4, 5, 8 ; idée de solution : 2 ; à expliciter par Claire : 6, 7.

**Retour de Claude** : l'apprenant accepte R1 à R5.

| # | Proposition | Classement final | Origine |
|---|---|---|---|
| 1 | Une application de gestion de tâches | Idée de solution, retenue comme contrainte (C1) | R1 |
| 2 | IA, Kanban, notifications, priorités | Idée de solution | apprenant |
| 3 | Post-it et fichiers Excel | Fait déclaré | apprenant |
| 4 | On perd des tâches | Fait déclaré ; besoin implicite à confirmer (ne plus perdre de tâches) | R2 |
| 5 | Délais clients non tenus | Fait déclaré ; besoin implicite à confirmer (tenir les délais) | R2 |
| 6 | Prêt pour septembre | Besoin (échéance), raison inconnue | R4 |
| 7 | Il faut que ce soit simple | Besoin, définition inconnue | R4 |
| 8 | Les équipes n'aiment pas les outils compliqués | Hypothèse (rapportée par Claire), à vérifier auprès des équipes | R3 |
| H1 | Post-it et Excel causent la perte des tâches (3 → 4) | Hypothèse implicite | R5 |
| H2 | Les tâches perdues causent les retards (4 → 5) | Hypothèse implicite | R5 |
| H3 | Un outil réglera ces deux problèmes | Hypothèse implicite | R5 |

## Questions ouvertes — première version de l'apprenant

1. « Décrivez-moi le process et le cycle de vie d'une tâche ? »
2. « Quel est votre objectif pour septembre en matière de production de l'application, le périmètre attendu et pour quelle raison ? »
3. « Comment allez-vous évaluer le succès de l'application et comment allez-vous mesurer qu'elle répond à vos problèmes ? »
4. « Peut-on s'entretenir avec les utilisateurs finaux pour observer leur façon de travailler durant une journée entière et nous permettre d'identifier les difficultés rencontrées et leurs besoins ? »

Retour de Claude : 4 questions sur 8 minimum. Q1 est trop générale ; Q2 contredit C3 et S1-Q1 ; Q3 suppose la solution ; Q4 est conforme à S1-Q3. Les thèmes non couverts sont les priorités, la simplicité et les outils abandonnés, les retards et les clients du studio. En attente de la version révisée.

## Questions ouvertes — version révisée

Décision de l'apprenant : adopter les reformulations de Claude pour Q1 à Q4 et ajouter les quatre thèmes manquants. Ce sont les thèmes que l'apprenant a choisis ; les formulations de Claude (Q6 à Q9) attendent sa validation.

| # | Question | Thème / décision | Formulation |
|---|---|---|---|
| 1 | Racontez-moi la dernière demande client que vous avez reçue, de son arrivée jusqu'à sa livraison. | S2-Q1, phrase 4 | Claude, adoptée |
| 2 | Racontez-moi la dernière fois qu'une tâche a été perdue. | S2-Q1, H1 | Claude, adoptée |
| 3 | Racontez-moi le dernier retard sur un délai client. Qu'est-ce qui s'est passé ? | S1-Q2, phrase 5, H2 | Claude, à valider |
| 4 | Quand deux demandes urgentes arrivent en même temps, qui décide laquelle passe en premier ? Racontez-moi la dernière fois. | S2-Q2 | Claude, à valider |
| 5 | Quels outils avez-vous déjà essayés ? Pourquoi les avez-vous abandonnés ? | S1-Q5, C1, phrases 7-8 | Claude, à valider |
| 6 | Qu'est-ce qui fait que les post-it et Excel sont encore utilisés aujourd'hui ? | S1-Q5, phrase 3 | Claude, à valider |
| 7 | Comment vos clients apprennent-ils qu'une livraison sera en retard ? | S2-Q6 | Claude, à valider |
| 8 | Pourquoi septembre ? Que se passe-t-il si c'est plus tard ? | S1-Q4, phrase 6 | Claude, adoptée |
| 9 | Qu'est-ce qui vous ferait dire, d'ici fin d'année, que le problème est réglé ? Qu'est-ce que vous mesurez aujourd'hui ? | S2-Q3 | Claude, adoptée |
| 10 | (Clôture) Pouvons-nous convenir d'une rencontre avec vos différents collaborateurs (différents profils) pour observer leur travail sur une ou deux heures ? | S1-Q3, phrase 8 | Apprenant (reformulée après le retour de Claude) |

Validation : l'apprenant valide les formulations Q3 à Q7 et reformule Q10. Résultat enregistré dans [01-plan-entretien.md](01-plan-entretien.md).

## Reste à faire pour terminer l'étape 1 (rappel de l'énoncé)

- Pour toute question dont seule Claire connaît la réponse, répondre « inconnu, à demander à Claire » plutôt que valider la recommandation.
- Noter au moins une recommandation de grilling refusée, avec la raison. Fait : série 2, Q4 et Q5.
- Quand la frontière est vide, demander le classement de chaque phrase du courriel (fait déclaré, besoin, idée de solution, hypothèse, inconnue) et la liste des questions ouvertes ; corriger ce classement soi-même.
- Enregistrer le résultat dans `livrables/TP-PRJ-01/01-plan-entretien.md`, avec 8 à 12 questions ouvertes.
- Étape 0 : écrire `livrables/TP-PRJ-01/notes.md` avec la liste affichée par `/skills`.
