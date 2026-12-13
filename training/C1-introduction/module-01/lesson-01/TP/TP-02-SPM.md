# CASE-002 — Éprouver spm-product-vision

**Ce que tu vas apprendre.** Vérifier qu’une vision produit dit à qui elle s’adresse, quel problème elle traite et comment vérifier qu’elle aide vraiment. Tu réutilises Student Task Manager et tes réponses de CASE-001.

## 1. Préparer une autre session

Attends d’avoir archivé [CASE-001](TP-01-MATT-POCOCK.md). Une **session SPM seule** utilise le prototype spm-product-vision sans les skills Matt Pocock. Utilise un dossier de test séparé, hors du dépôt parent, et place une copie du [prototype](../../../../../skills/spm-product-vision/README.md) dans son dossier .claude/skills/spm-product-vision/. Conserve le même modèle. [Protocole des sessions](../../../../../evaluations/PROTOCOLE.md)

Dans PowerShell, depuis le dossier de test, vérifie l’emplacement, le dépôt et les skills avant de lancer la dernière commande. Si Git indique la racine bootcamp-coursera, change de dossier. L’absence de dépôt Git est acceptable pour cet essai de conception.

    Get-Location
    git --no-optional-locks rev-parse --show-toplevel
    Get-ChildItem -Force -Directory -LiteralPath .claude/skills
    claude

## 2. Coller le prompt et examiner la vision

> /spm-product-vision
>
> Pour Student Task Manager, formalise une vision produit d’après les faits ci-dessous. Les étudiants veulent organiser leurs devoirs, leurs révisions et leurs échéances. Demande uniquement les précisions qui changent la vision. Indique ce qui reste à confirmer et propose une preuve utilisateur. Arrête-toi à la conception.

1. Réutilise les réponses de CASE-001. Si un fait reste inconnu, dis-le.
2. Copie la vision initiale dans tes notes. Souligne une phrase qui décrit le besoin et une phrase qui décrit comment observer un utilisateur.
3. Demande à Claude de réviser une hypothèse. Vérifie que le statut de la vision reste « Brouillon » jusqu’à une approbation explicite. Si tu approuves la vision, vérifie que le changement de statut est consigné.

## 3. Vérifier le résultat

**Exemple sur un autre cas.** Pour une application de réservation de salles, « un assistant trouve et réserve une salle libre sans aide » décrit ce que tu peux observer. « L’application sera un succès » n’indique aucune observation possible.

Commence par noter **besoin**, **observation proposée** et **statut de la vision**. Ensuite, renseigne les autres points PV-001 à PV-010 avec la [spécification](../../../../../skills/spm-product-vision/SPEC.md) et la [fiche de preuves](../../../../../evaluations/MODELE_PREUVES.md). Si une affirmation semble inventée, cite-la et compare-la aux faits fournis avant de corriger ou de rejouer.

**Tu as terminé** si tu peux montrer la vision, une hypothèse encore ouverte et une observation qui aiderait à la vérifier. L’approbation du document reste une décision distincte d’un futur essai avec des étudiants.
