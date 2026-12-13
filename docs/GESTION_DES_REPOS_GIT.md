# Gérer ses repos git pour apprendre sur Coursera

Ce guide fixe les règles d'organisation des repos git pour suivre des cours Coursera avec un agent de code (Claude Code ou Codex de ChatGPT), sur PC comme sur smartphone.

> Vue illustrée : [GESTION_DES_REPOS_GIT.html](GESTION_DES_REPOS_GIT.html)

## En bref

| Question | Décision |
|---|---|
| Combien de repos ? | **Un repo par parcours** (spécialisation ou bootcamp) |
| Quel nom ? | `coursera-<parcours>` en kebab-case, ex. `coursera-software-product-management` |
| Quel hébergeur ? | **GitHub**, en **privé** |
| Où mettre la configuration de l'agent ? | **À la racine du repo** : `.claude/`, `CLAUDE.md`, `AGENTS.md` |
| Que faire des sources Coursera ? | Jamais en public. Les committer dans le repo privé uniquement si l'agent mobile doit les lire, sinon `.gitignore` |

## 1. Le découpage : un repo par parcours

Trois options sont possibles. Seule celle du milieu tient la durée.

| Option | Avantages | Inconvénients |
|---|---|---|
| Un repo pour **tous** les cours Coursera | Un seul endroit | Fourre-tout : historique, instructions de l'agent et contexte se mélangent entre des cours sans rapport |
| **Un repo par parcours** ✅ | Les cours d'une même spécialisation partagent leur cadre : suivi de progression, TP, projet fil rouge, commandes et skills | Un repo de plus à chaque nouveau parcours |
| Un repo par cours | Isolation maximale | Le cadre commun est copié d'un repo à l'autre puis diverge ; le projet fil rouge est découpé |

**Règle :** un cours isolé, sans lien avec un autre, peut avoir son propre repo. Dans une spécialisation, tous les cours vont dans le même repo, un dossier par cours (`C1/`, `C2/`…).

## 2. Le nommage

Format : `coursera-<nom-du-parcours>`

- **Le parcours, pas le cours** : le nom reste vrai quand les cours suivants arrivent.
- **Préfixe `coursera-`** : tous les repos d'apprentissage se rangent ensemble dans la liste GitHub.
- **kebab-case** : minuscules et tirets, sans accents ni espaces.

Exemples : `coursera-software-product-management`, `coursera-machine-learning`, `coursera-google-ux-design`.

## 3. L'hébergeur : GitHub

L'objectif est de travailler aussi bien depuis le PC que depuis le smartphone (apps Claude et ChatGPT).

| Usage | Ce qu'il faut |
|---|---|
| Claude Code sur le web et dans l'app mobile Claude | Repo connecté via l'app GitHub de Claude |
| Codex de ChatGPT en mode cloud | Repo connecté à GitHub |
| Claude Code en CLI sur le PC | N'importe quel remote git |

Les sessions cloud des deux agents sont pensées d'abord pour GitHub. Le support de GitLab y est limité ou absent selon l'outil : GitHub est le choix qui marche partout.

**Toujours en privé** : les conditions d'utilisation de Coursera interdisent de redistribuer le contenu des cours.

## 4. La structure : la configuration à la racine

Une session cloud clone le repo et **démarre à la racine**. Elle ne charge donc que la configuration placée à la racine. Une configuration rangée dans un sous-dossier fonctionne sur le PC (en lançant l'agent depuis ce dossier) mais pas sur le téléphone.

```
coursera-software-product-management/
├── .claude/            # commandes et skills Claude Code
├── CLAUDE.md           # instructions pour Claude Code
├── AGENTS.md           # instructions pour Codex (et autres agents)
├── README.md
├── .gitignore
├── docs/
├── Ressources/         # sources Coursera privées (voir section 5)
│   ├── C1/
│   └── C2/
└── ...                 # supports, TP, projet fil rouge
```

## 5. Les sources Coursera (`Ressources/`)

Transcriptions, notes et glossaires issus des cours restent privés. Deux choix possibles :

| Choix | Quand | Conséquence |
|---|---|---|
| **Committer** dans le repo privé | L'agent mobile doit lire les sources | Les fichiers sont sur GitHub, dans un repo privé uniquement |
| **Ignorer** (`Ressources/` dans `.gitignore`) | L'agent n'en a besoin que sur le PC | Les sources restent sur le disque local, rien n'est envoyé |

Ne jamais passer un repo qui contient `Ressources/` en public. Avant de changer la visibilité d'un repo, retirer les sources de l'historique.

## 6. Le flux de travail PC ↔ smartphone

1. **Sur le PC** : Claude Code en CLI, puis `git push`.
2. **Sur le smartphone** : une session cloud (Claude Code ou Codex) sur le repo. Elle travaille sur une **branche** et la pousse, ou ouvre une pull request.
3. **De retour sur le PC** : `git fetch` puis `git pull` (ou fusion de la pull request) avant de reprendre.

**Règle d'or :** synchroniser avant chaque changement d'appareil. Les fichiers de suivi modifiés partout (comme `PROGRESS.yaml`) sont les premiers à créer des conflits.

## 7. Migrer un repo GitLab vers GitHub

1. Créer le repo sur GitHub : **Private**, **sans** README, `.gitignore` ni licence (l'historique existe déjà).
2. Vérifier que l'arbre de travail est propre et décider du sort de `Ressources/` (section 5).
3. Renommer l'ancien remote et ajouter le nouveau :
   ```bash
   git remote rename origin gitlab
   git remote add origin git@github.com:<compte>/<repo>.git
   ```
4. Pousser toutes les branches et tous les tags. `git push --all` n'envoie que les branches locales : pour inclure aussi les branches qui n'existent que sur GitLab, pousser depuis les références du remote `gitlab` :
   ```bash
   git fetch gitlab
   git push origin 'refs/remotes/gitlab/*:refs/heads/*'
   git push origin --tags
   git push origin --delete HEAD   # supprime la branche parasite « HEAD » créée par la ligne précédente
   ```
5. Vérifier sur GitHub : branches, nombre de commits, absence de fichiers sensibles inattendus.
6. Connecter le repo à Claude (app GitHub) et à Codex, puis tester une session depuis le smartphone.
7. Une fois tout validé : archiver le projet GitLab et retirer le remote `gitlab`.

## Checklist de création d'un nouveau repo de parcours

- [ ] Nom `coursera-<parcours>` en kebab-case
- [ ] Repo **privé** sur GitHub
- [ ] `.claude/`, `CLAUDE.md` et `AGENTS.md` à la racine
- [ ] Décision prise pour `Ressources/` : committée ou ignorée
- [ ] Repo connecté à Claude et à Codex
- [ ] Session test lancée depuis le smartphone
