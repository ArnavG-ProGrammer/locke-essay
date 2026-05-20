# Corrections Log

This file records every deviation from the locked scaffold files. Scaffold files in `scaffold/` remain immutable per project rules. All corrections, with justifications, are logged here.

## Correction 1 — Phase 1 sanity check failure (Fig. 1 electronics series)

**Date**: 2026-05-20
**Phase**: 1
**Sanity check failed**: Fig. 1 electronics CPI direction and tolerance

**Issue**: scaffold/04_LOCKED_FIGURES.md specifies FRED series CUUR0000SERA ("Video and Audio") for the "consumer electronics" line in Fig. 1, with a 2024 rebased target of 40–70 (direction DOWN). The series returned 116.52 in 2024 (direction UP), failing both the tolerance and the direction check.

**Root cause**: CUUR0000SERA includes streaming subscriptions (Netflix, Spotify, cable), which have inflated since 2000. It is not a clean proxy for consumer electronics in the BLS classification.

**Resolution**: Approved by author. FRED series replaced with CUSR0000SEEE ("Information Technology, Hardware and Services"), which is the BLS-standard category for consumer electronics and deflates over time. Rebased 2024 value: 56.15 — passes tolerance (40–70) and direction (DOWN).

**Scope of change**: Limited to `scripts/build_figures.py`, the Fig. 1 caption, and the Fig. 1 source line. `scaffold/04_LOCKED_FIGURES.md` is NOT modified, per the "do not modify scaffold" rule.

**Argument impact**: Strengthens the customer-surplus section. The corrected series shows a 44-point real-terms deflation in consumer electronics relative to a 2000 baseline of 100, against headline CPI of ~178, giving a clean visual demonstration of price decline in one of Amazon's dominant categories.
