---
name: method-paper-gate
description: Classify research candidates as method-primary, audit-support, or audit-only, and force candidates toward an implementable method delta. Use when idea discovery produces measurement, benchmark, reproduction, taxonomy, diagnostic, or failure-analysis proposals.
---

# Method Paper Gate

Keep the dominant contribution on an implementable method.

## Classification

- `method-primary`: proposes an implementable delta to a named step or
  pipeline and can isolate its effect.
- `audit-support`: measurement or diagnosis supports a separate method claim.
- `audit-only`: no method delta and cannot become the selected paper.

## Required Test

For each candidate write:

```text
method_delta:
method_interface: input, output, parameters, entrypoint
attribution_test:
audit_role:
```

The delta must change a named step. "Apply X to Y" is insufficient unless the
adaptation is a concrete mechanism with a transfer and failure boundary.

## Drift Patterns

Convert:

- "methods fail" -> identify the failing step and change it;
- "we measure" -> propose a mechanism and use measurement as evidence;
- "what is the ceiling" -> oracle analysis only, never the main thesis;
- "benchmark comparison" -> second-setting evidence;
- "reproduction" -> prerequisite;
- "taxonomy gap" -> related-work positioning.

If no implementable delta exists, record `audit-only` and block advancement.

## Output

Write `idea-stage/METHOD_PAPER_GATE.md`. Only `method-primary` may proceed to
`research-refine`.
