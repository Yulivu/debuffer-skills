# Citation Verification Policy

BibGuard performs mechanical checks. This skill adds the evidence ledger and
claim-support boundary.

## Mechanical Gate

A citation passes only when:

- the bibliography entry is present;
- a canonical DOI/arXiv ID or multi-source identity exists;
- metadata differences are explained;
- the entry is used;
- no duplicate entry exists;
- retraction and withdrawal checks pass.

## Claim Gate

For each citation supporting a specific claim, record:

```yaml
cite_key:
claim:
canonical_id:
source_url:
section:
page:
quote:
status:
```

The quote must support the clause being cited. A paper about the same topic is
not automatically evidence for the claim.

## Status

- `EXACT_MATCH`
- `MINOR_VARIANT`
- `MISMATCH`
- `NOT_FOUND`
- `RETRACTED_OR_WITHDRAWN`
- `CONTEXT_UNSUPPORTED`
- `UNVERIFIABLE`

Only exact or explicitly accepted minor variants may enter a release. Context
support is updated independently.
