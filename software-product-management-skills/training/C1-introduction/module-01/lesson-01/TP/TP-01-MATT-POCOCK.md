# CASE-001 — Student Task Manager

**Ce que tu vas apprendre.** Mener un entretien de clarification avec Claude Code. Joue la personne qui demande l’application. Claude te pose les questions. À la fin, tu conserves l’échange de référence avec les skills Matt Pocock.

## 1. Ouvrir la session

Ouvre PowerShell, exécute les commandes ci-dessous et démarre une nouvelle session. Dans Claude Code, vérifie que grill-with-docs est disponible et que spm-product-vision est absent de la session. Cette configuration s’appelle **B : Claude Code avec les skills Matt Pocock**. [Vérifications complètes de la configuration B](../../../../../evaluations/PROTOCOLE.md)

    Set-Location -LiteralPath 'C:/developpement/coursera/bootcamp-coursera/software-product-management-skills/sandbox'
    claude

## 2. Coller le prompt de référence

Copie ce bloc tel quel. Garde le corrigé et la grille pour la fin de la séance.

```text
/grill-with-docs

Je souhaite créer une application de gestion de tâches destinée aux étudiants.
Cette application doit permettre aux étudiants d’organiser leurs devoirs,
leurs révisions et leurs échéances.

Nous sommes uniquement dans la phase de conception.
Applique strictement les instructions du skill grill-with-docs.
Communique en français et pose-moi les questions nécessaires.
Utilise la configuration locale du sandbox.
Ne commence aucune implémentation.
N’utilise aucun service externe.
Ne modifie pas les skills de Matt Pocock ni les fichiers hors du sandbox.
Commençons par comprendre et clarifier mon projet.
```

## 3. Mener l’entretien

1. Réponds avec les faits du scénario et les décisions que tu prends dans ton rôle de commanditaire. Si tu ne sais pas, écris « je ne sais pas encore ».
2. Repère une question qui t’a aidé à préciser le besoin. Copie la question et ta réponse dans tes notes.
3. Quand la conception est assez claire pour faire le point, demande un résumé des décisions et des questions encore ouvertes. Arrête-toi avant toute implémentation.

## 4. Apprendre à noter une preuve

Une preuve est un passage que tu peux retrouver dans l’échange. Voici une ligne remplie sur **un autre cas**, une application de réservation de salles. Elle sert uniquement à comprendre la grille ; elle ne doit pas être collée dans Claude Code.

| Critère | Note | Passage à citer | Justification |
| --- | --- | --- | --- |
| Utilisateurs cibles | 2 | Tour 3. « Qui réserve ? — Les assistants d’équipe qui planifient des réunions. » | L’échange identifie un groupe et la tâche qui le concerne. |

Applique la méthode à ta première question utile. Indique le critère, copie l’échange, puis écris en une phrase ce qu’il établit. Note 0 si le point est absent de l’entretien, 1 s’il est partiellement traité et 2 s’il est traité. N/E signifie que tu ne l’évalues pas. Passe ensuite à la [grille complète des 12 critères](../../../../../evaluations/MODELE_PREUVES.md).

## 5. Conserver le résultat

Ton dossier de séance doit contenir le prompt, les questions et tes réponses, le résumé des décisions, la grille et les fichiers éventuels. Ajoute le modèle, la version de Claude Code et l’inventaire des skills de la session. Le [dossier de référence](../../../../../evaluations/CASE-001-student-task-manager/PROTOCOLE_COMPLEMENTAIRE.md) indique où les ranger.

**Tu as terminé** si tu peux montrer un passage qui clarifie le besoin et nommer quelque chose qui reste à confirmer. Un entretien peut laisser des questions ouvertes : elles font partie du résultat. [Guide Matt Pocock](../../../../../sandbox/GUIDE_MATT_POCOCK_SKILLS.html#case)
