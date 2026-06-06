# Coaching Evidence Briefs PRD

## Product

Coaching Evidence Briefs converts a governed set of research claims into a
short decision brief for a specific sport, population, intervention, and
performance outcome.

## Problem

Research summaries often flatten uncertainty or invent a confident answer when
evidence does not match the athlete population. Coaches need citations,
caveats, conflicting findings, and an explicit evidence-gap response.

## Goals

- Build briefs only from matching normalized claims.
- Preserve citations and caveats as first-class output.
- Surface disagreement rather than averaging it away.
- Refuse to fill evidence gaps.

## Non-goals

- Replacing a sports scientist, physician, or coach.
- Prescribing treatment or return-to-play decisions.
- Generating unsupported findings.

## Architecture

```mermaid
flowchart LR
  A[Curated paper claims] --> B[Population and sport filter]
  B --> C[Intervention and outcome matcher]
  C --> D[Confidence ordering]
  D --> E[Disagreement detector]
  E --> F[Citation-backed brief]
```

## Success Criteria

- Every included claim has a citation.
- Conflicting evidence is visibly labeled.
- Unsupported questions return `insufficient_evidence`.
- Tests and demo run without external services.
