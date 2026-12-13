# TaskManagerAI — espace de travail Claude Code

Projet fil rouge du laboratoire SPM. Communiquer en français ; garder les identifiants techniques en anglais.

**Phase actuelle : conception (cadrage du besoin).** Aucun code, aucune architecture, aucun ticket d'implémentation tant que l'apprenant ne l'a pas décidé dans un TP. Aucun service externe, aucun commit.

**Rôles.** L'apprenant est Product Manager et tech lead : il prend les décisions produit. Claude recommande, puis attend sa décision. Une fonctionnalité candidate n'est pas une exigence validée.

**Fichiers du projet.**
- Artefacts produit : GLOSSARY.md et docs/adr/ (domain-modeling), docs/product/ (vision, cadrage), .scratch/ (specs et tickets, quand ils seront autorisés).
- Énoncés de TP : tp/. **Ne jamais lire un dossier tp/*/reference/** sauf si le prompt de l'apprenant le demande nommément (client simulé, ou correction après sa tentative).
- Preuves de l'apprenant : livrables/<TP-ID>/ (transcripts, notes, bilans).

Les skills de cet espace sont installés par `python scripts/setup_workspace.py projects/taskmanagerai` depuis la racine du laboratoire : Matt Pocock (f72828b, non modifiés) et prototypes SPM. Règles générales : [AGENTS.md](../../AGENTS.md).

## Agent skills

### Issue tracker

Fichiers Markdown locaux sous `.scratch/` à la racine de cet espace (`projects/taskmanagerai/`), créés seulement quand les specs et tickets sont autorisés. See `docs/agents/issue-tracker.md`.

### Domain docs

Single-context : `GLOSSARY.md` et `docs/adr/` à la racine de cet espace. See `docs/agents/domain.md`.
