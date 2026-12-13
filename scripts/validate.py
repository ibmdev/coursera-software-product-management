from __future__ import annotations

import hashlib
import html
import json
import re
import subprocess
import sys
import zipfile
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / "archive/migration-2026-12-06"
TP = ROOT / "training/C1-introduction/module-01/lesson-01/TP"
FENCE = "\x60" * 3
# Éléments initiaux retirés avec l'accord de l'apprenant (2026-12-11) ; copie intègre dans SNAPSHOT.
RETIRED = {
    "create-spm-structure.ps1",
    "knowledge/C1-introduction/module-01/lesson-01/C1-M1-L01_BETTER_SOFTWARE.html",
    "knowledge/C1-introduction/module-01/lesson-01/C1-M1-L01_BETTER_SOFTWARE.md",
    "examples",
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = []
        self.links = []
        self.scripts = []
        self.in_script = False

    def handle_starttag(self, tag, attributes):
        attributes = dict(attributes)
        if "id" in attributes:
            self.ids.append(attributes["id"])
        for attr in ("href", "src", "action"):
            if attr in attributes:
                self.links.append((attr, attributes[attr]))
        if tag == "script":
            self.in_script = True

    def handle_endtag(self, tag):
        if tag == "script":
            self.in_script = False

    def handle_data(self, data):
        if self.in_script:
            self.scripts.append(data)


def verify_pages():
    pages = {}
    for path in sorted(ROOT.rglob("*.html")):
        if path.is_relative_to(ROOT / "scripts/portal"):
            continue
        page = Page()
        page.feed(path.read_text(encoding="utf-8-sig"))
        assert len(page.ids) == len(set(page.ids)), (path, "identifiants HTML dupliqués")
        pages[path] = page
    anchors = 0
    scripts = 0
    for path, page in pages.items():
        for attr, url in page.links:
            parsed = urlsplit(url)
            if parsed.scheme or parsed.netloc:
                assert attr != "src", (path, "ressource externe", url)
                continue
            target = (path.parent / unquote(parsed.path)).resolve() if parsed.path else path
            assert target.exists(), (path, url)
            if parsed.fragment and target in pages:
                assert unquote(parsed.fragment) in pages[target].ids, (path, url)
            anchors += 1
        for script in page.scripts:
            subprocess.run(["node", "--check", "-"], input=script, encoding="utf-8", check=True)
            scripts += 1
    print(f"{len(pages)} HTML, {anchors} liens locaux et {scripts} scripts JavaScript vérifiés.")


def verify_markdown_links():
    count = 0
    for path in sorted(ROOT.rglob("*.md")):
        if path.is_relative_to(ROOT / "sandbox/.claude"):
            continue
        if path.is_relative_to(ROOT / "projects") and ".claude" in path.relative_to(ROOT / "projects").parts:
            continue  # copies installées par scripts/setup_workspace.py
        text = path.read_text(encoding="utf-8-sig")
        text = re.sub(rf"(?ms)^{FENCE}[^\n]*\n.*?^{FENCE}\s*$", "", text)
        for href in re.findall(r"\[[^\]\n]+\]\(([^)\n]+)\)", text):
            parsed = urlsplit(href)
            if parsed.scheme or parsed.netloc:
                continue
            target = (path.parent / unquote(parsed.path)).resolve() if parsed.path else path
            assert target.exists(), (path, href)
            if parsed.fragment and target.suffix == ".md":
                headings = re.findall(r"(?m)^#{1,6}\s+(.+)$", target.read_text(encoding="utf-8-sig"))
                slugs = {re.sub(r"[^\w-]", "", title.lower().replace(" ", "-")) for title in headings}
                assert unquote(parsed.fragment) in slugs, (path, href)
            count += 1
    print(f"{count} liens Markdown locaux du projet vérifiés.")


def verify_snapshot():
    manifest = json.loads((SNAPSHOT / "inventaire-initial.json").read_text(encoding="utf-8"))
    backup = SNAPSHOT / manifest["archive"]
    assert digest(backup.read_bytes()) == manifest["archive_sha256"]
    changed = []
    with zipfile.ZipFile(backup) as archive:
        assert archive.testzip() is None
        assert set(archive.namelist()) == {entry["path"] for entry in manifest["files"]} | {folder + "/" for folder in manifest["directories"]}
        for directory in manifest["directories"]:
            assert directory in RETIRED or (ROOT / directory).is_dir(), directory
        for entry in manifest["files"]:
            name = entry["path"]
            assert digest(archive.read(name)) == entry["sha256"], name
            current = ROOT / name
            if name in RETIRED:
                assert not current.exists(), name
                continue
            assert current.is_file(), name
            if digest(current.read_bytes()) != entry["sha256"]:
                changed.append(name)
    allowed = {
        "README.md", "CLAUDE.md", "CHANGELOG.md", "compatibility/matt-pocock.md",
        "knowledge/C1-introduction/module-01/lesson-01/C1-M1-L01_BETTER_SOFTWARE.md",
        "knowledge/C1-introduction/module-01/lesson-01/C1-M1-L01_BETTER_SOFTWARE.html",
        "skills/spm-product-vision/SKILL.md",
        "workflows/existing-project.md", "workflows/new-feature.md", "workflows/new-product.md",
    }
    assert set(changed) <= allowed, changed
    for name in sorted(changed):
        print(f"Modifié : {name}")
    print(f"{len(manifest['files']) - len(RETIRED & {e['path'] for e in manifest['files']})} fichiers initiaux présents, {len(RETIRED)} retirés et conservés dans l'archive. Skills tiers et configuration du sandbox identiques à la sauvegarde.")


def verify_data():
    json_files = list(ROOT.rglob("*.json"))
    for path in json_files:
        json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=lambda pairs: unique_keys(path, pairs))
    yaml_files = list(ROOT.rglob("*.yaml"))
    for path in yaml_files:
        assert isinstance(yaml.safe_load(path.read_text(encoding="utf-8-sig")), dict), path
    lock = json.loads((ROOT / "sandbox/skills-lock.json").read_text(encoding="utf-8"))["skills"]
    skills = ROOT / "sandbox/.claude/skills"
    assert set(lock) == {path.name for path in skills.iterdir() if path.is_dir()}
    prototype = ROOT / "skills/spm-product-vision"
    assert not (skills / prototype.name).exists()
    for path in [*skills.glob("*/SKILL.md"), prototype / "SKILL.md"]:
        match = re.match(r"\A---\n(.*?)\n---\n", path.read_text(encoding="utf-8-sig"), re.S)
        assert match, path
        metadata = yaml.safe_load(match[1])
        assert metadata["name"] == path.parent.name and metadata["description"], path
    evals = json.loads((prototype / "evals/evals.json").read_text(encoding="utf-8"))
    assert evals["skill_name"] == prototype.name
    assert len({item["id"] for item in evals["evals"]}) == len(evals["evals"])
    assertions = " ".join(assertion for item in evals["evals"] for assertion in item["expectations"])
    spec = (prototype / "SPEC.md").read_text(encoding="utf-8")
    trace = (ROOT / "knowledge/C1-introduction/module-01/lesson-01/TRACEABILITY.md").read_text(encoding="utf-8")
    assert set(re.findall(r"PV-\d{3}", assertions)) == set(re.findall(r"PV-\d{3}", spec)) == set(re.findall(r"PV-\d{3}", trace))
    registry = (ROOT / "knowledge/KNOWLEDGE_REGISTRY.md").read_text(encoding="utf-8")
    ids = re.findall(r"(?m)^\| (C1-K\d{3}) \|", registry)
    assert len(ids) >= 17 and ids == [f"C1-K{i:03}" for i in range(1, len(ids) + 1)]
    for path in (ROOT / "knowledge/C1-introduction").rglob("TRACEABILITY.md"):
        assert set(re.findall(r"C1-K\d{3}", path.read_text(encoding="utf-8"))) <= set(ids), path
    historic = (ROOT / "sandbox/PLAN_DE_TRAVAIL_SPM.md").read_text(encoding="utf-8")
    canonical = historic.split(FENCE + "text\n", 1)[1].split("\n" + FENCE, 1)[0]
    assert canonical in (TP / "TP-01-MATT-POCOCK.md").read_text(encoding="utf-8")
    assert f"<code>{html.escape(canonical)}</code>" in (TP / "TP-01-MATT-POCOCK.html").read_text(encoding="utf-8")
    proof_ids = set(re.findall(r"EV-\d{3}", (ROOT / "evaluations/MODELE_PREUVES.md").read_text(encoding="utf-8")))
    assert proof_ids == set(re.findall(r"EV-\d{3}", historic)) == {f"EV-{i:03}" for i in range(1, 13)}
    print(f"{len(json_files)} JSON, {len(yaml_files)} YAML, 13 front matters, {len(ids)} identifiants C1, exigences PV et 12 critères CASE-001 vérifiés.")


def unique_keys(path, pairs):
    keys = Counter(key for key, _ in pairs)
    assert all(count == 1 for count in keys.values()), path
    return dict(pairs)


def main():
    subprocess.run([sys.executable, "-B", str(ROOT / "scripts/build_portal.py"), "--check"], check=True)
    verify_snapshot()
    verify_pages()
    verify_markdown_links()
    verify_data()


if __name__ == "__main__":
    main()
