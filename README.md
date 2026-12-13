# Layer by Layer

A home 3D printing field guide. Tap a topic below to read it on GitHub.

[48-page handbook](docs/Layer-by-Layer.pdf) · [Fillable workshop logs](docs/Workshop-Logs.pdf) · [Offline HTML download](docs/index.html)

On iPhone, open the PDF and use Share → Save to Files for a local copy. The HTML edition includes all images and search. Download it to use it outside GitHub.

## Contents

### At the bench
- [04 · Stop or keep printing?](#page-4)
- [05 · Set up a safer workspace](#page-5)
- [06 · From file to first layer](#page-6)
- [07 · Choose a starting profile](#page-7)
### Fault finder
- [08 · Read the first layer](#page-8)
- [09 · Corners lift or the base flares](#page-9)
- [10 · Strings, seams and zits](#page-10)
- [11 · Thin walls and missing lines](#page-11)
- [12 · Layer shifts and ringing](#page-12)
- [13 · Bridges and curled edges](#page-13)
- [14 · Holes and ridges on top](#page-14)
- [15 · Weak parts and split layers](#page-15)
### Material shelf
- [16 · Pick by service conditions](#page-16)
- [17 · Everyday filament ranges](#page-17)
- [18 · Engineering and specialty spools](#page-18)
- [19 · Dry, store and recover a spool](#page-19)
- [20 · Plate compatibility and release](#page-20)
### Slicer controls
- [21 · Walls, skins and detail](#page-21)
- [22 · Infill pattern atlas](#page-22)
- [23 · Spend plastic where it works](#page-23)
- [24 · Speed, heat and throughput](#page-24)
- [25 · Supports that come away](#page-25)
- [26 · Travel, retraction and seams](#page-26)
### Calibration lab
- [27 · What to tune next](#page-27)
- [28 · Temperature tower](#page-28)
- [29 · Maximum volumetric flow](#page-29)
- [30 · Pressure advance and corners](#page-30)
- [31 · Flow ratio by solid patches](#page-31)
- [32 · Retraction after travel](#page-32)
### Workshop methods
- [33 · Fit, clearance and holes](#page-33)
- [34 · Stronger parts by design](#page-34)
- [35 · Change filament or clear a jam](#page-35)
- [36 · Maintain a reliable printer](#page-36)
- [37 · Finish, join and add hardware](#page-37)
- [38 · Save a long print](#page-38)
### Reference desk
- [39 · How a filament printer works](#page-39)
- [40 · Translate slicer language](#page-40)
- [41 · Resin printing at home](#page-41)
- [42 · Quick calculations](#page-42)

<a name="page-4"></a>

## 04 · Stop or keep printing?

Read the machine first. A cosmetic flaw can wait. Heat, wiring faults and a loose part deserve immediate attention.

**Smoke or sparks**  
Move everyone away. Cut power only if safe. For fire or spreading smoke, evacuate and call emergency services. Do not reach into the enclosure or breathe the fumes.

**Heater fault**  
Stop and isolate power. Leave thermal protection enabled. A sensor error, damaged lead or implausible temperature needs diagnosis under the maker’s procedure before another heat cycle.

**Blob on hotend**  
Stop before plastic engulfs the heater wiring. Let the assembly cool and inspect without pulling. If wires disappear into plastic, seek service. A forceful tug can tear out a sensor.

**Loose print**  
Cancel if the part moves, plastic collects around the tip or a support falls under a future path. Wait for motion to stop and the plate to cool. Save a photo before cleanup.

**Light fuzz**  
If the part is secure and extrusion steady, observe the next layer. Fine hairs between posts may be cosmetic. Gaps through a loaded wall warrant rejection.

**Save evidence**  
Record height, time, direction and whether the defect repeats. Keep the project, profile, spool identity and a photo with the front of the bed marked.

> Restart with a small test of the failed feature. A full overnight reprint is an expensive diagnostic.

[Back to contents](#contents)

<a name="page-5"></a>

## 05 · Set up a safer workspace

A lid can keep heat in while particles and vapors escape into the room. Plan exposure control separately from temperature control.

**Location**  
Keep printers out of sleeping and eating areas. Choose a stable, noncombustible surface with clearance for the entire moving bed, cables and spool. Restrict access by children and pets.

**Capture**  
Prefer source capture exhausted safely outdoors, away from openings and people, consistent with local rules. Arrange makeup air. Avoid blowing a cold draft across the part.

**Filtration**  
HEPA captures particles. Gas removal needs suitable sorbent media with a replacement schedule. A thin carbon pad or absence of odor cannot establish safe air. Use lower-emitting materials where feasible.

**Fire prevention**  
Use approved power equipment and intact connectors. Keep combustibles away, maintain smoke detection and stay available to intervene. A camera cannot cut a damaged power connection.

**Hands and eyes**  
Let moving parts stop and hot parts cool. Disconnect power for cold service. Wear eye protection for clipping or scraping. Cut away from hands. Capture sanding dust at the source.

**End use**  
Ordinary prints can creep, crack and trap residue. For food contact, pressure, mains insulation, child safety or loads over people, use products certified for the actual duty.

> Read the material safety data sheet (SDS) and the printer manual. If you cannot control emissions at home, outsource that material.

[Back to contents](#contents)

<a name="page-6"></a>

## 06 · From file to first layer

A repeatable preflight catches errors that survive an attractive model preview. Work from the saved project whenever possible.

**01  Identify**  
Match the machine, plate, installed nozzle diameter and filament. Check the model license and units. STL has no reliable unit declaration. Measure one known dimension after import.

**02  Orient**  
Put a stable face down. Keep a bending load along continuous roads where possible. Keep supports away from fit surfaces. Look for cavities that would trap support.

**03  Slice**  
Start with a supported profile. Check the first layer for islands, missing walls and tiny contact patches. Scrub upward to find new features starting in midair. Inspect the underside of every roof.

**04  Inspect moves**  
Color the preview by speed and volumetric flow. Look for long bridges, seam positions and travel over curled tips. Check purge, brim and toolhead clearance, especially for sequential printing.

**05  Prepare**  
Confirm enough material including purge and supports. Seat the clean plate, check the spool turns freely and clear old plastic. Use the printer’s normal homing and leveling sequence.

**06  Watch**  
Run only trusted, compatible machine code. Watch the first perimeter and a patch of fill. Stop for dragging, bare strips or loose loops. Recheck when the first bridge or support interface prints.

> Save the slicer project with profile changes. G-code alone rarely tells you why a setting was chosen.

[Back to contents](#contents)

<a name="page-7"></a>

## 07 · Choose a starting profile

Worked example for plain PLA, a 0.4 mm nozzle and a compatible heated plate. Use the machine and filament presets when available.

**General purpose**  
Try 0.20 mm layers, 0.45 mm nominal line width, three walls, five top and four bottom layers, 15% gyroid. That gives about 1.0 mm of roof and 0.8 mm of floor.

**Temperature**  
If the spool and plate permit, 210 °C nozzle and 60 °C bed are reasonable trial values. Keep the stock first-layer fan ramp. Change one temperature at a time.

**First layer**  
Try 0.20 mm height and 20 mm/s on a conventional printer. Use normal first-layer flow. A wider first line can help contact but changes fine detail at the base.

**Display model**  
Try 0.12–0.16 mm layers for slopes, two walls and 10–15% fill. Preserve roof thickness as layer height falls. Place the seam behind a corner. Inspect narrow details in preview.

**Working bracket**  
Start with four walls, generous root fillets and 20–30% cubic. Orient the root against splitting. Test a spare in the actual load direction under controlled conditions.

**Large shell**  
Try adaptive cubic and local reinforcement below screws. Compare sliced mass and duration. A taller layer cuts passes only if the hotend can supply the increased flow.

> Keep a labeled baseline print. Record any change that improves one feature at the expense of another.

[Back to contents](#contents)

<a name="page-8"></a>

## 08 · Read the first layer

Peel a cooled single-layer patch and hold it up to light. Compare individual roads, then compare the center with all four corners.

![Left to right · excessive gap, fused roads, nozzle too close](images/112364_2.jpg)

_Left to right · excessive gap, fused roads, nozzle too close · Prusa Research_

**Round strands**  
Loose parallel threads with daylight between them suggest too much gap. Check plate seating and extrusion first. On an adjustable machine, move the nozzle physically closer in the smallest supported step.

**Rough ridges**  
Translucent streaks, plowed furrows or a clicking feeder suggest too little gap. Stop if the tip scrapes. Increase the gap slightly. Confirm the direction in the manual.

**One bad zone**  
Wash the approved surface, check underneath for debris, reseat and run the normal mesh routine at working temperature. A global offset shifts every zone together.

**Prove it**  
Print five patches one layer tall. Each should lift as one flexible sheet after cooling with no deep grooves. For automatic contact probing, clean the tip as directed before probing.

> A good patch that later curls points to shrinkage or loss of adhesion during the build. Check the next page.

[Back to contents](#contents)

<a name="page-9"></a>

## 09 · Corners lift or the base flares

Sight along a straightedge. A curved bottom suggests shrinkage. A flat bottom with a projecting lip suggests elephant’s foot.

![Elephant’s foot · the first roads extend beyond the intended outline](images/114487_0.jpg)

_Elephant’s foot · the first roads extend beyond the intended outline · Prusa Research_

**Loose immediately**  
Check the plate side, surface preparation and first layer. Confirm bed temperature for that exact plate and polymer. Keep fingers off the print area after cleaning.

**Lifts later**  
Upper layers contract and pull the edges up. Reduce drafts, keep ventilation effective and use an approved enclosure for materials that need one. Avoid overheating PLA feed parts.

**Anchor corners**  
Try a 5 mm brim or add thin removable discs at sharp corners. Inspect the brim gap in preview. Round corners or split a wide slab if it still bows.

**Flat but wide**  
Check the gap first. If a cooled 20.00 mm block measures 20.30 at the base only, try up to 0.15 mm inward compensation per side. Verify the slicer’s sign and small features.

> A brim can hold the edges while stress builds. Check flatness again after the part comes off the plate.

[Back to contents](#contents)

<a name="page-10"></a>

## 10 · Strings, seams and zits

Use the travel and seam overlays. A hair follows a move through air. A seam marks where a perimeter starts or ends.

![Fine strands between posts and thicker deposits around an opening](images/1805_0.jpg)

![Fine strands between posts and thicker deposits around an opening](images/1805_1.jpg)

_Fine strands between posts and thicker deposits around an opening · Prusa Research_

**Fine webs**  
Compare with a dry spool. Confirm temperature with a tower. Try a 5 °C reduction within range if layer bonds stay sound. Then tune retraction on two posts.

**Little branches**  
Material can collect on the nozzle and wipe off repeatedly. Check for stuck plastic and overfilled top surfaces. A leak above the nozzle needs service before tuning.

**Vertical scar**  
Match dots to perimeter starts. Align the seam on a rear edge or paint its location. Random placement spreads dots over the entire surface. A circle has no corner to hide them.

**Scattered bumps**  
Inspect random seams, wet filament and pauses at detailed curves. If bumps line up with pauses, compare a simpler mesh and a supported local storage path.

> A void just after travel suggests a poor restart. Undo extra retraction and check pressure advance before adding prime volume.

[Back to contents](#contents)

<a name="page-11"></a>

## 11 · Thin walls and missing lines

Find out whether the printer is short of plastic everywhere, only at speed, or only after it has been running for a while.

![Compare the broken texture at left with the continuous wall at right](images/2007_0.jpg)

_Compare the broken texture at left with the continuous wall at right · Prusa Research_

**Everywhere**  
Check selected nozzle, filament diameter and flow ratio. Look for spool drag, a tight guide bend or ground filament. Repeat with known-good dry material and a standard profile.

**Only fast areas**  
Compare the same geometry at half the volumetric limit. If the holes disappear, check melt capacity, nozzle restriction and temperature before changing the global flow ratio.

**After a delay**  
Suspect heat creep if extrusion stops after a warm interval and recovers after cooling. Check the heatsink fan, airflow and enclosure limits. The part fan serves a different purpose.

**Only thin details**  
Check preview first. An absent rib may be narrower than a printable path. Try variable line width or remodel it. More material cannot restore a missing toolpath.

> Stop repeated clicking. Grinding a notch into the filament makes it harder for the drive to recover.

[Back to contents](#contents)

<a name="page-12"></a>

## 12 · Layer shifts and ringing

Follow the outline above the defect. A shift moves the whole outline. Ringing leaves fading echoes beside a sharp feature.

![A single displacement and repeated small shifts](images/2020_0.jpg)

![A single displacement and repeated small shifts](images/2020_2.jpg)

_A single displacement and repeated small shifts · Prusa Research_

**One step**  
Check whether the print slipped. If still bonded, look for impact marks, curled edges, trapped cables or a spool snag. Record which way the upper section moved.

**Many steps**  
With power isolated, inspect belts, pulley fastening and travel clearance using the service guide. On coupled axes, a sideways error need not identify a single motor.

**Fading ripples**  
Check frame and bed stability, loose hardware and belt condition. Repeat with lower external-wall acceleration. Tune input shaping only after the hardware is sound.

**Even bands**  
Measure vertical pitch. Compare two different shapes. A repeat at the same Z interval suggests Z motion or cyclic extrusion. Bands at changing cross-sections suggest speed or cooling changes.

> Never tighten belts by guesswork. Excess tension loads bearings and can introduce new motion errors.

[Back to contents](#contents)

<a name="page-13"></a>

## 13 · Bridges and curled edges

A bridge lands at both ends. An overhang relies on the layer beside and below it. The remedies differ.

![Loose strands below a span indicate that the first crossing sagged](images/1802_0.jpg)

_Loose strands below a span indicate that the first crossing sagged · Prusa Research_

**Span droops**  
Check that bridge paths cross the shorter distance and have solid anchors. Try more bridge cooling within material limits. Test a few speeds because very slow strands can sag too.

**Ends detach**  
Inspect anchor extrusion, then reduce travel stress or excessive cooling. Restore default bridge flow before testing small decreases. Too little flow breaks the strand.

**Edge curls up**  
Use a smaller layer height for more overlap on a slope. Check fan direction by rotating the test 180°. Slow the overhang, add support or redesign with a chamfer.

**Tiny tip melts**  
Increase minimum layer time. If the nozzle dwells over the tip, print a second spaced copy so the first can cool. Check for extra strings between copies.

> Use the longest clean span on your own test, with margin. A short bridge demo does not predict a wide unsupported roof.

[Back to contents](#contents)

<a name="page-14"></a>

## 14 · Holes and ridges on top

Inspect the first solid layer over sparse fill, then the final skin. They answer different questions.

![Top surfaces · too little material, balanced flow and excess material](images/2257_0.jpg)

_Top surfaces · too little material, balanced flow and excess material · Prusa Research_

**Pillowing**  
Raised bubbles or holes over infill cells suggest a sagging first roof layer. Increase roof thickness by 0.2–0.4 mm or reduce cell span. Check cooling before raising flow.

**Parallel gaps**  
If solid patches also show gaps, verify extrusion and flow. If only the wall boundary opens, inspect perimeter overlap and line placement. Excess overlap can leave a raised rim.

**Rough ridges**  
Check for extra flow on a solid test tile away from edges. If only the first few layers look rough, inspect first-layer compression. Let several layers separate the test from the bed.

**Long scratches**  
Match scars to travel. Resolve high spots first. Route travel within infill or try modest lift if supported. Lift adds motion and can increase stringing.

> Use ironing for a final cosmetic pass on a sound roof. It cannot span holes and may pile material at edges.

[Back to contents](#contents)

<a name="page-15"></a>

## 15 · Weak parts and split layers

Read the fracture before changing infill. Keep a failed sample and mark its build direction.

**Clean split**  
A fracture parallel to the bed suggests weak layer bonding or tension across layers. Rotate the part so roads run through the loaded feature. Retest the same geometry.

**Crumbly wall**  
Check actual extrusion continuity, moisture and throughput. Repeat at lower flow demand. If still weak, test a slightly warmer nozzle within limits or less part cooling.

**Tall cracks**  
On shrink-prone materials, check for drafts and an uneven chamber temperature. Use an approved enclosure and compatible ventilation. Avoid abrupt wall thickness changes.

**At a screw**  
A wedge-shaped split can come from an undersized pilot or excess torque. Try a larger pilot coupon, extra local perimeters and a washer or captive nut.

**At a corner**  
A sharp inside corner concentrates stress. Add a generous radius or a gusset. Increase the depth of a bending section before filling its center solid.

**Slow distortion**  
A hook that bends over days may be creeping below its softening temperature. Reduce sustained stress, shorten the lever arm or change material. Test at real service temperature.

> For low-risk parts, compare duplicates in a guarded fixture. Stop at visible damage. A single successful test cannot establish a rated load.

[Back to contents](#contents)

<a name="page-16"></a>

## 16 · Pick by service conditions

Start with the worst day in the part’s life. Sun, a warm car, a constant pull or repeated flexing can change the choice.

**Desk organizer**  
Plain PLA gives crisp lettering, stiff dividers and low warp. Avoid a sunlit dashboard. A brittle snap tab may benefit from PETG or a longer, more compliant tab.

**Wet utility tray**  
PETG resists ordinary splashes and takes knocks well. Plan for strings and strong sheet adhesion. Test for leaks over a sink. Layered walls are not automatically watertight.

**Outdoor label**  
A UV-stabilized ASA grade is a strong candidate if you can control fumes and warping. For a lower-demand job consider UV-rated PETG. Check the actual color and grade for weathering data.

**Bumper or foot**  
Try 95A TPU. For a softer feel, thin the walls or introduce air space before buying a more difficult soft grade. Check permanent compression after a day under load.

**Sliding guide**  
Unfilled nylon can suit wear and impact. Allow for moisture-driven dimensional change. Check the mating material because exposed fibers in filled grades can abrade it.

**Hot fixture**  
Compare heat-deflection data at the stated load and printed orientation. Test creep. If a failure could injure someone or damage equipment, choose an appropriately rated commercial fixture.

> Read the technical data sheet (TDS) for performance and the SDS for handling. Molded-bar strength can greatly overstate a printed part’s Z strength.

[Back to contents](#contents)

<a name="page-17"></a>

## 17 · Everyday filament ranges

Approximate nozzle / bed windows in °C for common grades. Select a matching preset inside the spool, plate and printer limits. Never average conflicting limits.

**PLA   190–225 / 45–65**  
Stiff, easy to bridge and good for detail. Brittle grades chip and many soften in a warm car. Use generous part cooling after the first layers. Watch for heat creep in a closed chamber.

**PLA+ and silk**  
“Plus” has no fixed recipe. Silk emphasizes curves and seams but can have poor layer strength. Use the label’s range and compare gloss at one steady external-wall speed.

**PETG   225–255 / 65–90**  
Tougher and more compliant than typical PLA. Often stringy and prone to nozzle buildup. Use a compatible textured sheet or specified separator. Test moderate cooling against layer strength.

**TPU   210–240 / 30–60**  
Flexible, grippy and wear resistant. Feed slowly through a constrained path. Start with the vendor’s low-flow preset. Dry before blaming retraction. Confirm feeder compatibility.

**ABS   230–260 / 90–110**  
Impact tolerant and more heat resistant than PLA. Shrinks, can crack and emits styrene. Use controlled exhaust and an approved enclosure. Usually needs low part cooling.

**ASA   240–270 / 90–110**  
Weather-resistant grades suit sun exposure. Similar emission and shrinkage concerns to ABS. Hold ambient conditions steady and allow gradual cooling before removal.

> A bed value of 0 in a profile can mean the heater is off. Never exceed the continuous limit of the hotend, liner, bed, sheet or enclosure.

[Back to contents](#contents)

<a name="page-18"></a>

## 18 · Engineering and specialty spools

Check the hardware before opening a bag. The family name alone rarely specifies a safe print temperature.

**PA / nylon**  
Tough and fatigue resistant in suitable grades. Strongly moisture sensitive. PA6 and PA12 behave differently. Dry to specification, feed from a dry box and measure again after conditioning in service humidity.

**PC blends**  
Useful for heat and impact. Often require high nozzle and bed temperatures, enclosure control and a release layer. Check the continuous hardware rating and whether the grade demands a heated chamber.

**PP**  
Light and useful for living hinges. Shrinkage and poor adhesion to many plates complicate printing. Use a specified PP-compatible surface. Cycle-test the hinge along its intended bend.

**CF / GF**  
Short carbon or glass fibers often increase stiffness and reduce warp. They can reduce toughness and layer adhesion. Use a wear-resistant nozzle and the recommended minimum bore. Control dust when finishing.

**Wood / glow**  
Wood particles can clog a fine tip and scorch during long hot holds. Glow pigments can rapidly wear brass. Verify particle clearance, wear resistance and purge procedure.

**PVA / BVOH**  
Water-soluble supports can reach complex cavities. Keep dry, match interface adhesion and printing temperatures, and provide a water path. Collect liquid and follow local disposal rules.

> A 0.6 mm wear-resistant nozzle is common for filled grades. Some require a larger bore. Select the matching nozzle profile and recalibrate flow.

[Back to contents](#contents)

<a name="page-19"></a>

## 19 · Dry, store and recover a spool

Popping, bubbles, foam, fuzz and rough walls are clues. Compare a known-dry sample using the same file before changing the profile.

**01  Identify**  
Read the label and drying instructions. Confirm the spool, adhesive, tag and dryer tolerate the cycle. Remove unsuitable packaging. Never use a food oven or microwave.

**02  Dry**  
Use a regulated filament dryer with moisture removal. Confirm actual temperature. Follow the grade-specific time and heat. Excess heat can fuse adjacent turns or deform a cardboard reel.

**Examples**  
Prusa lists 45 °C for 6 h for its PLA/rPLA, 55 °C for 6 h for PETG and 60 °C for 4–6 h for TPU. These examples apply to the listed products. Check the current table for your spool.

**03  Feed**  
For fast moisture uptake, print directly from a compatible dry box. Route the outlet so the feeder pulls without kinks. Check for drag at both ends of carriage travel.

**04  Store**  
Seal cooled filament with refreshed desiccant and a humidity indicator. Label the date, profile and remaining mass. Box humidity measures the air. It cannot certify a dry filament core.

**05  Verify**  
Repeat the same small feature and compare hiss, surface and strand continuity. If unchanged, inspect the nozzle, feeder and travel settings. Repeated heat cycles may age material.

> Keep the free end under control whenever unloading. Clip it to the rim before releasing it to prevent a loop slipping under another turn.

[Back to contents](#contents)

<a name="page-20"></a>

## 20 · Plate compatibility and release

A clean interface must hold during printing and release after cooling. Consult the sheet maker’s compatibility chart before experimenting.

**Smooth PEI**  
Often excellent for PLA. PETG and TPU can tear a smooth surface when removed. Use the approved separator if specified or select a compatible alternate plate.

**Textured PEI**  
Often suits PETG. PLA with tiny feet can struggle for contact on coarse texture. Use a brim or another finish. Recheck Z when switching sheet thickness on machines without automatic compensation.

**Glass**  
Rigid and flat when properly seated. PETG may pull chips out of glass. Follow separator instructions. Let it cool gradually and never shock a hot plate with cold water.

**Clean**  
Handle edges. Where approved, wash a cool removable sheet with plain dish detergent and water, rinse thoroughly and dry immediately. Use approved alcohol only on a cool surface away from ignition.

**Release**  
Wait for the specified release temperature. Remove and gently flex a spring sheet if allowed. Work a plastic tool from an accessible tab, facing away from your hand. Stop if the coating starts to lift.

**Persistent trouble**  
Check the sheet profile, underside debris, nozzle cleanliness and probe routine. A polished patch that consistently fails after approved cleaning may indicate surface wear.

> Glue can serve as a sacrificial release film. More adhesive or a smaller gap can make an overbonded part even harder to remove.

[Back to contents](#contents)

<a name="page-21"></a>

## 21 · Walls, skins and detail

Read the sliced cross-section. Perimeters carry the outside of a beam, sparse fill supports its skins and solid layers close the ends.

**Layer height**  
Smaller steps smooth slopes and improve overhang overlap. They add passes and may reveal more heat buildup. A 0.4 mm nozzle commonly runs 0.12–0.28 mm. Follow the profile’s supported range.

**Line width**  
A wider road can close a gap or thicken a wall in fewer passes. It increases melt demand. Narrower paths can preserve detail until inconsistent extrusion sets a practical limit.

**Wall count**  
Three 0.45 mm paths suggest about 1.35 mm per side. Overlap and variable width change the result. Preview a narrow rib to see whether it becomes continuous walls or a gap-filled sliver.

**Top and bottom**  
Compute thickness from actual layers. Five at 0.20 mm give 1 mm. At 0.12 mm use nine to reach at least 1 mm. Check minimum thickness settings when using adaptive layers.

**Wall order**  
Inner first gives outer roads support on slopes. Outer first can improve some dimensions but may leave overhangs poorly supported. Run a mating-feature coupon before switching.

**Small text**  
Use broad strokes and open counters. At 0.45 mm line width try 0.9 mm strokes and at least two raised layers. Check the dots and centers of letters in preview.

> For a faster print, compare estimated time after each change. A shorter wall path can save more time than halving an already sparse infill.

[Back to contents](#contents)

<a name="page-22"></a>

## 22 · Infill pattern atlas

Compare equal parts at the same wall count. Density is a slicer target. Pattern, clipping and local solids change actual mass.

![PrusaSlicer previews · gyroid, cubic and rectilinear](images/177130_0.jpg)

![PrusaSlicer previews · gyroid, cubic and rectilinear](images/177130_1.jpg)

![PrusaSlicer previews · gyroid, cubic and rectilinear](images/177130_4.jpg)

_PrusaSlicer previews · gyroid, cubic and rectilinear · Prusa Research_

**Gyroid**  
Curving channels change with height without same-layer crossings. Good general choice for mixed directions and flexible parts. Fine curves can limit speed on motion-constrained machines.

**Cubic**  
A three-dimensional lattice gives distributed support and a useful stiffness-to-mass compromise. Inspect crossing behavior and compare print time against gyroid.

**Rectilinear**  
Parallel roads alternate direction on successive layers. Fast with few collisions. A roof may bridge a larger span than expected because only one direction lies directly below it.

**Grid**  
Both directions print in one layer. Provides regular roof support but intersections can build up material and catch the nozzle. Switch to rectilinear if you hear repeated tapping over fill.

> For a fair comparison, match sliced grams and load direction. A 20% label on two patterns does not guarantee equal strength.

[Back to contents](#contents)

<a name="page-23"></a>

## 23 · Spend plastic where it works

Choose the job of the interior before choosing a pattern. Some interiors exist mainly to carry the next layer.

![Support cubic, lightning and concentric](images/177130_3.jpg)

![Support cubic, lightning and concentric](images/177130_17.jpg)

![Support cubic, lightning and concentric](images/177130_11.jpg)

_Support cubic, lightning and concentric · Prusa Research_

**Adaptive cubic**  
Cells become smaller near boundaries. Useful in large bulky parts with empty centers. Less predictable for a screw buried deep inside. Preview the section at fastener height.

**Support cubic**  
Densifies near top surfaces. Efficient for decorative volumes with broad roofs. Avoid relying on sparse central regions to transfer a concentrated load.

**Lightning**  
Branches rise to support ceilings with little interior mass. Useful for display models. Check thin walls, overhangs and stability. A shell can crush under a hand grip.

**Concentric**  
Paths follow the outline. Useful for a flexible pad or a particular top pattern. Directional and sensitive to narrow center gaps. Compare bending both ways.

**Triangles / honeycomb**  
In-plane networks can stiffen a panel. Direction changes and, for some patterns, crossings cost time. For a thin plate first check whether any sparse region exists at all.

**Local solids**  
Add a modifier around a bolt boss, increase local walls or fill, then scrub across the transition. For solid areas use the slicer’s supported solid pattern. Excess flow has nowhere to escape.

> Slice a bracket with two walls and 40% fill, then four walls and 20%. Compare mass, time and a section through the root before printing either.

[Back to contents](#contents)

<a name="page-24"></a>

## 24 · Speed, heat and throughput

The number beside “print speed” is a request. Short paths, cooling limits and the hotend can all keep the printer below it.

**Melt demand**  
Approximate flow Q in mm³/s = line width × layer height × speed. At 0.45 × 0.20 × 100 the demand is 9 mm³/s. Rounded bead geometry changes the exact value.

**Speed ceiling**  
For a tested 12 mm³/s limit, 12 ÷ (0.45 × 0.20) gives about 133 mm/s. At 0.28 mm height it drops to 95 mm/s. Inspect the slicer’s actual flow view.

**Acceleration**  
Higher acceleration helps on short segments but adds vibration and can cause missed motion. Reduce it on visible walls if corners echo. Respect firmware limits.

**Temperature**  
More heat can aid high flow and bonding. It can also increase ooze, sag and degradation. A tower printed slowly may understate heat needs at production flow.

**Cooling**  
Part cooling freezes small details and bridges. Too much can weaken bonds or lift corners. Minimum layer time can slow tiny sections. A heatsink fan protects the cold side of the hotend.

**Surface finish**  
Gloss bands often follow a change in external speed or layer time. Compare preview colors at the band. Try a consistent outer speed that the entire perimeter can reach.

> Flow ratio adjusts how much plastic a path receives. A volumetric limit slows paths so the hotend can keep up. These controls solve different problems.

[Back to contents](#contents)

<a name="page-25"></a>

## 25 · Supports that come away

Plan removal before you slice. Every contact needs a path for a tool and an exit for the broken support.

**01  Orient**  
Rotate a bore upright, split on a hidden face or replace a flat underside with a chamfer. Measure overhang angle using the slicer’s convention. Some measure from horizontal, others from vertical.

**02  Choose**  
Use normal supports for broad flat shelves. Organic or tree branches reach scattered islands with fewer scars. Check tall branches for wobble and add base area as needed.

**03  Limit**  
Build-plate-only keeps marks off the part but can miss ledges. Paint enforcers beneath isolated starts and blockers in accessible self-supporting holes. Check the result layer by layer.

**04  Separate**  
For same-material supports at 0.20 mm layers, trial a one-layer top gap. A tighter gap improves finish but can weld. Increase XY clearance for side scars. Check rounding to full layers.

**05  Interface**  
Try two or three dense interface layers for a flat ceiling. Compare contact scars with underside sag. Zero gap is typically reserved for a validated dissimilar or soluble interface.

**06  Remove**  
Cool fully, use eye protection and break away small sections from the outside. Brace thin features. Record which contact snapped cleanly and which needed excessive force.

> Test a cropped underside with the same orientation, layer height and support interface. Keep a representative span and the real removal angle.

[Back to contents](#contents)

<a name="page-26"></a>

## 26 · Travel, retraction and seams

A travel crosses empty space without depositing a planned line. Control leakage, then decide where the remaining marks can live.

**Retraction**  
Pulling filament back reduces nozzle pressure. Too little can leave webs. Too much can cause restart gaps or jams. Direct and Bowden paths have different compliance. Start at the machine default.

**Retract speed**  
A fast pull can grind filament or lose motion. A slow pull extends the ooze interval. Change speed separately from distance and inspect both the departure and return.

**Wipe**  
Moving across an existing path during pressure release can hide a bead. Excess wipe may thin the end of a perimeter. Check sharp corners under side light.

**Avoid crossing**  
Routing within walls can hide scars on visible surfaces. Longer detours may add ooze and time. Compare travel lines with the actual scratches.

**Z lift**  
Briefly raising the nozzle can clear a ridge. It adds time, may string and cannot cure a lifting part. Use the smallest effective lift after fixing the cause.

**Seam**  
Choose a back edge or concave corner. A scarf seam tapers an overlap to blend the joint on suitable surfaces. Test on a short ring before using it for a precision cylinder.

> If the defect follows a painted seam to a new position, investigate start and stop behavior. If it stays on the same side, look at cooling and mechanics.

[Back to contents](#contents)

<a name="page-27"></a>

## 27 · What to tune next

Keep the stock profile intact. Clone it for one machine, nozzle and material combination. Change one variable, print a control and label both samples immediately.

**New printer**  
Complete the manufacturer’s self-test and alignment. Check the plate and first layer. Print a known model from the matching profile. Avoid changing firmware movement calibration based on a plastic cube.

**New filament**  
Start with dry material. Check temperature, maximum flow, pressure advance if supported, then flow ratio and retraction. Repeat advance if the ratio changes substantially. Keep slower tests below the flow ceiling.

**Nozzle change**  
Confirm nozzle type and diameter in machine and slicer. Check installation, probe clearance and first layer. Revisit flow capacity and pressure response even at the same bore if nozzle material changes.

**Mechanical work**  
Check safe travel and run the maker’s homing and leveling sequence. Repeat vibration tuning after changes to moving mass or belts. Recheck a known part before touching filament settings.

**Automatic modes**  
Find out whether startup calibration overwrites manual values. Use a single supported method during the test. Restore normal settings afterward and verify which result persists through restart.

**Release test**  
Print one small article with a hole, a flat top, a corner and a bridge. Repeat once. Save the result, date, slicer version and profile with a photograph. Keep the last working version.

> If yesterday’s file suddenly fails on the same spool, check hardware, moisture, plate condition and changed defaults before recalibrating everything.

[Back to contents](#contents)

<a name="page-28"></a>

## 28 · Temperature tower

Use a tower with a bridge, an overhang, two separated features and readable bands. A model by itself cannot command heat changes.

![Check the temperature preview against the physical bands](images/temp8.jpg)

![Check the temperature preview against the physical bands](images/temp10.jpg)

_Check the temperature preview against the physical bands · OrcaSlicer wiki_

**01  Set bounds**  
Intersect the spool range with the printer’s limits. For a spool marked 200–220 °C, test 220, 215, 210, 205 and 200 °C if the generator runs hot to cool.

**02  Verify**  
Use a built-in calibration generator or supported layer changes. Check band order and actual setpoints in preview or exported commands. Keep speed, flow, cooling and layer height fixed.

**03  Compare**  
Ignore transition layers while heat settles. Score sag, fuzz, corner definition and wall continuity in each band. Record the clean interval rather than picking by gloss alone.

**04  Confirm**  
Compare separate coupons at the best two temperatures for bonding at production speed. Choose a value inside the passing interval and validate it on the real feature.

> If all bands look identical, verify the setpoint actually changed. A clean cold bridge can coexist with a weak layer bond.

[Back to contents](#contents)

<a name="page-29"></a>

## 29 · Maximum volumetric flow

Find a sustainable rate for one nozzle, material and temperature. A successful short burst may still fail in a long wall.

![Flow ramp in preview and a measured test wall](images/volumetric_speed10.jpg)

![Flow ramp in preview and a measured test wall](images/volumetric_speed8.jpg)

_Flow ramp in preview and a measured test wall · OrcaSlicer wiki_

**01  Generate**  
Start below the known stable rate. Set a conservative end within machine limits. Use the generator’s specified ramp and note whether height starts above a base. Check preview for a real increase.

**02  Watch**  
Stop at clicking, gaps, roughness or loss of bonding. A gloss change alone is a cue to inspect. Mark the first suspect height and compare it with flow in preview.

**03  Calculate**  
For a linear ramp only, start + height above ramp origin × rate per mm. At 5 mm³/s plus 0.5 mm³/s per mm over 16 mm, the suspect point is 13 mm³/s.

**04  Validate**  
Trial a cap around 80–90% of onset, here about 10–11.5 mm³/s. Confirm with sustained walls and compare strength against a slow sample. Reduce again if necessary.

> If acceleration or cooling capped the entire test, you found no upper limit. Keep the highest verified clean rate with margin.

[Back to contents](#contents)

<a name="page-30"></a>

## 30 · Pressure advance and corners

Pressure builds as extrusion accelerates and persists when it slows. Firmware can compensate for the delay. Use a generator made for your firmware.

![Corner tower · measure from the test origin specified by the generator](images/pressure_advance10.jpg)

![Corner tower · measure from the test origin specified by the generator](images/pressure_advance12.jpg)

_Corner tower · measure from the test origin specified by the generator · OrcaSlicer wiki_

**01  Prepare**  
Check motion first. Use dry material, a verified temperature and a rate below the flow cap. Select the correct firmware and feed system. Avoid an automatic routine overriding the test.

**02  Print**  
Use a supported line, pattern or tower test. Confirm the parameter changes across the sample. Examine the speed transitions. Ignore the seam and the first-layer flare.

**03  Read**  
Too little compensation often leaves swollen corners. Too much can thin the approach or leave breaks. Pick the smoothest continuous corner. If tied, try the lower setting.

**04  Save**  
For a linear tower use start + measured test height × factor. For lines read the label. Save in one supported location and reprint a square at normal acceleration.

> Klipper PA, Marlin Linear Advance K and vendor flow dynamics can use different scales. Never transfer a number blindly between them.

[Back to contents](#contents)

<a name="page-31"></a>

## 31 · Flow ratio by solid patches

Tune steady extrusion after first-layer and feed checks. Inspect the center of the top skin under low, sideways light.

![Look across the central roads, away from perimeter buildup](images/2257_4.jpg)

![Look across the central roads, away from perimeter buildup](images/2257_5.jpg)

_Look across the central roads, away from perimeter buildup · Prusa Research_

**01  Prepare**  
Use the slicer’s flow test or shallow solid tiles with several layers. Turn ironing off. Keep speed, top pattern, width and temperature constant. Mark each tile’s value on its back.

**02  Compare**  
Try the existing value and small changes on either side. Visible open grooves suggest too little. Raised ridges that catch a fingernail suggest too much. Select an even, closed center.

**03  Convert**  
For relative percent labels, new ratio = old × (1 + label ÷ 100). A −2% tile at 0.98 gives 0.9604. For additive offsets or absolute labels follow the generator’s own rule.

**04  Refine**  
Bracket the best tile in smaller steps, such as 1%. Confirm with a normal roof and perimeter. If the entire set looks poor, revisit first layer, moisture, nozzle and flow ceiling.

> Do not force a single-wall thickness to equal the slicer’s nominal width. Bead shape, overlap and caliper pressure can bias the reading.

[Back to contents](#contents)

<a name="page-32"></a>

## 32 · Retraction after travel

Find the least retraction that clears the gap without starving the next line. Tune with the actual filament path and travel speed.

![Two-post test · match each height to its programmed retraction](images/retraction10.jpg)

![Two-post test · match each height to its programmed retraction](images/retraction11.jpg)

_Two-post test · match each height to its programmed retraction · OrcaSlicer wiki_

**01  Stabilize**  
Dry the material and set printing temperature first. Check for nozzle residue. Use your supported retraction preset and record wipe, lift and minimum travel distance.

**02  Sweep**  
Generate a narrow distance sweep around the default within the hotend limit. A direct-drive test might step by 0.1 mm. Keep speed fixed and ensure the moves actually trigger retraction.

**03  Judge**  
Inspect both posts for fine hairs, thicker branches and missing material immediately after each crossing. Find the first clean band with intact restarts. Check the band map before saving.

**04  Confirm**  
Try a part with many short travels. If needed, compare two supported retract speeds at the chosen distance. Stop for clicking or grinding. Restore any disabled travel features one at a time.

> A long Bowden profile can jam a short direct-drive system. Flexible filament often benefits from less retraction and a slower pull.

[Back to contents](#contents)

<a name="page-33"></a>

## 33 · Fit, clearance and holes

Specify what has to move, then measure a cooled sample. A sliding lid, a press fit and a print-in-place hinge need different tests.

**01  Define the gap**  
A 10.00 mm pin in a 10.40 mm bore has 0.40 mm diametral clearance, or 0.20 mm per side when centered. Label sketches with the convention you use.

**02  Make a ladder**  
For an ordinary 0.4 mm setup try 0.10, 0.20, 0.30 and 0.40 mm per side. Use the actual pin or rail geometry, build direction, wall count and seam placement. Label every slot.

**03  Measure**  
Cool parts, remove burrs and zero the calipers. Measure at several heights in X and Y, away from the base. Small bores are better checked against known pins. Repeat the winning pair.

**04  Diagnose**  
Only the bottom binds? Check flare. Holes tight with good outer dimensions? Try hole compensation. A horizontal hole with a drooping crown needs a shape or support change.

**05  Correct**  
For a round hole measuring 9.80 instead of 10.00 mm, trial an outward radial correction of 0.10 mm if the control uses radius. Confirm direction in preview and print again.

**06  Scale last**  
Compare short and long standards. A consistent proportional error after mechanical checks may justify material scaling. A fixed offset does not. Recheck fits after moisture conditioning.

> Print-in-place joints may fuse even when separate pieces slide. Test the assembled joint, including its vertical gap and first layer.

[Back to contents](#contents)

<a name="page-34"></a>

## 34 · Stronger parts by design

Sketch the load path from the point of contact to the mounting point. A stronger print often starts with one change in orientation.

**Shelf clip**  
Picture the clip bending open. Put its C-shaped outline flat on the bed if possible so continuous roads run around the bend. Round the inside of the C and inspect perimeters through the root.

**Beam**  
For a solid rectangular cross-section, bending stiffness scales with width × depth³ about the appropriate axis. Turn the deep dimension into the bend. A printed hollow beam also depends on skin and web design.

**Snap arm**  
Lengthen the compliant section and round the root to spread strain. Add a lead-in ramp and a travel stop. Test repeated opening on a short sample before printing the enclosure.

**Bolt boss**  
Use a broad base, a fillet and enough continuous walls around the hole. Add a washer seat. Preview the boss at the insertion depth to check for an unsupported thin ring.

**Horizontal bore**  
Replace the upper arc with two printable slopes meeting in a point when clearance permits. Keep the functional lower arc. A split housing can give a cleaner bearing seat.

**Large parts**  
Split at accessible, low-stress faces. Add alignment pins and a lap or keyed joint. Leave clearance for adhesive. Dry-fit and clamp a small trial before committing to the whole assembly.

> A corner fillet on the bottom edge can create a severe overhang. A chamfer there often prints cleaner while a large internal radius protects the root.

[Back to contents](#contents)

<a name="page-35"></a>

## 35 · Change filament or clear a jam

Start with the least invasive check. Use the manufacturer’s unload, purge and service procedures for the installed hotend.

![Inspect the feed path and identify the heatsink cooling hardware](images/2007_2.jpg)

![Inspect the feed path and identify the heatsink cooling hardware](images/2007_4.jpg)

_Inspect the feed path and identify the heatsink cooling hardware · Prusa Research_

**01  Trace**  
Check reel tangles, tubing bends and feeder debris. Stop repeated retries if the drive clicks. Use the approved unload cycle. Never yank cold filament through a solid plug.

**02  Reload**  
Secure the old end. Trim the new end as directed, straighten it and load through the normal path. For incompatible temperature ranges use an approved transition material or procedure.

**03  Verify**  
Purge safely into the waste area until flow is steady and the previous color is gone. A strand that curls slightly is inconclusive. Test a slow patch for missing lines.

**04  Escalate**  
If restricted, use a cold pull only on a compatible assembly with the specified material and temperatures. Follow model-specific instructions for nozzle replacement. Stop if wiring is buried or damaged.

> Some nozzle systems require hot tightening and others are changed cold. Identify the exact assembly before applying a wrench.

[Back to contents](#contents)

<a name="page-36"></a>

## 36 · Maintain a reliable printer

Use this as an inspection schedule. Follow the machine’s service intervals and approved products for lubrication, tension and replacement.

**Before printing**  
Check the plate underside and locating tabs, spool path, nozzle exterior and full travel envelope. Look for loose connectors, frayed insulation and plastic around the heater.

**Every spool**  
With the machine cool and isolated, inspect the drive gear for debris, tube ends for wear and fan intakes for dust. Check bed and toolhead play using the maker’s procedure.

**Periodically**  
Inspect belts for fraying and pulley alignment. Check cable strain relief at points of repeated flexing. Service rails, rods and screws only as specified. Some bushings must run dry.

**After abrasives**  
Look for a worn tip, changes in flat width and loss of detail on a reference part. Compare with a known-good nozzle. Check guides and drive teeth for accelerated wear.

**After service**  
Restore covers and guards, clear tools and verify sensors read plausibly. Run self-test and watch the initial heat, home and first layer. Stop for a new noise or unexpected movement.

**Keep on hand**  
A compatible spare nozzle or module, correct service tools, approved lubricant, lint-free wipes, flush cutters, eye protection and a known-good spool cover many interruptions.

> Log machine hours and what changed. A nozzle swap, slicer update and new spool on the same day make a sudden defect hard to trace.

[Back to contents](#contents)

<a name="page-37"></a>

## 37 · Finish, join and add hardware

Test the entire finishing sequence on a scrap printed with the same material and orientation. Keep a clean sample for comparison.

**Trim**  
Wear eye protection. Support the part close to the cut and snip supports into small pieces. Deburr away from fingers. A small CAD chamfer can eliminate repeated edge cleanup.

**Smooth**  
Start around 220 grit for obvious ridges, then 400 for refinement. Use light pressure to avoid softening. Control dust and collect debris. Avoid dry sanding fiber-filled prints at home.

**Paint**  
Clean and dry the surface. Mask threads and fits. Try a compatible plastic primer on scrap. Follow coating safety, ventilation and cure instructions. Keep solvent vapors away from heat and ignition.

**Bond**  
Match adhesive to polymer. Test a lap joint with the recommended preparation and cure. PP can need special treatment. A keyed joint helps alignment and spreads shear better than a narrow butt joint.

**Heat-set insert**  
Use the insert supplier’s pilot, taper and depth. Print a boss coupon. In a ventilated work area, use a temperature-controlled insertion tool, press straight without forcing, then let cool before threading.

**Captive nut**  
Allow clearance across flats and a route to insert the nut. Check that the screw length will not bottom out. For a paused print, test the pause command and keep metal fully below the next path.

> A pressed insert can displace enough plastic to swell a nearby wall. Section a spare boss to inspect the remaining material and bottom clearance.

[Back to contents](#contents)

<a name="page-38"></a>

## 38 · Save a long print

Prevent the expensive failures first. A small section can answer a question about fit, support access or finish in minutes.

**Material budget**  
Weigh the reel and subtract the empty spool mass. A 720 g reel with 245 g tare holds about 475 g. A 450 g estimate leaves only 25 g for estimation error and any uncounted purge.

**Crop a test**  
Cut out the hinge, socket or embossed text in a copy of the project. Keep orientation and nearby walls intact. Preserve the original height if testing cooling, wobble or tall supports.

**Anchor an ear**  
Place a one-layer disc just overlapping a troublesome corner. Check that it merges in preview and misses functional edges. Trim after cooling. Repeat with identical bed preparation.

**Plan the pause**  
Use a supported layer pause for a color change. Preview the first new-color layer, then test parking and resume on a short model. Purge clear of the part and remove loose strands safely.

**Lose one object**  
If the printer supports object exclusion and objects were labeled, cancel the failed object only when debris cannot interfere. A moving loose part or nozzle blob calls for stopping the job.

**Recover a section**  
If a tall part failed cleanly, measure the usable flat portion after removal. Cut the model at that height, print the remainder separately and join on a low-stress seam. Expect a visible line.

> Keep a small library of your own reference prints. A labeled fit ladder and a bridge sample are faster to consult than another full calibration run.

[Back to contents](#contents)

<a name="page-39"></a>

## 39 · How a filament printer works

Follow the plastic from spool to part. Each stage leaves a different signature when something goes wrong.

**Feed**  
The extruder grips solid filament. A direct drive sits near the hotend. A Bowden system pushes through a longer tube, which stores more elastic movement. Either can lose traction if spool drag rises.

**Melt**  
A heatsink and heat break keep the upstream path cool. The heater melts polymer near the nozzle. A temperature sensor measures the block or heater region. Fast-moving polymer may leave cooler than the setpoint suggests.

**Lay down**  
The tip squeezes a bead onto the previous surface. Adjacent roads overlap and hot polymer joins across the interface. A hot strand laid over empty space must reach support before it sags.

**Move**  
X and Y describe the layer plane. Z stacks the layers. Bed-moving and coupled-belt printers use different motor combinations to produce those same coordinates.

**Cool**  
A new road must stay hot enough to bond and cool soon enough to hold shape. Uneven contraction pulls at corners. Hot upper walls over a cold base can introduce stress long after the first layer.

**Interpret**  
A slicer converts surfaces to paths. Firmware schedules movement and heating. If a line is missing in preview, investigate geometry or slicing. If it exists only in preview, investigate delivery and motion.

> Fused filament fabrication (FFF) and fused deposition modeling (FDM) describe the same broad process in this guide.

[Back to contents](#contents)

<a name="page-40"></a>

## 40 · Translate slicer language

Names differ across PrusaSlicer, Cura, OrcaSlicer and related tools. Confirm units, scope and sign in the tooltip before copying a value.

**Perimeters**  
Walls or shells around each layer. Wall loops count paths. Wall thickness requests a distance. Top and bottom shells are solid skins. “External” usually refers to paths on exposed boundaries, including holes.

**Flow**  
Extrusion multiplier or flow ratio. A ratio of 0.98 corresponds to 98%. Maximum volumetric speed is a separate rate in mm³/s. Firmware flow overrides can multiply slicer corrections.

**Tram / mesh / Z**  
Tramming aligns the bed plane to XY travel. A mesh maps surface variation. Z offset defines a vertical reference correction. A tilted bed, a local bump and a uniformly wrong gap are different faults.

**Skirt / brim / raft**  
A skirt outlines the print without touching it. A brim attaches around the base to add grip. A raft builds a sacrificial platform underneath and changes bottom finish, time and material use.

**STL / STEP / 3MF**  
STL is a triangle mesh. STEP can carry precise CAD geometry into compatible tools. A 3MF project may include units, multiple parts and settings. Open unfamiliar projects cautiously and review overrides.

**Manifold**  
A solid should enclose a volume with no open seams or ambiguous intersections. Repair geometry, then inspect the sliced result. Automatic repair can close intentional openings.

> Machine profiles describe hardware, filament profiles describe the spool and process profiles describe the print. Check object and region overrides when a global edit seems to do nothing.

[Back to contents](#contents)

<a name="page-41"></a>

## 41 · Resin printing at home

Vat photopolymerization cures liquid resin with light. Choose it for fine detail only if you can manage the full chemical workflow, including contaminated waste.

**Before buying**  
Plan a dedicated ventilated area with spill containment, washable work surfaces and separate clean and dirty zones. Exclude children and pets. Read resin, cleaner and equipment safety guidance.

**Protect**  
Wear splash goggles, protective clothing and chemical-resistant gloves selected from the SDS for the resin and cleaner. Replace contaminated gloves promptly. Wash exposed skin with soap and water, never solvent.

**Prepare**  
Use a supported machine and resin profile. Orient to reduce abrupt changes in layer area. Support new islands and avoid suction cups. Hollow parts need drain and vent paths and access for washing and curing inside.

**Print**  
Inspect the vat and film as directed. Run a small exposure test for the resin, layer height and temperature. After a failure check for cured debris before the plate descends again.

**Wash and cure**  
Use the specified wash liquid, time and post-cure schedule. Keep flammable cleaners sealed away from ignition. Dry as required before curing. Reject sealed pockets of uncured resin.

**Waste**  
Keep uncured resin, wash water, solvent and contaminated wipes out of drains. Collect in compatible labeled containers and follow local hazardous-waste rules. Water-washable resin still contaminates the rinse.

> If liquid reaches eyes, flush immediately with clean water and seek urgent medical guidance per the SDS. Stop work for a spill beyond your training or equipment.

[Back to contents](#contents)

<a name="page-42"></a>

## 42 · Quick calculations

Use the same units throughout. These estimates help catch implausible slicer values before you commit a roll.

**Filament length**  
For round filament, area = π × diameter² ÷ 4. A 1.75 mm strand is about 2.405 mm². One meter therefore occupies about 2.405 cm³. At 1.24 g/cm³ that is roughly 2.98 g/m.

**Remaining length**  
Divide net grams by grams per meter. At 2.98 g/m, 150 g gives about 50 m. Use the density of the exact grade. Filled and foaming products can differ substantially.

**Project cost**  
Material = grams ÷ 1,000 × price per kg. A 180 g job at $24/kg costs $4.32 in plastic. Add purge, rejected parts and consumables if omitted from the estimate.

**Power**  
Measured average kW × hours × tariff. At 0.12 kW for 8 h and $0.25/kWh, energy costs $0.24. Heater nameplate wattage is a peak rating. Use a suitably rated meter for the average.

**Thickness**  
Required top layers = desired roof thickness ÷ layer height, rounded up. For 1.2 mm at 0.16 mm use eight layers. With variable height inspect actual skin depth in preview.

**Time**  
A saved job estimated at 6 h but taking 6 h 36 min has a factor of 1.10. Budget about 11 h for a similar 10 h estimate, then allow for preparation and cooling.

> Keep units on the label. Linear speed uses mm/s, acceleration uses mm/s² and melt throughput uses mm³/s.

[Back to contents](#contents)

## Sources and photo credits

- [08   First layer calibration · Fig. 8](https://help.prusa3d.com/article/first-layer-calibration-i3_112364)
- [10   Stringing and oozing · Fig. 10](https://help.prusa3d.com/article/stringing-and-oozing_1805)
- [09   Warping](https://help.prusa3d.com/article/warping_2011)
- [12   Layer shifting · Fig. 12](https://help.prusa3d.com/article/layer-shifting_2020)
- [11, 35   Under-extrusion · Figs. 11 and 35](https://help.prusa3d.com/article/under-extrusion_2007)
- [22–23   Infill patterns · Figs. 22 and 23](https://help.prusa3d.com/article/infill-patterns_177130)
- [13   Poor bridging · Fig. 13](https://help.prusa3d.com/article/poor-bridging_1802)
- [09   Elephant foot compensation · Fig. 9](https://help.prusa3d.com/article/elephant-foot-compensation_114487)
- [35   Clogged nozzle and hotend · model-specific example](https://help.prusa3d.com/article/clogged-nozzle-hotend-mk3s-mk2-5s_2008)
- [14, 31   Extrusion multiplier calibration · Figs. 14 and 31](https://help.prusa3d.com/article/extrusion-multiplier-calibration_2257)
- [16–20   Filament material guide and surface compatibility](https://help.prusa3d.com/materials)
- [19   Drying filament · product-specific temperature and time table](https://help.prusa3d.com/article/drying-filament_332086)
- [25   Support material](https://help.prusa3d.com/article/support-material_1698)
- [21   Layers and perimeters](https://help.prusa3d.com/article/layers-and-perimeters_1748)
- [05, 41   NIOSH · Approaches to Safe 3D Printing, 2024–103](https://www.cdc.gov/niosh/docs/2024-103/pdfs/2024-103.pdf)
- [41   Formlabs · material handling and safety resources](https://formlabs.com/safety/)
- [17, 32   Prusa · flexible materials](https://help.prusa3d.com/article/flexible-materials_2057)
- [17, 20   Prusa · PETG](https://help.prusa3d.com/article/petg_2059)
- [27–32   OrcaSlicer · calibration guide](https://github.com/OrcaSlicer/OrcaSlicer/wiki/calibration_guide)
- [28   OrcaSlicer · temperature · Fig. 28](https://github.com/OrcaSlicer/OrcaSlicer/wiki/temp_calib)
- [29   OrcaSlicer · volumetric speed · Fig. 29](https://github.com/OrcaSlicer/OrcaSlicer/wiki/volumetric_speed_calib)
- [30   OrcaSlicer · pressure advance · Fig. 30](https://github.com/OrcaSlicer/OrcaSlicer/wiki/pressure_advance_calib)
- [32   OrcaSlicer · retraction · Fig. 32](https://github.com/OrcaSlicer/OrcaSlicer/wiki/retraction_calib)
- [30   Klipper · pressure advance](https://www.klipper3d.org/Pressure_Advance.html)
- [12, 27   Klipper · resonance compensation](https://www.klipper3d.org/Resonance_Compensation.html)
- [24, 29   Ellis’ Print Tuning Guide · maximum flow](https://ellis3dp.com/Print-Tuning-Guide/articles/determining_max_volumetric_flow_rate.html)
