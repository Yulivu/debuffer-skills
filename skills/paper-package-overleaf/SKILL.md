---
name: paper-package-overleaf
description: Package the actually used LaTeX sources, figures, tables, bibliography, and venue files into an Overleaf-ready zip, then rebuild it in a clean directory and verify the resulting PDF. Use for upload, collaboration, or archival handoff.
---

# Overleaf Package

Package only files needed to rebuild the manuscript.

## Inputs

Read `main.tex` from the paper root and recursively collect:

- `\input` and `\include`;
- `\includegraphics`;
- bibliography and bbl files;
- required cls, sty, bst, and macro files.

Exclude build junk, unused sections, unused figures, local caches, traces, and
machine-specific files.

## Command

```bash
python scripts/package_overleaf.py <paper-dir> <out.zip> --main main
```

The script will:

1. collect the dependency set;
2. preserve the relative paper directory structure;
3. create the zip;
4. extract to a temporary directory;
5. compile with the detected LaTeX engine;
6. compare page count and extracted text with the paper root's existing PDF
   when Poppler tools are available;
7. report missing files, page count, and compile or comparison status.

Do not flatten the source tree. The `content/`, `figure/`, and `table/`
directories must remain intact.

## Portability

Run `research-repo-architect/scripts/check_portable_paths.py` before packaging.
Override any machine-specific path in local config, not in the submitted source.
