# L02-TP01 — Préparer une démonstration avec Matt Pocock

**Ta mission.** Tu es responsable du portail de demandes d’intervention et tech lead. Vendredi, tu dois dire au métier ce que tu pourras lui montrer. Claude joue le rôle de la personne qui t’aide à clarifier le problème.

## 1. Démarrer l’entretien

Ouvre PowerShell dans le sandbox de référence et lance une nouvelle session avec Matt Pocock. Vérifie que le prototype SPM n’est pas chargé. Ce TP est une séance de formation distincte de CASE-001.

    Set-Location -LiteralPath 'C:/developpement/coursera/bootcamp-coursera/software-product-management-skills/sandbox'
    Get-Location
    Get-ChildItem -Force -Directory -LiteralPath .claude/skills
    claude

## 2. Coller le prompt

> /grill-with-docs
>
> Tu m’aides à préparer la démonstration vendredi d’un portail interne de demandes d’intervention. Le formulaire enregistre une panne et le connecteur crée un ticket quand on les teste séparément. Personne n’a encore vérifié le parcours complet. Le référent du connecteur est absent. Il reste cinq jours-personnes : trois pour relier formulaire et ticket, deux pour vérifier qu’un renvoi après absence de réponse ne crée pas de doublon. Ces deux vérifications sont obligatoires pour déclarer la démonstration prête. L’export CSV, estimé à trois jours-personnes, est optionnel. Le métier décide du périmètre et le tech lead confirme la préparation technique.
>
> Pose-moi des questions en français pour préparer vendredi. Aide-moi à préciser ce qu’on peut montrer, le test qui le prouvera et la décision à demander au métier. Reste à la conception. Aucun code, ticket, service externe ou commit.

## 3. Faire le point

1. Réponds comme responsable de l’application avec la [fiche des faits du TP](../../../../../evaluations/C1-M1-L02/PROTOCOLE.md). Dis « je ne sais pas » si la réponse n’y figure pas.
2. À la fin de l’entretien, demande à Claude de résumer en trois lignes : **ce qu’on veut montrer**, **le test encore à faire** et **la décision à prendre**.
3. Copie ces lignes et un échange qui les justifie. Vérifie que Claude présente le test comme restant à faire et identifie qui peut reprendre le connecteur ou explique que le relais reste à désigner.

**Exemple de note après l’entretien.** « À montrer : une panne déclarée devient un ticket dans l’autre outil. À vérifier : l’identifiant du ticket correspond bien à la panne de test. À décider : demander au métier de reporter l’export CSV. »

**Tu as terminé** si ta note permet à un collègue de savoir quoi tester et à la responsable métier de savoir ce qu’elle doit décider. Utilise ensuite L02-EV01 et L02-EV03 dans la [grille du TP](../../../../../evaluations/C1-M1-L02/PROTOCOLE.md#critères-et-preuves).
