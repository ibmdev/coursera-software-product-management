# Protocole de TP accompagné

Utilisé par `/spm-learning practice` et `/spm-learning resume`.

## Démarrage

1. Lis l'énoncé du TP (chemin `enonce` dans PROGRESS.yaml). **N'ouvre pas** le dossier `reference/` du TP à ce stade : il contient le corrigé et, le cas échéant, les faits cachés d'un client simulé.
2. Si `learning/sessions/<TP-ID>.md` n'existe pas, crée-le à partir du [modèle](../../../../learning/sessions/_MODELE_SESSION.md) et passe le TP à `en_cours`, `etape_courante: 1` dans PROGRESS.yaml (après accord de l'apprenant).
3. Présente en moins de 15 lignes : contexte, objectif, connaissances (identifiants K), données d'entrée, résultat attendu, étapes, skills utilisables.
4. Demande à l'apprenant de réaliser l'étape courante. Arrête-toi là.

## Pour chaque étape

1. Lis le livrable de l'apprenant (chemin indiqué dans l'énoncé). S'il n'existe pas, demande-le.
2. Analyse-le au regard du critère « Terminé quand » de l'étape et des critères d'acceptation concernés. Cite des passages précis.
3. Pour chaque écart : explique le principe en jeu (identifiant K), puis donne **un indice**, pas la réponse. Second indice si l'apprenant le demande. La correction de l'étape n'est donnée qu'après une seconde tentative ou sur demande explicite (« montre-moi la correction »).
4. Valide les acquis : formule en une phrase ce que l'étape démontre.
5. Mets à jour le fichier de session (étape, date, observations, difficultés) et `etape_courante`.
6. Annonce l'étape suivante et attends.

## Rôles à ne pas confondre

- Quand l'énoncé prévoit un **client simulé**, il se joue dans une session séparée. Dans la session d'accompagnement, ne joue pas le client et ne révèle aucun fait caché.
- Les **décisions produit** (périmètre, priorités, arbitrages) appartiennent à l'apprenant. Tu peux recommander ; tu n'écris pas la décision à sa place.

## Clôture

1. Demande l'auto-évaluation selon la grille de l'énoncé.
2. Ouvre alors le corrigé (`reference/CORRIGE.md`) et compare, critère par critère, avec la production réelle.
3. Rédige le bilan dans le fichier de session : compétences appliquées (avec chemin du livrable), points à approfondir, prochaine activité.
4. Propose la mise à jour de PROGRESS.yaml : TP `termine`, compétences démontrées `applique_tp` avec preuve, difficultés en `a_approfondir`. `valide` uniquement si les critères de réussite sont atteints et que l'apprenant confirme.
5. Lance `python scripts/learning_status.py check`.

## Démonstration complète

Si l'apprenant demande explicitement une démonstration, réalise le TP en expliquant chaque décision, dans un fichier distinct `livrables/<TP-ID>/DEMO.md`. Une démonstration ne fait passer aucune compétence à `applique_tp`.
