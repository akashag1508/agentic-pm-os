# Verification protocol

An unverified model is unfinished. "Done" means the change exists and you observed it.

## Minimum checks (every edit)

| Check | Pass |
|---|---|
| Formula errors | Zero error values after recalculation (`model_check errors`) |
| Built-in checks | Every check cell shows OK |
| Before and after diff | Only intended cells changed (`model_check snapshot` then `diff`) |
| Defaults restored | Every test input is back, confirmed by read-back |
| Text references | No stale tab names in labels, notes or validations (`model_check names`) |
| Buried constants | Business numbers live on Inputs, not inside formulas (`model_check literals`) |

## Independent recalculation

Rebuild the key outputs in Python from the raw inputs, following the logic in plain terms, not by reading the sheet's intermediate cells. Compare to 4 decimals. Cover every scale point and case. Report the count and the mismatches (target zero).

Sanity rules on top: outputs move the right way when drivers rise, capacity never falls below workload, components sum to totals.

## Scenario sweep

Switch every selector to each option, recalculate, compare to the independent engine. Test an off-grid value to prove grids are live. Restore the default.

## Flow check

- In: every input link points at the correctly labelled source cell.
- Through: calculations follow the documented method.
- Out: every consumer still reads the right cell and agrees.

## Source reconciliation

When two sources disagree, show both, explain the gap (numerator, denominator, window, definition), and state which one the model uses and why.

## What to report

A short table of check, scope, result. Then one or two lines on what you did not verify.
