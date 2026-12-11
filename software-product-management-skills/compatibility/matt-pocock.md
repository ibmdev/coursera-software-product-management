# Couverture locale Matt Pocock

Inventaire statique de la révision f72828b indiquée par [le verrouillage](../sandbox/skills-lock.json). Le [guide](../sandbox/GUIDE_MATT_POCOCK_SKILLS.html) couvre également des skills proposés en amont et absents localement.

| Skill | Responsabilité et dépendances constatées | Implication SPM |
|---|---|---|
| setup-matt-pocock-skills | Configure tracker et conventions métier | Configuration locale déjà rédigée |
| grill-me | Délègue à grilling | Réutilisable pour l’entretien |
| grilling | Explore les décisions par tours | Couverture besoin et objectifs à mesurer |
| grill-with-docs | Délègue à grilling et domain-modeling | Référence CASE-001 |
| domain-modeling | Formalise vocabulaire et ADR métier | Réutiliser les termes dans la vision |
| to-spec | Synthétise la discussion et publie vers le tracker | Mesurer la frontière vision et spécification |
| to-tickets | Produit des tickets et leurs dépendances | Enchaînement après décision produit |
| codebase-design | Vocabulaire de conception et testabilité | Spécifique à la conception technique |
| tdd | Boucle test-first, peut solliciter codebase-design | Vérification technique |
| implement | Implémente avec tdd si possible et code-review. Prévoit des commits. | Réservé à une extension explicitement autorisée et isolée |
| code-review | Examine conformité à la spécification et standards | Vérification, complément d’une validation utilisateur |
| writing-for-agents | Guide la rédaction de documents d’instructions | Réutiliser pour rédiger les skills et conventions |

Écarts à observer sur les trois cas. Les critères de réussite, la validation utilisateur et le suivi peuvent être déjà couverts en pratique. Une observation précède toute décision définitive de créer ou étendre un skill.

La [leçon C1-M1-L02](../knowledge/C1-introduction/module-01/lesson-02/KNOWLEDGE.md) reprend grill-with-docs pour clarifier la démonstration et ses dépendances. Les TP formatifs vérifient ensuite si la vision produit ajoute une preuve utilisateur ou un arbitrage exploitable. Le suivi continu de l’intégration reste à mesurer avant de développer un skill dédié.

La [leçon C1-M1-L03](../knowledge/C1-introduction/module-01/lesson-03/KNOWLEDGE.md) prépare la comparaison entre clarification, vision et spécification. Les TP examinent l’effet de la reformulation par public et de l’observation du besoin sur la qualité des exigences candidates.

La [leçon C1-M1-L04](../knowledge/C1-introduction/module-01/lesson-04/KNOWLEDGE.md) est organisationnelle (conseils d’étude, plagiat, structure de la spécialisation). Ses besoins sont déjà couverts par spm-product-vision (provenance des faits), domain-modeling (ADR) et spm-learning (journal de session, protocole PRACTICE). Décision KNOWLEDGE_ONLY, sans TP.

## Décisions de benchmark (2026-12-11)

Vocabulaire défini dans [la méthodologie](../docs/METHODOLOGIE_APPRENTISSAGE.md). Couverture établie **à la lecture** des SKILL.md de f72828b ; aucune n'est encore confirmée par une exécution.

| Besoin | Composants examinés | Décision | Justification |
|---|---|---|---|
| Entretien de clarification où Claude interroge l'apprenant | grill-me → grilling ; grill-with-docs → grilling + domain-modeling | REUSE | grilling couvre l'arbre de décisions par rondes avec réponse recommandée. Limite à observer : les réponses recommandées peuvent anticiper des décisions qui reviennent au client. |
| Entretien où l'apprenant interroge un client | Aucun skill Matt Pocock (grilling inverse les rôles) | TEMPLATE | Fiche de client simulé par TP (TP-PRJ-01). Un skill ne se justifie qu'après plusieurs TP de ce type. |
| Cadrage du besoin et vision produit | to-spec (orienté implémentation : seams, décisions techniques), domain-modeling, spm-product-vision (prototype) | COMPOSE | TP-PRJ-01 enchaîne grill-me, domain-modeling, spm-product-vision et grill-with-docs ; l'apprenant note apport et limite de chaque skill. to-spec intervient plus tard (TP-PRJ-03). |
| Pilotage de l'apprentissage et reprise des TP | Aucun équivalent | CREATE + SCRIPT | `spm-learning` (routeur user-invoked, sans coût de contexte) et `learning_status.py` (calculs déterministes). |
| Disposer de B + SPM dans un projet | Copie manuelle décrite dans CASE-002/003 | SCRIPT | `setup_workspace.py` copie à l'identique les skills Matt Pocock du sandbox et les prototypes SPM non vides ; vérification par `--check`. |
| Intégration d'une leçon | docs/PROCESS_INTEGRATION_CONNAISSANCES.md (Codex) | CREATE (enveloppe) | `coursera-to-skills` pilote le processus existant sans le dupliquer ; ajoute reprise et points d'arrêt. |
| Rédaction de skills | writing-for-agents | REUSE | Règles de rédaction et d'invocation appliquées aux deux nouveaux skills. |
| Citer ses sources, dater ses décisions, soumettre son propre travail (C1-M1-L04) | spm-product-vision, domain-modeling (ADR-FORMAT), spm-learning (practice.md) | KNOWLEDGE_ONLY | Couverture constatée à la lecture, aucun écart ; leçon sans méthode produit nouvelle. |
| Validation, vérification, critères de réussite, risques, suivi, processus, revue des exigences | Placeholders SPM vides | DEFER | Aucun écart observé ; attendre les preuves des CASE et l'intégration de C3. |
