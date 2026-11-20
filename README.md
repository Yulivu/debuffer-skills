# debuffer-skills

Academic research skills for Codex. The pack contains 28 research-specific
capabilities and does not vendor general document, coding, testing, PDF,
spreadsheet, or presentation tooling.

## Install

Codex:

1. Open a shell and run
   `codex plugin marketplace add Yulivu/debuffer-skills --ref master`.
2. Run `codex plugin add debuffer@debuffer`.
3. Start a new Codex session.

The `/plugins` UI is only the browser/installer surface. This is a GitHub
hosted repo marketplace, not an OpenAI official marketplace listing. Adding it
does not submit or publish anything to OpenAI.

CC Switch:

1. Add `Yulivu/debuffer-skills` as a GitHub skill repository.
2. Set the skill path to `skills`.
3. Choose the skills you need and sync them to Codex or another agent.

No repository-owned installation or update script is required.

## Scope

The default auto-discoverable entry skills are:

- `research-repo-architect`
- `research-pipeline`
- `research-lit`
- `research-review`
- `paper-writing`

All other capabilities are explicit workflow or audit skills:

- planning: `idea-discovery`, `method-paper-gate`, `research-refine`,
  `research-blueprint`, `experiment-plan`
- execution: `experiment-runner`, `autodl-hpc`, `pro6000-hpc`
- paper delivery: `paper-plan`, `paper-workspace`,
  `paper-package-overleaf`, `anonymous-code-package`
- post-submission and theory: `proof-theory`, `rebuttal-resubmit`
- evidence gates: `novelty-check`, `result-to-claim`, `experiment-audit`,
  `experiment-writeup-audit`, `paper-claim-audit`, `citation-audit`,
  `paper-math-consistency-audit`
- durable state and funding: `research-wiki`, `grant-proposal`

The complete catalog is in [docs/SKILLS_CATALOG.md](docs/SKILLS_CATALOG.md).

## Research Workspace

The default workspace is:

```text
Research/
|-- datasets/
|-- models/
`-- projects/
```

Projects use only `lite` or `standard` levels. Shared resource paths are
resolved through environment variables or ignored local configuration, not
hard-coded operating-system paths.

## Evidence Boundary

- Citation checks use BibGuard plus claim-level source locators.
- Paper numbers and comparisons are audited against raw results.
- Smoke or pilot runs are never treated as paper evidence.
- External review is prepared for the user to run manually in a separate
  conversation. There is no automatic review or revision loop.

## Maintenance

```bash
python tools/check_skills_inventory.py
python tools/audit_skill_library.py --stdout
python -m pytest tests -q
git diff --check
```
