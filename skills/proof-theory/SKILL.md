---
name: proof-theory
description: Develop, organize, and verify mathematical derivations, theorem statements, assumptions, and proofs for an academic manuscript. Use for theory construction, proof writing, dependency ledgers, and consistency checks.
---

# Proof And Theory

Keep theory tied to the paper's method and claims.

## Workflow

1. Freeze definitions, notation, assumptions, and target theorem.
2. Build a lemma dependency graph.
3. Distinguish exact identities, approximations, sampling, and empirical
   claims.
4. Write the proof or derivation.
5. Audit quantifiers, side conditions, parameter dependencies, and scope.
6. Update the paper-facing statement and appendix together.

## Verification

Check:

- every symbol is defined once;
- theorem assumptions match the method and experiments;
- conclusions do not exceed the stated scope;
- proof steps identify the lemma or identity used;
- appendix restatements match the main text;
- complexity and approximation claims have explicit conditions.

When Lean or another formal verifier is available and the user requests it, use
the formal tool rather than simulating verification.

## Output

- `docs/theory/DERIVATION_PACKAGE.md`
- `docs/theory/PROOF_PACKAGE.md`
- optional Lean or symbolic-verification sources

Do not mark a proof verified because the prose sounds plausible. A proof check
requires a complete argument or a successful formal check.
