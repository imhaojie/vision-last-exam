# Solvability & Provenance Notes (`bio-drosophila-density-order-001`)

## Solvability Reason
Each `field_XX_dna.png` + `field_XX_actin.png` pair (`400x400`) images dense *Drosophila* Kc167 cells with one bright DNA-stained nucleus per cell surrounded by cytoplasmic actin. Background-subtracted Otsu thresholding, hole filling, Euclidean distance transform, and local-peak separation on the nuclear channel (cross-checked with actin cell envelopes) recovers counts that strictly preserve the true ascending density order across all 6/6 fields. Adjacent fields differ by at least 10 cells (31, 45, 61, 77, 96, 106; >= 10.4% separation), well above segmentation uncertainty, while random-guess probability is 1/6! = 0.14%.

## Ground Truth Provenance
Official human-expert biologist nuclear/cell outlines from the Broad Bioimage Benchmark Collection BBBC007 v1 (`CC0-1.0`, Jones et al., Carpenter Lab, Broad Institute, `https://bbbc.broadinstitute.org/BBBC007`). Exact cell counts are extracted directly from the published `BBBC007_v1_outlines.zip` masks with zero subjective estimation.
