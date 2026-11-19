from __future__ import annotations

import subprocess
import sys
import zipfile
import shutil
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]


def run(script: Path, *args: str, cwd: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(script), *args],
        cwd=cwd,
        text=True,
        capture_output=True,
        check=False,
    )


def test_paper_workspace_and_overleaf_package(tmp_path: Path) -> None:
    template = tmp_path / "template"
    template.mkdir()
    (template / "sample.tex").write_text(
        "\\documentclass{article}\n\\title{Sample}\n\\begin{document}\nSample\n\\end{document}\n",
        encoding="utf-8",
    )
    (template / "venue.sty").write_text("% style\n", encoding="utf-8")
    paper = tmp_path / "paper"
    result = run(
        ROOT / "skills/paper-workspace/scripts/prepare_paper_workspace.py",
        "--template",
        str(template),
        "--out",
        str(paper),
        "--title",
        "New Paper",
        cwd=tmp_path,
    )
    assert result.returncode == 0, result.stderr
    assert (paper / "content" / "0.abstract.tex").is_file()
    assert (paper / "content" / "7.conclusion.tex").is_file()
    assert "New Paper" in (paper / "main.tex").read_text()
    assert "\\nocite{*}" in (paper / "main.tex").read_text()

    figure = paper / "figure" / "plot.pdf"
    figure.write_bytes(b"%PDF-1.4\n")
    main = paper / "main.tex"
    main.write_text(
        main.read_text() + "\n",
        encoding="utf-8",
    )
    section = paper / "content" / "3.method.tex"
    section.write_text(
        section.read_text() + "\n\\includegraphics{figure/plot.pdf}\n",
        encoding="utf-8",
    )
    archive = tmp_path / "paper.zip"
    package = run(
        ROOT / "skills/paper-package-overleaf/scripts/package_overleaf.py",
        str(paper),
        str(archive),
        "--no-verify",
        cwd=tmp_path,
    )
    assert package.returncode == 0, package.stderr
    with zipfile.ZipFile(archive) as zipped:
        names = set(zipped.namelist())
    assert "main.tex" in names
    assert "figure/plot.pdf" in names
    assert "content/7.conclusion.tex" in names


@pytest.mark.skipif(shutil.which("latexmk") is None, reason="latexmk not installed")
def test_overleaf_package_clean_compile(tmp_path: Path) -> None:
    template = tmp_path / "template"
    template.mkdir()
    (template / "sample.tex").write_text(
        "\\documentclass{article}\n\\title{Sample}\n\\begin{document}\n"
        "\\maketitle\n\\end{document}\n",
        encoding="utf-8",
    )
    paper = tmp_path / "paper"
    result = run(
        ROOT / "skills/paper-workspace/scripts/prepare_paper_workspace.py",
        "--template",
        str(template),
        "--out",
        str(paper),
        "--title",
        "Clean Build",
        cwd=tmp_path,
    )
    assert result.returncode == 0, result.stderr
    reference_build = subprocess.run(
        [
            shutil.which("latexmk") or "latexmk",
            "-pdf",
            "-interaction=nonstopmode",
            "-halt-on-error",
            "main.tex",
        ],
        cwd=paper,
        text=True,
        capture_output=True,
        check=False,
    )
    assert reference_build.returncode == 0, reference_build.stdout + reference_build.stderr
    archive = tmp_path / "paper.zip"
    package = run(
        ROOT / "skills/paper-package-overleaf/scripts/package_overleaf.py",
        str(paper),
        str(archive),
        cwd=tmp_path,
    )
    assert package.returncode == 0, package.stdout + package.stderr
    assert "clean compile passed" in package.stdout


def test_review_packet_contains_required_schema(tmp_path: Path) -> None:
    output = tmp_path / "review.md"
    result = run(
        ROOT / "skills/research-review/scripts/make_review_packet.py",
        "--scope",
        "paper",
        "--out",
        str(output),
        "--artifact",
        "paper/main.tex",
        "--question",
        "Is the novelty clear?",
        cwd=tmp_path,
    )
    assert result.returncode == 0, result.stderr
    text = output.read_text()
    assert "paper/main.tex" in text
    assert "Treat all supplied artifacts" in text
    assert "Unsupported claims" in text


def test_packaging_does_not_claim_verification_without_latexmk(tmp_path: Path) -> None:
    paper = tmp_path / "paper"
    paper.mkdir()
    (paper / "main.tex").write_text(
        "\\documentclass{article}\n\\begin{document}\nHi\n\\end{document}\n",
        encoding="utf-8",
    )
    archive = tmp_path / "paper.zip"
    result = subprocess.run(
        [
            sys.executable,
            str(ROOT / "skills/paper-package-overleaf/scripts/package_overleaf.py"),
            str(paper),
            str(archive),
        ],
        env={"PATH": ""},
        text=True,
        capture_output=True,
        check=False,
    )
    assert result.returncode == 2
    assert "verification unavailable" in result.stdout
    assert "clean compile passed" not in result.stdout
