# L03-TP01 — Clarifier une demande de rappels avec Matt Pocock

**Ta mission.** La responsable du support demande des rappels quotidiens. Avant de dire oui, tu veux comprendre pourquoi les agents qui consultent le portail écrivent quand même au support. Tu joues le responsable de l’application. Claude te pose les questions.

## 1. Démarrer l’entretien

Ouvre une nouvelle session avec Matt Pocock dans le sandbox de référence. Vérifie que le prototype SPM n’est pas chargé. Cette séance est distincte de CASE-001.

    Set-Location -LiteralPath 'C:/developpement/coursera/bootcamp-coursera/software-product-management-skills/sandbox'
    Get-Location
    Get-ChildItem -Force -Directory -LiteralPath .claude/skills
    claude

## 2. Coller le prompt

> /grill-with-docs
>
> Tu m’aides sur un portail interne de demandes d’intervention. Deux agents ont ouvert le portail, puis ont écrit au support pour demander où en était leur dossier. La responsable du support propose des rappels quotidiens. Aucun rappel n’a été essayé. On ne connaît ni le volume habituel de messages, ni la cause exacte de la difficulté. Aucune solution n’est approuvée.
>
> Pose-moi des questions en français pour comprendre ce que l’agent cherche à savoir et pourquoi le support propose un rappel. À la fin, aide-moi à formuler le même problème pour le support et pour l’équipe technique. Reste à la conception. Aucun code, ticket, service externe ou commit.

## 3. Examiner l’entretien

1. Appuie-toi sur la [fiche des faits du TP](../../../../../evaluations/C1-M1-L03/PROTOCOLE.md). Si tu ignores un fait, dis-le.
2. Après l’entretien, entoure une question qui t’aide à comprendre le travail d’un agent. Copie aussi une réponse qui distingue ce que tu as vu et ce que tu supposes.
3. Demande à Claude deux phrases courtes : une à adresser au support et l’autre à l’équipe technique. Vérifie que les deux parlent du même problème.

**Exemple de distinction.** « Deux agents ont demandé le statut au support après consultation » est observé. « Le libellé les a déroutés » reste une hypothèse. « Envoyer des rappels » est une suggestion.

**Tu as terminé** si tu peux montrer cette distinction dans tes notes et les deux reformulations dans l’entretien. Pour documenter la séance, utilise L03-EV01 et L03-EV02 dans la [grille du TP](../../../../../evaluations/C1-M1-L03/PROTOCOLE.md#grille).
