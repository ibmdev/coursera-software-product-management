# Projets fil rouge

Les projets fil rouge servent de terrain d'application continu. Ils évoluent avec les connaissances acquises : on n'y ajoute une étape (exigences, architecture, code…) que lorsque la formation l'a outillée. Les fonctionnalités listées sont **candidates**, jamais des exigences validées.

| Projet | Niveau | Statut | Démarrage prévu |
|---|---|---|---|
| [TaskManagerAI](taskmanagerai/README.md) | Débutant | Actif | Maintenant — cadrage du besoin (C1) |
| MessengerAI | Intermédiaire | Planifié | Après l'intégration de C3. Vérifier d'abord les contraintes Android (rôle d'application SMS par défaut, permissions) avant toute exigence SMS. |
| SmartMaintenanceAI | Avancé | Planifié | Après C3 et C4. Pas d'architecture distribuée imposée a priori. |

## Organisation d'un projet

```text
projects/<projet>/
├── README.md        Contexte, fonctionnalités candidates, état d'avancement
├── tp/<TP-ID>/      Énoncé, modèles, et dossier reference/ (corrigé, à ouvrir après la tentative)
└── livrables/       Productions de l'apprenant (fiches, transcripts, specs), versionnées
```

Le développement ne commence pour une fonctionnalité qu'après la définition de ses exigences ([workflow de conception](../workflows/application-design.md)). Un prototype exploratoire est possible s'il est nommé comme tel.
