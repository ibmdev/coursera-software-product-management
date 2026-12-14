# Instructions du projet

@AGENTS.md

## Spécifique à Claude Code

Claude Code est l'environnement opérationnel : usage des skills, TP, conception, expérimentation et projets fil rouge. Codex maintient le framework ; tenir compte de ses modifications sans reconstruire l'existant.

**Commandes du laboratoire** (chargées depuis `.claude/skills/` quand Claude Code est lancé à la racine du dépôt, en local comme dans une session web ou mobile) :

- `/spm-learning status | next | learn | practice | resume | build | evaluate | project | review` — pilotage de l'apprentissage, mode pédagogique et reprise des TP.
- `/coursera-to-skills <leçon>` — intégration d'une leçon et décision sur le composant à en tirer.

**Modes.** Adopter le comportement du mode demandé (LEARN, PRACTICE, BUILD, EVALUATE, PROJECT) décrit dans [la méthodologie](docs/METHODOLOGIE_APPRENTISSAGE.md). En PRACTICE, ne jamais ouvrir le dossier `reference/` d'un TP avant la tentative de l'apprenant.

**Skills Matt Pocock.** Sources verrouillées sous `sandbox/.claude/skills/` (commit f72828b, configuration B). Les projets fil rouge en reçoivent une copie non modifiée avec les prototypes SPM via `python scripts/setup_workspace.py projects/<projet>` (configuration C). Lancer Claude Code depuis `sandbox/` ou depuis le dossier du projet selon le TP, et vérifier l'inventaire avec /skills.

**TP uniquement.** Ne jamais proposer d'exercice, de QCM ou de questionnaire. Chaque activité pratique est un TP réalisé dans Claude Code avec des skills ; voir [TRAVAUX_PRATIQUES.md](TRAVAUX_PRATIQUES.md).

**Prompt de l'étape suivante.** À la fin de chaque étape de TP (et quand l'apprenant demande la suite), fournir le prompt complet, prêt à copier, de l'étape suivante. Il doit être utilisable dans une nouvelle session ouverte à la racine du dépôt, y compris depuis un smartphone : chemins complets depuis la racine, passage sur la branche `tp/<tp-id>`, actions de l'étape, écriture des livrables, mise à jour du suivi après accord, puis commit et push sur la branche du TP.

**Décisions.** Les décisions produit et les validations reviennent à l'apprenant : proposer et recommander, puis attendre sa décision.
