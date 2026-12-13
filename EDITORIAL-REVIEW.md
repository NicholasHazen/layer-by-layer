# Layer by Layer · Editorial review

**Edition 2.1** · [Reviewed edition](https://github.com/NicholasHazen/layer-by-layer/tree/bbc8657a104e7f2b7ef65452c3b8e3c93c0c286c) · [Current binder](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Layer-by-Layer.pdf) · [Printable tests](tests)

## Verdict

The guide covers the main decisions a home filament printer owner makes, from choosing a spool to diagnosing a failed part. The most consequential gaps were in how readers translate a measurement into a setting. Those gaps deserved priority over adding more polymers or infill patterns.

The revised edition keeps the 56-page layout. It works best as a diagnostic guide and a companion to a supported printer profile. It cannot establish safe load ratings, identify a universal drying cycle or certify a particular machine's calibration.

## What changed and why

| Pages | Bench question | Editorial decision and evidence |
|---|---|---|
| 8, 49 | I saved a mesh. Why is one corner still wrong? | Check whether the job actually uses it. [Klipper](https://www.klipper3d.org/Bed_Mesh.html#loading-the-default-profile) removed automatic loading of the default mesh. A fresh startup probe and a saved profile are two different paths. Avoid overwriting a fresh probe. |
| 10, 32 | Does stringing always mean too hot? | Both temperature extremes can string. Compare dry material and bonded bands first. For an Orca test, use the calibration comment to read the distance because a wipe can split the retraction. [Temperature](https://github.com/OrcaSlicer/OrcaSlicer/wiki/temp_calib) · [Retraction](https://github.com/OrcaSlicer/OrcaSlicer/wiki/retraction_calib) |
| 14, 21 | Will raising flow fix a gap or missing text? | Compare the center with the perimeter and check for an absent toolpath. A boundary gap, missing XY detail and globally thin extrusion call for different adjustments. [Orca infill wall overlap](https://github.com/OrcaSlicer/OrcaSlicer/wiki/strength_settings_infill) · [Prusa layers and perimeters](https://help.prusa3d.com/article/layers-and-perimeters_1748) |
| 17, 19 | Which numbers can I actually use? | Replaced broad nozzle and bed windows with labeled Prusa examples. PETG changes from 230 to 240 °C at the nozzle and 85 to 90 °C on the bed in that example. The flex example extends to 75 °C on the bed, beyond the old table. Keep drying temperatures separate from printing temperatures. [PETG](https://help.prusa3d.com/article/petg_2059) · [Flex](https://help.prusa3d.com/article/flexible-materials_2057) · [Drying](https://help.prusa3d.com/article/drying-filament_332086) |
| 22–23 | Why does the nozzle tap only over the infill? | Distinguished grid, triangles and cubic crossings from alternating rectilinear paths in PrusaSlicer. At comparable mass, rectilinear can place supporting lines closer together. Inspect the layer under the roof. [Prusa infill patterns](https://help.prusa3d.com/article/infill-patterns_177130) · [Orca crossing strategies](https://github.com/OrcaSlicer/OrcaSlicer/wiki/strength_settings_infill) |
| 24, 29 | Why does the preview disagree with my speed calculation? | The width × height estimate assumes a rectangular path. PrusaSlicer uses rounded edges and the lower active flow cap. Separate loss of gloss from deformation and leave margin below distortion. [Prusa volumetric speed](https://help.prusa3d.com/article/max-volumetric-speed_127176) · [Orca flow ramp](https://github.com/OrcaSlicer/OrcaSlicer/wiki/volumetric_speed_calib) |
| 25 | Why did changing the support gap do nothing? | At 0.20 mm layers the Prusa guidance of 50–75% gives 0.10–0.15 mm. Orca can round both top and bottom distances to layer multiples. Inspect the generated layers. Compare side clearance separately. [Prusa supports](https://help.prusa3d.com/article/support-material_1698) · [Orca support settings](https://github.com/OrcaSlicer/OrcaSlicer/wiki/support_settings_advanced) |
| 27–30 | Which calibration comes first? | Kept Orca's sequence and added its prerequisite and exit step. Begin with correct feed calibration, then start a fresh project after the tests. Pressure advance and flow can interact. Repeat advance after a large ratio change. [Orca order](https://github.com/OrcaSlicer/OrcaSlicer/wiki/calibration_guide) · [Pressure test](https://github.com/OrcaSlicer/OrcaSlicer/wiki/pressure_advance_calib) · [Klipper rotation distance](https://www.klipper3d.org/Rotation_Distance.html) |
| 31 | Is the number on the winning tile an offset or a percentage? | Named the two methods. YOLO uses 0.95 − 0.02 = 0.93. Legacy two-pass uses 0.95 × 0.98 = 0.931. Read the test name before saving. [Orca flow ratio](https://github.com/OrcaSlicer/OrcaSlicer/wiki/flow_ratio_calib) |
| 33, 50–51 | A pin binds but the outside is correct. Which dimension changes? | Separate the hole, the outside contour and whole-part scale. A 0.20 mm diameter shortfall suggests a 0.10 mm outward radial trial. A real mating coupon remains the final check. [Orca precision](https://github.com/OrcaSlicer/OrcaSlicer/wiki/quality_settings_precision) · [Tolerance calibration](https://github.com/OrcaSlicer/OrcaSlicer/wiki/tolerance_calib) |
| 46–47 | Are regularly spaced stripes the same as ringing? | Fading echoes suggest a corner-response test. Persistent fine vertical marks warrant a speed sweep at several wall angles. Confirm actual speed because flow limits can flatten the sweep. [Orca VFA](https://github.com/OrcaSlicer/OrcaSlicer/wiki/vfa_calib) · [Klipper resonance](https://www.klipper3d.org/Resonance_Compensation.html) |

## What belongs in the binder

**Keep** the symptom list, eight-picture key, paired section studies and reusable logs. The visual key is strongest for distinguishing similar shapes. The symptom list also catches failures that leave few clues on the part, such as a delayed feed stoppage.

**Keep conditional** the 0.4 mm PLA starting recipe, clearance ladder and all speed examples. These are trials. Record material grade, nozzle, sheet, profile and measured result before turning a trial into a shop rule. The plate supplier's compatibility chart and the spool data take precedence.

**Leave out** universal retraction distances, unsourced strength rankings, a single maximum bridge length and model-independent hotend disassembly instructions. Each depends on hardware or service conditions. The [RepRap calibration guide](https://reprap.org/wiki/Triffid_Hunter%27s_Calibration_Guide) usefully distinguishes measured feed from print appearance, but its 2018 hardware examples and temperature practices should not become presets for modern machines.

## Where the coverage still runs out

1. **Real fault photographs.** The highest-value next addition is a matched photographic series of warping, layer shifts and ringing from the same machine. The section studies illustrate mechanisms. They exaggerate geometry and cannot tell a reader how severe a real mark is.
2. **Printer-specific evidence.** For a particular printer, add one filled-in log per nozzle, plate and filament combination. Record a measured flow limit, fit and bridge result. The included STL geometry was checked digitally. It has not been print-tested for this review.
3. **Other ecosystems.** The detailed controls favor OrcaSlicer, PrusaSlicer and Klipper. A Cura field-name crosswalk and tested Bambu Studio or AMS procedures would be useful extensions. The Bambu filament wiki denied automated access during this review, so no Bambu drying settings were inferred from Prusa data.
4. **Scope.** The resin page is a short orientation. A complete resin troubleshooting atlas needs its own resin, exposure, temperature, wash and cure data. The same is true for advanced multi-material purge tuning.

## Verification and maintenance

This was a desk review of the second edition. I compared high-impact claims with the linked project documentation, checked the worked arithmetic, and checked the 38 source links on pages 52–53 for successful responses. A working link alone does not validate a recommendation. Wiki pages change, and controls may differ across installed releases.

For an existing binder, the changed technical entries are on **8, 10, 14, 17, 19, 21–25, 27, 29–33, 47 and 49**. The cover, index and references also changed. For duplex replacement, print **1–2, 7–10, 13–14, 17–34, 43–44 and 47–54** on the long edge. Existing completed log sheets can stay in place.
