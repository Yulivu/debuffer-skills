# Overleaf Package Policy

The zip should contain the smallest source tree that reproduces the target PDF.

Include:

- main source and recursively referenced content;
- used figures and generated table fragments;
- bibliography and bbl;
- official class/style/macros.

Exclude:

- `.aux`, `.log`, `.out`, `.toc`, `.synctex`, caches;
- unused sample sections, figures, and tables;
- local config, traces, reviewer notes, and machine paths;
- hidden Git directories.

Do not rename files during packaging. Preserve relative directories so
`\input{content/...}` and `\includegraphics{figure/...}` remain valid.

The package passes only after a clean compile from the extracted zip.
