# Instructions communes — Codex et Claude Code

Ce fichier est la source unique des règles permanentes du laboratoire. [CLAUDE.md](CLAUDE.md) l'importe et n'ajoute que des précisions propres à Claude Code.

## Objet

Laboratoire d'apprentissage du Software Product Management (spécialisation University of Alberta, Coursera) : apprendre, appliquer sur des projets fil rouge, construire des composants réutilisables (skills, templates, scripts, workflows) qui complètent les skills Matt Pocock, et mesurer leur valeur ajoutée. Méthode détaillée : [docs/METHODOLOGIE_APPRENTISSAGE.md](docs/METHODOLOGIE_APPRENTISSAGE.md).

## Organisation

| Dossier | Contenu |
|---|---|
| `knowledge/` | Cours, registre des connaissances (identifiants C1-Kxxx), traçabilité |
| `training/` | Exercices et TP rattachés aux leçons |
| `projects/` | Projets fil rouge : chacun est un espace Claude Code (configuration C), avec ses TP et les livrables de l'apprenant |
| `learning/` | État de l'apprenant (`PROGRESS.yaml`) et journaux de session des TP |
| `skills/` | Sources des skills SPM en développement (non chargés automatiquement) |
| `.claude/skills/` | Skills d'orchestration chargés par Claude Code : `spm-learning`, `coursera-to-skills` |
| `sandbox/` | Configuration B : skills Matt Pocock verrouillés, expérimentations |
| `evaluations/` | Protocoles et preuves d'exécution |
| `compatibility/` | Matrice comparative Matt Pocock / SPM |
| `workflows/` | Workflows de conception |
| `scripts/` | Portail, validations, suivi d'apprentissage |
| `docs/` | Méthode, processus, suivi des livrables et [gestion des repos git](docs/GESTION_DES_REPOS_GIT.md) |
| `Ressources/` | Sources Coursera privées (transcriptions, notes de cours, cartes, glossaires) : ne jamais les publier |

## Règles

**Langue.** Travailler en français et conserver les termes techniques anglais utiles à l'apprentissage. Identifiants techniques en anglais.

**Connaissances.** Pour chaque nouvelle leçon, appliquer [le processus d'intégration](docs/PROCESS_INTEGRATION_CONNAISSANCES.md). Réutiliser les identifiants du [registre](knowledge/KNOWLEDGE_REGISTRY.md). Distinguer une source consultée, une fiche de synthèse et une proposition pédagogique. Ne jamais inventer le contenu d'un cours non fourni.

**Pédagogie.** L'apprenant ne fait que des **travaux pratiques dans Claude Code**, en pilotant les skills Matt Pocock et les skills SPM ; aucun exercice papier, QCM ou questionnaire n'est produit. Les exercices existants sous training/ sont conservés mais retirés du parcours. Point d'entrée : [TRAVAUX_PRATIQUES.md](TRAVAUX_PRATIQUES.md). Les corrigés restent séparés des énoncés. Ne pas réaliser un TP à la place de l'apprenant sauf demande explicite de démonstration. Une compétence n'est « appliquée » ou « validée » qu'avec une preuve conservée ; une synthèse ou un skill généré ne prouve rien sur l'apprenant.

**Suivi.** Maintenir les supports Markdown et leurs vues HTML. Mettre à jour [l'état des livrables](docs/PLAN_DE_TRAVAIL.md) et [l'état de l'apprenant](learning/PROGRESS.yaml) à partir de preuves. Inscrire les changements dans [le journal](CHANGELOG.md) et les jalons dans [la feuille de route](ROADMAP.md).

**Skills.** Avant de créer un skill, lire les SKILL.md réellement installés et décider selon le vocabulaire REUSE / COMPOSE / EXTEND / CREATE / TEMPLATE / SCRIPT / WORKFLOW / KNOWLEDGE_ONLY / DEFER, consigné dans [la matrice](compatibility/matt-pocock.md). Un skill répond à un besoin opérationnel démontré. Préférer un script déterministe quand aucun raisonnement n'est nécessaire. Les fichiers d'origine de Matt Pocock restent intacts.

**Expérimentations.** Elles se déroulent sous `sandbox/` selon ses [instructions](sandbox/CLAUDE.md) et le [protocole](evaluations/PROTOCOLE.md). Respecter le tracker Markdown local et la séparation des configurations A, B et C. Ne jamais inventer de résultat ; documenter toute limite d'isolation.

**Projets.** Les fonctionnalités candidates ne sont pas des exigences validées. Pas de développement avant des exigences suffisantes pour la fonctionnalité ; un prototype exploratoire doit être nommé comme tel. Les TP de conception ne déclenchent aucune implémentation.

**Dépôt.** Préserver les fichiers locaux et les modifications en cours de l'autre agent. Modifications incrémentales, pas de refonte destructive. Demander l'accord avant une suppression, un commit, un push ou un accès à des sources hors périmètre. Le sandbox appartient au dépôt Git. Le dépôt GitHub est privé : ne jamais le rendre public tant que `Ressources/` est dans l'historique.

**Branches de TP.** Chaque TP se déroule sur sa propre branche `tp/<tp-id>` (en minuscules, par exemple `tp/tp-prj-01`), créée depuis `main` au démarrage du TP. Toutes les sessions du TP, sur PC ou sur smartphone, commencent par `git fetch origin` puis se placent sur cette branche ; elles y commitent et poussent leurs livrables et leur suivi. La branche est fusionnée dans `main` quand le TP est terminé (étape de bilan faite), après accord de l'apprenant.

## Validation

Depuis la racine du laboratoire : `python scripts/build_portal.py --check`, `python scripts/validate.py`, `python scripts/learning_status.py check`, `python scripts/setup_workspace.py projects/<projet> --check`.
