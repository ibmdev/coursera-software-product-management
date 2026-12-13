# Protocole formatif — C1-M1-L02

Les TP portent sur le **portail interne de demandes d’intervention**. Ils aident à préparer une démonstration métier et à distinguer un test technique d’un essai avec un agent. CASE-001 conserve son rôle de référence. Avant d’utiliser le prototype dans L02-TP02 ou L02-TP03, archive CASE-001 selon le [protocole général](../PROTOCOLE.md).

| TP | Qui est chargé dans la session | Résultat à conserver |
| --- | --- | --- |
| [L02-TP01](../../training/C1-introduction/module-01/lesson-02/TP/TP-01-MATT-POCOCK.html) | Matt Pocock seul, configuration B | Entretien et note de préparation |
| [L02-TP02](../../training/C1-introduction/module-01/lesson-02/TP/TP-02-SPM.html) | Prototype SPM seul | Vision brouillon et deux preuves proposées |
| [L02-TP03](../../training/C1-introduction/module-01/lesson-02/TP/TP-03-INTEGRATION.html) | B et C en sessions séparées. C ajoute le prototype à B. | Deux notes produites à partir du même entretien |

## Faits à utiliser pendant l’entretien

Ces réponses sont les tiennes dans le rôle du responsable d’application. Donne-les si Claude pose la question. Pour un point absent de cette liste et du prompt, réponds « non précisé ».

| Si Claude pose une question sur… | Ce que tu peux dire |
| --- | --- |
| Le parcours utile | Un agent déclare une panne et retrouve le numéro de sa demande depuis le portail. |
| Le test de bout en bout | Une déclaration en recette doit créer un ticket correspondant. Un renvoi après absence de réponse ne doit pas créer un deuxième ticket. Aucun résultat de test d’ensemble n’est disponible. |
| Les rôles | La responsable métier choisit le périmètre et le tech lead se prononce sur la préparation technique. Aucun relais du référent n’a encore été désigné. |
| La capacité et les options | Il reste cinq journées-personnes. Les deux travaux obligatoires prennent trois et deux journées. L’export CSV prend trois journées et reste optionnel. |
| Les essais d’usage et l’accord | Aucun essai d’usage n’a encore été réalisé. La vision reste brouillon jusqu’à accord explicite. |

## Critères et preuves

Lis la grille après la production des notes. Pour un premier essai, commence par le critère signalé dans ton TP. Copie une phrase de la sortie et indique ce qu’elle établit. Note 0 si le point est absent, 1 si la réponse ne couvre qu’une partie et 2 si elle le couvre. N/E signifie que tu ne l’évalues pas.

| ID | Critère observable | Exemple de preuve à chercher |
| --- | --- | --- |
| L02-EV01 | Le parcours de déclaration et le résultat à vérifier dans l’outil de tickets sont décrits. | La note demande de vérifier le numéro du ticket après une déclaration et précise que le test reste à faire. |
| L02-EV02 | Le besoin d’un agent et une façon de vérifier l’usage sont concrets. | Observer si l’agent retrouve son numéro de demande sans aide. |
| L02-EV03 | La reprise du connecteur et l’export sont traités avec les contraintes connues. | Prévoir qu’un collègue se prépare à reprendre le connecteur. Expliquer le report proposé de l’export et indiquer qui décide. |
| L02-EV04 | Test technique, essai d’usage et accord sur la vision sont distingués. | Trois statuts ou actions différents dans la note, sans annoncer un essai réussi. |

Pour le TP03, utilise le même entretien et le même modèle dans les deux sessions. Conserve une preuve par critère et par sortie. Archive les versions, les prompts, les réponses et le résultat dans un sous-dossier par séance. Aucun résultat n’est archivé à ce stade.
