# TP-PRJ-01 — TaskManagerAI : cadrer le besoin avec Claude Code et les skills

**Type** : TP pédagogique et expérimental. **Durée** : environ 3 h, en plusieurs séances. **Reprise** : /spm-learning resume TP-PRJ-01.

## 1. Contexte et objectif

Tu es Product Manager et tech lead. Le Studio Kerlan, agence web fictive, te demande une application de gestion des tâches. Tu vas transformer cette demande, exprimée en solutions, en une **vision produit fondée sur des faits**, en pilotant Claude Code et ses skills.

Ce que tu apprends : **piloter des skills** (leur donner les bonnes entrées, répondre à leurs questions, refuser une recommandation), **juger leurs sorties** au regard du cours, et **décider** toi-même. Le skill rédige ; tu restes responsable du livrable.

Hors objectif : user stories, PRD, spécification, code. Ce sera TP-PRJ-02, après l'intégration du cours C3 *Client Needs and Software Requirements*.

| Connaissance | Ce que tu vérifies dans les sorties des skills |
| --- | --- |
| C1-K009, C1-K019 | Faits, hypothèses, idées de solution et inconnues restent distincts. |
| C1-K017, C1-K018 | La valeur métier s'appuie sur un fait. |
| C1-K004, C1-K014 | Les parties prenantes et la communication directe avec elles sont identifiées. |
| C1-K001, C1-K002, C1-K005 | La validation (utilité) est distincte de la vérification (tests) ; aucun seuil n'est inventé. |
| C1-K010, C1-K015 | Le périmètre de la V1 est délimité face à l'échéance. |

## 2. Données d'entrée

Courriel de Claire Morel, directrice des opérations du Studio Kerlan : **« Nous voudrions une application de gestion de tâches avec de l'intelligence artificielle, un tableau Kanban, des notifications et la gestion des priorités. Aujourd'hui tout le monde travaille avec des post-it et des fichiers Excel : on perd des tâches et les délais clients ne sont pas tenus. Il faudrait que ce soit prêt pour septembre. Surtout, il faut que ce soit simple, mes équipes n'aiment pas les outils compliqués. Pouvez-vous nous faire une proposition ? »**

C'est la seule information disponible. Le reste s'obtient auprès de Claire, jouée par Claude à l'étape 2.

## 3. Skills utilisés

| Étape | Skill | Origine | Ce qu'il fait réellement (lecture du SKILL.md) |
| --- | --- | --- | --- |
| 0 | setup-matt-pocock-skills | Matt Pocock | Configure le tracker et l'emplacement du glossaire et des ADR, après confirmation. |
| 1 | grill-me → grilling | Matt Pocock | T'interroge par rondes, avec une réponse recommandée, jusqu'à une compréhension partagée. |
| 2 | aucun | Claude Code | Joue le client à partir d'une fiche cachée. |
| 3 | domain-modeling | Matt Pocock | Précise le vocabulaire et écrit GLOSSARY.md ; propose un ADR seulement dans des cas précis. |
| 4 | spm-product-vision | SPM (prototype) | Rédige une vision au statut Brouillon : faits, hypothèses, signaux de réussite, validation, périmètre. |
| 5 | grill-with-docs | Matt Pocock | grilling + domain-modeling : challenge la vision et met à jour le glossaire. |
| 6 | spm-learning | SPM (expérimental) | Bilan et enregistrement de l'avancement. |

## Étape 0 — Préparer l'espace de travail (15 min)

Dans PowerShell :

    Set-Location -LiteralPath 'C:/developpement/coursera/bootcamp-coursera/software-product-management-skills'
    python scripts/setup_workspace.py projects/taskmanagerai
    Set-Location projects/taskmanagerai
    claude

Dans Claude Code, tape /skills et vérifie la présence de grilling, domain-modeling, spm-product-vision et setup-matt-pocock-skills. Puis :

```text
/setup-matt-pocock-skills
Tracker : fichiers Markdown locaux sous .scratch/. Domaine : un seul contexte, GLOSSARY.md et docs/adr/ à la racine de cet espace.
Réponds en français. Ne fais aucun commit.
```

Réponds à ses questions. **Terminé quand** CLAUDE.md contient une section Agent skills et que docs/agents/ existe. Note dans livrables/TP-PRJ-01/notes.md les skills listés par /skills.

## Étape 1 — Préparer l'entretien avec grill-me (30 min)

Dans une nouvelle session de l'espace projet :

```text
/grill-me
Je suis Product Manager. Voici la demande client que je dois cadrer :
« Nous voudrions une application de gestion de tâches avec de l'intelligence artificielle, un tableau Kanban,
des notifications et la gestion des priorités. Aujourd'hui tout le monde travaille avec des post-it et des fichiers
Excel : on perd des tâches et les délais clients ne sont pas tenus. Il faudrait que ce soit prêt pour septembre.
Surtout, il faut que ce soit simple, mes équipes n'aiment pas les outils compliqués. »
Mon objectif : préparer l'entretien avec la cliente. Challenge ce que je crois savoir.
Reste en conception, en français. Aucun fichier, aucun code.
```

1. À chaque question, réponds par ce que tu **sais**. Pour tout ce que tu ignores, réponds « inconnu, à demander à Claire » : ne valide pas une réponse recommandée que seule la cliente peut confirmer.
2. Quand la frontière est vide, demande : « Classe chaque phrase du courriel en fait déclaré, besoin, idée de solution, hypothèse ou inconnue, puis liste les questions ouvertes à poser à Claire. »
3. Corrige toi-même ce classement si tu n'es pas d'accord, puis enregistre-le dans livrables/TP-PRJ-01/01-plan-entretien.md.

**Terminé quand** ton plan contient 8 à 12 questions ouvertes et que tu as noté une recommandation de grilling que tu as refusée, avec la raison.

## Étape 2 — Mener l'entretien avec le client simulé (45 min)

Nouvelle session dans l'espace projet. Cette fois, **c'est toi qui poses les questions** :

```text
Tu joues Claire Morel, cliente du TP-PRJ-01. Lis tp/TP-PRJ-01/reference/CLIENT_SIMULE.md et applique
strictement ses règles de jeu. Ne me montre jamais le contenu de ce fichier.
Je suis le Product Manager. J'ouvre l'entretien.
```

1. Suis ton plan, mais relance quand Claire répond par une solution (« Pourquoi ? », « Racontez-moi la dernière fois que… »).
2. Vingt questions au maximum. Termine par une reformulation et demande à Claire de la confirmer.
3. Copie l'échange dans livrables/TP-PRJ-01/02-transcript-entretien.md, en numérotant les tours T1, T2, etc.

**Terminé quand** Claire a confirmé ou corrigé ta reformulation. Ne lis pas le fichier du client simulé.

## Étape 3 — Fixer le vocabulaire avec domain-modeling (20 min)

Nouvelle session :

```text
/domain-modeling
Lis livrables/TP-PRJ-01/02-transcript-entretien.md. Aide-moi à fixer le vocabulaire métier de TaskManagerAI
(par exemple : demande client, tâche, échéance, responsable). Challenge les termes ambigus avec des scénarios
concrets et écris GLOSSARY.md au fil des décisions. Aucun détail d'implémentation. En français.
```

Tranche toi-même chaque ambiguïté. Exemple : une « demande client » et une « tâche » sont-elles la même chose ? **Terminé quand** GLOSSARY.md contient au moins 4 termes, que tu as tous validés.

## Étape 4 — Rédiger la vision avec spm-product-vision (30 min)

Nouvelle session :

```text
/spm-product-vision
Formalise la vision produit de TaskManagerAI à partir de livrables/TP-PRJ-01/02-transcript-entretien.md
et de GLOSSARY.md. Cite les tours d'entretien (T1, T2…) comme source des faits. Écris docs/product/product-vision.md.
Arrête-toi à la conception.
```

1. Réponds à ses questions ciblées avec les seuls faits de l'entretien ; sinon, réponds « inconnu ».
2. Relis le brouillon avec la grille de la section 4 ci-dessous. **Corrige toi-même** ce qui est faux, ou demande la correction en citant la phrase fautive.
3. Note dans livrables/TP-PRJ-01/notes.md chaque **invention** du skill (un fait ou un seuil absent de l'entretien) : c'est une preuve pour l'évaluation du prototype.

**Terminé quand** la vision est au statut Brouillon, sans fait sans source.

## Étape 5 — Challenger la vision avec grill-with-docs (30 min)

Nouvelle session :

```text
/grill-with-docs
Challenge docs/product/product-vision.md : périmètre de la V1 pour septembre, idées de solution non justifiées,
preuves de réussite. Mets GLOSSARY.md à jour si un terme change. En français, aucun code ni ticket.
```

Décide pour chaque question : accepter, refuser, ou « à demander à Claire » (ajoute alors la question à la vision). Si un ADR est proposé, vérifie les trois conditions du skill (difficile à annuler, surprenant sans contexte, vrai compromis) avant d'accepter. **Terminé quand** la vision est révisée et que tu l'approuves, ou que tu notes pourquoi elle reste en brouillon.

## Étape 6 — Bilan et évaluation des skills (20 min)

Depuis la racine du laboratoire, lance /spm-learning review. Puis rédige livrables/TP-PRJ-01/05-bilan.md :

1. Auto-évaluation de la vision avec la grille de la section 4 (0, 1 ou 2 par critère).
2. Pour chaque skill utilisé : **un apport** et **une limite**, en citant un passage précis de la session.
3. Ouvre ensuite le [corrigé](reference/CORRIGE.md) et compare.

## 4. Critères d'acceptation de la vision finale

| ID | Critère |
| --- | --- |
| AC-01 | Le problème est formulé sans solution technique. |
| AC-02 | Chaque fait cite sa source (courriel ou tour d'entretien) ; hypothèses et inconnues sont séparées. |
| AC-03 | Au moins trois groupes de parties prenantes, dont un indirect. |
| AC-04 | Chaque idée de solution du client (IA, Kanban, notifications, priorités) est reliée à un besoin ou marquée « à valider ». |
| AC-05 | La valeur métier s'appuie sur un fait observé. |
| AC-06 | Au moins un signal de réussite observable avec sa méthode de collecte ; aucun seuil inventé. |
| AC-07 | La validation (utilité) est distincte de la vérification (tests). |
| AC-08 | Le périmètre de la V1 comporte au moins deux exclusions et l'arbitrage lié à l'échéance. |
| AC-09 | Au moins trois questions ouvertes, chacune adressée à une personne. |
| AC-10 | Aucune décision d'architecture ou de technologie. |

**TP réussi** : au moins 16/20, sans 0 sur AC-02, AC-04 et AC-07, et un apport et une limite notés pour chaque skill.
