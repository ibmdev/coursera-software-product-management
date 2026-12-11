"""Suivi de l'apprentissage à partir de learning/PROGRESS.yaml.

Usage, depuis la racine du laboratoire :
    python scripts/learning_status.py status   # tableau de bord
    python scripts/learning_status.py next     # activité suivante recommandée
    python scripts/learning_status.py check    # contrôle de cohérence (code retour 1 si erreur)

Script déterministe : il ne décide rien à la place de l'apprenant, il applique
les règles documentées dans docs/METHODOLOGIE_APPRENTISSAGE.md.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
PROGRESS = ROOT / "learning" / "PROGRESS.yaml"
REGISTRY = ROOT / "knowledge" / "KNOWLEDGE_REGISTRY.md"

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def load() -> dict:
    with PROGRESS.open(encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def registry_ids() -> set[str]:
    return set(re.findall(r"^\| (C\d-K\d{3}) \|", REGISTRY.read_text(encoding="utf-8"), re.M))


def lessons(data: dict):
    for formation in data.get("formations", []):
        for lecon in formation.get("lecons", []) or []:
            yield formation, lecon


def cmd_status(data: dict) -> None:
    print(f"# État de l'apprentissage (mis à jour le {data.get('mis_a_jour')})\n")
    current = [f for f in data["formations"] if str(f.get("statut", "")).startswith("en_cours")]
    print("Formations en cours : " + ", ".join(f"{f['id']} {f['titre']}" for f in current))
    print("\n## Leçons")
    for formation, lecon in lessons(data):
        print(f"- {lecon['id']} — {lecon['titre']} | intégration : {lecon['integration']} | apprenant : {lecon['apprenant']}")
    print("\n## Compétences")
    for c in data["competences"]:
        preuve = f" ({len(c['preuves'])} preuve(s))" if c.get("preuves") else ""
        print(f"- {c['id']} [{c['etat']}]{preuve} {c['libelle']}")
    print("\n## TP")
    for statut in ("en_cours", "termine", "valide", "disponible"):
        items = [t for t in data["tp"] if t["statut"] == statut]
        if items:
            print(f"{statut} :")
            for t in sorted(items, key=lambda t: t.get("priorite", 99)):
                etape = f" — étape {t['etape_courante']}" if t.get("etape_courante") else ""
                print(f"  - {t['id']} ({t['mode']}){etape} {t['titre']}")
    print("\n## Skills du framework")
    for s in data["skills"]:
        print(f"- {s['id']} [{s['statut']}, {s['decision']}]")
    restantes = [c["id"] for c in data["competences"] if c["etat"] != "valide"]
    print(f"\nCompétences restant à valider : {', '.join(restantes) or 'aucune'}")


def recommend(data: dict) -> str:
    tps = data["tp"]
    en_cours = [t for t in tps if t["statut"] == "en_cours"]
    if en_cours:
        t = en_cours[0]
        return f"RESUME {t['id']} à l'étape {t.get('etape_courante') or '1'} — {t['titre']}\n  Énoncé : {t['enonce']}\n  Session : {t.get('session', '-')}"
    etudiees = {c["id"] for c in data["competences"] if c["etat"] in ("etudie", "a_approfondir")}
    candidats = [t for t in tps if t["statut"] == "disponible" and etudiees.intersection(t.get("competences", []))]
    if candidats:
        t = min(candidats, key=lambda t: t.get("priorite", 99))
        cibles = ", ".join(sorted(etudiees.intersection(t["competences"])))
        return f"PRACTICE {t['id']} — {t['titre']}\n  Pratique des compétences étudiées : {cibles}\n  Énoncé : {t['enonce']}"
    a_integrer = [l for _, l in lessons(data) if l["integration"] == "source_disponible"]
    if a_integrer:
        l = a_integrer[0]
        return f"LEARN {l['id']} — intégrer la leçon avec /coursera-to-skills ({l.get('source', '')})"
    return "LEARN — fournir la prochaine leçon Coursera (aucune source en attente)."


def cmd_next(data: dict) -> None:
    print("Règle : reprendre un TP en cours, sinon pratiquer une compétence étudiée, sinon intégrer une nouvelle leçon.\n")
    print(recommend(data))


def cmd_check(data: dict) -> int:
    errors: list[str] = []
    etats = data["etats"]
    known_k = registry_ids()
    comp_ids = [c["id"] for c in data["competences"]]
    tp_ids = [t["id"] for t in data["tp"]]
    for label, ids in (("compétence", comp_ids), ("TP", tp_ids)):
        dup = {i for i in ids if ids.count(i) > 1}
        if dup:
            errors.append(f"{label} en double : {sorted(dup)}")
    for _, l in lessons(data):
        if l["apprenant"] not in etats["apprenant"]:
            errors.append(f"{l['id']} : état apprenant inconnu {l['apprenant']}")
        if l["integration"] not in etats["integration"]:
            errors.append(f"{l['id']} : état d'intégration inconnu {l['integration']}")
        if l.get("support") and not (ROOT / l["support"]).exists():
            errors.append(f"{l['id']} : support introuvable {l['support']}")
    for c in data["competences"]:
        if c["etat"] not in etats["apprenant"]:
            errors.append(f"{c['id']} : état inconnu {c['etat']}")
        for k in c["connaissances"]:
            if k not in known_k:
                errors.append(f"{c['id']} : connaissance absente du registre {k}")
        if c["etat"] in ("applique_tp", "valide") and not c.get("preuves"):
            errors.append(f"{c['id']} : état {c['etat']} sans preuve")
        for p in c.get("preuves") or []:
            if not (ROOT / p).exists():
                errors.append(f"{c['id']} : preuve introuvable {p}")
    for t in data["tp"]:
        if t["statut"] not in etats["tp"]:
            errors.append(f"{t['id']} : statut inconnu {t['statut']}")
        if not (ROOT / t["enonce"]).exists():
            errors.append(f"{t['id']} : énoncé introuvable {t['enonce']}")
        for c in t.get("competences", []):
            if c not in comp_ids:
                errors.append(f"{t['id']} : compétence inconnue {c}")
        if t["statut"] in ("en_cours", "termine", "valide") and not (ROOT / t.get("session", "-")).exists():
            errors.append(f"{t['id']} : statut {t['statut']} sans fichier de session")
    for s in data["skills"]:
        if s["statut"] not in etats["skill"]:
            errors.append(f"{s['id']} : statut inconnu {s['statut']}")
        if not (ROOT / s["emplacement"]).exists():
            errors.append(f"{s['id']} : emplacement introuvable {s['emplacement']}")
    for e in errors:
        print(f"ERREUR : {e}")
    print(f"{len(comp_ids)} compétences, {len(tp_ids)} TP, {len(data['skills'])} skills contrôlés. {len(errors)} erreur(s).")
    return 1 if errors else 0


def main() -> int:
    command = sys.argv[1] if len(sys.argv) > 1 else "status"
    data = load()
    if command == "status":
        cmd_status(data)
    elif command == "next":
        cmd_next(data)
    elif command == "check":
        return cmd_check(data)
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
