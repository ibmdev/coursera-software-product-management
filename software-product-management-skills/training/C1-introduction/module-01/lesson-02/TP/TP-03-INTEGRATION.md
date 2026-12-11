# L02-TP03 — Comparer deux comptes rendus avant une démonstration

**Ta mission.** Choisir laquelle de deux notes aiderait le mieux le métier à préparer vendredi. Dans les deux sessions, Claude reçoit le même entretien. Tu observes l’apport du prototype de vision produit.

## 1. Préparer la comparaison

Garde une copie de l’entretien du [TP Matt Pocock](TP-01-MATT-POCOCK.md). Relis les deux types de preuves du [TP SPM](TP-02-SPM.md). Utilise le même modèle et deux sessions séparées. **B** contient les skills Matt Pocock. **C** contient les mêmes skills, plus le prototype. Termine et archive CASE-001 avant d’utiliser C. Vérifie depuis chaque dossier de test les skills chargés.

    Get-Location
    Get-ChildItem -Force -Directory -LiteralPath .claude/skills
    claude

## 2. Demander la note en session B

> À partir de l’entretien que je vais joindre sur le portail de demandes d’intervention, aide-moi à préparer la démonstration de vendredi. Donne le parcours à montrer, le test technique à faire, un essai à mener avec un agent et la décision sur l’export CSV. Indique qui pourrait reprendre le connecteur, ce qui reste à vérifier et qui décide. Précise si la vision est approuvée ou reste un brouillon. Garde les faits du dialogue. Réponds dans le chat sans écrire de code ni créer de ticket.

Ajoute le texte de l’entretien sous le prompt avant d’envoyer le message. Sauvegarde la réponse sous le nom **Note B**.

## 3. Demander la note en session C

> /spm-product-vision
>
> À partir de l’entretien que je vais joindre sur le portail de demandes d’intervention, aide-moi à préparer la démonstration de vendredi. Donne le parcours à montrer, le test technique à faire, un essai à mener avec un agent et la décision sur l’export CSV. Indique qui pourrait reprendre le connecteur, ce qui reste à vérifier et qui décide. Précise si la vision est approuvée ou reste un brouillon. Garde les faits du dialogue. Réponds dans le chat sans écrire de code ni créer de ticket.

Ajoute exactement la même copie de l’entretien sous le prompt avant d’envoyer le message. Sauvegarde la réponse sous le nom **Note C**.

## 4. Comparer les notes

1. Commence par une question : **que faut-il vérifier pour montrer que le formulaire et le connecteur travaillent ensemble ?** Copie la phrase de chaque note qui y répond. Écris « absent » si tu ne la trouves pas.
2. Vérifie que la phrase décrit un test à faire et qu’elle ne prétend pas qu’il a réussi. Choisis la formulation la plus utile pour préparer le test et explique ton choix en une phrase.
3. Applique la même méthode aux autres points de la [grille L02](../../../../../evaluations/C1-M1-L02/PROTOCOLE.md#critères-et-preuves). Relie chaque appréciation à une phrase de la note correspondante.

**Exemple de comparaison.** « B écrit “intégration à vérifier”. C précise qu’il faut déclarer une panne et retrouver l’identifiant dans les deux outils. C donne un contrôle que l’équipe peut réaliser. Aucune note ne doit présenter le test comme déjà réussi. »

**Tu as terminé** quand tu as les deux notes, une preuve par critère et une conclusion courte sur l’apport du prototype. Une égalité entre les notes est un résultat possible.
