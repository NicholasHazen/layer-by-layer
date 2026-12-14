# Layer by Layer
**A maker’s desk reference · Edition 4**

[Find a task](WORKSHOP.md#p85) · [Match a failed print](ATLAS.md#photo-index) · [Browse A–Z](WORKSHOP.md#p128) · [Book research](BOOKS.md)

[![Printed enclosure and circuit board](workshop/case.jpg)](WORKSHOP.md#p87)

[128-page binder PDF](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Layer-by-Layer.pdf) · [Desk index](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Desk-index.pdf) · [Workshop supplement 85–128](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Workshop.pdf) · [Search offline](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Offline-reader.zip)

On iPhone, open the PDF in Safari and use Share → Save to Files. Tap the cover to open the task index. For local browser search, extract the offline ZIP and open index.html in a browser that runs local scripts.

Print US Letter, duplex, flip on the long edge. Punch the wide margin. Move the 85–86 sheet just behind the cover sheet and leave page 128 at the back. For an existing edition 3 binder print the 22-sheet supplement only.

| I want to… | Pages |
|---|---|
| [Fix a failed print](ATLAS.md#photo-index) | 3–15, 58–71 |
| [Choose material and tune my printer](#page-16) | 16–32 |
| [Translate slicer settings](ATLAS.md#slicer-dictionary) | 72–75 |
| [Check stresses and fit](ATLAS.md#engineering) | 76–79 |
| [Check a specific machine](ATLAS.md#machine-guides) | 80–83 |
| [Design a part and save print time](WORKSHOP.md#p87) | 87–94 |
| [Wire, program and diagnose](WORKSHOP.md#p95) | 95–106 |
| [Use shop tools and materials](WORKSHOP.md#p107) | 107–116 |
| [Try a master study](WORKSHOP.md#p117) | 117–124 |
| [Build a desk beacon](WORKSHOP.md#p125) | 125–126 |

[Project kit](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Workshop-kit.zip) · [Editable CAD, models and Arduino sketch](kit) · [Printable tests](tests) · [Fillable logs](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Workshop-Logs.pdf) · [Photo supplement 57–84](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Photo-Atlas.pdf)

### Print troubleshooting

[![Shifted layers](photos/110.jpg)](ATLAS.md#f07) | [![Stringing](photos/23.jpg)](ATLAS.md#f13) | [![Porous walls](photos/38.jpg)](ATLAS.md#f16)
---|---|---
[Layer shift](ATLAS.md#f07) | [Stringing](ATLAS.md#f13) | [Under-extrusion](ATLAS.md#f16)

Photos by Lithanium, Fredo Corleone and Tinkerman255 · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [Credits and original posts](ATLAS.md)

[Choose filament](#page-16) · [Compare infill](#page-22) · [Calibrate](#page-27) · [Check a fit](#page-51) · [Edition 2.1 editorial review](EDITORIAL-REVIEW.md)

## Contents

### Find the fault
- [04 · Match the print](#page-4)
- [05 · What failed first?](#page-5)
### Prepare a print
- [06 · From file to first layer](#page-6)
- [07 · Choose a starting profile](#page-7)
### Fix a defect
- [08 · Read the first layer](#page-8)
- [09 · Corners lift or the base flares](#page-9)
- [10 · Strings, seams and zits](#page-10)
- [11 · Thin walls and missing lines](#page-11)
- [12 · Layer shifts and ringing](#page-12)
- [13 · Bridges and curled edges](#page-13)
- [14 · Holes and ridges on top](#page-14)
- [15 · Weak parts and split layers](#page-15)
### Choose a material
- [16 · Which filament fits the job?](#page-16)
- [17 · Nozzle and bed temperatures](#page-17)
- [18 · Engineering and specialty spools](#page-18)
- [19 · Dry, store and recover a spool](#page-19)
- [20 · Plate compatibility and release](#page-20)
### Set up the slicer
- [21 · Walls, skins and detail](#page-21)
- [22 · Infill pattern atlas](#page-22)
- [23 · Specialized infill patterns](#page-23)
- [24 · Speed, heat and throughput](#page-24)
- [25 · Supports that come away](#page-25)
- [26 · Travel, retraction and seams](#page-26)
### Calibrate
- [27 · Which test comes next?](#page-27)
- [28 · Temperature tower](#page-28)
- [29 · Find the flow ceiling](#page-29)
- [30 · Bulging corners at speed](#page-30)
- [31 · Flow ratio by solid patches](#page-31)
- [32 · Retraction after travel](#page-32)
### Make and maintain
- [33 · Fit, clearance and holes](#page-33)
- [34 · Stronger parts by design](#page-34)
- [35 · Change filament or clear a jam](#page-35)
- [36 · Maintain a reliable printer](#page-36)
- [37 · Finish, join and add hardware](#page-37)
- [38 · Can I save a long print?](#page-38)
### Look it up
- [39 · How a filament printer works](#page-39)
- [40 · Translate slicer language](#page-40)
- [41 · Resin printing at home](#page-41)
- [42 · Quick calculations](#page-42)
### Section studies
- [44 · Inside a printed wall](#page-44)
- [45 · Why a roof falls in](#page-45)
- [46 · Shift or echo?](#page-46)
- [47 · Test an echo](#page-47)
- [48 · What the first pass leaves](#page-48)
- [49 · Map the build plate](#page-49)
- [50 · A pin through a bore](#page-50)
- [51 · A fit ladder you can keep](#page-51)

<a name="page-4"></a>

## 04 · Match the print

Choose the closest surface or outline. Follow its page number to tell similar defects apart.

[![First-layer gaps](images/112364_2.jpg)](#page-8)  
[First-layer gaps · 8](#page-8)

[![Corner lifting](images/warp.jpg)](#page-9)  
[Corner lifting · 9](#page-9)

[![Stringing](images/1805_0.jpg)](#page-10)  
[Stringing · 10](#page-10)

[![Under-extrusion](images/2007_0.jpg)](#page-11)  
[Under-extrusion · 11](#page-11)

[![Layer shift](images/shift.jpg)](#page-12)  
[Layer shift · 12](#page-12)

[![Bridge sag](images/1802_0.jpg)](#page-13)  
[Bridge sag · 13](#page-13)

[![Uneven flow](images/2257_0.jpg)](#page-31)  
[Uneven flow · 31](#page-31)

[![Ringing](images/echo.jpg)](#page-46)  
[Ringing · 46](#page-46)

**Loose parallel roads**  
If strands separate when you lift the patch, check the nozzle gap on page 8.

**Tilted base**  
If the first layer was sound and a corner lifted later, check shrinkage on page 9.

**Threads in space**  
Compare the paths of the hairs with travel moves on page 10.

**Porous walls**  
Check whether the gaps start only on the fastest lines on page 11.

**Displaced layers**  
Follow one edge from bottom to top. A lasting step points to page 12.

**Sagging span**  
Look for loops underneath the first crossing on page 13.

> If two faults appear together, find the lowest damaged layer. Diagnose that one first.

[Contents](#contents)

<a name="page-5"></a>

## 05 · What failed first?

A nest of filament hides the useful evidence. Find the last good layer, then compare the layer above it with the sliced preview.

**The base moved**  
Look for an intact model under the loose strands. If the whole base came free, inspect the underside for separated lines or a single lifted edge. Check contact on 08 and shrinkage on 09.

**The base stayed put**  
Scrub to the first stray line. Does a new island appear with nothing underneath? Rotate the part or paint support there. If the slicer shows support, look for a broken tower on the plate.

**Plastic coats the tip**  
Cancel before the blob reaches the wires. Once cool, look for a missing first layer stuck to the underside. Plastic emerging above the heater block suggests a leak. Do not pull on buried leads.

**It fails at one height**  
Compare the first bad layer on two prints. If the same feature fails after you rotate the model, inspect its toolpaths. At a fixed machine height across different parts, check Z travel and cable clearance.

**It fails after an hour**  
If different models stop feeding after similar elapsed time, inspect the heatsink fan, enclosure temperature and spool drag. A fault that clears after cooling suggests heat creep.

**One object failed**  
If object exclusion is available and the debris is clear of travel, skip that object. Cancel the job when a loose part can catch the nozzle or wipe out the neighboring models.

> Before clearing the plate, take one photo at bed height and one from above. Mark the front of the bed in the photo so you can map the failure back to the preview.

[08 Read the first layer](#page-8) · [11 Thin walls and missing lines](#page-11) · [38 Can I save a long print?](#page-38)

[Contents](#contents)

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

[07 Choose a starting profile](#page-7) · [21 Walls, skins and detail](#page-21) · [25 Supports that come away](#page-25)

[Contents](#contents)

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

[17 Nozzle and bed temperatures](#page-17) · [24 Speed, heat and throughput](#page-24) · [27 Which test comes next?](#page-27)

[Contents](#contents)

<a name="page-8"></a>

## 08 · Read the first layer

Peel a cooled single-layer patch and hold it up to light. Compare individual roads, then compare the center with all four corners.

<img src="images/112364_2.jpg" width="12%" alt="Left to right · excessive gap, fused roads, nozzle too close"> 

_Left to right · excessive gap, fused roads, nozzle too close · Prusa Research_

**Round strands**  
Loose parallel threads with daylight between them suggest too much gap. Check plate seating and extrusion first. On an adjustable machine, move the nozzle physically closer in the smallest supported step.

**Rough ridges**  
Translucent streaks, plowed furrows or a clicking feeder suggest too little gap. Stop if the tip scrapes. Increase the gap slightly. Confirm the direction in the manual.

**One bad zone**  
Wash the approved surface, check underneath for debris, reseat and run the normal mesh routine at working temperature. A global offset shifts every zone together.

**Prove it**  
Print five patches one layer tall. Each should lift intact after cooling, without deep grooves. For automatic contact probing, clean the tip as directed before probing.

> A good patch that later curls points to shrinkage or loss of adhesion during the build. Check the next page.

[09 Corners lift or the base flares](#page-9) · [20 Plate compatibility and release](#page-20) · [49 Map the build plate](#page-49)

[Contents](#contents)

<a name="page-9"></a>

## 09 · Corners lift or the base flares

Sight along a straightedge. A curved bottom suggests shrinkage. A flat bottom with a projecting lip suggests elephant’s foot.

<img src="images/warp.jpg" width="12%" alt="The right corner curls upward. A flared base stays flat."> 

_The right corner curls upward. A flared base stays flat. · Illustration_

**Loose immediately**  
Check the plate side, surface preparation and first layer. Confirm bed temperature for that exact plate and polymer. Keep fingers off the print area after cleaning.

**Lifts later**  
Upper layers contract and pull the edges up. Reduce drafts, keep ventilation effective and use an approved enclosure for materials that need one. Avoid overheating PLA feed parts.

**Anchor corners**  
Try a 5 mm brim or add thin removable discs at sharp corners. Inspect the brim gap in preview. Round corners or split a wide slab if it still bows.

**Flat but wide**  
Check the gap first. If a cooled 20.00 mm block measures 20.30 at the base only, try up to 0.15 mm inward compensation per side. Verify the slicer’s sign and small features.

> A brim can hold the edges while stress builds. Check flatness again after the part comes off the plate.

[08 Read the first layer](#page-8) · [20 Plate compatibility and release](#page-20) · [33 Fit, clearance and holes](#page-33)

[Contents](#contents)

<a name="page-10"></a>

## 10 · Strings, seams and zits

Use the travel and seam overlays. A hair follows a move through air. A seam marks where a perimeter starts or ends.

<img src="images/1805_0.jpg" width="7%" alt="Fine strands between posts and thicker deposits around an opening"> <img src="images/1805_1.jpg" width="7%" alt="Fine strands between posts and thicker deposits around an opening"> 

_Fine strands between posts and thicker deposits around an opening · Prusa Research_

**Fine webs**  
Compare a dry sample. Both cold and hot bands can string. Test nearby temperatures in 5 °C steps within the spool range. Choose a clean band that still bonds well before tuning retraction.

**Little branches**  
Material can collect on the nozzle and wipe off repeatedly. Check for stuck plastic and overfilled top surfaces. A leak above the nozzle needs service before tuning.

**Vertical scar**  
Match dots to perimeter starts. Align the seam on a rear edge or paint its location. Random placement spreads dots over the entire surface. A circle has no corner to hide them.

**Scattered bumps**  
Inspect random seams, wet filament and pauses at detailed curves. If bumps line up with pauses, compare a simpler mesh and a supported local storage path.

> A void just after travel suggests a poor restart. Undo extra retraction and check pressure advance before adding prime volume.

[19 Dry, store and recover a spool](#page-19) · [26 Travel, retraction and seams](#page-26) · [32 Retraction after travel](#page-32)

[Contents](#contents)

<a name="page-11"></a>

## 11 · Thin walls and missing lines

Find out whether the printer is short of plastic everywhere, only at speed, or only after it has been running for a while.

<img src="images/2007_0.jpg" width="16%" alt="Compare the broken texture at left with the continuous wall at right"> 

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

[19 Dry, store and recover a spool](#page-19) · [29 Find the flow ceiling](#page-29) · [35 Change filament or clear a jam](#page-35)

[Contents](#contents)

<a name="page-12"></a>

## 12 · Layer shifts and ringing

Follow the outline above the defect. A shift moves the whole outline. Ringing leaves fading echoes beside a sharp feature.

<img src="images/shift.jpg" width="10%" alt="The upper walls step sideways together. Compare ringing on 46."> 

_The upper walls step sideways together. Compare ringing on 46. · Illustration_

**One step**  
Check whether the print slipped. If still bonded, look for impact marks, curled edges, trapped cables or a spool snag. Record which way the upper section moved.

**Many steps**  
With power isolated, inspect belts, pulley fastening and travel clearance using the service guide. On coupled axes, a sideways error need not identify a single motor.

**Fading ripples**  
Check frame and bed stability, loose hardware and belt condition. Repeat with lower external-wall acceleration. Tune input shaping only after the hardware is sound.

**Even bands**  
Measure vertical pitch. Compare two different shapes. A repeat at the same Z interval suggests Z motion or cyclic extrusion. Bands at changing cross-sections suggest speed or cooling changes.

> Never tighten belts by guesswork. Excess tension loads bearings and can introduce new motion errors.

[36 Maintain a reliable printer](#page-36) · [46 Shift or echo?](#page-46) · [47 Test an echo](#page-47)

[Contents](#contents)

<a name="page-13"></a>

## 13 · Bridges and curled edges

A bridge lands at both ends. An overhang projects past the layer below it. The remedies differ.

<img src="images/1802_0.jpg" width="16%" alt="Loose strands below a span indicate that the first crossing sagged"> 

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

[24 Speed, heat and throughput](#page-24) · [25 Supports that come away](#page-25) · [45 Why a roof falls in](#page-45)

[Contents](#contents)

<a name="page-14"></a>

## 14 · Holes and ridges on top

Inspect the first solid layer over sparse fill, then the final skin. They answer different questions.

<img src="images/2257_0.jpg" width="16%" alt="Top surfaces · too little material, balanced flow and excess material"> 

_Top surfaces · too little material, balanced flow and excess material · Prusa Research_

**Pillowing**  
Raised bubbles or holes over infill cells suggest a sagging first roof layer. Increase roof thickness by 0.2–0.4 mm or reduce cell span. Check cooling before raising flow.

**Parallel gaps**  
Gaps across a solid test tile point toward flow. A slit only along the boundary calls for a preview of wall overlap. Check which setting affects the top skin. Excess overlap raises a rim.

**Rough ridges**  
Check for extra flow on a solid test tile away from edges. If only the first few layers look rough, inspect first-layer compression. Let several layers separate the test from the bed.

**Long scratches**  
Match scars to travel. Resolve high spots first. Route travel within infill or try modest lift if supported. Lift adds motion and can increase stringing.

> Use ironing for a final cosmetic pass on a sound roof. It cannot span holes and may pile material at edges.

[21 Walls, skins and detail](#page-21) · [31 Flow ratio by solid patches](#page-31) · [45 Why a roof falls in](#page-45)

[Contents](#contents)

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

[16 Which filament fits the job?](#page-16) · [24 Speed, heat and throughput](#page-24) · [34 Stronger parts by design](#page-34)

[Contents](#contents)

<a name="page-16"></a>

## 16 · Which filament fits the job?

Start with the worst day in the part’s life. Sun, a warm car, a constant pull or repeated flexing can change the choice.

<img src="images/reels.jpg" width="10%" alt="Filament selection"> 

_Filament selection · Illustration_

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

[17 Nozzle and bed temperatures](#page-17) · [18 Engineering and specialty spools](#page-18) · [19 Dry, store and recover a spool](#page-19)

[Contents](#contents)

<a name="page-17"></a>

## 17 · Nozzle and bed temperatures

Prusa examples in °C. Nozzle / bed. Arrows show first layer to later layers. Use the preset for your own printer, sheet and spool.

**PLA   215 → 210 / 60**  
Stiff, crisp and easy to bridge. Prusa favors satin or smooth PEI. Use strong cooling after the first layers. If a long print stops feeding in a warm chamber, check heat creep on 11.

**PLA+ and silk**  
“Plus” has no fixed recipe. Silk emphasizes curves and seams but can have poor layer strength. Use the label’s range and compare gloss at one steady external-wall speed.

**PETG   230 → 240 / 85 → 90**  
Tougher and more compliant than typical PLA. Prusa favors textured or satin sheets. A smooth PEI coating can tear. Compare moderate cooling against layer strength.

**TPU / flex   230–245 / 60–75**  
Select by hardness, brand and part size. Try a flex preset near 20 mm/s. Check the feeder and use the specified release layer.

**ABS   255 / 100**  
Prusa’s bed example varies from 80 to 110 °C with size. ABS shrinks and emits styrene. Use an approved enclosure and effective source exhaust. Check separator requirements.

**ASA   260 / 105 → 110**  
Weather-resistant grades suit sunlight. Use the same emission controls as for ABS. Prusa specifies glue on its smooth or powder-coated PEI. Let the part cool gradually.

> Check the continuous limits of the hotend, liner and bed. If the profile exceeds a limit, change the material or equipment. HEPA alone cannot remove vapors.

[18 Engineering and specialty spools](#page-18) · [19 Dry, store and recover a spool](#page-19) · [20 Plate compatibility and release](#page-20)

[Contents](#contents)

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

[19 Dry, store and recover a spool](#page-19) · [35 Change filament or clear a jam](#page-35) · [36 Maintain a reliable printer](#page-36)

[Contents](#contents)

<a name="page-19"></a>

## 19 · Dry, store and recover a spool

Popping, bubbles, foam, fuzz and rough walls are clues. Compare a known-dry sample using the same file before changing the profile.

**01  Identify**  
Read the grade’s drying instructions. Check spool, adhesive, tag and dryer limits. Secure the free end before releasing it. Never use a food oven or microwave.

**02  Dry**  
Use a regulated filament dryer with moisture removal. Confirm actual temperature. Follow the grade-specific time and heat. Excess heat can fuse adjacent turns or deform a cardboard reel.

**Examples**  
Prusa lists 45 °C for 6 h for its PLA/rPLA, 55 °C for 6 h for PETG and 60 °C for 4–6 h for TPU. These examples apply to the listed products. Check the current table for your spool.

**03  Feed**  
For moisture-sensitive filament, print directly from a compatible dry box. Route the outlet so the feeder pulls without kinks. Check for drag at both ends of carriage travel.

**04  Store**  
Seal cooled filament with refreshed desiccant and a humidity indicator. Label the date, profile and remaining mass. Box humidity measures the air. It cannot certify a dry filament core.

**05  Verify**  
Repeat the same small feature and compare hiss, surface and strand continuity. If unchanged, inspect the nozzle, feeder and travel settings. Repeated heat cycles may age material.

> Storage keeps a dry spool dry. If your test still pops after drying, check the dryer’s actual temperature and moisture removal before adding more hours.

[10 Strings, seams and zits](#page-10) · [11 Thin walls and missing lines](#page-11) · [17 Nozzle and bed temperatures](#page-17)

[Contents](#contents)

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

[08 Read the first layer](#page-8) · [09 Corners lift or the base flares](#page-9) · [17 Nozzle and bed temperatures](#page-17)

[Contents](#contents)

<a name="page-21"></a>

## 21 · Walls, skins and detail

Read the sliced cross-section. Perimeters carry the outside of a beam, sparse fill supports its skins and solid layers close the ends.

<img src="images/shell.jpg" width="10%" alt="Roof, walls and infill"> 

_Roof, walls and infill · Illustration_

**Layer height**  
Smaller steps smooth slopes and improve overhang overlap. They add passes and may reveal more heat buildup. Try 0.12–0.28 mm with a 0.4 mm nozzle. Prusa advises staying below 80% of bore diameter. Follow your profile’s limit.

**Line width**  
A wider road can close a gap or thicken a wall in fewer passes. It increases melt demand. Narrower paths can preserve detail until inconsistent extrusion sets a practical limit.

**Wall count**  
Three 0.45 mm paths suggest about 1.35 mm per side. Overlap and variable width change the result. Preview a narrow rib to see whether it becomes continuous walls or a gap-filled sliver.

**Top and bottom**  
Compute thickness from actual layers. Five at 0.20 mm give 1 mm. At 0.12 mm use nine to reach at least 1 mm. Check minimum thickness settings when using adaptive layers.

**Wall order**  
Inner first gives outer roads support on slopes. Outer first can improve some dimensions but may leave overhangs poorly supported. Run a mating-feature coupon before switching.

**Small text**  
Finer layers smooth slopes. For lettering on a flat lid, XY detail depends on path width. Try 0.9 mm strokes for a 0.45 mm line. If counters close in preview, enlarge them or try a finer nozzle.

> For a faster print, compare estimated time after each change. A shorter wall path can save more time than halving an already sparse infill.

[14 Holes and ridges on top](#page-14) · [24 Speed, heat and throughput](#page-24) · [44 Inside a printed wall](#page-44)

[Contents](#contents)

<a name="page-22"></a>

## 22 · Infill pattern atlas

Compare equal parts at the same wall count. Density is a slicer target. Pattern, clipping and local solids change actual mass.

<img src="images/177130_0.jpg" width="2%" alt="PrusaSlicer previews · gyroid, cubic, rectilinear and grid"> <img src="images/177130_1.jpg" width="2%" alt="PrusaSlicer previews · gyroid, cubic, rectilinear and grid"> <img src="images/177130_4.jpg" width="2%" alt="PrusaSlicer previews · gyroid, cubic, rectilinear and grid"> <img src="images/177130_6.jpg" width="2%" alt="PrusaSlicer previews · gyroid, cubic, rectilinear and grid"> 

_PrusaSlicer previews · gyroid, cubic, rectilinear and grid · Prusa Research_

**Gyroid**  
Curving channels change with height without same-layer crossings. Good general choice for mixed directions and flexible parts. Fine curves can limit speed on motion-constrained machines.

**Cubic**  
A three-dimensional lattice distributes support. PrusaSlicer’s cubic crosses itself within a layer. If the tip taps the intersections, compare gyroid at similar mass.

**Rectilinear**  
Parallel lines rotate 90° each layer in PrusaSlicer. No same-layer crossings. At equal mass the lines can be closer than grid. Check that the first roof crosses them.

**Grid**  
Two directions on each layer. The nozzle revisits each crossing and can catch on buildup. For repeated tapping over fill, compare rectilinear and check for curled edges.

> For a fair comparison, match sliced grams and load direction. A 20% label on two patterns does not guarantee equal strength.

[21 Walls, skins and detail](#page-21) · [23 Specialized infill patterns](#page-23) · [44 Inside a printed wall](#page-44)

[Contents](#contents)

<a name="page-23"></a>

## 23 · Specialized infill patterns

Choose the job of the interior before choosing a pattern. Some interiors exist mainly to carry the next layer.

<img src="images/177130_3.jpg" width="3%" alt="Support cubic, lightning and concentric"> <img src="images/177130_17.jpg" width="3%" alt="Support cubic, lightning and concentric"> <img src="images/177130_11.jpg" width="3%" alt="Support cubic, lightning and concentric"> 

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
PrusaSlicer triangles cross in three directions. Honeycomb avoids crossings but can take longer. Compare sliced mass and time. Check for sparse fill inside thin panels before changing pattern.

**Local solids**  
Add a modifier around a bolt boss, increase local walls or fill, then scrub across the transition. For solid areas use the slicer’s supported solid pattern. Excess flow has nowhere to escape.

> Slice a bracket with two walls and 40% fill, then four walls and 20%. Compare mass, time and a section through the root before printing either.

[22 Infill pattern atlas](#page-22) · [34 Stronger parts by design](#page-34) · [45 Why a roof falls in](#page-45)

[Contents](#contents)

<a name="page-24"></a>

## 24 · Speed, heat and throughput

The number beside “print speed” is a request. Short paths, cooling limits and the hotend can all keep the printer below it.

**Melt demand**  
Approximate flow Q in mm³/s = line width × layer height × speed. At 0.45 × 0.20 × 100 the demand is 9 mm³/s. Rounded bead geometry changes the exact value.

**Speed ceiling**  
At a 12 mm³/s limit, 12 ÷ (0.45 × 0.20) gives roughly 133 mm/s. PrusaSlicer models rounded edges, so its preview can show a higher speed. Use preview to check the actual limit.

**Acceleration**  
Higher acceleration helps on short segments but adds vibration and can cause missed motion. Reduce it on visible walls if corners echo. Respect firmware limits.

**Temperature**  
More heat can aid high flow and bonding. It can also increase ooze, sag and degradation. Confirm the chosen setting at production speed.

**Cooling**  
Part cooling freezes small details and bridges. Too much can weaken bonds or lift corners. Minimum layer time can slow tiny sections. A heatsink fan protects the cold side of the hotend.

**Surface finish**  
Gloss bands often follow a change in external speed or layer time. Compare preview colors at the band. Try a consistent outer speed that the entire perimeter can reach.

> Flow ratio changes the dose. A flow cap slows the path. In PrusaSlicer check both print and filament profiles. The lower active cap wins.

[28 Temperature tower](#page-28) · [29 Find the flow ceiling](#page-29) · [30 Bulging corners at speed](#page-30)

[Contents](#contents)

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
For 0.20 mm layers, PrusaSlicer suggests a 0.10–0.15 mm top gap. OrcaSlicer rounds to layer multiples unless independent support height is on. Inspect the sliced gap before testing.

**05  Interface**  
Try two or three dense interface layers under a shelf. Increase the top gap if welded, decrease if sagging. A support standing on the part uses a bottom gap. For side scars, check XY distance.

**06  Remove**  
Cool fully, use eye protection and break away small sections from the outside. Brace thin features. Record which contact snapped cleanly and which needed excessive force.

> For same-material supports, avoid zero top gap. Test a cropped underside in the final orientation. Verify that you can actually reach and remove the support.

[13 Bridges and curled edges](#page-13) · [21 Walls, skins and detail](#page-21) · [45 Why a roof falls in](#page-45)

[Contents](#contents)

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

[10 Strings, seams and zits](#page-10) · [30 Bulging corners at speed](#page-30) · [32 Retraction after travel](#page-32)

[Contents](#contents)

<a name="page-27"></a>

## 27 · Which test comes next?

Keep the stock profile intact. Clone it for one machine, nozzle and material combination. Change one variable, print a control and label both samples immediately.

**New printer**  
Run self-test and alignment, then a known part. Orca’s filament sequence assumes correct feed calibration. A plastic cube alone cannot diagnose X/Y travel. Check mechanics before firmware.

**New filament**  
Start with dry material. Check temperature, maximum flow, pressure advance if supported, then flow ratio and retraction. Repeat advance if the ratio changes substantially. Keep slower tests below the flow ceiling.

**Nozzle change**  
Confirm nozzle type and diameter in machine and slicer. Check installation, probe clearance and first layer. Revisit flow capacity and pressure response even at the same bore if nozzle material changes.

**Mechanical work**  
Check safe travel and run the maker’s homing and leveling sequence. Repeat vibration tuning after changes to moving mass or belts. Recheck a known part before touching filament settings.

**Automatic modes**  
Find out whether startup calibration overwrites manual values. Use a single supported method during the test. Restore normal settings afterward and verify which result persists through restart.

**Release test**  
In OrcaSlicer start a new project to exit calibration mode. Reload the saved preset and print a small part with a hole, flat top and bridge. Repeat and save both results with the slicer version.

> If yesterday’s file suddenly fails on the same spool, check hardware, moisture, plate condition and changed defaults before recalibrating everything.

[28 Temperature tower](#page-28) · [29 Find the flow ceiling](#page-29) · [30 Bulging corners at speed](#page-30)

[Contents](#contents)

<a name="page-28"></a>

## 28 · Temperature tower

Use a tower with a bridge, an overhang, two separated features and readable bands. A model by itself cannot command heat changes.

<img src="images/temp8.jpg" width="8%" alt="Check the temperature preview against the physical bands"> <img src="images/temp10.jpg" width="8%" alt="Check the temperature preview against the physical bands"> 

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

[19 Dry, store and recover a spool](#page-19) · [29 Find the flow ceiling](#page-29) · [31 Flow ratio by solid patches](#page-31)

[Contents](#contents)

<a name="page-29"></a>

## 29 · Find the flow ceiling

Find a sustainable rate for one nozzle, material and temperature. A successful short burst may still fail in a long wall.

<img src="images/volumetric_speed10.jpg" width="2%" alt="Flow ramp in preview and a measured test wall"> <img src="images/volumetric_speed8.jpg" width="2%" alt="Flow ramp in preview and a measured test wall"> 

_Flow ramp in preview and a measured test wall · OrcaSlicer wiki_

**01  Generate**  
Start below the known stable rate. Set a conservative end within machine limits. Use the generator’s specified ramp and note whether height starts above a base. Check preview for a real increase.

**02  Watch**  
Mark the first sheen change and the first deformed curve separately. Stop for clicking or missing lines. Use deformation to bound general flow. For appearance, stay below the sheen change on outer walls.

**03  Calculate**  
For a linear ramp only, start + height above ramp origin × rate per mm. At 5 mm³/s plus 0.5 mm³/s per mm over 16 mm, the suspect point is 13 mm³/s.

**04  Validate**  
Start 10–20% below first distortion. For 13 mm³/s, try 10.4–11.7 mm³/s. Compare a long wall against a slow control for gaps and bonding. Reduce again if weak.

> Check the flow preview at the measured height. If the ramp flattened early, it did not test the higher rates. A clean last band only proves that tested rate.

[11 Thin walls and missing lines](#page-11) · [24 Speed, heat and throughput](#page-24) · [30 Bulging corners at speed](#page-30)

[Contents](#contents)

<a name="page-30"></a>

## 30 · Bulging corners at speed

Pressure builds as extrusion accelerates and persists when it slows. Firmware can compensate for the delay. Use a generator made for your firmware.

<img src="images/pressure_advance10.jpg" width="2%" alt="Corner tower · measure from the test origin specified by the generator"> <img src="images/pressure_advance12.jpg" width="2%" alt="Corner tower · measure from the test origin specified by the generator"> 

_Corner tower · measure from the test origin specified by the generator · OrcaSlicer wiki_

**01  Prepare**  
Check motion first. Use dry material, a verified temperature and a rate below the flow cap. Select the correct firmware and feed system. Avoid an automatic routine overriding the test.

**02  Print**  
Use a supported line, pattern or tower test. Confirm the parameter changes across the sample. Examine the speed transitions. Ignore the seam and the first-layer flare.

**03  Read**  
Too little compensation often leaves swollen corners. Too much can thin the approach or leave breaks. Pick the smoothest continuous corner. If tied, try the lower setting.

**04  Save**  
Linear tower example only. Start 0 plus 8 mm × 0.002 per mm gives 0.016. Use your own factor. For line tests read the label. Save in one place and repeat at normal acceleration.

> Klipper PA, Marlin Linear Advance K and vendor flow dynamics can use different scales. Never transfer a number blindly between them.

[12 Layer shifts and ringing](#page-12) · [26 Travel, retraction and seams](#page-26) · [31 Flow ratio by solid patches](#page-31)

[Contents](#contents)

<a name="page-31"></a>

## 31 · Flow ratio by solid patches

Tune steady extrusion after first-layer and feed checks. Inspect the center of the top skin under low, sideways light.

<img src="images/2257_4.jpg" width="7%" alt="Look across the central roads, away from perimeter buildup"> <img src="images/2257_5.jpg" width="7%" alt="Look across the central roads, away from perimeter buildup"> 

_Look across the central roads, away from perimeter buildup · Prusa Research_

**01  Prepare**  
Use the slicer’s flow test or shallow solid tiles with several layers. Turn ironing off. Keep speed, top pattern, width and temperature constant. Mark each tile’s value on its back.

**02  Compare**  
Try the existing value and small changes on either side. Visible open grooves suggest too little. Raised ridges that catch a fingernail suggest too much. Select an even, closed center.

**03  Convert**  
Orca YOLO adds a signed offset. At 0.95, a −0.02 tile gives 0.93. Legacy two-pass labels are percentages. At 0.95, a −2% tile gives 0.95 × 0.98 = 0.931. Check the test name first.

**04  Refine**  
Bracket the best tile in smaller steps, such as 1%. Confirm with a normal roof and perimeter. If the entire set looks poor, revisit first layer, moisture, nozzle and flow ceiling.

> Do not force a single-wall thickness to equal the slicer’s nominal width. Bead shape, overlap and caliper pressure can bias the reading.

[14 Holes and ridges on top](#page-14) · [29 Find the flow ceiling](#page-29) · [32 Retraction after travel](#page-32)

[Contents](#contents)

<a name="page-32"></a>

## 32 · Retraction after travel

Find the least retraction that clears the gap without starving the next line. Tune with the actual filament path and travel speed.

<img src="images/retraction10.jpg" width="3%" alt="Two-post test · match each height to its programmed retraction"> <img src="images/retraction11.jpg" width="3%" alt="Two-post test · match each height to its programmed retraction"> 

_Two-post test · match each height to its programmed retraction · OrcaSlicer wiki_

**01  Stabilize**  
Dry the material and set printing temperature first. Check for nozzle residue. Use your supported retraction preset and record wipe, lift and minimum travel distance.

**02  Sweep**  
Generate a narrow distance sweep around the default within the hotend limit. A direct-drive test might step by 0.1 mm. Keep speed fixed and ensure the moves actually trigger retraction.

**03  Judge**  
Choose the shortest clean setting with intact restarts. In OrcaSlicer find Calib_Retraction_tower at that height in G-code preview. A single retract move may omit filament pulled back before wiping.

**04  Confirm**  
Try a part with many short travels. If needed, compare two supported retract speeds at the chosen distance. Stop for clicking or grinding. Restore any disabled travel features one at a time.

> A long Bowden profile can jam a short direct-drive system. Flexible filament often benefits from less retraction and a slower pull.

[10 Strings, seams and zits](#page-10) · [19 Dry, store and recover a spool](#page-19) · [26 Travel, retraction and seams](#page-26)

[Contents](#contents)

<a name="page-33"></a>

## 33 · Fit, clearance and holes

Specify what has to move, then measure a cooled sample. A sliding lid, a press fit and a print-in-place hinge need different tests.

<img src="images/bore.jpg" width="12%" alt="Pin clearance"> 

_Pin clearance · Illustration_

**01  Define the gap**  
A 10.00 mm pin in a 10.40 mm bore has 0.40 mm diametral clearance, or 0.20 mm per side when centered. Label sketches with the convention you use.

**02  Make a ladder**  
For an ordinary 0.4 mm setup try 0.10, 0.20, 0.30 and 0.40 mm per side. Use the actual pin or rail geometry, build direction, wall count and seam placement. Label every slot.

**03  Measure**  
Cool parts, remove burrs and zero the calipers. Measure at several heights in X and Y, away from the base. Small bores are better checked against known pins. Repeat the winning pair.

**04  Diagnose**  
Only the bottom binds? Check flare. Holes tight with good outer dimensions? Try hole compensation. A horizontal hole with a drooping crown needs a shape or support change.

**05  Correct**  
If a circular hole reads 9.80 instead of 10.00 mm, test +0.10 mm radial X-Y hole compensation in OrcaSlicer. Positive contour compensation enlarges the outside. Check the next coupon before combining them.

**06  Scale last**  
Compare short and long standards. A consistent proportional error after mechanical checks may justify material scaling. A fixed offset does not. Recheck fits after moisture conditioning.

> Print-in-place joints may fuse even when separate pieces slide. Test the assembled joint, including its vertical gap and first layer.

[09 Corners lift or the base flares](#page-9) · [50 A pin through a bore](#page-50) · [51 A fit ladder you can keep](#page-51)

[Contents](#contents)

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

[15 Weak parts and split layers](#page-15) · [21 Walls, skins and detail](#page-21) · [37 Finish, join and add hardware](#page-37)

[Contents](#contents)

<a name="page-35"></a>

## 35 · Change filament or clear a jam

Start with the least invasive check. Use the manufacturer’s unload, purge and service procedures for the installed hotend.

<img src="images/2007_2.jpg" width="7%" alt="Inspect the feed path and identify the heatsink cooling hardware"> <img src="images/2007_4.jpg" width="7%" alt="Inspect the feed path and identify the heatsink cooling hardware"> 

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

[11 Thin walls and missing lines](#page-11) · [19 Dry, store and recover a spool](#page-19) · [36 Maintain a reliable printer](#page-36)

[Contents](#contents)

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

[12 Layer shifts and ringing](#page-12) · [27 Which test comes next?](#page-27) · [35 Change filament or clear a jam](#page-35)

[Contents](#contents)

<a name="page-37"></a>

## 37 · Finish, join and add hardware

Test the entire finishing sequence on a scrap printed with the same material and orientation. Keep a clean sample for comparison.

<img src="images/inserts.jpg" width="8%" alt="Insert and sectioned boss"> 

_Insert and sectioned boss · Illustration_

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

[33 Fit, clearance and holes](#page-33) · [34 Stronger parts by design](#page-34) · [51 A fit ladder you can keep](#page-51)

[Contents](#contents)

<a name="page-38"></a>

## 38 · Can I save a long print?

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

[05 What failed first?](#page-5) · [06 From file to first layer](#page-6) · [42 Quick calculations](#page-42)

[Contents](#contents)

<a name="page-39"></a>

## 39 · How a filament printer works

Follow the plastic from spool to part. Each stage leaves a different signature when something goes wrong.

<img src="images/nozzle.jpg" width="9%" alt="First pass"> 

_First pass · Illustration_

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

[11 Thin walls and missing lines](#page-11) · [24 Speed, heat and throughput](#page-24) · [48 What the first pass leaves](#page-48)

[Contents](#contents)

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

[06 From file to first layer](#page-6) · [21 Walls, skins and detail](#page-21) · [24 Speed, heat and throughput](#page-24)

[Contents](#contents)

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

[16 Which filament fits the job?](#page-16) · [25 Supports that come away](#page-25) · [39 How a filament printer works](#page-39)

[Contents](#contents)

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

[21 Walls, skins and detail](#page-21) · [24 Speed, heat and throughput](#page-24) · [38 Can I save a long print?](#page-38)

[Contents](#contents)

<a name="page-44"></a>

## 44 · Inside a printed wall

Three orange loops wrap the part. The ivory roof stops halfway across so you can see where the first solid layer has to bridge the teal interior.

<img src="images/cover.jpg" width="10%" alt="Section model with a partial roof. Colors identify path types."> 

_Section model with a partial roof. Colors identify path types. · Illustration_

**Read the edge**  
A scratch across one orange line can be cosmetic. A split that follows an entire layer can separate every wall at once. Check the direction of tension before increasing the wall count.

**Follow the span**  
The first roof pass can only land on the paths immediately below it. Tracks two layers down may look supportive from above but leave a void under the crossing.

> To inspect your own part, hide the top solid layers in preview, then bring back just the first one.

[21 Walls, skins and detail](#page-21) · [22 Infill pattern atlas](#page-22) · [45 Why a roof falls in](#page-45)

[Contents](#contents)

<a name="page-45"></a>

## 45 · Why a roof falls in

Two prints can have the same top thickness and different first spans. Compare them one layer below the roof.

<img src="images/bridge.jpg" width="9%" alt="Three orange strands sag between supports. The pale paths show the intended crossing."> 

_Three orange strands sag between supports. The pale paths show the intended crossing. · Illustration_

**01  Inspect**  
In preview, note which way the first roof roads run. Measure the widest distance between supporting lines along those roads. Check the center of the largest cell.

**02  Isolate**  
Crop two shallow lids with the same area and height. Hold the roof thickness fixed. On the second lid reduce the unsupported distance by increasing local fill.

**03  Decide**  
If only the second lid closes, change the support spacing. If both improve gradually with each new solid layer, test another two roof layers at the original density.

> A roof that opens only along its rim calls for a wall-overlap check. Extra fill at the center misses that failure.

[13 Bridges and curled edges](#page-13) · [14 Holes and ridges on top](#page-14) · [23 Specialized infill patterns](#page-23)

[Contents](#contents)

<a name="page-46"></a>

## 46 · Shift or echo?

Read the outline before the surface. A shift changes where the wall is. Ringing repeats the shape of a nearby edge and fades with distance.

<img src="images/echo.jpg" width="12%" alt="Exaggerated oscillation along the face just after the left corner."> 

_Exaggerated oscillation along the face just after the left corner. · Illustration_

**Follow a corner**  
Run a straightedge up the vertical edge. A permanent ledge above one layer suggests lost position. Several shallow copies of the edge side by side point to vibration.

**Move the light**  
Shine a lamp nearly parallel to the wall. Rotate the print slightly. Shallow ripples cast alternating bands while a step remains a distinct ledge.

> For a repeatable comparison, use one lamp position and mark the machine X and Y directions on each sample.

[12 Layer shifts and ringing](#page-12) · [36 Maintain a reliable printer](#page-36) · [47 Test an echo](#page-47)

[Contents](#contents)

<a name="page-47"></a>

## 47 · Test an echo

A square tower with a sharp outside corner can separate the effect of acceleration from filament or cooling changes.

<img src="images/shift.jpg" width="10%" alt="A true shift. The top section keeps its new position for every later layer."> 

_A true shift. The top section keeps its new position for every later layer. · Illustration_

**01  Set a control**  
Print a short hollow square with a seam on the far corner. Keep the same orientation, temperature and outer-wall speed. Record wall acceleration and any firmware cap.

**02  Change one input**  
Repeat at half the external-wall acceleration, within machine limits. Check that the firmware accepts the change. Compare the same face under raking light.

**03  Interpret**  
Less echo implicates motion response. Check mechanical play before resonance calibration. A persistent ledge deserves a collision and drive inspection even if slower motion hides it.

> Even stripes across the full face? Try Orca’s vertical fine artifact (VFA) speed test. Check achieved speeds in preview and compare wall angles before choosing a quieter speed band.

[12 Layer shifts and ringing](#page-12) · [30 Bulging corners at speed](#page-30) · [46 Shift or echo?](#page-46)

[Contents](#contents)

<a name="page-48"></a>

## 48 · What the first pass leaves

A nozzle deposits a flattened strand. Adjacent strands must touch without pushing excess material up into the next pass.

<img src="images/nozzle.jpg" width="9%" alt="The flat land around the nozzle outlet shapes the fresh road against the plate."> 

_The flat land around the nozzle outlet shapes the fresh road against the plate. · Illustration_

**Read the line**  
At a fixed extrusion volume, a larger gap leaves a narrower, rounder road. A smaller gap forces more plastic sideways. Eventually the tip starts dragging through it.

**Read the group**  
One tidy line cannot tell you whether adjacent roads fuse. Inspect several return passes, away from turns where acceleration changes pressure.

> Judge the underside, the upper surface and whether the patch stays together. Any one clue alone can be misleading.

[08 Read the first layer](#page-8) · [31 Flow ratio by solid patches](#page-31) · [49 Map the build plate](#page-49)

[Contents](#contents)

<a name="page-49"></a>

## 49 · Map the build plate

Print a patch at the center and near each usable corner. Keep a drawing of the five locations beside the printer.

<img src="images/gap.jpg" width="14%" alt="Exaggerated gaps at left, joined roads in the center and crowding at right."> 

_Exaggerated gaps at left, joined roads in the center and crowding at right. · Illustration_

**01  Slice**  
Place five 20 mm squares inside the printable area. Make them exactly one first layer tall. Check that all have the same fill direction and avoid purge lines, clips and excluded zones.

**02  Compare**  
Let the sheet cool. Label each patch before lifting it. Grade it as separated, joined or ridged. A uniform error suggests checking global setup. A single bad area calls for a local check.

**03  Repeat**  
Reseat a clean plate. On Klipper, check that startup probes a fresh mesh or loads the intended saved one. A saved default no longer loads automatically. Avoid replacing a fresh mesh with an old one.

> Repeat the same five patches. If a global adjustment helps one corner and spoils four, restore the original offset. Check the affected area and probe repeatability.

[08 Read the first layer](#page-8) · [20 Plate compatibility and release](#page-20) · [48 What the first pass leaves](#page-48)

[Contents](#contents)

<a name="page-50"></a>

## 50 · A pin through a bore

Two similar assemblies can feel completely different. For round, parallel parts, subtract the pin diameter from the bore diameter to find the diametral gap.

<img src="images/bore.jpg" width="12%" alt="Equal nominal bores with two pin diameters. Clearances exaggerated for comparison."> 

_Equal nominal bores with two pin diameters. Clearances exaggerated for comparison. · Illustration_

**Find the choke point**  
Mark the pin with a removable transfer medium suitable for the material. Slide it in gently, then examine where it rubs. A short mark at the mouth suggests flare. A full-length line can follow a seam.

**Check both ends**  
Try insertion from either side. If only the plate side catches, address that edge before enlarging the entire hole. Check for a tapered or oval bore.

> Roundness, surface texture and alignment affect sliding force. Use the mating part as the final gauge.

[09 Corners lift or the base flares](#page-9) · [33 Fit, clearance and holes](#page-33) · [51 A fit ladder you can keep](#page-51)

[Contents](#contents)

<a name="page-51"></a>

## 51 · A fit ladder you can keep

Use a measured pin and a labeled strip of holes. This example assumes a 6.00 mm pin. Substitute the measured diameter of yours.

<img src="images/fit.jpg" width="32%" alt="Nominal diameters in mm. One to four notches identify each test hole."> 

_Nominal diameters in mm. One to four notches identify each test hole. · Illustration_

**01  Draw**  
For radial gaps of 0.10, 0.20, 0.30 and 0.40 mm, draw bores of 6.20, 6.40, 6.60 and 6.80 mm. Use the actual engagement length. Keep walls and clear spaces between holes.

**02  Match**  
Print with the final part’s orientation, seam, walls and material. A flat strip with vertical holes cannot certify the fit of a horizontal bore. Condition nylon before scoring.

**03  Record**  
Test from tight to loose without forcing. Mark the first free slide and the first unacceptable wobble. Repeat the preferred fit twice. Label the strip with its profile revision.

> For an insert, use the maker’s pilot drawing and a separate boss coupon. A free-sliding pin test cannot predict insert retention.

[33 Fit, clearance and holes](#page-33) · [37 Finish, join and add hardware](#page-37) · [50 A pin through a bore](#page-50)

[Contents](#contents)

## Sources and image credits

The 3D illustrations show idealized geometry with some exaggerated features. Photographs and slicer examples are credited to Prusa Research and the OrcaSlicer wiki.

- [08   First layer calibration · Fig. 8](https://help.prusa3d.com/article/first-layer-calibration-i3_112364)
- [10   Stringing and oozing · Fig. 10](https://help.prusa3d.com/article/stringing-and-oozing_1805)
- [09   Warping](https://help.prusa3d.com/article/warping_2011)
- [12   Layer shifting](https://help.prusa3d.com/article/layer-shifting_2020)
- [11, 35   Under-extrusion · Figs. 11 and 35](https://help.prusa3d.com/article/under-extrusion_2007)
- [22–23   Infill patterns · Figs. 22 and 23](https://help.prusa3d.com/article/infill-patterns_177130)
- [13   Poor bridging · Fig. 13](https://help.prusa3d.com/article/poor-bridging_1802)
- [09   Elephant foot compensation](https://help.prusa3d.com/article/elephant-foot-compensation_114487)
- [35   Clogged nozzle and hotend · model-specific example](https://help.prusa3d.com/article/clogged-nozzle-hotend-mk3s-mk2-5s_2008)
- [14, 31   Extrusion multiplier calibration · Figs. 14 and 31](https://help.prusa3d.com/article/extrusion-multiplier-calibration_2257)
- [16–20   Filament material guide and surface compatibility](https://help.prusa3d.com/materials)
- [19   Drying filament · product-specific temperature and time table](https://help.prusa3d.com/article/drying-filament_332086)
- [25   Support material](https://help.prusa3d.com/article/support-material_1698)
- [21   Layers and perimeters](https://help.prusa3d.com/article/layers-and-perimeters_1748)
- [17   Prusa · PLA](https://help.prusa3d.com/article/pla_2062)
- [17   Prusa · ABS](https://help.prusa3d.com/article/abs_2058)
- [17   Prusa · ASA](https://help.prusa3d.com/article/asa_1809)
- [24   PrusaSlicer · volumetric limits](https://help.prusa3d.com/article/max-volumetric-speed_127176)
- [17, 41   NIOSH · Approaches to Safe 3D Printing, 2024–103](https://www.cdc.gov/niosh/docs/2024-103/pdfs/2024-103.pdf)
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
- [14, 22   Orca · infill overlap and crossings](https://github.com/OrcaSlicer/OrcaSlicer/wiki/strength_settings_infill)
- [25   Orca · support gaps](https://github.com/OrcaSlicer/OrcaSlicer/wiki/support_settings_advanced)
- [31   Orca · flow ratio methods](https://github.com/OrcaSlicer/OrcaSlicer/wiki/flow_ratio_calib)
- [33   Orca · hole and contour compensation](https://github.com/OrcaSlicer/OrcaSlicer/wiki/quality_settings_precision)
- [33, 51   Orca · tolerance test](https://github.com/OrcaSlicer/OrcaSlicer/wiki/tolerance_calib)
- [47   Orca · vertical fine artifacts](https://github.com/OrcaSlicer/OrcaSlicer/wiki/vfa_calib)
- [49   Klipper · bed mesh profiles](https://www.klipper3d.org/Bed_Mesh.html)
- [27   Klipper · rotation distance](https://www.klipper3d.org/Rotation_Distance.html)
