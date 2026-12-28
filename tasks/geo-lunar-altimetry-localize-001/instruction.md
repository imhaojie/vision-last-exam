# Cross-Modal Lunar Laser Altimetry to Optical Mosaic Localization

In `/workspace/`, you are given real spacecraft remote-sensing imagery of two unlabelled lunar farside highland regions captured by NASA's Lunar Reconnaissance Orbiter (LRO):

- **2 optical albedo mosaics (`1024x1024` grayscale PNG)**: `mosaic_01.png` and `mosaic_02.png` (from the LROC Wide Angle Camera).
- **8 laser-altimetry elevation patches (`192x192` color-shaded PNG)**: `lola_01.png` through `lola_08.png` (from the LOLA laser altimeter, where hypsometric color-shaded relief encodes surface elevation rather than sunlit optical reflectance).

Each `192x192` LOLA elevation patch was cropped cleanly at native pixel scale (`1:1`, no scaling or cropping distortion) from either `mosaic_01.png` or `mosaic_02.png` centered at integer pixel coordinate `(center_x, center_y)` (using standard image coordinates: `x` right from `0` to `1023`, `y` down from `0` to `1023`), and then independently rotated **clockwise** by `0`, `90`, `180`, or `270` degrees (`rotating lola_XX.png counter-clockwise by clockwise_rotation_deg restores mosaic orientation`).

## Required Output

Write your final prediction to `/workspace/answer.json` with the exact JSON format below (synthetic placeholder coordinates shown):

```json
{
  "patches": {
    "lola_01.png": { "mosaic": "mosaic_02.png", "center_x": 412.0, "center_y": 518.0, "clockwise_rotation_deg": 90 },
    "lola_02.png": { "mosaic": "mosaic_01.png", "center_x": 640.0, "center_y": 310.0, "clockwise_rotation_deg": 0 },
    "lola_03.png": { "mosaic": "mosaic_01.png", "center_x": 295.0, "center_y": 715.0, "clockwise_rotation_deg": 270 },
    "lola_04.png": { "mosaic": "mosaic_02.png", "center_x": 520.0, "center_y": 605.0, "clockwise_rotation_deg": 180 },
    "lola_05.png": { "mosaic": "mosaic_01.png", "center_x": 705.0, "center_y": 420.0, "clockwise_rotation_deg": 90 },
    "lola_06.png": { "mosaic": "mosaic_02.png", "center_x": 330.0, "center_y": 280.0, "clockwise_rotation_deg": 0 },
    "lola_07.png": { "mosaic": "mosaic_02.png", "center_x": 610.0, "center_y": 790.0, "clockwise_rotation_deg": 270 },
    "lola_08.png": { "mosaic": "mosaic_01.png", "center_x": 480.0, "center_y": 240.0, "clockwise_rotation_deg": 180 }
  }
}
```

## Grading Rules

- Strict binary reward `{0, 1}`:
  - Every key `lola_01.png` .. `lola_08.png` must be present with no missing, duplicate, or extra keys.
  - For all 8/8 patches simultaneously:
    1. `mosaic` must exactly match the ground-truth mosaic (`mosaic_01.png` or `mosaic_02.png`).
    2. Euclidean distance `hypot(pred_x - gt_x, pred_y - gt_y)` must be `<= 12.0` pixels.
    3. `clockwise_rotation_deg` must be an integer in `{0, 90, 180, 270}` matching ground truth exactly.
