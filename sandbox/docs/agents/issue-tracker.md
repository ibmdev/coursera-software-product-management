# Issue tracker : Markdown local

Les issues et les specs de ce sandbox sont des fichiers Markdown dans `.scratch/`.

## Conventions

- Un dossier par fonctionnalité : `.scratch/<feature-slug>/`
- La spec se trouve dans `.scratch/<feature-slug>/spec.md`
- Les issues d'implémentation sont des fichiers séparés, un par ticket : `.scratch/<feature-slug>/issues/<NN>-<slug>.md`, numérotés à partir de `01`. Jamais un fichier unique qui regroupe tous les tickets.
- L'état d'un ticket est noté sur une ligne `Status:` en haut de son fichier. Le skill `triage` n'est pas installé, donc aucun vocabulaire de labels de triage n'est configuré.
- Les commentaires et l'historique des échanges s'ajoutent en bas du fichier, sous un titre `## Comments`.

## Quand un skill demande de « publier dans l'issue tracker »

Créer un nouveau fichier sous `.scratch/<feature-slug>/`, en créant le dossier s'il n'existe pas.

## Quand un skill demande de « récupérer le ticket concerné »

Lire le fichier au chemin indiqué. L'utilisateur donne normalement le chemin ou le numéro de l'issue.

## Opérations de wayfinding

Utilisées par `/wayfinder`. La **map** est un fichier, avec un fichier **enfant** par ticket.

- **Map** : `.scratch/<effort>/map.md`. Elle contient les sections Notes / Decisions-so-far / Fog.
- **Ticket enfant** : `.scratch/<effort>/issues/NN-<slug>.md`, numéroté à partir de `01`, avec la question dans le corps. Une ligne `Type:` donne le type de ticket (`research`/`prototype`/`grilling`/`task`), une ligne `Status:` donne son état (`claimed`/`resolved`).
- **Blocage** : une ligne `Blocked by: NN, NN` en haut du fichier. Le ticket est débloqué quand tous les fichiers listés sont `resolved`.
- **Frontière** : parcourir `.scratch/<effort>/issues/` pour trouver les fichiers ouverts, non bloqués et non réclamés. Le plus petit numéro passe en premier.
- **Réclamer** : passer à `Status: claimed` et enregistrer le fichier avant tout travail.
- **Résoudre** : ajouter la réponse sous un titre `## Answer`, passer à `Status: resolved`, puis ajouter un pointeur de contexte (résumé + lien) dans la section Decisions-so-far de `map.md`.
