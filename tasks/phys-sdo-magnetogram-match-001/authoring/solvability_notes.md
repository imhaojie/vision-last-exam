# Solvability & Provenance Notes (`phys-sdo-magnetogram-match-001`)

## Solvability Reason
In simultaneous NASA SDO full-disk captures, bipolar photospheric magnetic active regions in HMI magnetograms (`mag_01..mag_08`, strong deviations `|B - median(B)|`) spatially co-locate with bright extreme-ultraviolet coronal loop arcades in AIA 171 Å (`euv_01..euv_08`). Computing Gaussian-smoothed normalized cross-correlation over the circular solar-disk interior across the 4 candidate 90-degree rotations for all 8x8 pairs and solving the maximum-weight assignment via the Hungarian algorithm uniquely recovers 8/8 pairs and 8/8 rotations (diagonal NCC 0.370–0.661, minimum diagonal-over-off-diagonal margin +0.127). Random-guess pass probability is 1 / (8! * 4^8) = 3.78e-10.

## Ground Truth Provenance
100% objective spacecraft telemetry pairing from NASA Solar Dynamics Observatory (SDO) public-domain browse archives (`sdo.gsfc.nasa.gov/assets/img/browse/`) across 8 distinct observation dates (2022–2024). Each `(HMIB, AIA 0171)` pair is recorded within ~7 minutes by co-aligned instruments aboard SDO, with exact known `{0, 90, 180, 270}` clockwise rotations applied deterministically during packaging.
