# Contribution Levels

Classify the method honestly. A formula alone does not make a mechanism, and a
large system alone does not make a contribution.

## Level 1: Heuristic Rule

Examples include fixed thresholds, hand-written top-k, manually selected decay,
and hard-coded triggers. The logic changes when the dataset or threshold changes.

Use this as a baseline, diagnostic, or engineering component, not the central
algorithmic contribution unless the rule itself is the object of study.

## Level 2: Empirical Algorithmic Mechanism

This can be a standard method paper when:

- the decision is learned, estimated, or derived from an explicit objective
  rather than fixed by hand;
- the method predicts when it should work;
- counterfactual or matched controls show the gain comes from the mechanism;
- it is more than concatenating two existing modules.

A+B is not a new mechanism unless the interaction has a testable purpose and
the evidence separates A-only, B-only, A+B, and a matched or randomized control.

## Level 3: Theoretical Contribution

This requires a new definition, theorem, bound, optimality result, guarantee, or
proof. It is not required for every empirical paper.

## Four Diagnostic Questions

1. Is the decision criterion manually specified or learned/derived?
2. Can the method predict its applicability conditions in advance?
3. Does a matched control remove the claimed gain?
4. Does the mechanism transfer across data, candidate scale, or model scale?
