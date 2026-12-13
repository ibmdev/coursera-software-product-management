# L03-TP03 — Comparer deux propositions avant de rédiger une exigence

**Ta mission.** Tu veux transmettre à ton équipe une règle testable au bon moment. Tu compares deux notes pour voir laquelle garde les faits, propose un essai utile et précise ce que le métier doit encore approuver.

## 1. Préparer la comparaison

Garde une copie de l’entretien du [TP Matt Pocock](TP-01-MATT-POCOCK.md) et relis le [TP SPM](TP-02-SPM.md). Utilise le même modèle et deux sessions séparées. **B** contient les skills Matt Pocock. **C** contient les mêmes skills, plus le prototype. Termine et archive CASE-001 avant d’utiliser C. Vérifie depuis chaque dossier de test les skills chargés.

    Get-Location
    Get-ChildItem -Force -Directory -LiteralPath .claude/skills
    claude

## 2. Demander la note en session B

> À partir de l’entretien que je vais joindre sur le portail de demandes d’intervention, prépare une note courte. Sépare ce qui a été observé, la demande de rappels et une hypothèse à vérifier. Propose un test simple, un résultat à regarder et une condition pour changer d’avis. Écris une phrase pour le support et une pour l’équipe technique. Termine par une règle candidate au format Donné, Quand, Alors. Garde les faits du dialogue. Réponds dans le chat sans écrire de code ni créer de ticket.

Ajoute l’entretien sous le prompt avant d’envoyer le message. Enregistre la réponse sous le nom **Note B**.

## 3. Demander la note en session C

> /spm-product-vision
>
> À partir de l’entretien que je vais joindre sur le portail de demandes d’intervention, prépare une note courte. Sépare ce qui a été observé, la demande de rappels et une hypothèse à vérifier. Propose un test simple, un résultat à regarder et une condition pour changer d’avis. Écris une phrase pour le support et une pour l’équipe technique. Termine par une règle candidate au format Donné, Quand, Alors. Garde les faits du dialogue. Réponds dans le chat sans écrire de code ni créer de ticket.

Ajoute la même copie de l’entretien sous le prompt avant d’envoyer le message. Enregistre la réponse sous le nom **Note C**.

## 4. Comparer les deux notes

1. Cherche d’abord la phrase qui dit pourquoi les agents appellent le support. Si Claude affirme une cause comme certaine, compare sa phrase à ce qui a réellement été observé.
2. Cherche une règle qui peut être vérifiée. Regarde si la note indique l’accord qui manque avant de la transmettre comme exigence convenue.
3. Pour chaque critère de la [grille L03](../../../../../evaluations/C1-M1-L03/PROTOCOLE.md#grille), copie une phrase de B et une phrase de C, ou écris « absent ». Termine par une décision que tu pourrais défendre devant l’équipe.

**Exemple de règle candidate.** « Donné un dossier que le service a pris en charge, quand l’agent ouvre ce dossier, alors le portail affiche “En cours de traitement”. » Elle reste une suggestion jusqu’à ce que le métier et l’équipe soient d’accord sur cette correspondance.

**Tu as terminé** si tu peux montrer une amélioration, une erreur ou une absence de différence. La séance s’arrête à la note et à la règle candidate.
