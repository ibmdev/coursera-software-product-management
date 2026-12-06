# Protocole comparatif — Student Task Manager

**État.** Protocole préparé. Aucune session ni résultat n’est archivé.

| Configuration | Contenu | Usage |
|---|---|---|
| A | Claude Code seul dans un environnement propre | Contrôle. Reprendre le contexte métier et la demande de conception sans commande de skill. |
| B | Claude Code et les 12 skills Matt Pocock verrouillés | CASE-001, référence. Utiliser le prompt canonique. Pour comparer une synthèse, ajouter une demande neutre après l’entretien. |
| SPM seul | Claude Code et le prototype évalué | CASE-002, exercice formatif pour attribuer les comportements du prototype. |
| C | Inventaire B et prototype SPM | CASE-003. Mesurer l’apport de la synthèse produit à partir du même contexte que B. |

## Préparer une exécution

1. Geler les documents métier initiaux, le modèle, la version de Claude Code et les versions des skills. Fixer la règle d’arrêt à la conception.
2. Ouvrir une session neuve par configuration dans une copie propre. Examiner l’inventaire réellement chargé, les instructions héritées, extensions, plugins, ressources globales et outils actifs. Relever les différences. Si des skills additionnels restent chargés en A ou B, qualifier la session comme non comparable avant de commencer.
3. Préparer une fiche de réponses alignée avec le scénario ou figer les réponses de la première session pédagogique. Rejouer les mêmes faits dans les configurations comparées. Répondre « non précisé » aux données absentes. Une question jamais posée reste un résultat exploitable.
4. Dans CASE-001 utiliser [le prompt canonique](../training/C1-introduction/module-01/lesson-01/TP/TP-01-MATT-POCOCK.md). Pour A, retirer la commande et les références aux instructions du skill tout en conservant le besoin. Pour C, partir du même entretien. Ne pas communiquer la grille à l’agent. Pour isoler l’apport de la vision, comparer des synthèses sur le même transcript et relever l’intervention supplémentaire.
5. Après chaque séance, archiver le prompt, les échanges, les réponses, les versions, les livrables et la grille datée dans le dossier du cas, avec un sous-dossier par exécution. Les résultats d’un utilisateur et les exemples pédagogiques restent identifiables.

## Noter et comparer

Reprendre EV-001 à EV-012 du [plan historique](../sandbox/PLAN_DE_TRAVAIL_SPM.md#5-grille-dévaluation-case-001). Utiliser [le modèle de preuve](MODELE_PREUVES.md) pour chaque configuration. Noter 0 absent, 1 partiel, 2 couvert, N/E non évalué. Comparer les mêmes critères et indiquer la couverture commune. Score sur critères évalués = somme des notes divisée par deux fois le nombre de critères évalués. Conserver les notes individuelles, le nombre de tours, les questions répétées, les inventions et la durée. Tester les résultats critiques sur plusieurs exécutions comparables. Un manque critique ne disparaît pas dans une moyenne.

## Tracker local et protection du dépôt parent

Le contrat local fait foi sous sandbox/. Pour to-spec, écrire le livrable dans .scratch/<feature>/spec.md. Le label ready-for-agent ne déclenche aucun triage. Si l’état d’un ticket doit être noté, utiliser sa ligne Status: et documenter la convention retenue pour le TP. Ne pas solliciter GitLab Issues.

Les trois cas de la leçon s’arrêtent avant l’implémentation. Le skill implement comporte des étapes de commit. Toute extension future qui l’utilise doit partir d’un répertoire de test isolé du dépôt parent. Vérifier la racine Git effective et n’autoriser un commit de test qu’avec l’accord de l’utilisateur. Les skills tiers ne nécessitent aucune modification.

Avant d’évaluer un skill SPM, contrôler ses métadonnées et ses références. Distinguer vérifications statiques, cas comportementaux, déclenchement, intégration et non-régression. Toute validation finale demande une revue humaine.
