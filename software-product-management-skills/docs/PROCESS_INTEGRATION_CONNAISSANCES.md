# Processus d’intégration des connaissances

Appliquer ce processus à chaque nouvelle leçon, module ou cours Coursera. Le skill `coursera-to-skills` le pilote et le regroupe en six phases ([méthodologie](METHODOLOGIE_APPRENTISSAGE.md)). Depuis le 2026-12-11, l’étape 9 (exercices) n’est plus appliquée. Les étapes 10 à 12 produisent uniquement des TP réalisés dans Claude Code avec des skills, de préférence comme étape d’un projet fil rouge, et les inscrivent dans [le parcours](../TRAVAUX_PRATIQUES.md). Travail en français, terminologie anglaise conservée lorsqu’elle aide à réviser.

| Étape | Action et livrable |
|---|---|
| 1 | Identifier cours, module, leçon, auteur, version et passages sources. Consigner ce qui a été consulté et ce qui reste à vérifier. Référencer les originaux privés sans les publier. |
| 2 | Rédiger le support Markdown avec objectifs, théorie, définitions, exemples, erreurs fréquentes et synthèse. |
| 3 | Produire une vue HTML autonome avec schémas, comparaisons et exemples visuels. Vérifier la lisibilité et l’utilité des interactions. |
| 4 | Enregistrer les connaissances dans le registre avec leur identifiant stable, leur origine et leur statut. |
| 5 | Comparer les nouvelles entrées aux anciennes. Enrichir les entrées existantes et consigner les divergences. |
| 6 | Examiner les instructions réelles des skills Matt Pocock, des skills SPM et des workflows locaux. Qualifier la couverture à la lecture ou par preuve d’exécution. |
| 7 | Choisir entre réutiliser, enrichir, créer, modifier un workflow et documenter. Justifier chaque nouveau comportement par l’écart à couvrir. |
| 8 | Spécifier les comportements observables, leurs limites et leurs tests avant validation du skill. Tracer source, connaissance, principe, pratique, exigence et test. |
| 9 | Commencer par un exemple résolu, enchaîner des questions courtes et terminer sur une décision liée au rôle de responsable d’application ou de tech lead. Expliquer les termes nécessaires et fournir le barème et le corrigé séparément. |
| 10 | Préparer un TP Matt Pocock avec une mission explicite, des étapes courtes, les commandes, le prompt, un exemple de résultat et une façon de vérifier que la séance est terminée. |
| 11 | Préparer un TP SPM avec état du skill, conditions d’usage et critères mesurables. |
| 12 | Préparer un TP d’intégration et contrôler les doublons entre les sorties des skills. |
| 13 | Mettre à jour le portail et régénérer les vues. Contrôler les chemins relatifs et la lecture hors connexion. |
| 14 | Actualiser le plan et le changelog à partir des livrables et preuves. |
| 15 | Contrôler identifiants, traçabilité, fichiers, liens, syntaxe et critères. Présenter les hypothèses, les sources manquantes et les résultats effectivement obtenus. |

## Organisation d’une leçon

Sous knowledge/<cours>/<module>/<leçon>/, utiliser COURS.md et COURS.html pour le support, KNOWLEDGE.md pour les apports et TRACEABILITY.md pour les exigences et scénarios. Consigner les références dans SOURCES.md. Le registre central porte les identifiants stables et l’index de traçabilité renvoie vers les fiches par leçon.

Sous training/<cours>/<module>/<leçon>/, utiliser TP/ (les exercices et corrigés ont été retirés le 2026-12-11). Les TP de projet fil rouge vont sous projects/<projet>/tp/. Nommer les TP selon leur ordre pédagogique. Les protocoles et preuves d’exécution restent sous evaluations/, par cas.

Les exemples et recommandations ajoutés sont étiquetés comme tels. Une entrée dont la source manque peut conserver son identifiant et son contexte connu avec le statut à vérifier. Une préparation pédagogique peut être livrée avec ses limites documentées. Un TP réalisé ou un skill validé exige une preuve conservée.
