#!/usr/bin/env python3
"""Create a clean paper workspace from an official LaTeX template."""

from __future__ import annotations

import argparse
import re
import shutil
import tempfile
import zipfile
from pathlib import Path


SECTION_NAMES = [
    "0.abstract",
    "1.introduction",
    "2.background",
    "3.method",
    "4.experiments",
    "5.analysis",
    "6.discussion",
    "7.conclusion",
]
SECTION_TITLES = {
    "0.abstract": None,
    "1.introduction": "Introduction",
    "2.background": "Background",
    "3.method": "Methodology",
    "4.experiments": "Experiments",
    "5.analysis": "Analysis",
    "6.discussion": "Discussion",
    "7.conclusion": "Conclusion",
}


def materialize_template(source: Path, temporary: Path) -> Path:
    if source.is_dir():
        return source
    if source.suffix.lower() == ".zip":
        destination = temporary / "template"
        destination.mkdir(parents=True)
        with zipfile.ZipFile(source) as archive:
            archive.extractall(destination)
        return destination
    raise ValueError("template must be a directory or .zip")


def find_main(root: Path) -> Path:
    candidates = []
    for path in root.rglob("*.tex"):
        text = path.read_text(encoding="utf-8", errors="ignore")
        if "\\documentclass" in text:
            candidates.append(path)
    if not candidates:
        raise ValueError("no file containing \\documentclass was found")
    candidates.sort(
        key=lambda path: (
            path.name.lower() not in {"main.tex", "paper.tex"},
            len(path.parts),
        )
    )
    return candidates[0]


def clean_preamble(text: str, title: str) -> str:
    preamble = text.split("\\begin{document}", 1)[0].rstrip() + "\n"
    preamble = re.sub(
        r"\\title\s*\{.*?\}", r"\\title{" + title + "}", preamble, count=1, flags=re.S
    )
    return preamble


def write_new(path: Path, content: str, dry_run: bool) -> None:
    if path.exists():
        print(f"keep {path}")
        return
    print(f"create {path}")
    if not dry_run:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content.rstrip() + "\n", encoding="utf-8")


def build_main(preamble: str, anonymous: bool) -> str:
    abstract_input = "\\input{content/0.abstract}"
    section_inputs = "\n".join(
        f"\\input{{content/{name}}}" for name in SECTION_NAMES[1:4]
    )
    remaining = "\n".join(f"\\input{{content/{name}}}" for name in SECTION_NAMES[4:])
    author = "Anonymous Author(s)" if anonymous else "Author Name"
    if not re.search(r"\\author\s*\{", preamble):
        preamble += f"\\author{{{author}}}\n"
    if "acmart" in preamble:
        body = f"""
\\begin{{document}}
{abstract_input}
\\maketitle
{section_inputs}
{remaining}
\\bibliographystyle{{ACM-Reference-Format}}
\\nocite{{*}}
\\bibliography{{references}}
\\end{{document}}
"""
    else:
        body = f"""
\\begin{{document}}
\\maketitle
{abstract_input}
{section_inputs}
{remaining}
\\bibliographystyle{{plain}}
\\nocite{{*}}
\\bibliography{{references}}
\\end{{document}}
"""
    return preamble + body


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--template", required=True, help="Official template dir or zip."
    )
    parser.add_argument("--out", required=True, help="Output paper directory.")
    parser.add_argument("--title", default="Paper Title")
    parser.add_argument("--venue", default="")
    parser.add_argument("--year", default="")
    parser.add_argument("--anonymous", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    source = Path(args.template).expanduser().resolve()
    out = Path(args.out).expanduser().resolve()
    with tempfile.TemporaryDirectory() as temporary_name:
        template_root = materialize_template(source, Path(temporary_name))
        main_tex = find_main(template_root)
        preamble = clean_preamble(
            main_tex.read_text(encoding="utf-8", errors="ignore"),
            args.title,
        )

        if not args.dry_run:
            out.mkdir(parents=True, exist_ok=True)
            for suffix in (".cls", ".sty", ".bst", ".bbx", ".cbx"):
                for style in template_root.rglob(f"*{suffix}"):
                    destination = out / style.name
                    if not destination.exists():
                        shutil.copy2(style, destination)

        write_new(out / "main.tex", build_main(preamble, args.anonymous), args.dry_run)
        write_new(
            out / "references.bib",
            "% Add verified bibliography entries here.",
            args.dry_run,
        )
        for name in SECTION_NAMES:
            if name == "0.abstract":
                content = "\\begin{abstract}\nWrite the abstract here.\n\\end{abstract}"
            else:
                title = SECTION_TITLES[name]
                content = f"\\section{{{title}}}\nWrite this section here."
            write_new(out / "content" / f"{name}.tex", content, args.dry_run)
        write_new(out / "figure" / ".gitkeep", "", args.dry_run)
        write_new(out / "table" / ".gitkeep", "", args.dry_run)

    if args.venue or args.year:
        print(f"template={args.venue} {args.year}".rstrip())
    print(f"paper={out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
