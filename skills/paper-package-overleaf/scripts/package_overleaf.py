#!/usr/bin/env python3
"""Collect used LaTeX dependencies, create an Overleaf zip, and verify it."""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path


INPUT_RE = re.compile(r"\\(?:input|include)\{([^}]+)\}")
GRAPHICS_RE = re.compile(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}")
BIB_RE = re.compile(r"\\bibliography\{([^}]+)\}")
STYLE_RE = re.compile(r"\\bibliographystyle\{([^}]+)\}")


def strip_comments(text: str) -> str:
    return re.sub(r"(?<!\\)%.*", "", text)


def resolve_tex(root: Path, name: str) -> Path:
    path = root / name
    if path.is_file():
        return path
    tex_path = Path(str(path) + ".tex")
    return tex_path


def collect_files(root: Path, main_name: str) -> set[Path]:
    main = resolve_tex(root, main_name)
    if not main.is_file():
        raise FileNotFoundError(f"main file not found: {main}")
    files: set[Path] = set()
    queue = [main]
    seen: set[Path] = set()
    while queue:
        tex = queue.pop()
        if tex in seen or not tex.is_file():
            continue
        seen.add(tex)
        files.add(tex)
        text = strip_comments(tex.read_text(encoding="utf-8", errors="ignore"))
        for name in INPUT_RE.findall(text):
            queue.append(resolve_tex(root, name.strip()))
        for name in GRAPHICS_RE.findall(text):
            base = root / name.strip()
            candidates = (
                [base]
                if base.suffix
                else [
                    base.with_suffix(ext)
                    for ext in (".pdf", ".png", ".jpg", ".jpeg", ".eps")
                ]
            )
            found = next((path for path in candidates if path.is_file()), None)
            if found is None:
                raise FileNotFoundError(f"missing figure: {name}")
            files.add(found)
        for group in BIB_RE.findall(text):
            for name in group.split(","):
                path = root / f"{name.strip()}.bib"
                if path.is_file():
                    files.add(path)
        for style in STYLE_RE.findall(text):
            path = root / f"{style.strip()}.bst"
            if path.is_file():
                files.add(path)

    for pattern in ("*.cls", "*.sty", "*.bbx", "*.cbx", "*.bbl"):
        files.update(path for path in root.rglob(pattern) if path.is_file())
    return files


def pdf_pages(pdf: Path) -> int | None:
    pdfinfo = shutil.which("pdfinfo")
    if not pdfinfo:
        return None
    result = subprocess.run(
        [pdfinfo, str(pdf)],
        text=True,
        capture_output=True,
        check=False,
    )
    match = re.search(r"^Pages:\s+(\d+)$", result.stdout, re.MULTILINE)
    return int(match.group(1)) if match else None


def pdf_text(pdf: Path) -> list[str] | None:
    pdftotext = shutil.which("pdftotext")
    if not pdftotext:
        return None
    result = subprocess.run(
        [pdftotext, str(pdf), "-"],
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode:
        return None
    return [line.rstrip() for line in result.stdout.splitlines() if line.strip()]


def compile_archive(
    zip_path: Path,
    main_name: str,
    reference_pdf: Path | None,
) -> bool | None:
    latexmk = shutil.which("latexmk")
    if not latexmk:
        print("WARN: latexmk not found; clean compile skipped")
        return None
    with tempfile.TemporaryDirectory() as temporary_name:
        destination = Path(temporary_name) / "paper"
        destination.mkdir()
        with zipfile.ZipFile(zip_path) as archive:
            archive.extractall(destination)
        result = subprocess.run(
            [
                latexmk,
                "-pdf",
                "-interaction=nonstopmode",
                "-halt-on-error",
                f"{main_name}.tex",
            ],
            cwd=destination,
            text=True,
            capture_output=True,
            check=False,
        )
        if result.returncode:
            sys.stderr.write(result.stdout[-4000:])
            sys.stderr.write(result.stderr[-4000:])
            return False
        rebuilt_pdf = destination / f"{main_name}.pdf"
        if not rebuilt_pdf.is_file():
            return False
        if reference_pdf is None or not reference_pdf.is_file():
            return True

        rebuilt_pages = pdf_pages(rebuilt_pdf)
        reference_pages = pdf_pages(reference_pdf)
        rebuilt_text = pdf_text(rebuilt_pdf)
        reference_text = pdf_text(reference_pdf)
        if None in (rebuilt_pages, reference_pages, rebuilt_text, reference_text):
            print("WARN: PDF comparison tools unavailable; clean compile only")
            return None
        if rebuilt_pages != reference_pages:
            print(
                f"ERROR: page count differs: {rebuilt_pages} != {reference_pages}"
            )
            return False
        if rebuilt_text != reference_text:
            print("ERROR: rebuilt PDF text differs from reference PDF")
            return False
        return True


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paper_dir")
    parser.add_argument("out_zip")
    parser.add_argument("--main", default="main")
    parser.add_argument("--no-verify", action="store_true")
    args = parser.parse_args()

    root = Path(args.paper_dir).expanduser().resolve()
    output = Path(args.out_zip).expanduser().resolve()
    files = sorted(collect_files(root, args.main))
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in files:
            archive.write(path, path.relative_to(root).as_posix())
    print(f"files={len(files)}")
    print(output)
    if not args.no_verify:
        verified = compile_archive(output, args.main, root / f"{args.main}.pdf")
        if verified is None:
            print("ERROR: clean compile verification unavailable")
            return 2
        if not verified:
            print("ERROR: clean compile failed")
            return 1
        print("clean compile passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
