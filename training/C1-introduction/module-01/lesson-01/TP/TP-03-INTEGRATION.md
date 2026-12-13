# CASE-003 — Combiner entretien et vision produit

**Ce que tu vas apprendre.** Comparer deux synthèses d’un même entretien pour voir si le prototype apporte quelque chose d’utile. Termine et archive [CASE-001](TP-01-MATT-POCOCK.md), puis relis ta vision de [CASE-002](TP-02-SPM.md).

## 1. Préparer les deux sessions

- **Session B.** Claude Code avec Matt Pocock. Elle servira à obtenir une synthèse sans invoquer le prototype.
- **Session C.** Claude Code avec les mêmes skills Matt Pocock et le prototype déjà essayé. Prépare une copie de travail séparée selon le [protocole](../../../../../evaluations/PROTOCOLE.md).

Dans C, reprends le prompt CASE-001 pour l’entretien et donne les mêmes réponses à des questions équivalentes. À la fin, sauvegarde le texte de l’entretien avant d’invoquer le prototype. Note aussi toute différence entre l’entretien de référence et celui de C.

## 2. Demander les synthèses

Dans C, envoie le bloc ci-dessous. Pour comparer le travail de synthèse seul, fournis **une copie du même entretien** dans une nouvelle session B et envoie la même demande en texte ordinaire, sans la ligne /spm-product-vision. Garde séparément la séance CASE-001 de référence.

> /spm-product-vision
>
> À partir de notre entretien Student Task Manager et des décisions consignées, formalise la vision produit. Cite l’origine des faits et conserve les termes métier déjà définis. Identifie les hypothèses, les limites et une façon de vérifier le besoin auprès des étudiants. Arrête-toi à la conception.

## 3. Comparer un résultat à la fois

1. Enregistre le texte de l’entretien et les deux versions de la vision. Note quelle session a produit chaque version.
2. Choisis d’abord un point facile à comparer, par exemple la façon de vérifier le besoin. Copie la phrase de chaque sortie. Si une sortie n’en parle pas, écris « absent ».
3. Compare les deux phrases aux faits de l’entretien. Étends ensuite la comparaison aux autres critères retenus dans le protocole. Note séparément le résultat de l’entretien et celui de la synthèse.

| Exemple sur une application de réservation de salles | Ce que tu noterais |
| --- | --- |
| B propose de demander un avis général. C propose d’observer une réservation sans aide. | C rend le prochain essai plus concret, si le scénario correspond bien au besoin identifié. |
| C annonce que 90 pour cent des utilisateurs réussissent, sans essai réalisé. | Le chiffre est une invention. Il ne faut pas le compter comme une amélioration. |

**Tu as terminé** si ta conclusion d’une ou deux phrases cite des extraits des deux sorties et explique ce que le prototype a ajouté, répété ou déformé. Tu peux aussi conclure que les deux sorties se valent. [Fiche de preuves](../../../../../evaluations/MODELE_PREUVES.md)
