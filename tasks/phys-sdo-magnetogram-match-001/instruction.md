# Cross-Modal Solar Magnetogram to EUV Corona Alignment

In `/workspace/`, you are given **16 circularly masked solar disk images** (`512x512` PNG) captured by the NASA Solar Dynamics Observatory (SDO) across 8 distinct observation dates:

- **8 photospheric line-of-sight magnetograms**: `mag_01.png` through `mag_08.png` (grayscale maps where bright/dark bipolar patches denote positive/negative magnetic polarity and mid-gray denotes weak quiet-Sun field).
- **8 extreme-ultraviolet (EUV, 171 Å) coronal images**: `euv_01.png` through `euv_08.png` (capturing glowing coronal plasma loops heated above active magnetic regions).

Each magnetogram corresponds uniquely to **one** simultaneous EUV image (an exact 8-to-8 bijection). In addition, each EUV image has been independently rotated **clockwise** by a multiple of 90 degrees (`0`, `90`, `180`, or `270` degrees) relative to its paired magnetogram (`mag_XX.png` is unrotated; rotating `euv_YY.png` **counter-clockwise** by `clockwise_rotation_deg` aligns it with `mag_XX.png`).

## Required Output

Write your final prediction to `/workspace/answer.json` with the exact JSON structure below (synthetic placeholder values shown):

```json
{
  "matches": {
    "mag_01.png": { "euv": "euv_04.png", "clockwise_rotation_deg": 90 },
    "mag_02.png": { "euv": "euv_01.png", "clockwise_rotation_deg": 0 },
    "mag_03.png": { "euv": "euv_07.png", "clockwise_rotation_deg": 270 },
    "mag_04.png": { "euv": "euv_02.png", "clockwise_rotation_deg": 180 },
    "mag_05.png": { "euv": "euv_08.png", "clockwise_rotation_deg": 90 },
    "mag_06.png": { "euv": "euv_03.png", "clockwise_rotation_deg": 0 },
    "mag_07.png": { "euv": "euv_05.png", "clockwise_rotation_deg": 270 },
    "mag_08.png": { "euv": "euv_06.png", "clockwise_rotation_deg": 180 }
  }
}
```

## Grading Rules

- Strict binary reward `{0, 1}`:
  - Every magnetogram key `mag_01.png` .. `mag_08.png` must be present with no missing, duplicate, or extra keys.
  - The mapped `euv` values must form an exact 1-to-1 bijection over `euv_01.png` .. `euv_08.png` matching ground truth on all 8/8 pairs.
  - Every `clockwise_rotation_deg` must be an integer in `{0, 90, 180, 270}` matching ground truth on all 8/8 pairs.
