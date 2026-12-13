# TP-PRJ-01 — Notes de l'apprenant

## Étape 0 — Skills disponibles

**Date** : 2026-12-12. **Espace** : `projects/taskmanagerai` (configuration C).
**Source** : sortie de `/skills` recopiée par l'apprenant, conservée telle quelle ci-dessous. La synthèse qui suit a été rédigée par Claude.

### Sortie brute de `/skills`

```text
√   built-in-browser           claude.ai sync · ~280 tokens
√   chrome-browser             claude.ai sync · ~260 tokens
√   computer-use               claude.ai sync · ~320 tokens
√   deep-research              claude.ai sync · ~200 tokens
√   docs                       claude.ai sync · ~340 tokens
√   docx                       claude.ai sync · ~320 tokens
√   google-workspace           claude.ai sync · ~330 tokens
√   import-memory              claude.ai sync · ~60 tokens
√   morning                    claude.ai sync · ~120 tokens
√   pdf                        claude.ai sync · ~150 tokens
√   pptx                       claude.ai sync · ~330 tokens
√   skill-creator              claude.ai sync · ~120 tokens
√   xlsx                       claude.ai sync · ~320 tokens
√   code-review                project · ~140 tokens
√   codebase-design            project · ~90 tokens
    coursera-to-skills         locked by author · user-only · project · ~50 tokens
√   domain-modeling            project · ~60 tokens
√   grill-me                   locked by author · user-only · project · ~20 tokens
√   grill-with-docs            locked by author · user-only · project · ~40 tokens
√   grilling                   project · ~50 tokens
√   implement                  locked by author · user-only · project · ~20 tokens
√   setup-matt-pocock-skills   locked by author · user-only · project · ~70 tokens
    spm-learning               locked by author · user-only · project · ~40 tokens
√   spm-product-vision         locked by author · user-only · project · ~90 tokens
√   tdd                        project · ~50 tokens
√   to-spec                    locked by author · user-only · project · ~50 tokens
√   to-tickets                 locked by author · user-only · project · ~90 tokens
√   writing-for-agents         project · ~40 tokens
√   find-skills                user · ~110 tokens
```

(Le curseur de sélection `>` présent devant `pptx` dans la copie a été retiré.)

### Synthèse par origine

| Origine affichée | Skills | Nombre | Rôle dans le laboratoire |
|---|---|---|---|
| `project`, Matt Pocock (f72828b) | code-review, codebase-design, domain-modeling, grill-me, grill-with-docs, grilling, implement, setup-matt-pocock-skills, tdd, to-spec, to-tickets, writing-for-agents | 12 | Installés par `setup_workspace.py` (configuration C) |
| `project`, prototype SPM | spm-product-vision | 1 | Installé par `setup_workspace.py` |
| `project`, orchestration du laboratoire | coursera-to-skills, spm-learning | 2 | Non cochés (voir les observations) |
| `claude.ai sync` | built-in-browser, chrome-browser, computer-use, deep-research, docs, docx, google-workspace, import-memory, morning, pdf, pptx, skill-creator, xlsx | 13 | Hors laboratoire : synchronisés depuis le compte claude.ai |
| `user` | find-skills | 1 | Hors laboratoire : installé au niveau utilisateur |

### Skills requis par l'énoncé

| Skill | Présent | Coché | Invocation |
|---|---|---|---|
| grilling | oui | oui | modèle et utilisateur |
| domain-modeling | oui | oui | modèle et utilisateur |
| spm-product-vision | oui | oui | utilisateur seulement (`/spm-product-vision`) |
| setup-matt-pocock-skills | oui | oui | utilisateur seulement (`/setup-matt-pocock-skills`) |

Les quatre skills requis sont disponibles.

### Observations

- **Skills réservés à l'utilisateur.** Neuf skills sont marqués `locked by author · user-only`, ce qui correspond à `disable-model-invocation: true`. Claude ne peut pas les déclencher de lui-même : il faut taper `/<nom>`.
- **`coursera-to-skills` et `spm-learning` ne sont pas cochés.** Ce sont les skills d'orchestration du laboratoire. L'interprétation probable est qu'ils sont détectés mais désactivés dans cet espace, ce qui conviendrait : ils servent depuis la racine du laboratoire, pas dans le projet. À confirmer.
- **Isolation de la configuration C.** En plus des skills du projet, l'espace charge 13 skills `claude.ai sync` et 1 skill `user`. La configuration C n'est donc pas isolée : ces 14 skills peuvent influencer les réponses de Claude. Cette limite est à reporter dans le bilan de l'étape 6 et dans l'évaluation des prototypes. Pendant le grilling de l'étape 1, aucun de ces skills n'a été utilisé.
- **`/setup-matt-pocock-skills`.** Lancé, selon l'apprenant (2026-12-12). Le critère de l'énoncé est rempli : CLAUDE.md contient une section « Agent skills » et `docs/agents/` existe.
