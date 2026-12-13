"""Installer les skills dans l'espace de travail Claude Code d'un projet fil rouge.

Usage, depuis la racine du laboratoire :
    python scripts/setup_workspace.py projects/taskmanagerai          # installer
    python scripts/setup_workspace.py projects/taskmanagerai --check  # vérifier sans écrire

Copie à l'identique (jamais de modification) :
- les skills Matt Pocock verrouillés du sandbox (sandbox/.claude/skills, révision de sandbox/skills-lock.json) ;
- les skills SPM sous skills/ dont le SKILL.md n'est pas vide (SKILL.md, references/, templates/).

L'espace obtenu correspond à la configuration C (Matt Pocock + SPM). Les copies sont ignorées par Git
(.gitignore) : relancer ce script après un clone ou une mise à jour des skills. Le sandbox n'est pas modifié.
"""
from __future__ import annotations

import filecmp
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MATT = ROOT / "sandbox" / ".claude" / "skills"
LOCK = ROOT / "sandbox" / "skills-lock.json"
SPM = ROOT / "skills"
SPM_PARTS = ("SKILL.md", "references", "templates")

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def sources() -> dict[str, list[Path]]:
    plan: dict[str, list[Path]] = {}
    for skill in sorted(p for p in MATT.iterdir() if (p / "SKILL.md").is_file()):
        plan[skill.name] = [skill]
    for skill in sorted(p for p in SPM.iterdir() if (p / "SKILL.md").is_file()):
        if (skill / "SKILL.md").stat().st_size == 0:
            continue
        plan[skill.name] = [skill / part for part in SPM_PARTS if (skill / part).exists()]
    return plan


def same_tree(src: Path, dst: Path) -> bool:
    if src.is_file():
        return dst.is_file() and filecmp.cmp(src, dst, shallow=False)
    if not dst.is_dir():
        return False
    cmp = filecmp.dircmp(src, dst)
    if cmp.left_only or cmp.right_only or cmp.diff_files or cmp.funny_files:
        return False
    return all(same_tree(src / d, dst / d) for d in cmp.common_dirs)


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    check = "--check" in sys.argv
    if len(args) != 1:
        print(__doc__)
        return 2
    workspace = (ROOT / args[0]).resolve()
    if ROOT not in workspace.parents or workspace == ROOT / "sandbox" or ROOT / "sandbox" in workspace.parents:
        print("Refus : l'espace doit être un dossier du laboratoire, hors du sandbox.")
        return 2
    if not workspace.is_dir():
        print(f"Dossier introuvable : {workspace}")
        return 2
    target = workspace / ".claude" / "skills"
    lock = json.loads(LOCK.read_text(encoding="utf-8"))["skills"]
    commits = sorted({v["commit"][:7] for v in lock.values()})
    stale = []
    for name, parts in sources().items():
        dest = target / name
        for part in parts:
            src_root = part
            dst_root = dest if part.parent == MATT else dest / part.name
            if not same_tree(src_root, dst_root):
                stale.append(name)
                if not check:
                    if dst_root.exists():
                        shutil.rmtree(dst_root) if dst_root.is_dir() else dst_root.unlink()
                    dst_root.parent.mkdir(parents=True, exist_ok=True)
                    if src_root.is_dir():
                        shutil.copytree(src_root, dst_root)
                    else:
                        shutil.copy2(src_root, dst_root)
    installed = sorted(sources())
    origin = {n: ("Matt Pocock " + ", ".join(commits)) if n in lock else "SPM (prototype)" for n in installed}
    print(f"Espace : {workspace.relative_to(ROOT).as_posix()}")
    for name in installed:
        print(f"- {name} — {origin[name]}")
    stale = sorted(set(stale))
    if check:
        print("À jour." if not stale else "À installer ou mettre à jour : " + ", ".join(stale))
        return 1 if stale else 0
    print(f"{len(installed)} skills disponibles ; {len(stale)} copiés ou mis à jour.")
    print("Lancer ensuite Claude Code depuis ce dossier et vérifier la liste avec /skills.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
