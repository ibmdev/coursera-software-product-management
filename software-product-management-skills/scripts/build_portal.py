from __future__ import annotations

import argparse
import html
import json
import os
import re
from pathlib import Path
from string import Template
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "scripts" / "portal"
KNOWLEDGE = Path("knowledge/C1-introduction/module-01/lesson-01")
TRAINING = Path("training/C1-introduction/module-01/lesson-01")
PRACTICALS = (
    ("TP-01-MATT-POCOCK", "CASE-001 · Matt Pocock", "Entretien de conception et constitution de la référence."),
    ("TP-02-SPM", "CASE-002 · SPM", "Formaliser et examiner une vision produit."),
    ("TP-03-INTEGRATION", "CASE-003 · Intégration", "Comparer l’apport de la vision à partir des mêmes faits."),
)
CATALOGUE = json.loads((ASSETS / "catalogue.json").read_text(encoding="utf-8"))
FENCE = "\x60" * 3
PRACTICE_PAGE = Path("TRAVAUX_PRATIQUES.html")
PROJECT_TPS = (Path("projects/taskmanagerai/tp/TP-PRJ-01/ENONCE.md"),)
CSS = (ASSETS / "style.css").read_text(encoding="utf-8").strip()


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def link(source, target):
    return quote(os.path.relpath(target, source.parent).replace(os.sep, "/"))


def page(path, title, body, script=""):
    home = link(path, Path("INDEX.html"))
    progress = link(path, Path("docs/SUIVI.html"))
    practice = link(path, PRACTICE_PAGE)
    script_tag = f"<script>{script}</script>" if script else ""
    return f"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} · SPM Learning &amp; Skills Lab</title><style>{CSS}</style></head>
<body><header><nav aria-label="Navigation principale"><a class="brand" href="{home}">SPM Learning &amp; Skills Lab</a><div><a href="{home}#cours">Cours</a><a href="{practice}">Pratique</a><a href="{progress}">Suivi</a></div></nav></header>
<main>{body}</main><footer>Software Product Management · Laboratoire d’apprentissage</footer>{script_tag}</body></html>
"""


def table(group, render_cell=html.escape):
    def row(values, tag):
        return "<tr>" + "".join(f"<{tag}>{render_cell(value)}</{tag}>" for value in values) + "</tr>"

    return '<div class="table" tabindex="0"><table><thead>' + row(group[0], "th") + "</thead><tbody>" + "".join(row(values, "td") for values in group[2:]) + "</tbody></table></div>"


def markdown_tables(path):
    source = read(path)
    groups = re.findall(r"(?m)(?:^\|.*\|\s*\n)+", source)
    return "\n".join(table([[cell.strip() for cell in line.strip("|").split("|")] for line in group.strip().splitlines()]) for group in groups)


def card(title, description, href=None):
    label = html.escape(title)
    if href:
        label = f'<a href="{href}">{label}</a>'
    return f'<article class="card"><h3>{label}</h3><p>{html.escape(description)}</p></article>'


def index():
    courses = CATALOGUE["courses"]
    course_cards = []
    for code, title, focus, status in courses:
        extra = ""
        if code == "C1":
            links = "".join(
                f'<li><a href="{KNOWLEDGE.with_name(folder).as_posix()}/COURS.html">{html.escape(info["title"])}</a></li>'
                for folder, info in CATALOGUE["lessons"].items()
            )
            extra = f'<ul>{links}</ul><p class="meta">Module 2 · Fondements à venir</p>'
        course_cards.append(f'<article class="card"><p class="meta">{html.escape(code)} · {html.escape(status)}</p><h3>{html.escape(title)}</h3><p>{html.escape(focus)}</p>{extra}</article>')
    docs = [
        ("Intégrer un cours", "Mémo : déposer les sources, lancer /coursera-to-skills, valider.", "docs/INTEGRER_UN_COURS.html"),
        ("Registre des connaissances", "Identifiants, provenance et statut.", "knowledge/REGISTRE.html"),
        ("Glossaire méthodologique", "Termes français et anglais.", "knowledge/GLOSSAIRE.html"),
        ("Guide Matt Pocock", "Catalogue et scénarios du sandbox.", "sandbox/GUIDE_MATT_POCOCK_SKILLS.html"),
        ("Skills SPM", "Huit candidats et état du prototype.", "docs/SKILLS.html"),
        ("Workflows", "Nouveau produit, fonctionnalité et projet existant.", "docs/WORKFLOWS.html"),
        ("Évaluations", "Protocole et collecte des preuves.", "evaluations/PROTOCOLE.md"),
        ("Plan de travail", "Jalons et état des livrables.", "docs/PLAN_DE_TRAVAIL.md"),
        ("Journal des évolutions", "Changements documentés.", "CHANGELOG.md"),
    ]
    exercises = card("Parcours de travaux pratiques", "Tous les TP avec Claude Code, les skills Matt Pocock et les skills SPM.", PRACTICE_PAGE.as_posix())
    exercises += card("TP-PRJ-01 — TaskManagerAI", "TP principal : cadrer un besoin en pilotant une chaîne de skills.", PROJECT_TPS[0].with_suffix(".html").as_posix())
    exercises += card("Méthodologie", "Learning by doing, modes et règles des TP.", "docs/METHODOLOGIE_APPRENTISSAGE.md")
    return f"""<section class="hero"><p class="meta">Université de l’Alberta · Parcours Coursera</p><h1>SPM Learning<br>&amp; Skills Lab</h1><p>Apprendre à décider quel produit construire, à vérifier ce qui a été réalisé et à organiser le travail. Appliquer ces méthodes avec Claude Code.</p><a class="button" href="{KNOWLEDGE.as_posix()}/COURS.html">Commencer la leçon</a> <a href="docs/SUIVI.html">Voir l’avancement</a></section>
<section id="cours"><h2>Les six cours</h2><div class="grid">{''.join(course_cards)}</div></section>
<section><h2>Mettre en pratique</h2><div class="grid">{exercises}</div></section>
<section><h2>Références du laboratoire</h2><div class="grid">{''.join(card(*item) for item in docs)}</div></section>"""


def lesson_inline(text):
    """Render the inline Markdown used by the course files, escaping source text."""
    pattern = r"\[([^\]\n]+)\]\(([^)\n]+)\)|\*\*(.+?)\*\*|`([^`\n]+)`"
    parts = []
    end = 0
    for match in re.finditer(pattern, text):
        parts.append(html.escape(text[end:match.start()]))
        label, target, strong, code = match.groups()
        if code is not None:
            parts.append(f"<code>{html.escape(code)}</code>")
        elif target is not None:
            parts.append(f'<a href="{html.escape(target)}">{html.escape(label)}</a>')
        else:
            parts.append(f"<strong>{html.escape(strong)}</strong>")
        end = match.end()
    parts.append(html.escape(text[end:]))
    return "".join(parts)


def copy_block(content, label, anchor=None):
    target = f' id="{anchor}"' if anchor else ""
    return (
        '<div class="copy-block">'
        f'<button type="button" data-copy>{html.escape(label)}</button> '
        '<span class="copy-status" role="status"></span>'
        f'<pre{target}><code>{html.escape(content)}</code></pre></div>'
    )


def reading_article(source, heading, anchor):
    title, _, content = source.partition("\n")
    if not title.startswith("# "):
        raise ValueError("Le fichier Markdown doit commencer par son titre.")
    chapters = []
    chunks = []
    fenced = rf"^{FENCE}[^\n]*\n[\s\S]*?^{FENCE}[ \t]*(?=\n|$)"
    blocks = [
        block
        for index, part in enumerate(re.split(f"({fenced})", content, flags=re.M))
        for block in ([part] if index % 2 else re.split(r"\n[ \t]*\n", part.strip("\n")))
        if block.strip()
    ]
    for block in blocks:
        lines = block.splitlines()
        if block.startswith(FENCE):
            chunks.append(copy_block("\n".join(lines[1:-1]), "Copier le prompt"))
        elif all(line.startswith("    ") for line in lines):
            chunks.append(copy_block("\n".join(line[4:] for line in lines), "Copier les commandes"))
        elif all(line == ">" or line.startswith("> ") for line in lines):
            chunks.append(copy_block("\n".join(line[2:] for line in lines), "Copier le prompt"))
        elif len(lines) == 1 and block.startswith("## "):
            label = block[3:]
            chapter_anchor = re.sub(r"[^\w-]", "", label.lower().replace(" ", "-"))
            if chapter_anchor == "objectifs-pédagogiques":
                chapter_anchor = "objectifs"
            if chapter_anchor == anchor or chapter_anchor in {key for key, _ in chapters}:
                raise ValueError(f"Titre de section répété : {label}")
            chapters.append((chapter_anchor, label))
            chunks.append(f'<h3 id="{chapter_anchor}">{lesson_inline(label)}</h3>')
        elif all(line.startswith("|") and line.endswith("|") for line in lines):
            rows = [[cell.strip() for cell in line.strip("|").split("|")] for line in lines]
            chunks.append(table(rows, lesson_inline))
        elif all(line.startswith("- ") for line in lines):
            items = "".join(f"<li>{lesson_inline(line[2:])}</li>" for line in lines)
            chunks.append(f"<ul>{items}</ul>")
        elif all(re.match(r"\d+\. ", line) for line in lines):
            items = "".join(f"<li>{lesson_inline(line.split('. ', 1)[1])}</li>" for line in lines)
            start = int(lines[0].split(".", 1)[0])
            attribute = f' start="{start}"' if start != 1 else ""
            chunks.append(f"<ol{attribute}>{items}</ol>")
        else:
            chunks.append(f"<p>{lesson_inline(' '.join(lines))}</p>")
    items = "".join(f'<li><a href="#{anchor}">{html.escape(label)}</a></li>' for anchor, label in chapters)
    toc = f'<aside class="card" aria-label="Sommaire"><ul>{items}</ul></aside>' if chapters else ""
    return (
        f'<article class="lesson-reading" aria-labelledby="{anchor}">'
        f'<h2 id="{anchor}">{html.escape(heading)}</h2>{toc}'
        + "\n".join(chunks)
        + "</article>"
    )


def lesson(path):
    folder = path.parent.name
    template_name = "lesson.html" if folder == KNOWLEDGE.name else f"{folder}.html"
    template = Template((ASSETS / template_name).read_text(encoding="utf-8"))
    return template.substitute(
        article=reading_article(read(path.with_suffix(".md")), "Cours complet", "cours-complet"),
        practice=link(path, PRACTICE_PAGE),
        registry=link(path, Path("knowledge/REGISTRE.html")),
    )


def practical(path, practicals):
    source = read(path.with_suffix(".md"))
    title = source.splitlines()[0].removeprefix("# ")
    for stem, _, _ in practicals:
        source = source.replace(f"]({stem}.md)", f"]({stem}.html)")
    article = reading_article(source, "Consignes du TP", "consignes")
    body = (
        f'<h1>{html.escape(title)}</h1>'
        f'<p><a href="{link(path, PRACTICE_PAGE)}">Revenir aux travaux pratiques</a></p>'
        + article
    )
    return title, body, COPY


def practice_overview():
    source = read("TRAVAUX_PRATIQUES.md")
    source = re.sub(r"\]\(((?:training|projects)/[^)]+)\.md\)", r"](\1.html)", source)
    title = source.splitlines()[0].removeprefix("# ")
    return title, f"<h1>{html.escape(title)}</h1>" + reading_article(source, "Parcours", "tp"), COPY


def reference_page(path, heading):
    source = read(path.with_suffix(".md"))
    title = source.splitlines()[0].removeprefix("# ")
    return title, f"<h1>{html.escape(title)}</h1>" + reading_article(source, heading, "memo"), COPY


def project_practical(path):
    source = read(path.with_suffix(".md"))
    title = source.splitlines()[0].removeprefix("# ")
    body = (
        f"<h1>{html.escape(title)}</h1>"
        f'<p><a href="{link(path, PRACTICE_PAGE)}">Revenir aux travaux pratiques</a></p>'
        + reading_article(source, "Consignes du TP", "consignes")
    )
    return title, body, COPY


COPY = """
for (const block of document.querySelectorAll(".copy-block")) {
  const code = block.querySelector("code");
  const status = block.querySelector(".copy-status");
  block.querySelector("[data-copy]").addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(code.textContent);
      status.textContent = "Copié.";
    } catch {
      const range = document.createRange();
      range.selectNodeContents(code);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      status.textContent = "Texte sélectionné. Copie avec Ctrl+C.";
    }
  });
}
"""


def alias(title, target, anchors):
    markers = "".join(f'<span id="{anchor}"></span>' for anchor in anchors)
    body = f'<h1>{html.escape(title)}</h1>{markers}<p><a id="destination" href="{target}">Ouvrir la page de référence</a></p>'
    script = """const destination = document.getElementById("destination");
destination.hash = location.hash;
location.replace(destination.href);"""
    return title, body, script


def main():
    parser = argparse.ArgumentParser(description="Générer les vues autonomes du laboratoire.")
    parser.add_argument("--check", action="store_true", help="Vérifier sans réécrire les vues.")
    args = parser.parse_args()
    titles = [
        "spm-product-vision", "spm-success-criteria", "spm-process-definition",
        "spm-requirements-review", "spm-risk-management", "spm-verification",
        "spm-validation", "spm-monitoring",
    ]
    catalogue = card(titles[0], "Prototype local préparé. Évaluation comportementale à réaliser.", "../skills/spm-product-vision/README.md")
    catalogue += "".join(card(name, "Dossier candidat.") for name in titles[1:])
    outputs = {
        Path("INDEX.html"): ("Accueil", index(), ""),
        PRACTICE_PAGE: practice_overview(),
        Path("docs/INTEGRER_UN_COURS.html"): reference_page(Path("docs/INTEGRER_UN_COURS.html"), "Mémo"),
        **{tp.with_suffix(".html"): project_practical(tp.with_suffix(".html")) for tp in PROJECT_TPS},
        Path("knowledge/REGISTRE.html"): ("Registre", '<h1>Registre des connaissances</h1><p><a href="KNOWLEDGE_REGISTRY.md">Source Markdown</a> · <a href="TRACEABILITY.md">Traçabilité</a></p>' + markdown_tables("knowledge/KNOWLEDGE_REGISTRY.md"), ""),
        Path("knowledge/GLOSSAIRE.html"): ("Glossaire", '<h1>Glossaire méthodologique</h1>' + markdown_tables("knowledge/GLOSSARY.md"), ""),
        Path("docs/SUIVI.html"): ("Suivi", '<h1>État des livrables</h1><p><a href="PLAN_DE_TRAVAIL.md">Plan de travail et prochains jalons</a> · <a href="../CHANGELOG.md">Journal des évolutions</a></p>' + markdown_tables("docs/PLAN_DE_TRAVAIL.md"), ""),
        Path("docs/SKILLS.html"): ("Skills SPM", '<h1>Skills SPM</h1><div class="grid">' + catalogue + "</div>", ""),
        Path("docs/WORKFLOWS.html"): ("Workflows", '<h1>Workflows</h1><div class="grid">' + card("Nouveau produit", "De l’entretien à la vision.", "../workflows/new-product.md") + card("Nouvelle fonctionnalité", "Du besoin à l’arbitrage.", "../workflows/new-feature.md") + card("Projet existant", "Partir des décisions et des preuves disponibles.", "../workflows/existing-project.md") + "</div>", ""),
    }
    for folder, info in CATALOGUE["lessons"].items():
        course = KNOWLEDGE.with_name(folder) / "COURS.html"
        training = TRAINING.with_name(folder)
        title = info["title"]
        practicals = info.get("practicals", PRACTICALS)
        outputs[course] = (title, lesson(course), "")
        for stem, _, _ in practicals:
            path = training / "TP" / f"{stem}.html"
            outputs[path] = practical(path, practicals)
    stale = []
    for path, (title, body, script) in outputs.items():
        content = page(path, title, body, script)
        if args.check:
            if not (ROOT / path).is_file() or read(path) != content:
                stale.append(path.as_posix())
        else:
            (ROOT / path).write_text(content, encoding="utf-8", newline="\n")
    if stale:
        parser.exit(1, "Vues à régénérer : " + ", ".join(stale) + "\n")
    print(f"{len(outputs)} vues HTML {'vérifiées' if args.check else 'générées'}.")


if __name__ == "__main__":
    main()
