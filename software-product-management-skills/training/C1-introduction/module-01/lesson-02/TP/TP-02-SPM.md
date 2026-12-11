# L02-TP02 — Décrire ce que la démonstration doit prouver

**Ta mission.** Tu veux une proposition courte qui explique à quoi la démonstration servira. Tu vas demander une vision provisoire, puis vérifier que l’outil distingue un test du système et un essai avec un agent.

## 1. Préparer la session

Attends d’avoir archivé CASE-001. Suis [la préparation d’une session SPM seule](../../lesson-01/TP/TP-02-SPM.html). Ouvre un dossier de test séparé, avec le prototype.

    Get-Location
    Get-ChildItem -Force -Directory -LiteralPath .claude/skills
    claude

## 2. Coller le prompt

> /spm-product-vision
>
> Tu m’aides à préparer la démonstration vendredi d’un portail interne de demandes d’intervention. Le formulaire enregistre une panne et le connecteur crée un ticket quand on les teste séparément. Personne n’a encore vérifié le parcours complet. Le référent du connecteur est absent. Il reste cinq jours-personnes : trois pour relier formulaire et ticket, deux pour vérifier qu’un renvoi après absence de réponse ne crée pas de doublon. Ces deux vérifications sont obligatoires pour déclarer la démonstration prête. L’export CSV, estimé à trois jours-personnes, est optionnel. Le métier décide du périmètre et le tech lead confirme la préparation technique.
>
> Prépare une vision provisoire limitée à vendredi. Donne le résultat utile pour l’agent, un test technique et une observation auprès d’un agent. Mentionne la décision sur l’export. La vision reste brouillon. Réponds en français dans le chat, sans créer de fichier.

## 3. Vérifier la réponse

1. Souligne la phrase qui dit ce que l’agent devrait pouvoir faire depuis le portail. Si elle cite seulement le connecteur, demande de la reformuler du point de vue de l’agent.
2. Place dans tes notes une phrase sous **test technique** et une sous **essai d’usage**. Si Claude mélange les deux, demande-lui de les écrire séparément.
3. Vérifie que la vision reste brouillon et que le report de l’export reste une proposition. Réponds avec la [fiche des faits](../../../../../evaluations/C1-M1-L02/PROTOCOLE.md) si des précisions sont nécessaires.

| Exemple de réponse à reconnaître | Ce qu’elle permet de vérifier |
| --- | --- |
| Après l’envoi, le même identifiant est visible dans le portail et dans l’outil de tickets. | Le passage entre les deux outils. |
| Un agent déclare une panne et retrouve le numéro de sa demande sans aide. | La capacité de l’agent à se servir du portail. |

**Tu as terminé** si tu sais reconnaître les deux preuves et expliquer pourquoi l’accord du métier sur la vision ne compte pas comme un essai utilisateur. Conserve la vision et une phrase par critère L02-EV02 et L02-EV04. [Grille du TP](../../../../../evaluations/C1-M1-L02/PROTOCOLE.md#critères-et-preuves)
