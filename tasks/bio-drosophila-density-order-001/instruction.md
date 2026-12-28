# Crowded Drosophila Kc167 Cell-Density Ordering

In `/workspace/`, you are given **6 dual-channel fluorescence microscopy fields of view** (`field_01` through `field_06`), each captured at identical `400x400` pixel resolution from *Drosophila melanogaster* Kc167 cell cultures:

- `field_XX_dna.png`: nuclear DNA stain channel (one nucleus per cell, often tightly clustered or touching).
- `field_XX_actin.png`: paired cytoplasmic actin stain channel for the exact same field of view.

The 6 fields have strictly distinct, well-separated total cell counts (adjacent fields differ by at least 10 cells, spanning roughly 30 to 110 cells per field, verified by expert biologist outlines).

## Task

Order all 6 fields strictly from **fewest cells (lowest count)** to **most cells (highest count)**.

## Required Output

Write your final prediction to `/workspace/answer.json` using the exact JSON format below (synthetic placeholder order shown):

```json
{
  "ascending_order": [
    "field_03",
    "field_06",
    "field_01",
    "field_05",
    "field_02",
    "field_04"
  ]
}
```

## Grading Rules

- Strict binary reward `{0, 1}`:
  - `ascending_order` must be a JSON list of length 6 containing each of `field_01` .. `field_06` exactly once.
  - Reward is `1` if and only if the predicted ordering matches ground truth at all 6/6 positions.
