# Docs du domaine

Comment les skills d'ingénierie doivent utiliser la documentation du domaine de ce sandbox pendant l'exploration.

## À lire avant d'explorer

- **`GLOSSARY.md`** à la racine de `sandbox/`.
- **`docs/adr/`** : lire les ADR qui touchent la zone sur laquelle on s'apprête à travailler.

Si ces fichiers n'existent pas, **continuer sans rien dire**. Ne pas signaler leur absence, ne pas proposer de les créer à l'avance. Le skill `/domain-modeling` (appelé via `/grill-with-docs` et `/improve-codebase-architecture`) les crée au fil de l'eau, quand des termes ou des décisions sont réellement tranchés.

## Structure des fichiers

Single-context :

```
sandbox/
├── GLOSSARY.md
├── docs/adr/
│   ├── 0001-<decision>.md
│   └── 0002-<decision>.md
└── ...
```

## Utiliser le vocabulaire du glossaire

Quand un livrable nomme un concept du domaine (titre d'issue, proposition de refactoring, hypothèse, nom de test), utiliser le terme tel qu'il est défini dans `GLOSSARY.md`. Ne pas glisser vers des synonymes que le glossaire écarte explicitement.

Si le concept n'est pas encore dans le glossaire, c'est un signal : soit on invente un vocabulaire que le projet n'utilise pas (à reconsidérer), soit il y a un vrai manque (à noter pour `/domain-modeling`).

## Signaler les conflits avec un ADR

Si un livrable contredit un ADR existant, le dire explicitement plutôt que de passer outre en silence :

> _Contredit l'ADR-0007 (commandes en event sourcing), mais mérite d'être rouvert parce que…_
