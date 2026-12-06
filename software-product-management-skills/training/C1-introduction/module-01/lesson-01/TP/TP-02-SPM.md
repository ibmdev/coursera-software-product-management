# CASE-002 — Éprouver spm-product-vision

**Objectif.** Savoir formaliser une vision produit et distinguer le besoin des hypothèses et des solutions. Prérequis : CASE-001 archivé, prototype relu et environnement de test séparé préparé selon le [protocole](../../../../../evaluations/PROTOCOLE.md).

Dans un dossier de test distinct du sandbox B, hors dépôt parent si possible, copier le prototype sous .claude/skills/spm-product-vision/. Conserver le même modèle. Ouvrir PowerShell dans ce dossier et exécuter :

    Get-Location
    git --no-optional-locks rev-parse --show-toplevel
    Get-ChildItem -Force -Directory -LiteralPath .claude/skills
    claude

Vérifier que le dossier affiché est celui de l’essai. La commande Git peut signaler qu’il n’existe aucun dépôt. Si elle pointe vers bootcamp-coursera, choisir un autre espace avant le test. Vérifier également l’inventaire chargé dans la session. Réutiliser les faits fournis en CASE-001. Consigner toute donnée manquante avec le même statut que dans le premier entretien.

> /spm-product-vision
>
> Pour Student Task Manager, formalise une vision produit d’après les faits ci-dessous. Les étudiants veulent organiser leurs devoirs, leurs révisions et leurs échéances. Demande uniquement les précisions qui changent la vision. Indique ce qui reste à confirmer et propose une preuve utilisateur. Arrête-toi à la conception.

1. Apporte les mêmes réponses que dans CASE-001 quand leur question équivalente apparaît.
2. Recueille les questions, la vision, ses hypothèses et son plan de validation.
3. Vérifie PV-001 à PV-010. Demande une révision d’une hypothèse et contrôle le passage de Brouillon à Approuvée après accord explicite. Conserve une preuve par critère.
4. Si le besoin métier ou les critères sont inventés, relève les passages et rejoue après correction.

**Solution indicative.** Une vision courte cite les utilisateurs cibles confirmés, un problème observable, des objectifs, des indicateurs possibles et leurs données manquantes. La validation proposée décrit une tâche utilisateur à observer. Les limites et zones incertaines sont visibles. Le prototype rédige et structure une vision à partir des informations disponibles. Les faits de terrain et les décisions restent sous la responsabilité de l’apprenant.
