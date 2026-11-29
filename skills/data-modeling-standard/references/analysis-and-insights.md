# Analysis and insights

## Define a metric before computing it

| Element | Question to settle |
|---|---|
| Numerator | All events, or reviewed ones only? Which severity? |
| Denominator | Installed units, active units, unit-days? |
| Window | Which months? Partial periods excluded? |
| Aggregation | Mean of monthly rates, pooled rate, max month? |
| Unit of application | How the rate is multiplied in the model |

Use the same definition for every segment you compare. Show average and max per segment, with the blend method labelled (simple mean or volume weighted). If a definition choice moves results, quantify it and let the owner decide.

## Pull and reconcile data

- State the query logic in plain words (filters, joins, window).
- Report sample size beside every rate. Flag thin samples.
- Exclude partial periods by a stated rule, not by eye.

## Scenarios

Conservative default and realistic base case side by side, both labelled. Optional levers default to zero.

## Turn numbers into insight

An insight states the business meaning, the number behind it, and the lever:

> At [price], [case] breaks even at about [scale]. Below that, [driver] dominates cost because [reason]. [Lever] is worth [amount per unit] at [scale].

Always cover where it loses money and why, what scale and price reach the target margin, the two or three drivers that decide the outcome, and which conclusions rest on an assumption.

## Push back with numbers

When an instruction would make the model inconsistent, say where you agree, where you differ, the impact in numbers, and a middle option. Then let the owner decide.
