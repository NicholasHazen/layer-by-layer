# Failed-print atlas

Find the lowest damaged layer. Tap the closest photograph and compare its neighbor. Check the likely cause before changing one setting, then repeat the same part.

[Slicer dictionary](#slicer-dictionary) · [Engineering](#engineering) · [Machine guides](#machine-guides) · [Binder PDF](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Layer-by-Layer.pdf)

All 24 photos are credited below under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Layout crops and rescaling carry the same license. Marks within the photos are from the sources. The checks and adjustments are editorial suggestions. A photograph alone cannot confirm the cause.

## Photo index

[F01 · Loose starts](#f01) | [F02 · Ripples in a solid patch](#f02)
---|---
[![The purple loops have little knots at the same corner. A line cuts across open space.](photos/50.jpg)](#f01) | [![Waves build across a broad patch. The strands touch, but the surface buckles.](photos/71.jpg)](#f02)

[F03 · Corner peeling up](#f03) | [F04 · Bulging lower layers](#f04)
---|---
[![Daylight opens beneath the left edge. The skirt still lies flat.](photos/13.jpg)](#f03) | [![Look at the shoulders near the base of the blue clip. Compare their width with the walls above.](photos/130.jpg)](#f04)

[F05 · A nest above the print](#f05) | [F06 · Support tears the face](#f06)
---|---
[![Loose curls surround the last recognizable shape. The tangle hides where failure started.](photos/28.jpg)](#f05) | [![A ragged strip remains stuck to the gray part along a contact surface.](photos/97.jpg)](#f06)

[F07 · Staircase shift](#f07) | [F08 · Echoes after a corner](#f08)
---|---
[![Upper sections walk sideways in steps. The displacement persists above each step.](photos/110.jpg)](#f07) | [![Look for faint repeats beside the lettering and sharp edges. The original outline stays in place.](photos/0.jpg)](#f08)

[F09 · Fine vertical ripples](#f09) | [F10 · Band at a feature](#f10)
---|---
[![Closely spaced stripes run across the gray face, well away from its holes.](photos/53.jpg)](#f09) | [![The original red marks flag fine lines at heights where the shape changes.](photos/106.jpg)](#f10)

[F11 · One line of pimples](#f11) | [F12 · Beads along an edge](#f12)
---|---
[![A narrow trail climbs the inside of the red vase. The neighboring wall is smooth.](photos/89.jpg)](#f11) | [![Small raised beads cluster on the shiny orange edge. Inspect where each line turns.](photos/46.png)](#f12)

[F13 · Fine webs](#f13) | [F14 · Branches from a post](#f14)
---|---
[![Thin strands connect the white posts across open air. Most walls remain intact.](photos/23.jpg)](#f13) | [![Thick crooked stems grow inward. Each new crossing adds material to an earlier deposit.](photos/116.jpg)](#f14)

[F15 · Starved restart](#f15) | [F16 · Porous walls](#f16)
---|---
[![Small openings repeat beside the same blue edge. Most of each long line is intact.](photos/39.jpg)](#f15) | [![The black walls look like open mesh. Even the middle of long roads is affected.](photos/38.jpg)](#f16)

[F17 · Filament chewed flat](#f17) | [F18 · Pits in a purge line](#f18)
---|---
[![The drive has cut into the strand. Plastic dust fills the gear teeth at right.](photos/3.jpg)](#f17) | [![Tiny craters interrupt a straight purge line. The original author circled three examples.](photos/126.jpg)](#f18)

[F19 · Pattern showing through](#f19) | [F20 · Rucked-up roof lines](#f20)
---|---
[![Both yellow lids show repeated openings in the same directions as the sparse fill.](photos/41.jpg)](#f19) | [![Parallel strands bunch and fold on the first solid pass above infill.](photos/113.jpg)](#f20)

[F21 · A dark horizontal slit](#f21) | [F22 · A band of broken roads](#f22)
---|---
[![One nearly straight opening divides otherwise regular layers. The two sides remain aligned.](photos/159.jpg)](#f21) | [![Several layers contain short gaps. The wall resumes above the damaged zone.](photos/112.jpg)](#f22)

[F23 · Broken sloping shoulder](#f23) | [F24 · Loose bridge strands](#f24)
---|---
[![The widening shoulder is rough and partly detached around the gray upright.](photos/61.jpg)](#f23) | [![Separate strands hang across the white opening. A sloped ceiling can create new unsupported starts above the first span.](photos/185.jpg)](#f24)

## A loose start or a crowded surface?

### F01

**Loose starts** · p. 60 · [Compare F02 · Ripples in a solid patch](#f02)

![The purple loops have little knots at the same corner. A line cuts across open space.](photos/50.jpg)

The purple loops have little knots at the same corner. A line cuts across open space.

**Likely causes**  First contact is weak, or the nozzle starts moving before the line anchors.

**Check first**  Print a filled square. If all lines peel apart, check the plate and gap. If only the starts lift, watch the prime line.

**Try this**  Clean the approved surface and slow the first perimeter. Adjust the gap only if the whole patch calls for it.

**Pass**  The start stays down through the first turn.

Photo by [Philipp Wacker](https://3dprinting.stackexchange.com/questions/19098/blobs-at-beginning-and-end-of-layer-and-no-adhesion) · 3D Printing Stack Exchange · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

[Binder p. 8](README.md#page-8) · [Photo index](#photo-index)

### F02

**Ripples in a solid patch** · p. 60 · [Compare F01 · Loose starts](#f01)

![Waves build across a broad patch. The strands touch, but the surface buckles.](photos/71.jpg)

Waves build across a broad patch. The strands touch, but the surface buckles.

**Likely causes**  The tip may be plowing surplus plastic. Local bed height or a dirty spot can mimic overfill.

**Check first**  Move a small patch from the good area to the bad one. See whether the ridges stay at the same bed coordinates.

**Try this**  Reseat the plate and check the mesh. For uniform plowing on a manual machine, increase the gap one supported step.

**Pass**  The patch peels as one sheet without raised waves.

Photo by [Kevin](https://3dprinting.stackexchange.com/questions/7229/what-causes-ripples-on-part-of-first-layer) · 3D Printing Stack Exchange · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

[Binder p. 49](README.md#page-49) · [Photo index](#photo-index)

## A lifted edge or a wider footprint?

### F03

**Corner peeling up** · p. 61 · [Compare F04 · Bulging lower layers](#f04)

![Daylight opens beneath the left edge. The skirt still lies flat.](photos/13.jpg)

Daylight opens beneath the left edge. The skirt still lies flat.

**Likely causes**  Contraction has pulled a previously attached corner away, or contact was weak there from the start.

**Check first**  Watch the first perimeter. If it never sticks, start with F01. If it lifts later, check for drafts and sharp corners.

**Try this**  Restore the recommended bed profile. Test a brim on that edge. Keep ventilation effective while reducing direct drafts.

**Pass**  The underside stays flat after cooling and removal.

Photo by [Mark](https://3dprinting.stackexchange.com/questions/14167/petg-warping-adhesion-or-temperature-too-high) · 3D Printing Stack Exchange · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

[Binder p. 9](README.md#page-9) · [Photo index](#photo-index)

### F04

**Bulging lower layers** · p. 61 · [Compare F03 · Corner peeling up](#f03)

![Look at the shoulders near the base of the blue clip. Compare their width with the walls above.](photos/130.jpg)

Look at the shoulders near the base of the blue clip. Compare their width with the walls above.

**Likely causes**  Excess first-layer compression can spread the base. Several swollen layers also suggest a thermal or Z-motion issue.

**Check first**  Measure across a cooled square at its base and halfway up. Check flatness before compensating.

**Try this**  Correct the gap first. For a flat base alone measuring 0.20 mm wide of target, trial 0.10 mm inward per side. Check sign.

**Pass**  The foot clears its mate without shrinking the rest.

Photo by [Nathan Headley](https://3dprinting.stackexchange.com/questions/8493/how-to-fix-bulging-first-layers-of-print) · 3D Printing Stack Exchange · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

[Binder p. 33](README.md#page-33) · [Photo index](#photo-index)

## Loose strands or material welded on?

### F05

**A nest above the print** · p. 62 · [Compare F06 · Support tears the face](#f06)

![Loose curls surround the last recognizable shape. The tangle hides where failure started.](photos/28.jpg)

Loose curls surround the last recognizable shape. The tangle hides where failure started.

**Likely causes**  The part moved, a support fell or a new island began in air.

**Check first**  Check whether the base is still bonded. Match the last solid layer to preview. Find the first path with nothing underneath.

**Try this**  Cancel a loose job. Restore contact if it moved. Otherwise reorient or support the first unsupported island.

**Pass**  A short test passes the first failed layer intact.

Photo by [Daan Broux](https://3dprinting.stackexchange.com/questions/19595/print-turns-into-spaghetti-on-ender-3-pro) · 3D Printing Stack Exchange · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

[Binder p. 5](README.md#page-5) · [Photo index](#photo-index)

### F06

**Support tears the face** · p. 62 · [Compare F05 · A nest above the print](#f05)

![A ragged strip remains stuck to the gray part along a contact surface.](photos/97.jpg)

A ragged strip remains stuck to the gray part along a contact surface.

**Likely causes**  The interface may have fused to the part. Side contact can also trap a support.

**Check first**  Find the scar in preview. A scar under a shelf implicates top Z gap. A vertical scar points to XY clearance.

**Try this**  For same-material support, enlarge only the offending gap by one effective step. Verify rounding and test a cropped shelf.

**Pass**  Support releases without pulling out the skin.

Photo by [BanksySan](https://3dprinting.stackexchange.com/questions/7989/difficult-to-remove-support-material) · 3D Printing Stack Exchange · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

[Binder p. 25](README.md#page-25) · [Photo index](#photo-index)

## Did the entire outline move?

### F07

**Staircase shift** · p. 63 · [Compare F08 · Echoes after a corner](#f08)

![Upper sections walk sideways in steps. The displacement persists above each step.](photos/110.jpg)

Upper sections walk sideways in steps. The displacement persists above each step.

**Likely causes**  The drive lost position, the nozzle struck a curled edge or the part slid.

**Check first**  Check the base, then look at the first step for impact scars. Inspect belts, pulleys and cable clearance with power isolated.

**Try this**  Resolve the obstruction or loose hardware per the manual. Repeat at lower acceleration while watching that height.

**Pass**  Edges stay aligned through the old failure height.

Photo by [Lithanium](https://3dprinting.stackexchange.com/questions/20466/major-y-axis-skipping-anycubic-kobra) · 3D Printing Stack Exchange · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

[Binder p. 12](README.md#page-12) · [Photo index](#photo-index)

### F08

**Echoes after a corner** · p. 63 · [Compare F07 · Staircase shift](#f07)

![Look for faint repeats beside the lettering and sharp edges. The original outline stays in place.](photos/0.jpg)

Look for faint repeats beside the lettering and sharp edges. The original outline stays in place.

**Likely causes**  The motion system vibrates after changing direction.

**Check first**  Shine light across the wall. Check whether the repeats fade with distance. Even ripples across the entire face suggest F09.

**Try this**  Remove play first. Repeat the same tower at half the outer-wall acceleration before tuning resonance compensation.

**Pass**  The echoes diminish on the same face under the same light.

Photo by [Teaching Tech](https://github.com/teachingtechYT/teachingtechYT.github.io/blob/master/img/ghosting.jpg) · Teaching Tech · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

[Binder p. 47](README.md#page-47) · [Photo index](#photo-index)

## Periodic marks or a single band?

### F09

**Fine vertical ripples** · p. 64 · [Compare F10 · Band at a feature](#f10)

![Closely spaced stripes run across the gray face, well away from its holes.](photos/53.jpg)

Closely spaced stripes run across the gray face, well away from its holes.

**Likely causes**  A drive or motor resonance can leave vertical fine artifacts at particular wall speeds.

**Check first**  Compare a straight wall at several speeds and angles. Confirm actual speed in preview. A fading pattern belongs with F08.

**Try this**  Check belt condition and pulley alignment. Try a clean speed band on the visible wall while staying below the flow ceiling.

**Pass**  The full face improves without changing its dimensions.

Photo by [Pegasis](https://3dprinting.stackexchange.com/questions/19433/wavy-walls-on-one-axis-not-ringing) · 3D Printing Stack Exchange · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

[Binder p. 47](README.md#page-47) · [Photo index](#photo-index)

### F10

**Band at a feature** · p. 64 · [Compare F09 · Fine vertical ripples](#f09)

![The original red marks flag fine lines at heights where the shape changes.](photos/106.jpg)

The original red marks flag fine lines at heights where the shape changes.

**Likely causes**  A ledge, floor or hole changes cooling time, speed or shrinkage. A mechanical Z fault tends to recur at fixed intervals.

**Check first**  Compare the band height with speed and layer-time preview. Print a plain tower at the same height.

**Try this**  Test a steady outer-wall speed through the transition. If the plain tower also bands periodically, check Z motion.

**Pass**  The line weakens where the geometry changes.

Photo by [GmodCake](https://3dprinting.stackexchange.com/questions/15361/horizontal-lines-on-feature-geometry-density-change) · 3D Printing Stack Exchange · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

[Binder p. 24](README.md#page-24) · [Photo index](#photo-index)

## A column of dots or an irregular edge?

### F11

**One line of pimples** · p. 65 · [Compare F12 · Beads along an edge](#f12)

![A narrow trail climbs the inside of the red vase. The neighboring wall is smooth.](photos/89.jpg)

A narrow trail climbs the inside of the red vase. The neighboring wall is smooth.

**Likely causes**  Start and stop points stack into a seam. Pressure timing affects the size of each dot.

**Check first**  Compare seam markers with the trail. Move the seam to the other side on a short ring.

**Try this**  Hide it at a rear edge. If the dots still stand proud, check pressure advance and restart behavior.

**Pass**  The trail follows the chosen location and stays flush.

Photo by [dotswe](https://3dprinting.stackexchange.com/questions/15776/how-to-get-less-z-seam) · 3D Printing Stack Exchange · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

[Binder p. 26](README.md#page-26) · [Photo index](#photo-index)

### F12

**Beads along an edge** · p. 65 · [Compare F11 · One line of pimples](#f11)

![Small raised beads cluster on the shiny orange edge. Inspect where each line turns.](photos/46.png)

Small raised beads cluster on the shiny orange edge. Inspect where each line turns.

**Likely causes**  Extra plastic can collect at turns, along a top boundary or on a dirty tip.

**Check first**  Match bumps to seam markers. If they miss, compare the center of a solid tile with its perimeter.

**Try this**  Clean the tip as directed. If only turns swell, test pressure response. If the entire tile ridges, check flow first.

**Pass**  The edge is smooth without gaps just inside it.

Photo by [whackamadoodle3000](https://3dprinting.stackexchange.com/questions/16430/how-do-i-fix-mini-blobs-on-the-edge-of-a-part) · 3D Printing Stack Exchange · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

[Binder p. 30](README.md#page-30) · [Photo index](#photo-index)

## Threads or branches between posts?

### F13

**Fine webs** · p. 66 · [Compare F14 · Branches from a post](#f14)

![Thin strands connect the white posts across open air. Most walls remain intact.](photos/23.jpg)

Thin strands connect the white posts across open air. Most walls remain intact.

**Likely causes**  Melt leaks during travel. Moisture, temperature and retraction can each contribute.

**Check first**  Run the same two-post test with known-dry material. Compare temperature bands for both hairs and bonding.

**Try this**  Keep the clean bonded temperature. Then choose the least retraction that clears the gap without starving the restart.

**Pass**  No new web forms and both posts start solidly.

Photo by [Fredo Corleone](https://3dprinting.stackexchange.com/questions/8194/question-about-retraction-distance-and-stringing-print-quality-with-petg) · 3D Printing Stack Exchange · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

[Binder p. 32](README.md#page-32) · [Photo index](#photo-index)

### F14

**Branches from a post** · p. 66 · [Compare F13 · Fine webs](#f13)

![Thick crooked stems grow inward. Each new crossing adds material to an earlier deposit.](photos/116.jpg)

Thick crooked stems grow inward. Each new crossing adds material to an earlier deposit.

**Likely causes**  Repeated ooze or nozzle pickup can build a rigid branch. A leak above the heater needs service.

**Check first**  Inspect the cold hotend for deposits above the nozzle. Compare the branches to travel paths and check for overfilled tops.

**Try this**  Clear external residue per the manual. Use dry filament, check flow, then tune travel and retraction one at a time.

**Pass**  The branch stops growing through repeated crossings.

Photo by [ozhogin](https://3dprinting.stackexchange.com/questions/24291/can-t-solve-stringing-issue) · 3D Printing Stack Exchange · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

[Binder p. 10](README.md#page-10) · [Photo index](#photo-index)

## Only after travel or across the wall?

### F15

**Starved restart** · p. 67 · [Compare F16 · Porous walls](#f16)

![Small openings repeat beside the same blue edge. Most of each long line is intact.](photos/39.jpg)

Small openings repeat beside the same blue edge. Most of each long line is intact.

**Likely causes**  Pressure recovers late after a travel. Excess retraction or wipe can delay restart.

**Check first**  Overlay travel endpoints. Move the seam on a duplicate. Do the holes move with the starts?

**Try this**  Return to the matching retraction preset. Test a small reduction in distance before changing extra prime or flow.

**Pass**  Starts fill in without adding a blob at the seam.

Photo by [teovall](https://3dprinting.stackexchange.com/questions/23122/what-is-causing-this-under-extrusion-that-only-happens-after-travel-moves) · 3D Printing Stack Exchange · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

[Binder p. 32](README.md#page-32) · [Photo index](#photo-index)

### F16

**Porous walls** · p. 67 · [Compare F15 · Starved restart](#f15)

![The black walls look like open mesh. Even the middle of long roads is affected.](photos/38.jpg)

The black walls look like open mesh. Even the middle of long roads is affected.

**Likely causes**  Filament delivery cannot meet demand. Suspect drag, a partial clog or excessive melt rate.

**Check first**  Check spool rotation and the feed path. Repeat at half the current flow cap. Stop for repeated clicking.

**Try this**  Resolve drag first. If a slower wall closes, retest flow capacity. Persistent slow gaps call for a nozzle and drive check.

**Pass**  A sustained wall is continuous at the chosen rate.

Photo by [Tinkerman255](https://3dprinting.stackexchange.com/questions/8439/ender-3-severe-under-extrusion) · 3D Printing Stack Exchange · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

[Binder p. 11](README.md#page-11) · [Photo index](#photo-index)

## A damaged strand or a pitted purge?

### F17

**Filament chewed flat** · p. 68 · [Compare F18 · Pits in a purge line](#f18)

![The drive has cut into the strand. Plastic dust fills the gear teeth at right.](photos/3.jpg)

The drive has cut into the strand. Plastic dust fills the gear teeth at right.

**Likely causes**  Back pressure or a snag made the drive slip repeatedly. The notch now prevents reliable feeding.

**Check first**  Stop retries. Check reel drag, tube bends and whether the nozzle is blocked or pressed into the plate.

**Try this**  Unload by the approved procedure. Remove the damaged section, clean the cold drive as directed and retry a slow purge.

**Pass**  Fresh filament advances without grinding a new notch.

Photo by [Teaching Tech](https://github.com/teachingtechYT/teachingtechYT.github.io/blob/master/img/strippedfilament.jpg) · Teaching Tech · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

[Binder p. 35](README.md#page-35) · [Photo index](#photo-index)

### F18

**Pits in a purge line** · p. 68 · [Compare F17 · Filament chewed flat](#f17)

![Tiny craters interrupt a straight purge line. The original author circled three examples.](photos/126.jpg)

Tiny craters interrupt a straight purge line. The original author circled three examples.

**Likely causes**  Moisture is one possibility. Start-up air, residue or intermittent delivery can look similar.

**Check first**  Compare a second purge after steady flow begins, then the same file with known-dry filament. Listen for pops.

**Try this**  If drying helps, use the grade-specific cycle. If dry material still pits, inspect feed continuity and nozzle condition.

**Pass**  Repeated purges and a small wall both run smoothly.

Photo by [Diesel](https://3dprinting.stackexchange.com/questions/3431/what-causes-bubbles-in-extruded-filament) · 3D Printing Stack Exchange · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

[Binder p. 19](README.md#page-19) · [Photo index](#photo-index)

## Open cells or a torn first roof?

### F19

**Pattern showing through** · p. 69 · [Compare F20 · Rucked-up roof lines](#f20)

![Both yellow lids show repeated openings in the same directions as the sparse fill.](photos/41.jpg)

Both yellow lids show repeated openings in the same directions as the sparse fill.

**Likely causes**  The first roof may span too far or the lid may have too few solid layers. Global underfeed also leaves gaps.

**Check first**  Compare a fully solid patch. If it closes, inspect the spacing one layer below the lid.

**Try this**  Add two top layers at 0.20 mm or test closer local fill. Change one variable and keep the other lid as a control.

**Pass**  The cooled roof is opaque to direct holes under backlight.

Photo by [tjcaul](https://3dprinting.stackexchange.com/questions/17900/patterned-under-extrusion-on-ender-3-pro) · 3D Printing Stack Exchange · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

[Binder p. 14](README.md#page-14) · [Photo index](#photo-index)

### F20

**Rucked-up roof lines** · p. 69 · [Compare F19 · Pattern showing through](#f19)

![Parallel strands bunch and fold on the first solid pass above infill.](photos/113.jpg)

Parallel strands bunch and fold on the first solid pass above infill.

**Likely causes**  Poor anchoring, sag or nozzle pickup can disrupt that first crossing. The texture alone cannot establish excess flow.

**Check first**  Watch the first roof pass. Compare its direction with the last infill lines. Check if the strands land on both ends.

**Try this**  Shorten the span locally or rotate the infill. Test bridge cooling within material limits and check the following pass.

**Pass**  The first crossing stays anchored as the next layer arrives.

Photo by [Mauro](https://3dprinting.stackexchange.com/questions/24430/first-layer-after-infill-do-not-stick) · 3D Printing Stack Exchange · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

[Binder p. 45](README.md#page-45) · [Photo index](#photo-index)

## A single split or a porous band?

### F21

**A dark horizontal slit** · p. 70 · [Compare F22 · A band of broken roads](#f22)

![One nearly straight opening divides otherwise regular layers. The two sides remain aligned.](photos/159.jpg)

One nearly straight opening divides otherwise regular layers. The two sides remain aligned.

**Likely causes**  A missed extrusion interval and a bond that cracked later can look alike.

**Check first**  Check whether the slit appeared during deposition or opened on cooling. Look for intact strands on each side.

**Try this**  For a missed pass check feeding. For a later split test lower cooling or a warmer bonded setting within limits, one at a time.

**Pass**  A duplicate stays closed after cooling. Reject the damaged part.

Photo by [TreeBarkEater](https://3dprinting.stackexchange.com/questions/19057/prusa-i3mk3s-layer-skip-with-polycarbonate-overheating) · 3D Printing Stack Exchange · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

[Binder p. 15](README.md#page-15) · [Photo index](#photo-index)

### F22

**A band of broken roads** · p. 70 · [Compare F21 · A dark horizontal slit](#f21)

![Several layers contain short gaps. The wall resumes above the damaged zone.](photos/112.jpg)

Several layers contain short gaps. The wall resumes above the damaged zone.

**Likely causes**  Temporary feed loss, heat creep or a throughput spike can interrupt several lines in succession.

**Check first**  Compare speed and flow at that height. Across different models, note whether failure follows elapsed time or feature height.

**Try this**  Check spool drag and heatsink airflow. Retest the same height below the flow cap. Inspect a thin wall in preview for missing paths.

**Pass**  The complete band prints solid twice in succession.

Photo by [Mauro](https://3dprinting.stackexchange.com/questions/24411/incomplete-layers-in-the-middle-of-prints) · 3D Printing Stack Exchange · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

[Binder p. 11](README.md#page-11) · [Photo index](#photo-index)

## One supported side or two?

### F23

**Broken sloping shoulder** · p. 71 · [Compare F24 · Loose bridge strands](#f24)

![The widening shoulder is rough and partly detached around the gray upright.](photos/61.jpg)

The widening shoulder is rough and partly detached around the gray upright.

**Likely causes**  Each layer projects beyond its neighbor. The exposed edge may sag or curl into the nozzle.

**Check first**  Check for a ledge growing from one side. Rotate a test 180° to see whether the damage follows the cooling direction.

**Try this**  Try thinner layers to increase overlap. If still marginal, add local support or redesign the slope as a printable chamfer.

**Pass**  The shoulder holds its outline without curled edges.

Photo by [LucasN](https://3dprinting.stackexchange.com/questions/10426/damaged-overhang) · 3D Printing Stack Exchange · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

[Binder p. 13](README.md#page-13) · [Photo index](#photo-index)

### F24

**Loose bridge strands** · p. 71 · [Compare F23 · Broken sloping shoulder](#f23)

![Separate strands hang across the white opening. A sloped ceiling can create new unsupported starts above the first span.](photos/185.jpg)

Separate strands hang across the white opening. A sloped ceiling can create new unsupported starts above the first span.

**Likely causes**  Bridge paths may miss one anchor or a later widening layer may be treated as ordinary fill.

**Check first**  Scrub through the first crossing and the next two layers. Confirm each new path has two landing points.

**Try this**  Orient the path across the short gap. Add a midpoint support for a long span or local support beneath a widening step.

**Pass**  Both ends stay attached and the next pass clears the span.

Photo by [Victor Oliva](https://3dprinting.stackexchange.com/questions/11982/sloped-bridges-in-cura) · 3D Printing Stack Exchange · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

[Binder p. 13](README.md#page-13) · [Photo index](#photo-index)

## Slicer dictionary

[72 · Walls and surfaces](#p72) · [73 · Material and speed](#p73) · [74 · Travel and supports](#p74) · [75 · Fit and contact](#p75)

### P72

**Walls and surfaces**

Compare the same path in preview. A count of walls or solid layers changes physical thickness when width or height changes.

#### First layer

- **PrusaSlicer** · First layer height
- **Cura** · Initial Layer Height
- **OrcaSlicer** · First layer height
- **Bambu Studio** · Initial layer height

mm in many profiles. Keep the patch exactly one layer tall.

#### Wall count

- **PrusaSlicer** · Perimeters
- **Cura** · Wall Line Count
- **OrcaSlicer** · Wall loops
- **Bambu Studio** · Wall loops

Count around each boundary. A narrow rib may have no sparse center.

#### Default width

- **PrusaSlicer** · Default extrusion width
- **Cura** · Line Width
- **OrcaSlicer** · Line width · Default
- **Bambu Studio** · Line width · Default

Check whether the field uses mm or a percentage. Outer paths can override it.

#### Roof

- **PrusaSlicer** · Top solid layers
- **Cura** · Top Layers
- **OrcaSlicer** · Top shell layers
- **Bambu Studio** · Top shell layers

A thickness minimum can add passes. Count the actual roof in preview.

#### Top finish

- **PrusaSlicer** · Top fill pattern
- **Cura** · Top/Bottom Pattern
- **OrcaSlicer** · Top surface pattern
- **Bambu Studio** · Top surface pattern

This changes visible paths. Inspect the first solid pass separately for sag.

#### Seam

- **PrusaSlicer** · Seam position
- **Cura** · Z Seam Alignment
- **OrcaSlicer** · Seam position
- **Bambu Studio** · Seam position

Check start points before and after moving the seam. Random spreads the dots.

A 1.0 mm roof needs five 0.20 mm layers or nine 0.12 mm layers to reach at least the target. Check adaptive layers in section view.

[PrusaSlicer 2.9.4](https://github.com/prusa3d/PrusaSlicer/blob/version_2.9.4/src/libslic3r/PrintConfig.cpp) · [UltiMaker Cura](https://github.com/Ultimaker/Cura/blob/main/resources/definitions/fdmprinter.def.json) · [OrcaSlicer](https://github.com/OrcaSlicer/OrcaSlicer/blob/main/src/libslic3r/PrintConfig.cpp) · [Bambu Studio](https://github.com/bambulab/BambuStudio/blob/master/src/libslic3r/PrintConfig.cpp)

[Photo index](#photo-index)

### P73

**Material and speed**

Look in the filament profile for material limits. Check the process profile for speeds. The more restrictive active limit usually wins.

#### Steady dose

- **PrusaSlicer** · Extrusion multiplier
- **Cura** · Flow
- **OrcaSlicer** · Flow ratio
- **Bambu Studio** · Flow ratio

0.98 is 98%. Check object and feature overrides before applying a second correction.

#### Melt rate cap

- **PrusaSlicer** · Max volumetric speed
- **Cura** · Check profile or calculate
- **OrcaSlicer** · Max volumetric speed
- **Bambu Studio** · Max volumetric speed

mm³/s. In Cura check actual speeds and material limits. Flow % changes the dose.

#### Outer speed

- **PrusaSlicer** · External perimeters
- **Cura** · Outer Wall Speed
- **OrcaSlicer** · Outer wall
- **Bambu Studio** · Outer wall

Under Speed, in mm/s. Acceleration and cooling may prevent reaching it.

#### Bridge speed

- **PrusaSlicer** · Bridges
- **Cura** · Bridge Wall Speed
- **OrcaSlicer** · Bridge
- **Bambu Studio** · Bridge

Cura also separates bridge skin. Check bridge detection before editing.

#### Fill fraction

- **PrusaSlicer** · Fill density
- **Cura** · Infill Density
- **OrcaSlicer** · Sparse infill density
- **Bambu Studio** · Sparse infill density

Changing the pattern can change mass at the same percentage.

#### Fill geometry

- **PrusaSlicer** · Fill pattern
- **Cura** · Infill Pattern
- **OrcaSlicer** · Sparse infill pattern
- **Bambu Studio** · Sparse infill pattern

Inspect intersections on a single layer. Do not confuse this with the visible roof pattern.

At 0.45 × 0.20 mm and 100 mm/s, a rectangular estimate gives 9 mm³/s. If the tested cap is 7 mm³/s, trial 75 mm/s, then check the actual flow preview.

[PrusaSlicer 2.9.4](https://github.com/prusa3d/PrusaSlicer/blob/version_2.9.4/src/libslic3r/PrintConfig.cpp) · [UltiMaker Cura](https://github.com/Ultimaker/Cura/blob/main/resources/definitions/fdmprinter.def.json) · [OrcaSlicer](https://github.com/OrcaSlicer/OrcaSlicer/blob/main/src/libslic3r/PrintConfig.cpp) · [Bambu Studio](https://github.com/bambulab/BambuStudio/blob/master/src/libslic3r/PrintConfig.cpp)

[Photo index](#photo-index)

### P74

**Travel and supports**

Use these as English search terms. Some controls appear only with advanced visibility, retraction or supports enabled.

#### Retract

- **PrusaSlicer** · Retraction length
- **Cura** · Retraction Distance
- **OrcaSlicer** · Retraction · Length
- **Bambu Studio** · Retraction · Length

mm of filament. Tool changes can have a separate distance.

#### Lift

- **PrusaSlicer** · Lift height
- **Cura** · Z Hop Height
- **OrcaSlicer** · Z-hop height
- **Bambu Studio** · Z hop when retract

Look for the enable switch and hop type. Additional travel time can increase ooze.

#### Travel route

- **PrusaSlicer** · Avoid crossing perimeters
- **Cura** · Combing Mode
- **OrcaSlicer** · Avoid crossing walls
- **Bambu Studio** · Avoid crossing wall

Related routing controls. Cura combing changes where travel stays inside the model.

#### Support ceiling

- **PrusaSlicer** · Top contact Z distance
- **Cura** · Support Top Distance
- **OrcaSlicer** · Top Z distance
- **Bambu Studio** · Top Z distance

Gap under a shelf. Check effective layer rounding. Zero can fuse same-material parts.

#### Support floor

- **PrusaSlicer** · Bottom contact Z distance
- **Cura** · Support Bottom Distance
- **OrcaSlicer** · Bottom Z distance
- **Bambu Studio** · Bottom Z distance

Gap beneath a support that begins on the part. It cannot fix a scar above the tower.

#### Contact skin

- **PrusaSlicer** · Top interface layers
- **Cura** · Support Interface Thickness
- **OrcaSlicer** · Top interface layers
- **Bambu Studio** · Top interface layers

Counts versus mm. In Cura inspect roof-specific overrides and resulting layers.

For an underside that sags and also welds in spots, look for an uneven or unstable support first. Compare one cropped shelf at two actual gaps.

[PrusaSlicer 2.9.4](https://github.com/prusa3d/PrusaSlicer/blob/version_2.9.4/src/libslic3r/PrintConfig.cpp) · [UltiMaker Cura](https://github.com/Ultimaker/Cura/blob/main/resources/definitions/fdmprinter.def.json) · [OrcaSlicer](https://github.com/OrcaSlicer/OrcaSlicer/blob/main/src/libslic3r/PrintConfig.cpp) · [Bambu Studio](https://github.com/bambulab/BambuStudio/blob/master/src/libslic3r/PrintConfig.cpp)

[Photo index](#photo-index)

### P75

**Fit and contact**

Use a dimensioned coupon. Compare the base, mid-height, holes and outside outline before deciding which contour to change.

#### Base flare

- **PrusaSlicer** · Elephant foot compensation
- **Cura** · Initial Layer Horizontal Expansion
- **OrcaSlicer** · Elephant foot compensation
- **Bambu Studio** · Elephant foot compensation

In Cura shrink with a negative initial expansion. Positive compensation commonly shrinks the foot elsewhere.

#### Outer outline

- **PrusaSlicer** · XY Size Compensation
- **Cura** · Horizontal Expansion
- **OrcaSlicer** · X-Y contour compensation
- **Bambu Studio** · X-Y contour compensation

A positive global offset can shrink voids as solid regions grow. Inspect a hole too.

#### Bore only

- **PrusaSlicer** · Model the allowance
- **Cura** · Hole Horizontal Expansion
- **OrcaSlicer** · X-Y hole compensation
- **Bambu Studio** · X-Y hole compensation

PrusaSlicer 2.9.4 has a global XY control. For a bore alone, edit CAD. Check other slicers for hole filters.

#### Brim

- **PrusaSlicer** · Brim width
- **Cura** · Brim Width
- **OrcaSlicer** · Brim width
- **Bambu Studio** · Brim width

Enable the right adhesion type first. Check the brim-to-part gap and actual joined edges.

#### Support sides

- **PrusaSlicer** · XY separation between an object and its support
- **Cura** · Support X/Y Distance
- **OrcaSlicer** · Support/object XY distance
- **Bambu Studio** · Support/object xy distance

Horizontal clearance. Excessive spacing can lose support near corners.

#### Fill to wall

- **PrusaSlicer** · Infill/perimeters overlap
- **Cura** · Infill Overlap Percentage
- **OrcaSlicer** · Infill/wall overlap
- **Bambu Studio** · Infill/Wall overlap

Check the reference width. A separate skin or solid overlap may control the gap on top.

For a 9.80 mm test bore against a 10.00 mm target, trial 0.10 mm radial enlargement. Recheck the outside contour and the tightest spot, then print a second coupon.

[PrusaSlicer 2.9.4](https://github.com/prusa3d/PrusaSlicer/blob/version_2.9.4/src/libslic3r/PrintConfig.cpp) · [UltiMaker Cura](https://github.com/Ultimaker/Cura/blob/main/resources/definitions/fdmprinter.def.json) · [OrcaSlicer](https://github.com/OrcaSlicer/OrcaSlicer/blob/main/src/libslic3r/PrintConfig.cpp) · [Bambu Studio](https://github.com/bambulab/BambuStudio/blob/master/src/libslic3r/PrintConfig.cpp)

[Photo index](#photo-index)

## Engineering

[76 · A bracket that bends](#p76) · [77 · Creep, heat and relaxation](#p77) · [78 · A latch that cracks after use](#p78) · [79 · Holes, inserts and joint fit](#p79)

### P76

**A bracket that bends**

Measure the lever arm before adding material. A short, deep section often helps more than filling a long, shallow one solid.

> **ROOT MOMENT** · 10 N × 60 mm · 600 N·mm

> **HALF THE REACH** · 10 N × 30 mm · 300 N·mm

**Trace the force**  Sketch a shelf tab fixed at one end. A downward force at the tip puts the top of the root in tension. Follow those top roads back into the mounting face. A seam or a stack of interfaces at that turn deserves attention.

**Estimate the trend**  For a uniform solid rectangular cantilever, root stress is 6FL/(bh²). F is tip force, L is reach, b is width and h is vertical depth. In N and mm the result is N/mm², or MPa.

**Try a section**  With F = 10 N, L = 60 mm, b = 20 mm and h = 6 mm, ideal stress is 5 MPa. At 9 mm depth it falls to about 2.22 MPa. In the same ideal beam, tip deflection scales with L³/h³ at fixed width and material.

**Apply it to a print**  A sparse shell lacks a solid section. Treat those numbers as a comparison only. Add a root radius, move the load inward or deepen the section. Inspect continuous walls through the bend in preview.

**Verify**  Print two versions for a low-risk fixture. Hold orientation and material constant. Measure tip displacement under the same modest load and after unloading. Reject any that crack or retain unacceptable set.

These equations assume a slender, elastic, homogeneous beam. A printed bracket with holes, creep and layer interfaces needs testing. The example gives no load rating.

[MIT · Beam deflection](https://web.mit.edu/course/3/3.11/www/modules/bdisp.pdf) · [MIT · Beam stress](https://web.mit.edu/course/3/3.11/www/modules/bstress.pdf) · [Prusa · Part orientation](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135)

[Photo index](#photo-index)

### P77

**Creep, heat and relaxation**

A hook can keep bending under constant weight. A clip held at one opening can lose its grip even when its shape appears unchanged.

> **FIXED FORCE** · Watch displacement · Creep

> **FIXED OPENING** · Watch clamping force · Relaxation

**Define failure first**  For a cable tray, set a maximum sag before it touches anything. For a clip, choose the minimum retention you can accept. Define the warmest expected environment and how long the load stays on.

**Run a screen**  Use a sacrificial duplicate in a low-risk fixture. Mark a reference point and measure unloaded, just after loading, then at 1 hour, 24 hours and 7 days. Record ambient conditions and use a control at room temperature.

**Read the curve**  Immediate movement is the initial deflection. Additional movement under the same load is creep. If sag goes from 0.6 to 1.4 mm, the extra 0.8 mm matters. Measure again after removing the load and allowing recovery.

**Read a data sheet**  Glass transition describes a change in polymer mobility. Heat deflection temperature reports a specified deflection under a stated test load. Neither sets a continuous service limit for a printed hook. Compare matched test methods and stresses.

**Change the design**  Shorten the arm, enlarge the load-bearing area, add a stop or transfer sustained clamping to a spring or metal fastening system. Repeat at realistic humidity for moisture-sensitive polymers.

A week of stable readings does not establish a multi-year life. If failure can injure someone, use rated hardware. Never heat test parts in food equipment.

[MIT · Viscoelasticity](https://web.mit.edu/course/3/3.11/www/modules/visco.pdf) · [HDT overview](https://en.wikipedia.org/wiki/Heat_deflection_temperature)

[Photo index](#photo-index)

### P78

**A latch that cracks after use**

A single hard pull tests one event. A repeatedly flexed arm can fail at a lower load, especially at a sharp root or a layer boundary.

> **SAME DEFLECTION** · 20 mm arm · Reference strain

> **LONGER ARM** · 30 mm arm · About 44% of reference

**Mark the first damage**  Inspect the root under side light. A white hinge line, a growing crack or a visible opening between layers is a reason to stop. Mark the build direction on a spare.

**Separate two failures**  Keep one clip closed for the same time that you cycle another. Falling grip on the parked clip suggests stress relaxation. Cracks that appear with cycles suggest fatigue. Both processes can occur together.

**Reduce strain**  For a slender rectangular cantilever with a small imposed end deflection d, surface strain at the root is approximately 1.5hd/L². At unchanged thickness h and opening d, increasing length from 20 to 30 mm gives (20/30)² ≈ 0.44.

**Avoid the stiffening trap**  A thicker arm can help under fixed force. For a latch forced through a fixed opening, more thickness can increase root strain. Use a longer free arm, a smooth radius, a ramp and a stop that limits overtravel.

**Test repeatably**  Cycle spare clips through the actual opening at a consistent rate. Compare retention and cracks at 10, 50 and 100 cycles, then extend to the intended duty. Those checkpoints are examples. Retest several copies.

Keep the mating part, print orientation and temperature fixed for the comparison. Large rotations and tapered arms fall outside the simple beam estimate.

[MIT · Fatigue](https://web.mit.edu/course/3/3.11/www/modules/fatigue.pdf) · [Prusa · Part orientation](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135)

[Photo index](#photo-index)

### P79

**Holes, inserts and joint fit**

Decide whether the geometry guides motion, locates a part or carries clamp load. Each needs a different test piece.

> **6.00 mm PIN** · 6.40 mm bore · 0.20 mm per side

> **5 mm INSERT** · 0.5 mm thread pitch · 6 mm depth example

**Check the worst pair**  A pin measured from 5.98 to 6.05 mm and a bore from 6.21 to 6.32 mm have a tightest diametral gap of 6.21 − 6.05 = 0.16 mm. That leaves about 0.08 mm per side when centered. Check ovality and both entrances.

**Choose a thread**  For repeated service, compare a captive nut, a through bolt with a washer or a threaded insert. A direct screw into plastic can be fine for occasional assembly. Use the screw supplier’s pilot dimensions and test for splitting.

**Size the pocket**  Use the specific insert drawing for bore, taper and boss diameter. SPIROL’s heat-insert guidance calls for depth at least the insert length plus two thread pitches. For 5 mm length and 0.5 mm pitch, that is 6 mm. Confirm screw clearance separately.

**Inspect a spare**  Use a controlled insertion tool and follow the manufacturer’s process. Let the boss cool. Look for displaced material at the bore bottom, an expanded outer wall, tilt and cracks. Inspect a cutaway spare if needed.

**Check the assembly**  Seat the screw without bottoming. Verify the joint clamps at the intended stack height. Mark the fastener and insert separately so you can spot rotation, then repeat assembly on a spare.

Use the fit ladder on 51 for sliding parts. Use a separate boss coupon for inserts. A loose pilot that passes a pin test may let an insert spin.

[SPIROL · Insert holes](https://www.spirol.com/resources/white-papers/how-to-design-the-proper-hole-for-heat-ultrasonic-inserts/) · [Formlabs · Threads](https://formlabs.com/blog/adding-screw-threads-3d-printed-parts/)

[Photo index](#photo-index)

## Machine guides

[80 · Prusa first-layer diagnosis](#p80) · [81 · MMU3 stops during a load](#p81) · [82 · Bambu Studio preflight](#p82) · [83 · Color bleed after a swap](#p83)

### P80

**Prusa first-layer diagnosis**

Start with the installed sensing system. The MK3S+ and MK4S establish their first-layer reference differently.

> **MK3S+** · Probe + sheet profile · Live Adjust Z

> **MK4S / CORE One** · Nozzle contact · Check the tip first

**MK3S+ after a sheet swap**  Confirm the selected steel sheet profile matches the installed sheet. A textured sheet can differ in thickness from smooth PEI. Run First Layer Calibration for the active sheet. Never borrow another printer’s offset.

**Read the square**  Round separate roads need a smaller gap. Furrows need a larger one. On the MK3S+ a more negative Live Adjust Z brings the nozzle closer. Move in small steps and inspect the filled patch. Save the result for that sheet.

**MK4S or CORE One**  The nozzle contacts the sheet during probing. A cold remnant on the tip can change the contact point. Confirm the sheet sits flat and inspect the nozzle and cleaning area using the model-specific procedure.

**Cleaning failed**  For MK4S #26834 or CORE One #31834, inspect for residue and use the wizard’s purge and retry when offered. Repeated failure warrants the manufacturer’s nozzle and loadcell checks. Avoid forcing a manual offset to hide a sensing error.

**Confirm**  Print the five patches on 49. All five should stay attached and peel intact without deep grooves. If only one fails, examine the seating surface and the same location on a second compatible sheet.

These paths cover stock sensing hardware. A retrofit probe or modified firmware changes the procedure. Consult the specific machine’s service guide before disassembly.

[i3 first layer](https://help.prusa3d.com/article/first-layer-calibration-i3_112364) · [Nozzle cleaning](https://help.prusa3d.com/article/nozzle-cleaning-failed_689429)

[Photo index](#photo-index)

### P81

**MMU3 stops during a load**

Follow one strand from reel through buffer and selector to the extruder. The first sensor that misses it narrows the search.

> **#04101** · FINDA missed arrival · Check selector

> **#04103** · Extruder missed arrival · Check downstream

**Record first**  Note the failed slot, whether this was loading or unloading and the exact code. Observe where the tip stopped before withdrawing it. Use the printer’s recovery menu and keep clear of moving selectors and gears.

**#04101 · upstream**  The selector sensor did not report arrival. Trace reel drag, buffer loops, input tube bends and drive grip. Inspect the selector for fragments or fine strings and confirm it aligns with the requested slot.

**#04103 · downstream**  The extruder sensor did not trigger during load. Check that the tip leaves the selector and passes through the long PTFE tube. Inspect the tip for swelling or a hook. If the strand arrives but is not detected, use the model’s sensor test.

**One slot or every slot?**  Use the same known-good compatible material on a second path. One failing slot favors local drag or alignment. A failure shared by all slots points toward the shared selector, outlet path or extruder. Change one factor at a time.

**Recover**  Follow the prompt to clear the path and reload. Confirm the expected sensor transitions and a steady purge. Test several changes in both directions on a small two-color block before restarting a long job.

A failure to clear during unload has a different diagnostic path. Match the complete code. Never defeat a sensor or keep driving a jammed strand.

[MMU #04101](https://help.prusa3d.com/article/finda-didnt-trigger-04101-mmu_393894) · [MMU #04103](https://help.prusa3d.com/article/filament-sensor-didnt-trigger-04103-mmu_394514) · [FINDA check](https://help.prusa3d.com/article/finda-setup-and-troubleshooting_2250)

[Photo index](#photo-index)

### P82

**Bambu Studio preflight**

A project can open with a plausible process name and still target another printer. These examples use the stock 0.4 mm profiles.

> **A1** · GM030 · Standard @BBL A1

> **P1S / X1 Carbon** · GM014 / GM001 · May share X1C process

**Identify the machine**  Choose the physical machine and installed nozzle before importing overrides. The P1S profile reviewed here uses a 0.20mm Standard @BBL X1C process. The process suffix alone does not identify the selected machine.

**Check the plate**  Confirm the plate selected in the slicer matches the installed surface. In the reviewed P1S and X1 Carbon profiles, a front-corner exclusion spans 18 × 28 mm. The reviewed A1 profile has no such exclusion. Respect the current preview, including purge and brim.

**Map the material**  For AMS or AMS lite, compare actual spool, material preset and slot at send time. A matching color can hide a polymer mismatch. Verify feeder compatibility for the exact grade. Use the supported external path when required.

**Isolate a failed path**  For repeated feed errors, record the exact device message and slot. Follow its unload procedure. Compare an approved known-good spool in that path and the suspect spool in another compatible path. Do not bypass a block with force.

**Confirm**  Review preview by filament. Check the first tool, every color assigned to an object and the tower location. Run a small two-color example before sending the full plate. Recheck mapping after moving a reel.

Profile names and exclusions come from the linked Bambu Studio definitions. Your installed version and physical hardware take precedence. These are preflight checks, not disassembly instructions.

[A1 preset](https://github.com/bambulab/BambuStudio/blob/master/resources/profiles/BBL/machine/Bambu%20Lab%20A1%200.4%20nozzle.json) · [P1S preset](https://github.com/bambulab/BambuStudio/blob/master/resources/profiles/BBL/machine/Bambu%20Lab%20P1S%200.4%20nozzle.json) · [X1C preset](https://github.com/bambulab/BambuStudio/blob/master/resources/profiles/BBL/machine/Bambu%20Lab%20X1%20Carbon%200.4%20nozzle.json) · [Bambu Studio](https://github.com/bambulab/BambuStudio/blob/master/src/libslic3r/PrintConfig.cpp)

[Photo index](#photo-index)

### P83

**Color bleed after a swap**

In a single shared nozzle, melted pigment remains in the path. Diagnose color carryover separately from thin or broken restart lines.

> **BLACK → WHITE** · 80 out + 70 in · 150 mm³

> **WHITE → BLACK** · 20 out + 30 in · 50 mm³

**Read the transition**  Print a small dark → light → dark block with compatible materials. A full-width gray line fading into white suggests residual pigment. A gap, rough start or loose strand suggests delivery or pressure recovery.

**Find the cell**  In PrusaSlicer’s MMU example, read the outgoing filament down the left and incoming filament across the top. Its two illustrative totals differ by a factor of three. Check the direction labels in your own flushing or purging matrix.

**Tune one direction**  Hold the tower and material profiles fixed. Increase only the contaminated transition in a small documented increment. Compare the first visible light lines under the same lamp. Keep the lowest clean repeatable value with margin.

**Prime versus purge**  Purging exchanges the melt. A prime tower helps stabilize delivery after the change. Check the prime tower and feed path for gaps before increasing color flush. In Bambu Studio, flushing into infill can show through pale shells.

**Protect structural walls**  Avoid mixing unvalidated polymers in a loaded part. A support interface material that releases easily can weaken a structural road. For a cosmetic trial, compare waste mass, time and visible contamination in preview and on the sample.

The numbers above illustrate Prusa’s calculation. Do not copy them as universal settings. Transparent, white and strongly pigmented grades need their own transitions.

[Purge matrix](https://help.prusa3d.com/article/purging-volumes-mmu_125097) · [Wipe tower](https://help.prusa3d.com/article/wipe-tower_125010) · [Bambu Studio](https://github.com/bambulab/BambuStudio/blob/master/src/libslic3r/PrintConfig.cpp)

[Photo index](#photo-index)
