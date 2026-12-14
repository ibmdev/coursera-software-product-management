# Journal des évolutions

## 2026-12-14 — Une branche par TP et prompt de l'étape suivante

- AGENTS.md : chaque TP se déroule sur une branche `tp/<tp-id>` créée depuis `main`, fusionnée dans `main` à la fin du TP après accord de l'apprenant. Branche `tp/tp-prj-01` créée pour le TP en cours.
- CLAUDE.md : à chaque étape de TP, Claude fournit le prompt complet, prêt à copier, de l'étape suivante, utilisable depuis une session web ou mobile ouverte à la racine du dépôt.

## 2026-12-14 — Migration vers GitHub et laboratoire à la racine du dépôt

- Dépôt migré de GitLab vers GitHub (privé), branches `main` et `introduction-to-software-product-management`. L'ancien remote reste disponible sous le nom `gitlab`.
- Contenu de `software-product-management-skills/` remonté à la racine avec `git mv`, pour que `.claude/skills/`, `CLAUDE.md` et `AGENTS.md` soient chargés par les sessions web et mobile. README et CLAUDE.md de la racine fusionnés avec ceux du laboratoire.
- Chemins corrigés : liens vers `Ressources/` (SOURCES.md, INTEGRATION.md, PROGRESS.yaml, méthodologie, skill coursera-to-skills) et commandes `Set-Location` des TP et du mémo d'intégration. Les fichiers du sandbox couverts par l'inventaire initial gardent leurs anciens chemins.
- Ajout de [docs/GESTION_DES_REPOS_GIT.md](docs/GESTION_DES_REPOS_GIT.md) et de son infographie HTML.

## 2026-12-11 — Intégration de C1-M1-L04 (vidéos 1.1.4 à 1.1.6)

- Leçon intégrée avec /coursera-to-skills : COURS.md, SOURCES.md, KNOWLEDGE.md et INTEGRATION.md sous knowledge/C1-introduction/module-01/lesson-04/, vue HTML générée à partir du gabarit scripts/portal/lesson-04.html.
- Décisions de l'apprenant : métaphore de l'inukshuk en note de cours (pas d'entrée C1-K020), aucun TP, décision KNOWLEDGE_ONLY. Phase 5 sans objet.
- Registre : repère L04 sur C1-K006 et C1-K007. Traçabilité, matrice Matt Pocock, PROGRESS.yaml (leçon integree, apprenant non_etudie), plan de travail et feuille de route mis à jour.

## 2026-12-11 — Mémo d’intégration d’un cours

- [docs/INTEGRER_UN_COURS.md](docs/INTEGRER_UN_COURS.md) et sa vue HTML, accessible depuis l’accueil du portail.

## 2026-12-11 — Nettoyage, avec l’accord de l’apprenant

- Supprimés : exercices et corrigés de L01 à L03 (Markdown et HTML), PARCOURS.html, renvois CASE-001.md à CASE-003.md, C1-M1-L01_BETTER_SOFTWARE.md/.html, create-spm-structure.ps1, MODELE_FICHE_CADRAGE.md, dossiers vides examples/ et matt-pocock-skills/. Détail et récupération : [MIGRATION.md](docs/MIGRATION.md).
- Le générateur ne produit plus de pages d’exercices. validate.py tolère les éléments initiaux retirés et vérifie qu’ils restent intègres dans l’archive.

## 2026-12-11 — Parcours exclusivement composé de TP Claude Code

- Nouveau point d'entrée [TRAVAUX_PRATIQUES.md](TRAVAUX_PRATIQUES.md) et sa vue HTML : TP-PRJ-01, CASE-001 à 003, TP de L02 et L03. La navigation « Pratique » du portail, l'accueil et les cours y renvoient. Les exercices et corrigés sont conservés mais retirés du parcours.
- TP-PRJ-01 réécrit : six étapes réalisées dans Claude Code avec setup-matt-pocock-skills, grill-me, domain-modeling, spm-product-vision, grill-with-docs et spm-learning. Corrigé adapté, avec les risques attendus de chaque skill.
- scripts/setup_workspace.py installe une copie non modifiée des skills Matt Pocock et des prototypes SPM dans l'espace d'un projet (configuration C) ; copies ignorées par Git. CLAUDE.md propre à TaskManagerAI.
- Générateur du portail : rendu du code en ligne, pages du parcours et de TP-PRJ-01.

## 2026-12-11 — Apprentissage pratique et pilotage depuis Claude Code

- Méthodologie Learning by Doing : [docs/METHODOLOGIE_APPRENTISSAGE.md](docs/METHODOLOGIE_APPRENTISSAGE.md) (cycle en six phases, modes LEARN/PRACTICE/BUILD/EVALUATE/PROJECT, décisions de benchmark, états de l’apprenant).
- Règles communes Codex/Claude dans AGENTS.md ; CLAUDE.md l’importe et conserve toutes ses règles antérieures. CLAUDE.md racine ajouté comme pointeur.
- Suivi structuré : learning/PROGRESS.yaml, modèle de session, scripts/learning_status.py (status, next, check).
- Skills expérimentaux sous .claude/skills/ : spm-learning (routeur) et coursera-to-skills (pilote le processus d’intégration existant).
- Projets fil rouge : TaskManagerAI actif, MessengerAI et SmartMaintenanceAI planifiés. TP-PRJ-01 avec client simulé et corrigé séparés.
- Workflow cible en 22 étapes avec couverture réelle ; décisions de benchmark ajoutées à la matrice ; ROADMAP.md.
- Aucun fichier supprimé ; skills Matt Pocock et travaux Codex en cours non modifiés, hormis des ajouts au plan, au processus et à la matrice.

## 2026-12-07 — Revue de cohérence C1-M1-L01 à L03

- L03 : le corrigé ne présente plus les messages au support comme une observation du travail des agents. Le besoin reformulé reprend le sens du statut « Pris en charge ». La question 4 précise que le libellé retenu vient d’essais ultérieurs, sans contredire le résultat de la question 3.
- L02 : le corrigé situe l’essai de reprise du connecteur dans le travail d’intégration, en cohérence avec le budget de cinq jours-personnes. Unité harmonisée en jours-personnes dans les TP.
- README racine remplacé par une présentation du dépôt.

## 2026-12-07 — Travaux pratiques guidés

- Les neuf TP donnent des étapes courtes, un exemple de note ou de preuve et un résultat attendu. Le prompt et la grille de CASE-001 restent identiques.
- Les TP formatifs des leçons 2 et 3 reprennent le portail de demandes d’intervention. Leurs fiches scénario et critères ont été mis à jour.

## 2026-12-07 — Simplification pédagogique des exercices

- Les trois fiches commencent par un exemple résolu et progressent des notions à une décision concrète, avec un corrigé sur 20.

## 2026-12-07 — Exercices pour responsable d’application et tech lead

- Reprise des exercices des trois leçons intégrées autour d’un portail interne de demandes d’intervention.
- Consignes, faits et formats de réponse explicités. Corrigés séparés avec barèmes sur 20.
- Régénération des énoncés et corrigés HTML. Les TP comparatifs restent disponibles.

## 2026-12-07 — Intégration de C1-M1-L03

- Cours sur le rôle du chef de produit logiciel, visuels, exercices, corrigés et trois TP consultables en HTML hors connexion.
- Ajout de C1-K018 et C1-K019 sur la valeur métier et l’observation. Enrichissement des entrées sur le rôle, les besoins et la collaboration.
- Protocole formatif sur une demande de rappels quotidiens. La référence CASE-001 et le prototype existant restent applicables.

## 2026-12-07 — Intégration de C1-M1-L02

- Cours sur les causes d’une dérive de projet, infographie HTML, exercices, corrigés et trois TP consultables hors connexion.
- Ajout de C1-K016 et C1-K017 et enrichissement des entrées liées à la coordination, aux besoins, aux risques et au suivi.
- Protocole formatif distinct de CASE-001. Les skills existants sont réutilisés et les comportements restent à observer.

## 2026-12-06 — Travaux pratiques en HTML

- Les trois TP de C1-M1-L01 sont consultables depuis la page des exercices, avec copie des commandes et des prompts.

## 2026-12-06 — Classement des sources Coursera

- Copie vérifiée des neuf fichiers de Module1 dans Ressources/C1 à Ressources/C6. La transcription de C1-M1-L01 est sous Ressources/C1/module-01/lesson-01/.
- Les liens de la leçon pointent vers ces copies. Les fichiers d’origine de Module1 et les PDF précédemment déposés dans Ressources sont conservés.

## 2026-12-06 — Alignement sur la structure V0.2

- Leçon répartie entre COURS, KNOWLEDGE, TRACEABILITY et SOURCES.
- Exercices et corrigés intégralement disponibles en HTML sur deux pages. TP et fichiers du prototype nommés selon V0.2. Dossier CASE-001 réservé aux preuves de la référence et à son protocole.
- Génération et navigation vers les nouveaux chemins. COURS.html réunit le cours Markdown intégral, un sommaire, les schémas et les mises en situation interactives. Les anciens noms servent de renvois.
- Sauvegarde vérifiée de l’état avant alignement.

## 2026-12-06 — Consolidation du laboratoire

- Sauvegarde vérifiée des 63 fichiers et 62 dossiers initiaux. Inventaire SHA-256 et procédure de retour arrière.
- Création du portail, du processus d’intégration, du registre et de la traçabilité.
- Consolidation de C1-M1-L01 en confrontant la fiche initiale à la transcription et aux notes C1 V2.2 et ajout d’un parcours d’exercices et de TP.
- Préparation de CASE-001 à CASE-003 et d’un prototype local de vision produit. Le prototype reste en attente d’évaluation.
- Conservation des anciens tableaux de bord pour permettre la récupération des saisies locales.
- Archivage vérifié de la livraison V0.2 et mise à jour des références vers sa copie ZIP.
- Référencement des quatre sources C1 consultées sur disque. Rapprochement de la livraison V0.2, restauration des identifiants historiques et reprise des critères du prototype.
