---
name: paper-workspace
description: Create or normalize a venue-specific academic paper workspace from an official conference or journal template, using numbered content sections, figure/ and table/ directories, and a minimal root containing main.tex, bibliography, and required style files.
---

# Paper Workspace

Use an official template from the target venue's current author kit, CFP, or
official Overleaf template. Never substitute an unofficial copy when an official
source exists.

## Required Layout

```text
paper/
|-- main.tex
|-- references.bib
|-- venue class/style/macros required at root
|-- content/
|   |-- 0.abstract.tex
|   |-- 1.introduction.tex
|   |-- 2.background.tex
|   |-- 3.method.tex
|   |-- 4.experiments.tex
|   |-- 5.analysis.tex
|   |-- 6.discussion.tex
|   `-- 7.conclusion.tex
|-- figure/
`-- table/
```

Keep only the sections the paper needs, while preserving the numbered sequence.
Figures go under `figure/`; table fragments go under `table/`.

## Main File

`main.tex` contains:

- official document class;
- required packages and macros;
- title and venue metadata;
- `\input{content/...}` statements;
- bibliography and appendix entrypoints.

Do not copy sample prose, fake author information, fake results, or instructional
comments into the working paper.

## Scaffold

Use:

```bash
python scripts/prepare_paper_workspace.py \
  --template <official-template-dir-or-zip> \
  --out <paper-dir> \
  --venue <venue> \
  --year <year>
```

The script must be idempotent and must not overwrite non-empty content files.
Use `--dry-run` first for an existing project.

## Verification

Compile from the paper root. Confirm there are no missing style, figure, table,
or bibliography files. Keep all paths relative.
