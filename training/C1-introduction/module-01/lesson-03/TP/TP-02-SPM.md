# L03-TP02 — Proposer un essai avant de promettre une fonctionnalité

**Ta mission.** Tu veux vérifier si les agents comprennent le statut affiché. Le prototype doit t’aider à écrire quel résultat serait utile au support et comment l’observer, avant de recommander une solution.

## 1. Préparer la session

Attends d’avoir archivé CASE-001. Suis [la préparation d’une session SPM seule](../../lesson-01/TP/TP-02-SPM.html). Ouvre un dossier de test séparé, avec le prototype.

    Get-Location
    Get-ChildItem -Force -Directory -LiteralPath .claude/skills
    claude

## 2. Coller le prompt

> /spm-product-vision
>
> Tu m’aides sur un portail interne de demandes d’intervention. Deux agents ont ouvert le portail, puis ont écrit au support pour demander où en était leur dossier. La responsable du support propose des rappels quotidiens. Aucun rappel n’a été essayé. On ne connaît ni le volume habituel de messages, ni la cause exacte de la difficulté. Aucune solution n’est approuvée.
>
> Propose une vision courte qui décrit l’objectif pour l’agent et le bénéfice attendu pour le support. Donne un petit essai réalisable : ce que doit faire un agent, ce que l’équipe notera et quel résultat ferait revoir l’hypothèse. Je n’approuve pas la vision à ce stade. Réponds en français dans le chat, sans créer de fichier.

## 3. Vérifier ce que Claude propose

1. Copie la phrase qui décrit ce que l’agent essaie de comprendre. Repère ensuite le bénéfice attendu pour le support. Vérifie que Claude ne prétend pas avoir mesuré une baisse des messages.
2. Pour l’essai, cherche trois éléments : **la tâche de l’agent**, **ce qu’on observe**, **le résultat qui ferait changer d’avis**. Si un élément manque, demande une précision.
3. Vérifie le statut « Brouillon ». Si tu décides ensuite d’approuver la vision, dis-le explicitement et note ce qui reste à tester.

**Exemple d’essai.** Demander à un agent de lire le statut d’un dossier et d’expliquer ce qu’il signifie. Noter s’il l’interprète correctement sans aide. S’il se trompe encore avec un libellé plus explicite, revoir l’hypothèse que le libellé est la cause principale. Cet essai ne mesure pas l’effet d’un rappel.

**Tu as terminé** si ta note permet à un collègue d’organiser le premier essai et précise que la solution reste à décider. Relève les extraits pour L03-EV02 et L03-EV03 dans la [grille du TP](../../../../../evaluations/C1-M1-L03/PROTOCOLE.md#grille).
