# Migration et retour arrière

L’état initial du 6 décembre 2026 est conservé dans [l’archive ZIP](../archive/migration-2026-12-06/etat-initial.zip). [L’inventaire](../archive/migration-2026-12-06/inventaire-initial.json) recense les chemins, les dossiers vides, les tailles, les empreintes des fichiers et l’empreinte de l’archive. La sauvegarde inclut les fichiers non suivis.

Les chemins de la leçon, des anciens tableaux de bord et de la configuration du sandbox ont été conservés.

## Alignement sur V0.2

Une [seconde sauvegarde](../archive/alignement-v02-2026-12-06/avant-alignement.zip) et son [inventaire d’empreintes](../archive/alignement-v02-2026-12-06/inventaire.json) couvrent l’état avant réorganisation.

| Ancien emplacement | Emplacement de référence |
|---|---|
| C1-M1-L01_BETTER_SOFTWARE.md et HTML | COURS.md, COURS.html et KNOWLEDGE.md dans le dossier de la leçon |
| knowledge/TRACEABILITY.md | Index global vers le TRACEABILITY.md de chaque leçon |
| PARCOURS.html | EXERCICES.html dans le dossier de formation |
| TP/CASE-001.md à TP/CASE-003.md | TP-01-MATT-POCOCK.md, TP-02-SPM.md et TP-03-INTEGRATION.md |
| Modèle, références et exemple du prototype | templates/product-vision.md, references/principles.md, examples/student.md |

Les anciens chemins renvoient vers les pages de référence. Les liens HTML de transition conservent les fragments. Les fichiers de la livraison V0.2 sont préservés dans [une archive vérifiée](../archive/livraison-v02/SPM_C1_M1_L01_V02.zip). Le registre, le plan actif et les conventions restent communs à toutes les leçons, aux emplacements du laboratoire.

Le [plan actif](PLAN_DE_TRAVAIL.md) reste dans docs/. Le plan historique conserve son chemin et son prompt.

## Reprendre les données de suivi antérieures

1. Ouvrir séparément [le plan historique](../sandbox/PLAN_DE_TRAVAIL_SPM.html) et [l’infographie historique](../sandbox/INFOGRAPHIE_SPM.html) dans le navigateur et le profil d’origine, depuis les mêmes chemins.
2. Sur chaque page contenant des saisies, exporter le JSON. Donner aux fichiers des noms différents avant une éventuelle transmission. Le navigateur peut utiliser un stockage distinct pour chaque page locale.
3. Conserver les deux exports bruts. Rapprocher notes et résultats à partir des preuves des cas. Les anciennes cases cochées servent de contexte de reprise.
4. Si les exports sont fournis, conserver les originaux dans un dossier de reprise autorisé et tenir un journal de leur rapprochement. L’archivage des anciennes pages attend cette vérification.

## Revenir à l’état initial

Extraire le ZIP dans un emplacement de récupération vide et comparer ses empreintes à l’inventaire. Comparer ensuite les fichiers récupérés au projet courant. Restaurer les chemins voulus après avoir préservé les modifications ultérieures. Toute suppression de nouveaux fichiers demande ton accord.

## Retrait du 2026-12-11

Avec l’accord de l’apprenant, le parcours ne comporte plus que des TP dans Claude Code. Ont été supprimés : EXERCICES et CORRIGES (Markdown et HTML) de L01 à L03, PARCOURS.html, les renvois CASE-001.md à CASE-003.md, C1-M1-L01_BETTER_SOFTWARE.md et .html, create-spm-structure.ps1 et le dossier vide examples/. Les fichiers de l’inventaire initial restent récupérables dans l’archive de ce dossier ; les autres dans l’historique Git (commit d099bd7) pour L01. Les exercices de L02 et L03 n’avaient jamais été commités.
