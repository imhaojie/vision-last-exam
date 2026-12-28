# Solvability & Provenance Notes (`geo-lunar-altimetry-localize-001`)

## Solvability Reason
Lunar crater rims, central peaks, and scarp slopes produce sharp topographic gradients in LOLA laser-altimetry DEM patches (`lola_01..lola_08`, `192x192`) that spatially co-locate with sunlit/shadowed crater-wall intensity gradients in the co-registered LROC WAC optical mosaics (`mosaic_01.png`, `mosaic_02.png`, `1024x1024`). Evaluating 2D FFT normalized cross-correlation between Sobel gradient magnitudes across both mosaics and all 4 candidate 90-degree rotations uniquely localizes all 8/8 patches with 0.0 px Euclidean center error (well within the 12.0 px tolerance) and 8/8 exact rotations. Random-guess probability is ~2.3e-38.

## Ground Truth Provenance
100% objective planetary spacecraft co-registration from USGS Astrogeology Science Center / NASA Lunar Reconnaissance Orbiter (LRO) Planetary Maps WMS (Public Domain, `planetarymaps.usgs.gov`, layers `LROC_WAC` and `LOLA_color`, lunar farside highlands 120E–160E, 20S–0N). Exact crop center pixel coordinates and `{0, 90, 180, 270}` clockwise rotations are recorded deterministically at extraction.
