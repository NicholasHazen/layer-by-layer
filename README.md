# Layer by Layer
**3D printing, electronics & the fine art of fixing things · Edition 7**

[Open the book](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Layer-by-Layer.pdf) · [Find a task](WORKSHOP.md#p85) · [Match a failed print](ATLAS.md#photo-index) · [Browse A–Z](WORKSHOP.md#p128)

[![A little robot and a bench lamp size each other up in the workshop](images/bench.png)](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Layer-by-Layer.pdf)

Pull up a stool. If you’ve got a print in two pieces, keep both halves. If you’ve got a drawer full of unlabeled parts, welcome to the club.

The [desk index](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Desk-index.pdf) is the place to start when you know what you want to do. If you’re here for a good rummage, try the [workshop studies](WORKSHOP.md#p117). You can make a moving mechanism with a strip of card and a couple of paper fasteners.

**Updating an Edition 6 binder?** [Print these 21 replacement sheets](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Edition-7-Update.pdf) double-sided, flipping on the long edge. Swap by the page numbers in the corners. Your logs stay put. [See what changed](BOOKS.md#edition-7).

### Set up your copy

- **On iPhone**  Open the [128-page PDF](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Layer-by-Layer.pdf) in Safari and choose Share → Save to Files. Tap the cover illustration to open the task index.
- **At the bench**  Print US Letter, double-sided, flipping on the long edge. Punch the wide margin. Slip the sheet with pages 85–86 behind the cover sheet. Leave the A–Z at the back.
- **For the binder**  Print the [three bookmarks and twelve tabs](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Bench-cards.pdf) on a single sheet of card stock. Pick the tabs you’ll reach for with glue on your fingers.
- **Offline**  Unzip the [searchable reader](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Offline-reader.zip) and open index.html in a browser that runs local scripts. Try “PETG stuck,” “I2C same address” or a photo code such as F25. Type 55 to keep a calibration record. Save or copy your notes before you close the reader.

[Book notes](BOOKS.md) · [Workshop chapters 85–128](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Workshop.pdf) · [Fillable bench sheets](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Workshop-Logs.pdf)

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

[Project kit](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Workshop-kit.zip) · [Editable CAD, models and Arduino sketch](kit) · [Printable tests](tests) · [Photo atlas with six bench pages](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Photo-Atlas.pdf)

### Print troubleshooting

Can you slip paper between the walls? Try [F25](ATLAS.md#f25). If you can see daylight through the face instead, try [F16](ATLAS.md#f16). If the trouble is a bird’s nest under a peg, [find the first unsupported line](#page-5).

[![Shifted layers](photos/110.jpg)](ATLAS.md#f07) | [![Stringing](photos/23.jpg)](ATLAS.md#f13) | [![Porous walls](photos/38.jpg)](ATLAS.md#f16)
---|---|---
[Layer shift](ATLAS.md#f07) | [Stringing](ATLAS.md#f13) | [Under-extrusion](ATLAS.md#f16)

Photos by Lithanium, Fredo Corleone and Tinkerman255 · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [Credits and original posts](ATLAS.md)

[Choose filament](#page-16) · [Compare infill](#page-22) · [Calibrate](#page-27) · [Check a fit](#page-51) · [Edition 7 notes](BOOKS.md#edition-7)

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

Hold your print beside the pictures. Follow the closest match to its page.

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
If the patch unravels as you peel it, check the nozzle gap on page 8.

**Tilted base**  
A corner stayed put at first, then crept up. Try the shrinkage checks on page 9.

**Threads in space**  
Trace each wisp back to a travel move on page 10.

**Porous walls**  
Do the gaps start where the nozzle speeds up? Check page 11.

**Displaced layers**  
Run a finger up one edge. If you feel a lasting step, turn to page 12.

**Sagging span**  
Look under the first crossing for loops. See page 13.

> A print can have several things wrong with it. Start at the lowest damaged layer.

[Contents](#contents)

<a name="page-5"></a>

## 05 · What failed first?

The spaghetti gets all the attention. Put the part back in its print orientation in preview. Find the last good layer and go up one. What holds the first stray line up?

![A bridge lands on two printed walls. A sideways peg has no support under its tip. The orange line prints first.](images/bridge-peg.png)

**The base moved**  
Look under the tangle. If the whole print came loose, turn it over. Can you pick apart the lines? See page 8 for first contact. One curled edge? See page 9 for shrinkage.

**The base stayed put**  
A bridge lands at both ends (13). If a peg starts in air, turn the part or paint support under the tip (25). Support in preview? Look for a fallen tower on the bed.

**Plastic coats the tip**  
Cancel before the blob reaches the wires. Once cool, look under the nozzle for the missing first layer. Plastic oozing above the heater block suggests a leak. Never tug on buried wires.

**It fails at one height**  
Set two failures side by side. If the same feature gives up even when you rotate the part, inspect its toolpaths. If different parts fail at the same height above the bed, check Z travel and cable clearance.

**It fails after an hour**  
Do different prints quit feeding after about the same time? Check the heatsink fan, enclosure temperature and spool drag. If cooling down buys another hour, suspect heat creep.

**One object failed**  
If your printer can skip an object, use that option only when debris is clear of the nozzle’s path. Cancel if a loose part could catch the nozzle or knock its neighbors over.

> An L-shaped test can pass if its first line lands where the peg hangs free. Print just the real underside, the same way up. In Cura, try Support Top Distance on 74.

[Try local support](#page-25) · [Cura support settings](ATLAS.md#p74) · [Compare F05](ATLAS.md#f05)

[08 Read the first layer](#page-8) · [11 Thin walls and missing lines](#page-11) · [38 Can I save a long print?](#page-38)

[Contents](#contents)

<a name="page-6"></a>

## 06 · From file to first layer

A lovely preview can still turn into a very small chair. Open the saved project if you have it and check the scale first.

**01  Identify**  
Match the machine, plate, fitted nozzle size and filament. Check the model license and units. STL files don’t specify units, so measure one familiar dimension after import.

**02  Orient**  
Put a stable face down. Align continuous lines with the main pull in a bending part. Keep supports off mating faces and out of pockets you can’t reach.

**03  Slice**  
Start with a supported profile. Look for tiny islands, missing walls and wobbly little feet on layer one. Scroll up. Does anything start in thin air? Check what holds up each roof.

**04  Inspect moves**  
Color the preview by speed, then volumetric flow. Find long spans, seams and travel over tips that might curl. Allow room for purge, brim and toolhead, especially if printing one part at a time.

**05  Prepare**  
Count purge and supports in your filament budget. Seat the clean plate, clear stray plastic and give the spool a turn to check for drag. Home and level as the printer requires.

**06  Watch**  
Run only trusted code for your machine. Watch the first outline and a patch of fill. Stop for dragging, bare strips or loose loops. Come back in time to see the first bridge or support interface.

> Save the slicer project. Jot down why you changed that one setting. G-code leaves out the best bit.

[07 Choose a starting profile](#page-7) · [21 Walls, skins and detail](#page-21) · [25 Supports that come away](#page-25)

[Contents](#contents)

<a name="page-7"></a>

## 07 · Choose a starting profile

Use your printer and spool presets first. Here’s a fallback for plain PLA, a suitable heated plate and a 0.4 mm nozzle.

**General purpose**  
Try 0.20 mm layers, 0.45 mm nominal line width, three walls and 15% gyroid. Five solid layers on top give about 1.0 mm of roof and four below give 0.8 mm of floor.

**Temperature**  
If the spool and plate allow it, try 210 °C at the nozzle and 60 °C on the bed. Keep the preset fan ramp for the first layers. Change one temperature at a time.

**First layer**  
On a conventional printer, try 0.20 mm at 20 mm/s with normal first-layer flow. A wider first line can help it stick but may blur a small detail at the base.

**Display model**  
Try 0.12–0.16 mm layers on curves, two walls and 10–15% fill. Add top layers to keep the roof thick. Tuck the seam behind a corner. Zoom in on the smallest detail in preview.

**Working bracket**  
Try four walls and 20–30% cubic. Round the inside of the bend generously and orient it to resist splitting. Test a spare under controlled conditions in the real load direction.

**Large shell**  
Try adaptive cubic with extra material under the screws. Compare grams and minutes in preview. Taller layers mean fewer passes, but the hotend has to keep up.

> Keep the first decent print. Label it. It’s much easier to judge a change with one in each hand.

[17 Nozzle and bed temperatures](#page-17) · [24 Speed, heat and throughput](#page-24) · [27 Which test comes next?](#page-27)

[Contents](#contents)

<a name="page-8"></a>

## 08 · Read the first layer

Peel a cool, one-layer patch and hold it up to a window. Look between the lines, then compare the center with each corner.

<img src="images/112364_2.jpg" width="98%" alt="Left to right · excessive gap, fused roads, nozzle too close">

_Left to right · excessive gap, fused roads, nozzle too close · Prusa Research_

**Round strands**  
If daylight shows between loose strands, the gap may be too wide. Check plate seating and extrusion first. If your machine allows manual adjustment, bring the nozzle closer by the smallest supported step.

**Rough ridges**  
See-through streaks, plowed furrows or a clicking feeder suggest too little gap. Stop if the tip scrapes. Check the manual for direction, then open the gap a little.

**One bad zone**  
Clean the surface as directed. Look for crumbs under the plate, reseat it and run the usual mesh routine at printing temperature. A global offset moves every spot.

**Prove it**  
Print five patches, one layer each. Once cool, each should peel off intact without deep grooves. If the nozzle doubles as a probe, clean it as directed before probing.

> If the patch starts out lovely and curls up later, check shrinkage and adhesion on the next page.

[09 Corners lift or the base flares](#page-9) · [20 Plate compatibility and release](#page-20) · [49 Map the build plate](#page-49)

[Contents](#contents)

<a name="page-9"></a>

## 09 · Corners lift or the base flares

Lay a straightedge across the cool base. Daylight under a corner? It lifted. Flat with a wide lip? That’s elephant’s foot.

<img src="images/footpair.jpg" width="98%" alt="A curled corner leaves daylight under the part. A flared lip sticks out but stays flat.">

_Both defects are enlarged. Compare your print with photos F03 and F04 on 61. · Illustration_

**Loose immediately**  
Did you flip the plate? Check the finish, cleaning method and bed temperature for that face and filament. Keep fingers off the clean area. Check layer one on page 8.

**Lifts later**  
As upper layers cool and shrink, they tug on the corners. Block drafts while keeping ventilation effective. Use an approved enclosure where needed. Watch for heat creep with PLA.

**Anchor corners**  
Try a 5 mm brim or thin removable discs at sharp corners. Zoom in on the brim gap in preview. If a slab still bows, round its corners or split it.

**Flat but wide**  
Check the nozzle gap. A 20.00 mm block measures 20.30 mm only at its base? Try up to 0.15 mm inward per side. Check the sign and fine details in preview. Still tight? See 33.

> A brim can hold a stressed part flat until you peel it off. Check with the straightedge again.

[F03 · Lifted corner](ATLAS.md#f03) · [F04 · Lip at the bottom](ATLAS.md#f04)

[08 Read the first layer](#page-8) · [20 Plate compatibility and release](#page-20) · [33 Fit, clearance and holes](#page-33)

[Contents](#contents)

<a name="page-10"></a>

## 10 · Strings, seams and zits

Turn on travel and seam overlays. A wisp traces a trip through air. A seam marks a perimeter’s start or finish.

<img src="images/1805_0.jpg" width="49%" alt="Fine strands between posts and thicker deposits around an opening"> <img src="images/1805_1.jpg" width="49%" alt="Fine strands between posts and thicker deposits around an opening">

_Fine strands between posts and thicker deposits around an opening · Prusa Research_

**Fine webs**  
Try dry filament first. Both hot and cool bands can string. Test nearby temperatures in 5 °C steps within the spool range. Pick a clean band that bonds well before adjusting retraction.

**Little branches**  
Each visit can wipe a little more plastic off the nozzle onto a branch. Look for stuck plastic or overfilled tops. Service any leak above the nozzle before tuning.

**Vertical scar**  
Match the dots to perimeter starts. Put the seam on a back edge or paint it where you want it. A cylinder has nowhere to hide it. Random seams scatter the dots instead.

**Scattered bumps**  
Check for random seams, damp filament or a pause on each tiny curve. If the bumps match pauses, try a simpler mesh or print from supported local storage.

> A hole just after travel? Undo extra retraction and check pressure advance before adding extra plastic at the restart.

[19 Dry, store and recover a spool](#page-19) · [26 Travel, retraction and seams](#page-26) · [32 Retraction after travel](#page-32)

[Contents](#contents)

<a name="page-11"></a>

## 11 · Thin walls and missing lines

Holes down one edge? Move the seam on a copy. If the holes follow it, see F15 on 67. Holes through the face? Compare F16. Two solid walls that peel apart? Look down at the rim.

<img src="photos/10276.jpg" width="290" alt="Paper between the perimeters of a solid-looking blue wall.">

Photo by [theMouse](https://3dprinting.stackexchange.com/questions/10276) · 3D Printing Stack Exchange · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

**F25 · Walls peel apart**<br>
The floor is solid, yet paper slips between the walls. In preview, count the paths at that height. Do their edges touch?

**A gap on screen**<br>
Check the wall thickness and line widths on 72. Try variable width or change the rib to fit the paths. Slice again. If the lines already touch in preview, check the feed below.

**The paper test**<br>
Print a short open box with the same walls and orientation. After it cools, the same paper should stop at the rim. Don’t force it.

**Gaps everywhere**<br>
Check nozzle size, filament diameter and flow ratio. Look for spool drag, sharp bends and chewed filament. Retry with dry stock and a standard profile.

**Only fast areas**  
Print the same shape at half the flow limit. If that fills the holes, check melt capacity, nozzle restriction and heat before changing flow for the whole print.

**After a delay**  
When a warm printer quits feeding and a cool one starts again, suspect heat creep. Check enclosure limits, airflow and the heatsink fan. It’s easy to mistake the part fan for this one.

**Only thin details**  
Can you see the rib in preview? If it’s too thin for a path, try variable line width or thicken the rib. Extra flow can’t put a line where the slicer left none.

> Pause a clicking feeder. Once it chews a deep notch, the teeth have very little left to grip.

[F15 · Holes down one edge](ATLAS.md#f15) · [F16 · Porous walls](ATLAS.md#f16)

[F25 · Walls peel apart](ATLAS.md#f25) · [Check wall paths and widths](ATLAS.md#p72)

[19 Dry, store and recover a spool](#page-19) · [29 Find the flow ceiling](#page-29) · [35 Change filament or clear a jam](#page-35)

[Contents](#contents)

<a name="page-12"></a>

## 12 · Layer shifts and ringing

Follow a corner up the print. After a shift, the next layers stay out of line. Ringing leaves a row of fading echoes beside it.

<img src="images/shift.jpg" width="98%" alt="The upper walls step sideways together. Compare ringing on 46.">

_The upper walls step sideways together. Compare ringing on 46. · Illustration_

**One step**  
Did the part slide? If the base held, look for a collision mark, curled lip, trapped cable or spool snag. Note which way the upper section stepped.

**Many steps**  
Isolate power. Follow the service guide to check belts, pulley screws and travel clearance. On a coupled drive, a sideways step won’t tell you which motor to check.

**Fading ripples**  
Look for a rocking bed or frame, loose hardware and worn belts. Retry at lower outer-wall acceleration. Tune input shaping once the mechanics are sound.

**Even bands**  
Measure the vertical spacing on two different shapes. Repeats at the same interval suggest Z motion or a feeding cycle. Bands where a shape widens or narrows suggest speed or cooling changes.

> Follow the belt tension procedure for your printer. Overtightening loads bearings and can add new errors.

[36 Maintain a reliable printer](#page-36) · [46 Shift or echo?](#page-46) · [47 Test an echo](#page-47)

[Contents](#contents)

<a name="page-13"></a>

## 13 · Bridges and curled edges

A bridge has a landing at each end. An overhang grows out past the line below. Which do you have?

<img src="images/1802_0.jpg" width="98%" alt="Loose strands below a span indicate that the first crossing sagged">

_Loose strands below a span indicate that the first crossing sagged · Prusa Research_

**Span droops**  
Look for a solid landing at both ends and a route across the short way. Try more bridge cooling within the material’s limits. Try several speeds. A very slow strand has time to sag.

**Ends detach**  
Check for gaps at the anchors, then ease travel stress or excess cooling. Start at default bridge flow and test small reductions. Too little plastic snaps the strand.

**Edge curls up**  
Thinner layers overlap more on a slope. Turn the test 180° to see if the curl follows the fan. Slow the overhang, add support or replace the ledge with a chamfer.

**Tiny tip melts**  
Increase minimum layer time. If the nozzle lingers over a tiny tip, print a second copy a little way off to give each tip a rest. Look for strings between them.

> Leave some margin below your longest clean test span. A whole roof can sag where a single bridge sails across.

[24 Speed, heat and throughput](#page-24) · [25 Supports that come away](#page-25) · [45 Why a roof falls in](#page-45)

[Contents](#contents)

<a name="page-14"></a>

## 14 · Holes and ridges on top

Check two layers. What held up the first solid pass? What did the nozzle leave on the last one?

<img src="images/2257_0.jpg" width="98%" alt="Top surfaces · too little material, balanced flow and excess material">

_Top surfaces · too little material, balanced flow and excess material · Prusa Research_

**Pillowing**  
A quilt of bumps or holes matching the infill suggests a sagging first roof layer. Add 0.2–0.4 mm of roof or shrink the cells. Check cooling before raising flow.

**Parallel gaps**  
Gaps all over a solid tile suggest a flow issue. A slit at the rim? Preview how far the top lines reach into the walls. Find the overlap setting for that skin. Too much raises a lip.

**Rough ridges**  
Check the middle of a solid tile for overfill. Give it several layers to get clear of the bed. If the roughness only shows up down low, check first-layer compression.

**Long scratches**  
Do scratches follow travel lines? Fix high spots first. Route travel over infill or try a small Z lift if available. Lift adds motion and may leave strings.

> Save ironing for a sound roof. It smooths the top but can’t bridge a hole and may leave a ridge at the rim.

[21 Walls, skins and detail](#page-21) · [31 Flow ratio by solid patches](#page-31) · [45 Why a roof falls in](#page-45)

[Contents](#contents)

<a name="page-15"></a>

## 15 · Weak parts and split layers

Keep both halves. Mark which way was up and read the break before changing infill.

**Clean split**  
A split parallel to the bed suggests a weak bond or a pull across layers. Rotate the part so continuous lines run through the loaded feature. Retest the same shape.

**Crumbly wall**  
Check for broken lines, damp filament and high flow demand. Slow down to let plastic melt. Still weak? Try more heat within limits or less part cooling.

**Tall cracks**  
For filaments that shrink, look for drafts or cold spots in the chamber. Use an approved enclosure with suitable ventilation. Ease abrupt changes in wall thickness.

**At a screw**  
A wedge-shaped split suggests a tight pilot hole or too much torque. Test a larger pilot on scrap. Try extra walls, a washer or a captive nut.

**At a corner**  
Round off a sharp inside corner to spread stress, or add a gusset. For a part that bends, try a deeper section before filling the center solid.

**Slow distortion**  
A hook that slowly sags may be creeping well below its softening point. Lighten the load, shorten the reach or change material. Test at the temperature the hook will see.

> For low-risk parts, try duplicates in a guarded fixture. Stop at visible damage. One good result doesn’t establish a load rating.

[16 Which filament fits the job?](#page-16) · [24 Speed, heat and throughput](#page-24) · [34 Stronger parts by design](#page-34)

[Contents](#contents)

<a name="page-16"></a>

## 16 · Which filament fits the job?

Think of the toughest day this part will see. A hot car, a wet sill or a thousand bends can settle the choice.

<img src="images/reels.jpg" width="98%" alt="Filament selection">

_Filament selection · Illustration_

**Desk organizer**  
Plain PLA makes crisp lettering and stiff dividers with little warp. Keep it off a sunny dashboard. If a snap tab breaks, try PETG or give the tab more length to flex.

**Wet utility tray**  
PETG takes knocks and splashes well. Expect strings and a firm grip on the plate. Test over a sink before trusting it on the good table. Water finds gaps between layers.

**Outdoor label**  
Consider UV-stabilized ASA if you can manage fumes and warp. UV-rated PETG may suit a gentler spot. Check weathering data for the exact grade and color you’ll leave in the sun.

**Bumper or foot**  
Start with 95A TPU. Before wrestling a softer grade through the feeder, try thinner walls or a hollow center. Look for a permanent dent after a day under load.

**Sliding guide**  
Unfilled nylon can take wear and knocks. Allow for swelling as it absorbs moisture. Check the mating part for wear if you use a grade with exposed fibers.

**Hot fixture**  
Compare heat-deflection data at the stated load and print orientation. Test for creep. If failure could hurt someone or damage equipment, use a commercial fixture rated for the job.

> Read the technical data sheet (TDS) for performance and safety data sheet (SDS) for handling. Molded bars can far outperform a print across layers.

[17 Nozzle and bed temperatures](#page-17) · [18 Engineering and specialty spools](#page-18) · [19 Dry, store and recover a spool](#page-19)

[Contents](#contents)

<a name="page-17"></a>

## 17 · Nozzle and bed temperatures

Prusa examples in °C, nozzle / bed. Arrows go from layer one to later layers. Use the presets for your printer, sheet and spool.

**PLA   215 → 210 / 60**  
Crisp edges, stiff walls and tidy bridges. Prusa favors satin or smooth PEI. Use strong cooling after the first layers. If the feed stalls in a warm chamber, check heat creep on page 11.

**PLA+ and silk**  
“Plus” has no fixed recipe. Silk shows off every curve and every seam. Its layers may bond poorly. Follow the label’s range and compare gloss at one steady outer-wall speed.

**PETG   230 → 240 / 85 → 90**  
Usually tougher and more flexible than PLA. Prusa favors textured or satin sheets. PETG can tear smooth PEI. Try moderate cooling and check layer strength.

**TPU / flex   230–245 / 60–75**  
Match hardness, brand and part size. Try a flex preset near 20 mm/s. Check the feed path and use the specified release layer.

**ABS   255 / 100**  
Prusa varies the bed from 80 to 110 °C with part size. ABS shrinks and emits styrene. Use an approved enclosure and effective source exhaust. Check for a required separator.

**ASA   260 / 105 → 110**  
Weather-resistant grades suit sunny spots. Use the same emission controls as ABS. Prusa specifies glue on smooth or powder-coated PEI for ASA. Let it cool gradually.

> Check continuous limits for hotend, liner and bed. If the preset exceeds one, change material or equipment. HEPA alone can’t remove vapors.

[18 Engineering and specialty spools](#page-18) · [19 Dry, store and recover a spool](#page-19) · [20 Plate compatibility and release](#page-20)

[Contents](#contents)

<a name="page-18"></a>

## 18 · Engineering and specialty spools

Before you open the bag, read the fine print. Can your machine run this particular grade?

**PA / nylon**  
Some grades resist knocks and repeated flexing. Nylon takes on water readily. PA6 and PA12 differ. Dry as directed, feed from a dry box and remeasure after conditioning at the humidity the part will see.

**PC blends**  
Consider PC blends for heat and impact. Check continuous nozzle and bed ratings, release-layer needs and enclosure control. Some grades need a heated chamber even if the hotend can reach the target.

**PP**  
Light, with a knack for living hinges. PP shrinks and refuses to stick to many plates. Choose a specified PP surface. Flex a test hinge repeatedly along the intended fold.

**CF / GF**  
Short carbon or glass fibers often make parts stiffer and flatter, but can cost toughness and layer adhesion. Fit a wear-resistant nozzle at least as wide as specified. Control dust when finishing.

**Wood / glow**  
Wood particles clog fine tips and can scorch if left hot. Glow pigments wear brass fast. Check particle clearance, nozzle wear resistance and how to purge the material.

**PVA / BVOH**  
Dissolving supports can free a tricky cavity if water can reach it. Keep dry. Match temperatures and check how the two plastics bond. Collect the liquid and follow local disposal rules.

> Many filled grades use a 0.6 mm wear-resistant tip. Some need more room. Match the nozzle profile and recalibrate flow after a swap.

[19 Dry, store and recover a spool](#page-19) · [35 Change filament or clear a jam](#page-35) · [36 Maintain a reliable printer](#page-36)

[Contents](#contents)

<a name="page-19"></a>

## 19 · Dry, store and recover a spool

Hear pops or see foam, bubbles, fuzz or a rough wall? Print the same file from a known dry spool before touching the settings.

**01  Identify**  
Read drying directions for this grade. Check limits for reel, glue, tag and dryer. Secure the loose end before letting go. Never use a food oven or microwave.

**02  Dry**  
Use a regulated filament dryer that removes moisture. Check the actual temperature. Follow the grade’s time and heat limits. Too much heat can weld turns together or buckle a cardboard reel.

**Examples**  
For its own spools, Prusa lists PLA/rPLA at 45 °C for 6 h, PETG at 55 °C for 6 h and TPU at 60 °C for 4–6 h. Check the current drying table for your exact product.

**03  Feed**  
Feed moisture-sensitive filament straight from a compatible dry box. Aim the outlet for a smooth pull, then check for kinks and drag at both ends of carriage travel.

**04  Store**  
Seal the cool spool with fresh desiccant and a humidity indicator. Mark the date, profile and grams left. The indicator tells you about the air. The filament core may still be damp.

**05  Verify**  
Repeat the same small feature. Listen for hiss and compare the finish and lines. No change? Check the nozzle, feeder and travel settings. Repeated heating can age the plastic.

> A dry box keeps dry filament dry. If the spool still pops, check actual dryer heat and moisture removal before giving it another afternoon.

[10 Strings, seams and zits](#page-10) · [11 Thin walls and missing lines](#page-11) · [17 Nozzle and bed temperatures](#page-17)

[Contents](#contents)

<a name="page-20"></a>

## 20 · Plate compatibility and release

PETG stuck fast? Let the sheet cool to its release temperature. For the next print, check the maker’s chart for your exact plastic and finish. A good plate has to let go, too.

**Smooth PEI**  
Often a fine choice for PLA. PETG and TPU can take the smooth coating with them. Use an approved separator where specified or choose another compatible plate.

**Textured PEI**  
Often suits PETG. Tiny PLA feet can struggle to grip a coarse texture. Try a brim or a smoother finish. If your printer can’t compensate for a different sheet thickness, recheck Z.

**Glass**  
Properly seated glass gives a flat, rigid surface. PETG can chip it. Follow separator directions. Let it cool gradually. Never run cold water over a hot plate.

**Clean**  
Hold the edges. Where approved, wash a cool removable sheet with plain dish soap and water, rinse well and dry at once. Use approved alcohol only on a cool surface away from ignition.

**Release**  
Wait for the specified release temperature. If allowed, lift off the spring sheet and flex it gently. Slide a plastic tool under a tab, pushing away from your hand. Stop if the coating lifts.

**Persistent trouble**  
Check sheet preset, nozzle cleanliness and probing routine. Look beneath the plate for grit. If the same shiny patch misbehaves after proper cleaning, it may be worn.

> Glue can help a print let go. A thin release film can spare the surface. Extra grip or a tighter gap can make removal harder.

[08 Read the first layer](#page-8) · [09 Corners lift or the base flares](#page-9) · [17 Nozzle and bed temperatures](#page-17)

[Contents](#contents)

<a name="page-21"></a>

## 21 · Walls, skins and detail

Cut through a beam in preview. Its outer walls take bending stress, the sparse middle props up the skins and solid layers close the ends.

<img src="images/shell.jpg" width="98%" alt="Roof, walls and infill">

_Roof, walls and infill · Illustration_

**Layer height**  
Fine layers smooth slopes and overlap better on overhangs, at the cost of more passes and possible heat buildup. Try 0.12–0.28 mm with a 0.4 mm tip. Prusa advises staying below 80% of bore diameter. Respect your profile’s limit.

**Line width**  
A fat line can fill a gap or build a thick wall in fewer passes. It needs more melt. Narrow lines can save detail, right up to the point where the nozzle stops feeding evenly.

**Wall count**  
Three 0.45 mm lines give roughly 1.35 mm per side. Overlap and variable widths change that. Zoom in on a skinny rib. Does it get continuous walls or just a sliver of gap fill?

**Top and bottom**  
Count actual thickness. Five 0.20 mm layers make 1 mm. Switch to 0.12 mm and you’ll need nine to reach at least 1 mm. Check minimum thickness with adaptive layers.

**Wall order**  
Inner first gives the outer line a foothold on slopes. Outer first can improve some dimensions but leave overhangs unsupported. Test a small mating pair before switching.

**Small text**  
Smaller layers help slopes. On a flat lid, line width decides whether a tiny “e” keeps its eye. Try 0.9 mm strokes for a 0.45 mm line. If loops fill in preview, enlarge them or fit a finer tip.

> Watch the time estimate as you change one thing at a time. Shortening the wall path can beat halving an already sparse infill.

[14 Holes and ridges on top](#page-14) · [24 Speed, heat and throughput](#page-24) · [44 Inside a printed wall](#page-44)

[Contents](#contents)

<a name="page-22"></a>

## 22 · Infill pattern atlas

Slice one part with the same walls. At equal density settings, pattern, clipped cells and solid patches change the weight.

<img src="images/177130_0.jpg" width="24%" alt="PrusaSlicer previews · gyroid, cubic, rectilinear and grid"> <img src="images/177130_1.jpg" width="24%" alt="PrusaSlicer previews · gyroid, cubic, rectilinear and grid"> <img src="images/177130_4.jpg" width="24%" alt="PrusaSlicer previews · gyroid, cubic, rectilinear and grid"> <img src="images/177130_6.jpg" width="24%" alt="PrusaSlicer previews · gyroid, cubic, rectilinear and grid">

_PrusaSlicer previews · gyroid, cubic, rectilinear and grid · Prusa Research_

**Gyroid**  
Scroll up to watch channels bend without crossing on the same layer. A handy all-rounder for flex or changing loads. Tight curves can slow a machine that takes time to change direction.

**Cubic**  
A three-dimensional lattice spreads support. PrusaSlicer’s cubic crosses itself within a layer. If you hear a tap at each crossing, compare gyroid at similar weight.

**Rectilinear**  
Parallel lines turn 90° each layer in PrusaSlicer. With no same-layer crossings, they can sit closer than grid at equal mass. Check that the roof runs across them.

**Grid**  
Two directions per layer. At each crossing the tip may catch plastic left by the first pass. Hear tapping over the fill? Check for curls and try rectilinear.

> Match sliced grams and load direction for a fair trial. Two patterns labeled 20% can carry very different loads.

[21 Walls, skins and detail](#page-21) · [23 Specialized infill patterns](#page-23) · [44 Inside a printed wall](#page-44)

[Contents](#contents)

<a name="page-23"></a>

## 23 · Specialized infill patterns

What does the inside have to hold up? Sometimes the entire job is carrying the next layer.

<img src="images/177130_3.jpg" width="32%" alt="Support cubic, lightning and concentric"> <img src="images/177130_17.jpg" width="32%" alt="Support cubic, lightning and concentric"> <img src="images/177130_11.jpg" width="32%" alt="Support cubic, lightning and concentric">

_Support cubic, lightning and concentric · Prusa Research_

**Adaptive cubic**  
Cells shrink near the walls, leaving room in the middle of a bulky part. Check a section through each buried screw. The threads may end up in empty space.

**Support cubic**  
Densest near the top. Handy for a broad roof on a display piece. Keep concentrated loads off the sparse center.

**Lightning**  
A few branches grow up to meet the roof. Good for display pieces. Check thin walls, overhangs and stability. A shell that looks solid may crumple in your hand.

**Concentric**  
Paths follow the outline of a flexible pad or decorative top. Check for a slit at the center. Bend the pad both ways to feel the difference direction makes.

**Triangles / honeycomb**  
PrusaSlicer’s triangles cross three ways. Honeycomb avoids crossings but can take longer. Compare time and weight. Check whether a thin panel even has room for sparse fill before changing patterns.

**Local solids**  
Add a modifier to put extra walls or fill around a bolt boss. Scroll through the transition in preview. Use the slicer’s solid pattern for dense areas. Excess plastic has nowhere to go.

> Slice one bracket twice. Try two walls and 40% fill, then four walls and 20%. Compare weight, time and a cut through the root before printing.

[22 Infill pattern atlas](#page-22) · [34 Stronger parts by design](#page-34) · [45 Why a roof falls in](#page-45)

[Contents](#contents)

<a name="page-24"></a>

## 24 · Speed, heat and throughput

“Print speed” is a request. On a short run the nozzle may never get there. On a long one the hotend may run out of melt.

**Melt demand**  
Estimate flow in mm³/s as line width × layer height × speed. A 0.45 mm line at 0.20 mm and 100 mm/s asks for 9 mm³/s. Rounded edges shift the exact number.

**Speed ceiling**  
A cap of 12 mm³/s gives roughly 12 ÷ (0.45 × 0.20) = 133 mm/s. PrusaSlicer allows for rounded edges. Check preview to see how much faster it may let the nozzle go.

**Acceleration**  
More acceleration helps on short hops, but can shake the machine or cost steps. If corners echo, ease off on outer walls. Stay inside firmware limits.

**Temperature**  
More heat can help melt and bonding at speed. Watch for ooze, sag and breakdown. Check the result at the speed you’ll actually use.

**Cooling**  
Part cooling sets bridges and tiny details. Too much can weaken bonds or lift corners. Minimum layer time can slow tiny sections. The heatsink fan keeps the cold end cool.

**Surface finish**  
Follow a stripe of gloss around the print. Does preview show a change in outer speed or layer time there? Try a steady speed the entire perimeter can reach.

> Flow ratio changes how much you lay down. A flow cap slows the nozzle. In PrusaSlicer the lower active print or filament cap wins.

[28 Temperature tower](#page-28) · [29 Find the flow ceiling](#page-29) · [30 Bulging corners at speed](#page-30)

[Contents](#contents)

<a name="page-25"></a>

## 25 · Supports that come away

A nest under a peg (F05 on 62)? Check its first line on 5. If it starts in air, support just that spot. Picture the tweezers going in and the last scrap coming out.

**01  Orient**  
Stand a bore upright, split the part on a hidden face or swap a flat underside for a chamfer. Check where your slicer starts counting overhang angles. Some start at horizontal, others at vertical.

**02  Choose**  
Use ordinary supports under wide shelves. Tree or organic branches can reach scattered islands with fewer scars. Widen the base if a tall branch looks wobbly.

**03  Limit**  
Plate-only support keeps marks off places where a tower might start but can miss a ledge. Paint enforcers under lone starts and blockers in self-supporting holes. Check each layer.

**04  Separate**  
For 0.20 mm layers, PrusaSlicer suggests a 0.10–0.15 mm top gap. OrcaSlicer rounds to whole layers unless independent support height is on. Check the gap in preview.

**05  Interface**  
Try two or three dense layers just under the shelf. Open the top gap for welds, close it a bit for sag. Where support starts on the model, check its bottom gap. For side scars, check XY spacing.

**06  Remove**  
Let the part cool fully. Wear eye protection. Brace thin walls and work inward, breaking off small pieces. Note where support snapped cleanly and where it fought back.

> In Cura, look for Support Top Distance on 74. With matching plastics leave a gap. Print just the underside in its final orientation and check that the support comes away.

[Bridge or peg](#page-5) · [Compare F05](ATLAS.md#f05) · [Support Top Distance](ATLAS.md#p74)

[13 Bridges and curled edges](#page-13) · [21 Walls, skins and detail](#page-21) · [45 Why a roof falls in](#page-45)

[Contents](#contents)

<a name="page-26"></a>

## 26 · Travel, retraction and seams

Between lines the nozzle travels without laying down a path. A little plastic may come along for the ride. Here’s where to look.

**Retraction**  
Backing up the filament relieves nozzle pressure. Too little leaves webs, too much can cause gaps or jams. Bowden and direct drives have different springiness. Start at the machine default.

**Retract speed**  
Too fast a pull can grind filament or skip steps. Too slow gives plastic time to ooze. Change speed separately from distance. Inspect both ends of the trip.

**Wipe**  
A wipe along the last line can hide a bead as pressure falls. Too much can thin the end of a wall. Shine a light across the corners to check.

**Avoid crossing**  
A route inside the walls can spare visible faces. Detours add time and may leave wisps. Match the travel lines in preview to real scratches.

**Z lift**  
A small lift can clear a ridge. It costs time, may leave strings and won’t flatten a curled part. Fix the curl first, then use the least lift that works.

**Seam**  
Tuck the seam on a back edge or inside corner. A scarf seam blends the joint with a tapered overlap. Try a short ring before trusting it on a cylinder that needs to fit.

> Paint the seam somewhere else. If the mark follows, check starts and stops. If it stays put, look at cooling and mechanics.

[10 Strings, seams and zits](#page-10) · [30 Bulging corners at speed](#page-30) · [32 Retraction after travel](#page-32)

[Contents](#contents)

<a name="page-27"></a>

## 27 · Which test comes next?

Keep a marker handy. Copy the stock profile for this machine, nozzle and spool. Print a control, change one thing and label both while you know which is which.

**New printer**  
Run self-test and alignment. Print a familiar part. Orca’s sequence assumes accurate feeding. Even a perfect machine can print a cube that shrinks. Check X/Y travel before editing firmware.

**New filament**  
Start dry. Check temperature, maximum flow, pressure advance if supported, then flow ratio and retraction. If you change the ratio much, revisit advance. Keep the slower tests below the flow ceiling.

**Nozzle change**  
Match nozzle type and bore in printer and slicer. Check seating, probe clearance and first layer. Swapped brass for steel in the same size? Check melt capacity and pressure response again.

**Mechanical work**  
Check for obstructions, then home and level as the maker directs. After belt or moving mass changes, repeat vibration tuning. Try a familiar print before editing filament settings.

**Automatic modes**  
Some printers write fresh values at startup. Check yours. Use one supported calibration method for the test, restore your usual setup, then restart and see which values stuck.

**Release test**  
In OrcaSlicer, leave calibration mode by starting a new project. Reload your preset. Print a little part with a hole, flat top and bridge twice. Save both results and the slicer version.

> Yesterday’s file, yesterday’s spool, brand-new mess? Check the plate, hardware, moisture and any changed defaults before starting over.

[28 Temperature tower](#page-28) · [29 Find the flow ceiling](#page-29) · [30 Bulging corners at speed](#page-30)

[Contents](#contents)

<a name="page-28"></a>

## 28 · Temperature tower

Pick a tower with a bridge, overhang, two posts and clear bands. Those numbers are just decoration until you program the heat changes.

<img src="images/temp8.jpg" width="49%" alt="Match each band on the tower to its temperature in preview."> <img src="images/temp10.jpg" width="49%" alt="Match each band on the tower to its temperature in preview.">

_Match each band on the tower to its temperature in preview. · OrcaSlicer wiki_

**01  Set bounds**  
Stay inside both the spool range and the printer’s limits. For a 200–220 °C spool and a hot-to-cool test, try 220, 215, 210, 205 and 200 °C.

**02  Verify**  
Use the slicer’s tower tool or supported layer changes. Read the temperature commands in order in preview or the exported file. Hold speed, flow, cooling and layer height steady.

**03  Compare**  
Skip the layers where the temperature is settling. Look for sag, fuzz, soft corners and gaps in the walls. Pencil in the whole range that looks clean. Gloss can fool you.

**04  Confirm**  
Print separate samples at your two favorite temperatures at production speed. Compare layer bonding. Pick a value inside the range that passes and try it on the real feature.

> Five identical bands? Check that the setpoint changed. A cool band can win the bridge contest and still split at the layers.

[19 Dry, store and recover a spool](#page-19) · [29 Find the flow ceiling](#page-29) · [31 Flow ratio by solid patches](#page-31)

[Contents](#contents)

<a name="page-29"></a>

## 29 · Find the flow ceiling

A loop can look great at a rate the nozzle can’t sustain on a long wall. Test this nozzle, spool and temperature together.

<img src="images/volumetric_speed10.jpg" width="49%" alt="Flow ramp in preview and on the test wall."> <img src="images/volumetric_speed8.jpg" width="49%" alt="Flow ramp in preview and on the test wall.">

_Flow ramp in preview and on the test wall. · OrcaSlicer wiki_

**01  Generate**  
Begin below a rate you know works. Choose a modest upper bound within machine limits. Note the ramp rate and where the test starts above the base. Look for rising flow in preview.

**02  Watch**  
Mark where the shine changes and where a curve first loses shape. Keep outer walls below the first rate for even gloss. Use distortion to bound general flow. Stop for clicks or gaps.

**03  Calculate**  
On a linear ramp, flow = start + height into ramp × rate per mm. At 5 mm³/s plus 0.5 mm³/s per mm over 16 mm, you’re testing 13 mm³/s.

**04  Validate**  
Back off 10–20% from the first distortion. For 13 mm³/s, try 10.4–11.7 mm³/s. Compare a long wall with a slow one. Gaps or weak bonds? Lower the cap again.

> Read the flow preview at your mark. If the ramp leveled off early, the top of that lovely wall tells you nothing about the higher speeds.

[11 Thin walls and missing lines](#page-11) · [24 Speed, heat and throughput](#page-24) · [30 Bulging corners at speed](#page-30)

[Contents](#contents)

<a name="page-30"></a>

## 30 · Bulging corners at speed

Plastic keeps coming out for a moment as the nozzle slows into a corner. Pressure advance helps it stop on cue. Match the test to your firmware.

<img src="images/pressure_advance10.jpg" width="49%" alt="Measure up the corner tower from the start of the test section."> <img src="images/pressure_advance12.jpg" width="49%" alt="Measure up the corner tower from the start of the test section.">

_Measure up the corner tower from the start of the test section. · OrcaSlicer wiki_

**01  Prepare**  
Check for play first. Use dry filament, a proven temperature and a rate below the flow cap. Choose your firmware and feed type. Check that startup calibration won’t undo the test.

**02  Print**  
Print a line, pattern or tower test your setup supports. Confirm the value changes across the print. Look where speed changes, away from the seam and the flare at the base.

**03  Read**  
Puffy corners suggest too little advance. A thin or broken line just before a turn suggests too much. Pick the smoothest unbroken corner. In a tie, try the lower value.

**04  Save**  
On a linear tower starting at 0, 8 mm × 0.002 per mm gives 0.016. Use your own start and factor. For lines, read the label. Save in one place and retest at normal acceleration.

> Klipper PA, Marlin Linear Advance K and vendor flow dynamics may use different scales. Keep each number with the system that produced it.

[12 Layer shifts and ringing](#page-12) · [26 Travel, retraction and seams](#page-26) · [31 Flow ratio by solid patches](#page-31)

[Contents](#contents)

<a name="page-31"></a>

## 31 · Flow ratio by solid patches

Once the first layer and feed check out, put a lamp at bench height. Even a tiny ridge on the top skin will cast a shadow.

<img src="images/2257_4.jpg" width="49%" alt="Judge the center. Edges tend to collect extra plastic."> <img src="images/2257_5.jpg" width="49%" alt="Judge the center. Edges tend to collect extra plastic.">

_Judge the center. Edges tend to collect extra plastic. · Prusa Research_

**01  Prepare**  
Use the slicer’s flow test or make solid tiles several layers thick. Turn off ironing. Hold speed, top pattern, width and heat steady. Mark each tile’s back as you lift it.

**02  Compare**  
Try small steps either side of your current value. Open grooves suggest too little flow. Ridges that catch a fingernail suggest too much. Look for an even center with no gaps.

**03  Convert**  
Read the test name first. Orca YOLO adds the signed offset. At 0.95, a −0.02 tile gives 0.93. Legacy two-pass labels use percent. At 0.95, a −2% tile gives 0.95 × 0.98 = 0.931.

**04  Refine**  
Try finer steps around the winner, say 1%. Check a real roof and perimeter. If every tile looks rough, revisit the first layer, moisture, nozzle and flow ceiling.

> Resist chasing the last hundredth on a single wall. Bead shape, overlap and even your grip on the calipers affect the reading.

[14 Holes and ridges on top](#page-14) · [29 Find the flow ceiling](#page-29) · [32 Retraction after travel](#page-32)

[Contents](#contents)

<a name="page-32"></a>

## 32 · Retraction after travel

The first millimeter after the gap matters as much as the gap. Find the shortest pull that leaves the air clear and the new line full.

<img src="images/retraction10.jpg" width="49%" alt="Read each pair of posts at the height of the programmed pull."> <img src="images/retraction11.jpg" width="49%" alt="Read each pair of posts at the height of the programmed pull.">

_Read each pair of posts at the height of the programmed pull. · OrcaSlicer wiki_

**01  Stabilize**  
Use dry filament at a proven temperature. Clean residue off the nozzle as directed. Use the supported preset and usual feed path. Note wipe, lift and minimum travel distance.

**02  Sweep**  
Try a few distances near the default within hotend limits. A direct drive might use 0.1 mm steps. Hold travel and retract speeds steady. Check that the travel moves trigger retraction.

**03  Judge**  
Choose the shortest clean pull with full restarts. In OrcaSlicer, find Calib_Retraction_tower at that height in G-code preview. One move may omit filament pulled back before wiping.

**04  Confirm**  
Try a part with plenty of short hops. At that distance, compare two supported retract speeds if needed. Stop for clicking or grinding. Bring back any disabled travel features one by one.

> A long Bowden pull can jam a short direct drive. Flexible filament often behaves better with a shorter, slower pull.

[10 Strings, seams and zits](#page-10) · [19 Dry, store and recover a spool](#page-19) · [26 Travel, retraction and seams](#page-26)

[Contents](#contents)

<a name="page-33"></a>

## 33 · Fit, clearance and holes

Does the lid need a nudge or should it slide under its own weight? Making a batch? Pair the widest tongue with the narrowest groove. For interchangeable lids, see 89.

<img src="images/bore.jpg" width="98%" alt="Pin clearance">

_Pin clearance · Illustration_

**01  Define the gap**  
A 10.00 mm pin in a 10.40 mm bore leaves 0.40 mm across the diameter, or 0.20 mm per side if centered. Write “per side” or “total” on the sketch.

**02  Make a ladder**  
With a 0.4 mm nozzle, try 0.10, 0.20, 0.30 and 0.40 mm per side. Copy the real pin or rail shape, print direction, walls and seam. Label each slot.

**03  Measure**  
Let the parts cool, trim burrs and zero your calipers. Measure X and Y at several heights above the base. Try known pins in small bores. Reprint the best pair to check it repeats.

**04  Diagnose**  
If just the base binds, check for flare. If only the holes run small, try hole compensation. A drooping roof in a horizontal bore calls for a shape change or support.

**05  Correct**  
For a 10.00 mm hole that prints at 9.80 mm, try +0.10 mm radial X-Y hole compensation in OrcaSlicer. Positive contour compensation grows the outside. Check each change on its own strip first.

**06  Scale last**  
Compare short and long samples after mechanical checks. If twice the length gives twice the error, consider material scaling. A fixed error needs another fix. Recheck after moisture conditioning.

> Parts that slide beautifully can fuse when printed together. Test the joint in place, including its vertical gap and first layer.

[89 · Will these parts always slide?](WORKSHOP.md#p89)

[09 Corners lift or the base flares](#page-9) · [50 A pin through a bore](#page-50) · [51 A fit ladder you can keep](#page-51)

[Contents](#contents)

<a name="page-34"></a>

## 34 · Stronger parts by design

Trace a finger from the load to the mounting screw. Wherever that route turns a sharp corner, pause and look at how the layers meet.

**Shelf clip**  
Picture the clip springing open. Lay its C flat on the plate if you can, so the strands sweep right around the bend. Round the inside corner. Check that walls run through the root.

**Beam**  
A ruler bends easily flat and stiffens on edge. For a solid rectangle, bending stiffness scales with width × depth³. Put depth in the bend direction. Hollow prints depend on skins and webs, too.

**Snap arm**  
Lengthen the part that flexes and round its root. Give the latch a ramp on the way in and a stop before it bends too far. Cycle a small sample before printing the whole case.

**Bolt boss**  
Give the post a broad, filleted foot and a flat seat for a washer. Follow the walls around the hole in preview. Check for a thin unsupported ring where the insert ends.

**Horizontal bore**  
If there’s room above the pin, give the hole a pointed roof. Two gentle slopes can print cleanly while the lower arc stays round. For a bearing, consider a split housing.

**Large parts**  
Choose a seam you can reach in a lightly loaded area. Add locating pins and a lap or key. Allow space for glue. Try fitting and clamping a short stretch of the joint first.

> A lovely radius can leave the first few layers hanging in air. Try a chamfer along the bottom edge and keep the generous inside radius at the root.

[15 Weak parts and split layers](#page-15) · [21 Walls, skins and detail](#page-21) · [37 Finish, join and add hardware](#page-37)

[Contents](#contents)

<a name="page-35"></a>

## 35 · Change filament or clear a jam

Start at the reel. A crossed loop is a much nicer find than a blocked nozzle. Use the service steps for your exact hotend.

<img src="images/2007_2.jpg" width="49%" alt="Trace the feed path and locate the fan that cools the heatsink."> <img src="images/2007_4.jpg" width="49%" alt="Trace the feed path and locate the fan that cools the heatsink.">

_Trace the feed path and locate the fan that cools the heatsink. · Prusa Research_

**01  Trace**  
Check crossed turns, tight tube bends and grit in the feeder. If the drive clicks, stop retrying. Use the approved unload cycle. Never tug cold filament through a solid plug.

**02  Reload**  
Clip the old end to its reel. Trim the new tip as directed, straighten it and load normally. If temperature ranges don’t overlap, use an approved transition material or procedure.

**03  Verify**  
Purge into the waste area until the strand flows evenly and the old color clears. A little curl alone tells you very little. Print a slow patch and look for gaps.

**04  Escalate**  
Still restricted? Use a cold pull only if the maker supports it, with the specified filament and temperatures. For a nozzle change, follow that model’s steps. Stop for buried or damaged wires.

> Find the exact nozzle assembly in the manual before you reach for a wrench. Some need hot tightening. Others come out cold.

[11 Thin walls and missing lines](#page-11) · [19 Dry, store and recover a spool](#page-19) · [36 Maintain a reliable printer](#page-36)

[Contents](#contents)

<a name="page-36"></a>

## 36 · Maintain a reliable printer

Give the machine a quick look whenever a reel runs out. Use the maker’s intervals and supplies for lubrication, tension checks and replacement.

**Before printing**  
Look under the cool plate for stray plastic. Check locating tabs, spool path, nozzle and full travel. Look for loose plugs, worn insulation or plastic creeping up the heater.

**Every spool**  
With power disconnected and the machine cool, look for shavings in the drive gear, worn tube ends and dust at fan intakes. Check bed and toolhead play as the maker directs.

**Periodically**  
Check belt edges for fraying, pulley alignment and cable support where wires bend repeatedly. Service rails, rods and screws as specified. Some bushings need to stay dry.

**After abrasives**  
Compare the tip and its flat face width with a good nozzle. Check detail on a familiar part. Abrasive blends can wear the guides and drive teeth, too.

**After service**  
Replace covers and guards, clear tools and check sensor readings. Run self-test. Watch the first heat, homing move and first layer. Stop for a new sound or unexpected motion.

**Keep on hand**  
Keep a matching nozzle or module, service tools, approved lubricant, lint-free wipes, flush cutters and eye protection handy. Save a little of a spool you trust for testing.

> Log the hours and changes. A nozzle swap, new spool and slicer update on Saturday make Sunday’s mystery harder to solve.

[12 Layer shifts and ringing](#page-12) · [27 Which test comes next?](#page-27) · [35 Change filament or clear a jam](#page-35)

[Contents](#contents)

<a name="page-37"></a>

## 37 · Finish, join and add hardware

Print a scrap in the same material and orientation. Try the whole finish on it, primer through topcoat. Keep a bare twin beside it.

<img src="images/inserts.jpg" width="98%" alt="Insert and sectioned boss">

_Insert and sectioned boss · Illustration_

**Trim**  
Wear eye protection. Support the part near the cut. Snip supports into small bites and deburr away from fingers. If you keep trimming the same edge, add a chamfer in CAD.

**Smooth**  
Try 220 grit on high ridges, then 400 to refine. Press lightly so friction won’t soften the plastic. Control dust and collect debris. Avoid dry sanding fiber-filled prints at home.

**Paint**  
Clean and dry the part. Mask threads and mating faces. Try a plastic-compatible primer on scrap. Follow safety, ventilation and cure directions. Keep vapors clear of heat and ignition.

**Bond**  
Match glue to plastic. PP may need special treatment. Make a lap sample with the recommended prep and cure. A key helps the halves line up and spreads shear better than a narrow butt joint.

**Heat-set insert**  
Copy the supplier’s pilot hole, taper and depth into a test boss. Work with ventilation and a temperature-controlled insertion tool. Press straight, never force it, and let it cool before fitting a screw.

**Captive nut**  
Leave room across the flats and a way in for the nut. Check that the screw won’t bottom out. Test a print pause on scrap first. The nut must sit fully below the next nozzle path.

> A warm insert pushes plastic somewhere. Slice through a spare boss to see what’s left under the insert and whether the wall beside it swelled.

[33 Fit, clearance and holes](#page-33) · [34 Stronger parts by design](#page-34) · [51 A fit ladder you can keep](#page-51)

[Contents](#contents)

<a name="page-38"></a>

## 38 · Can I save a long print?

A sixteen-hour print deserves a ten-minute rehearsal. Pick the one feature you’re least sure of and give it the plate to itself.

**Material budget**  
Weigh the reel and subtract the empty spool. A 720 g reel with a 245 g core holds about 475 g. On a 450 g job that leaves just 25 g for estimate errors and any uncounted purge.

**Crop a test**  
Cut out the hinge, socket or raised lettering in a copy of the project. Keep the same orientation and nearby walls. For cooling, wobble or tall supports, keep the full height.

**Anchor an ear**  
Overlap a lifting corner with a disc one layer thick. Check in preview that the two join and the disc clears mating faces. Keep bed prep the same for the test. Trim the ear after cooling.

**Plan the pause**  
Preview the first layer in the new color. Rehearse a supported pause, park and restart on a short print. Purge clear of the part and remove loose strands safely.

**Lose one object**  
If your printer supports skipping labeled objects, skip the failed one only if debris stays clear. Stop the job if a loose piece slides around or plastic gathers on the nozzle.

**Recover a section**  
If the break is clean, remove the print and measure to the last usable flat surface. Split the model there. Print the rest separately if the joint sees little stress. Expect the seam to show.

> Keep a drawer of answers. A labeled fit strip and a little bridge from a good run can save a whole evening of calibration.

[05 What failed first?](#page-5) · [06 From file to first layer](#page-6) · [42 Quick calculations](#page-42)

[Contents](#contents)

<a name="page-39"></a>

## 39 · How a filament printer works

Tooth marks on filament, a skip in a wall, a lifted corner. Each tells you where to pick up the trail.

<img src="images/nozzle.jpg" width="98%" alt="First pass">

_First pass · Illustration_

**Feed**  
The extruder grips the filament. A direct drive sits by the hotend. In a Bowden tube the longer strand can flex like a spring. Either drive can slip if the spool pulls back too hard.

**Melt**  
A heatsink and heat break keep the incoming strand stiff. The heater melts it near the nozzle. The sensor reads near the heater. Plastic rushing through can leave cooler than the display suggests.

**Lay down**  
The nozzle presses a bead onto the surface. Neighbors overlap and fuse while hot. Over a gap, a strand has only the far edge to catch it before it sags.

**Move**  
X and Y draw the layer. Z sets the next one above it. Watch a moving bed and a coupled-belt printer draw the same square. The motors divide the work quite differently.

**Cool**  
A line needs heat to bond and time to cool into shape. Uneven shrinkage pulls at corners. Hot walls above a cool base can build up stress hours after the first layer went down.

**Interpret**  
The slicer draws paths. Firmware times the moves and heat. Missing line in preview? Look at the model and slicer. Line in preview but missing from the print? Check feeding and motion.

> You’ll see two names for this family of printers, fused filament fabrication (FFF) and fused deposition modeling (FDM).

[11 Thin walls and missing lines](#page-11) · [24 Speed, heat and throughput](#page-24) · [48 What the first pass leaves](#page-48)

[Contents](#contents)

<a name="page-40"></a>

## 40 · Translate slicer language

One slicer asks for a fraction, another a percentage. Before borrowing a setting, read the tooltip for its units, sign and where it applies.

**Perimeters**  
Perimeters trace the edges of a layer. Wall loops count passes. Wall thickness asks for a distance. Top and bottom shells make solid skins. The wall inside a hole usually counts as “external.”

**Flow**  
Extrusion multiplier and flow ratio scale the amount extruded. A ratio of 0.98 means 98%. Firmware overrides can multiply that again. Maximum volumetric speed caps the rate in mm³/s.

**Tram / mesh / Z**  
A tilt across the plate? Tramming aligns the bed to XY travel. A local bump? A mesh maps the surface. The same wrong gap everywhere? Check the Z offset, your vertical reference correction.

**Skirt / brim / raft**  
A skirt circles the print without touching. A brim grips the edges. A raft puts a disposable platform under the whole piece. Allow extra time and plastic, and expect a different bottom finish.

**STL / STEP / 3MF**  
STL stores triangles. STEP can bring precise geometry into compatible CAD tools. A 3MF project can include units, parts and settings. Review overrides carefully when opening someone else’s file.

**Manifold**  
Picture a solid with an unbroken skin. Check for open seams and crossing surfaces. Inspect the slice after repair. The software may have filled your screw holes.

> The machine profile covers hardware, filament covers the spool and process covers the print. A stubborn local setting? Look for an object or region override.

[06 From file to first layer](#page-6) · [21 Walls, skins and detail](#page-21) · [24 Speed, heat and throughput](#page-24)

[Contents](#contents)

<a name="page-41"></a>

## 41 · Resin printing at home

Light cures liquid resin one layer at a time. The fine detail is tempting. Make room for washing, curing and contaminated waste before you buy.

**Before buying**  
Set aside a ventilated space with spill containment, washable surfaces and separate clean and dirty areas. Keep children and pets out. Read the safety guidance for resin, cleaner and equipment.

**Protect**  
Wear splash goggles, protective clothing and chemical-resistant gloves. Check both safety data sheets (SDS) for glove choice. Change soiled gloves promptly. Wash skin with soap and water, never solvent.

**Prepare**  
Choose a supported printer and resin profile. Orient to ease sudden changes in layer area. Support islands and avoid cup shapes that trap suction. Hollow prints need drains, vents and access to wash and cure inside.

**Print**  
Check the vat and film as directed. Test exposure on a small piece at your layer height, temperature and resin choice. After a failure, check for cured fragments before the plate descends.

**Wash and cure**  
Follow the specified wash liquid, wash time and post-cure schedule. Seal flammable cleaners away from ignition. Dry as directed before curing. Reject sealed pockets of liquid resin.

**Waste**  
“Water-washable” still leaves resin in the rinse. Keep resin, wash water, solvents and used wipes out of drains. Collect in compatible labeled containers. Follow local hazardous-waste rules.

> For eye contact, flush immediately with clean water and seek urgent medical guidance per the SDS. Stop work if a spill exceeds your training or equipment.

[16 Which filament fits the job?](#page-16) · [25 Supports that come away](#page-25) · [39 How a filament printer works](#page-39)

[Contents](#contents)

<a name="page-42"></a>

## 42 · Quick calculations

How much is really left on that reel? Keep the units straight and you can work it out on a scrap of paper.

**Filament length**  
For round filament, area = π × diameter² ÷ 4. A 1.75 mm strand has an area of about 2.405 mm². A meter fills about 2.405 cm³. At 1.24 g/cm³ it weighs 2.98 g/m.

**Remaining length**  
Divide the plastic’s net weight by grams per meter. At 2.98 g/m, 150 g gives about 50 m. Check your grade’s density, especially for filled or foaming filament.

**Project cost**  
Divide grams by 1,000 and multiply by the kilo price. A 180 g job at $24/kg uses $4.32 of plastic. Add any purge, rejects and consumables the estimate missed.

**Power**  
Multiply average kW by hours and local price per kWh. At 0.12 kW for 8 h at $0.25/kWh, you spend $0.24. The heater label gives a peak rating. Use a suitably rated meter for the average.

**Thickness**  
Divide roof thickness by layer height and round up. A 1.2 mm roof at 0.16 mm takes eight layers. With variable layers, check actual skin depth in preview.

**Time**  
If a “6 h” job takes 6 h 36 min, multiply similar estimates by 1.10. For a 10 h estimate, allow about 11 h on the machine plus setup and cooling.

> Watch the exponents. Speed uses mm/s, acceleration uses mm/s² and melt throughput uses mm³/s.

[21 Walls, skins and detail](#page-21) · [24 Speed, heat and throughput](#page-24) · [38 Can I save a long print?](#page-38)

[Contents](#contents)

<a name="page-44"></a>

## 44 · Inside a printed wall

Three orange loops hug the rim. We’ve stopped the ivory roof halfway across so you can follow a single strand out over the teal infill.

<img src="images/cover.jpg" width="98%" alt="Cutaway model. Each color marks a different kind of path.">

_Cutaway model. Each color marks a different kind of path. · Illustration_

**Read the edge**  
A nick across one orange strand might just spoil the finish. A crack running along a layer can take every wall with it. Trace the pull on the part before adding more walls.

**Follow the span**  
Stand the model on edge in preview. A teal line two layers down looks reassuring from above. Only a line touching the underside can support that first roof crossing.

> Hide all the solid top layers in preview. Bring back just one. Where does each strand land?

[21 Walls, skins and detail](#page-21) · [22 Infill pattern atlas](#page-22) · [45 Why a roof falls in](#page-45)

[Contents](#contents)

<a name="page-45"></a>

## 45 · Why a roof falls in

Give two lids the same roof thickness and one can still sag. The clue lies one layer below the roof.

<img src="images/bridge.jpg" width="98%" alt="Three orange strands droop below the pale paths they were meant to follow.">

_Three orange strands droop below the pale paths they were meant to follow. · Illustration_

**01  Inspect**  
Find the first solid roof layer in preview. Follow a strand across the widest part of an infill cell. Measure how far it travels between supports along that line.

**02  Isolate**  
Cut two shallow lids of equal size and height. Keep the same roof thickness. Bring the supports closer together on just one lid by increasing local infill.

**03  Decide**  
If only the denser lid closes, tighten the spacing. If both lids improve a little with each new solid layer, try two more roof layers at the original infill density.

> If the only gap runs along the rim, check where the roof overlaps the wall. More plastic in the middle won’t reach it.

[13 Bridges and curled edges](#page-13) · [14 Holes and ridges on top](#page-14) · [23 Specialized infill patterns](#page-23)

[Contents](#contents)

<a name="page-46"></a>

## 46 · Shift or echo?

Look at the silhouette. A shift moves the wall. Ringing leaves it in place with a row of ever fainter copies of the corner beside it.

<img src="images/echo.jpg" width="98%" alt="A magnified view of the ripples trailing the left corner.">

_A magnified view of the ripples trailing the left corner. · Illustration_

**Follow a corner**  
Stand a straightedge against the corner. A lasting step in the outline suggests lost position. Several faint copies of the corner side by side suggest vibration.

**Move the light**  
Skim a lamp beam across the face and turn the part a little. Watch the bands of light and shade travel across the ripples. A step keeps its sharp outline.

> Mark X and Y on the base before lifting the print. Keep the lamp in one spot for the next comparison.

[12 Layer shifts and ringing](#page-12) · [36 Maintain a reliable printer](#page-36) · [47 Test an echo](#page-47)

[Contents](#contents)

<a name="page-47"></a>

## 47 · Test an echo

A square tower gives you four sharp turns to study. Change only the acceleration and watch what happens to the ripples.

<img src="images/shift.jpg" width="98%" alt="A true shift for comparison. Every layer above the step stays offset.">

_A true shift for comparison. Every layer above the step stays offset. · Illustration_

**01  Set a control**  
Print a short hollow square. Put the seam on the far corner. Record wall acceleration and any firmware cap. Keep orientation, temperature and outer-wall speed fixed.

**02  Change one input**  
Halve outer-wall acceleration within machine limits. Verify the firmware accepts it. Compare the same face of both towers under low side light.

**03  Interpret**  
Quieter ripples suggest vibration. Check for play before tuning resonance. A lasting step calls for a drive check and a search for collision marks, even if slowing down hides it.

> Even stripes from end to end? Run Orca’s vertical fine artifact (VFA) speed test. Check speeds in preview and compare wall angles before picking the cleanest speed range.

[12 Layer shifts and ringing](#page-12) · [30 Bulging corners at speed](#page-30) · [46 Shift or echo?](#page-46)

[Contents](#contents)

<a name="page-48"></a>

## 48 · What the first pass leaves

The nozzle lays a flattened strand. Its neighbor should just meet it, leaving no ridge for the tip to plow through.

<img src="images/nozzle.jpg" width="98%" alt="The flat ring around the nozzle opening shapes the new bead against the plate.">

_The flat ring around the nozzle opening shapes the new bead against the plate. · Illustration_

**Read the line**  
Hold extrusion volume steady. Open the gap and the bead gets rounder and narrower. Close it and the plastic spreads sideways until the nozzle starts dragging through it.

**Read the group**  
One gorgeous line tells you little about how two will join. Check several passes well away from the turns, where pressure changes.

> Look at the top, turn the patch over and see if it holds together when you flex it. Read all three clues.

[08 Read the first layer](#page-8) · [31 Flow ratio by solid patches](#page-31) · [49 Map the build plate](#page-49)

[Contents](#contents)

<a name="page-49"></a>

## 49 · Map the build plate

Draw the plate on a scrap of paper. Mark the front. Print one patch in the middle and one near each usable corner.

<img src="images/gap.jpg" width="98%" alt="Enlarged gaps at left, joined lines in the middle, crowding at right.">

_Enlarged gaps at left, joined lines in the middle, crowding at right. · Illustration_

**01  Slice**  
Place five 20 mm squares, each exactly one first layer tall. Give all five the same fill direction. Keep clear of purge lines, clips and any excluded areas.

**02  Compare**  
Let the plate cool. Label the patches before lifting them. Write “apart,” “joined” or “ridged” on your map. Five matching faults suggest a global issue. One odd square points to a local one.

**03  Repeat**  
Clean and reseat the plate. On Klipper, check that startup probes a fresh mesh or loads the right saved one. A saved default no longer loads on its own. Don’t load an old mesh over a fresh one.

> Run the same five patches. If you fix one corner and spoil four, put the offset back. Check the trouble spot and see how closely the probe repeats.

[08 Read the first layer](#page-8) · [20 Plate compatibility and release](#page-20) · [48 What the first pass leaves](#page-48)

[Contents](#contents)

<a name="page-50"></a>

## 50 · A pin through a bore

One pin glides home. The other sticks halfway. Start with two round, parallel parts. Bore diameter minus pin diameter gives the total gap across the hole.

<img src="images/bore.jpg" width="98%" alt="Same nominal bore, two pin sizes. We’ve exaggerated the gaps so you can see them.">

_Same nominal bore, two pin sizes. We’ve exaggerated the gaps so you can see them. · Illustration_

**Find the choke point**  
Use a removable marking medium that suits the pin. Slide it in gently and look for rub marks. A short scuff at the mouth suggests flare. A stripe end to end may trace the seam.

**Check both ends**  
Try the pin from both ends. If it catches only at the plate side, fix that lip before opening up the whole bore. Check for taper and ovality, too.

> Shape, texture and alignment all change how a pin slides. Give the actual mating part the last word.

[09 Corners lift or the base flares](#page-9) · [33 Fit, clearance and holes](#page-33) · [51 A fit ladder you can keep](#page-51)

[Contents](#contents)

<a name="page-51"></a>

## 51 · A fit ladder you can keep

Put the pin and its test strip in the same drawer. This one assumes a 6.00 mm pin. Measure yours before drawing the holes.

<img src="images/fit.jpg" width="98%" alt="Bore diameters in mm. Count the notches to identify each hole.">

_Bore diameters in mm. Count the notches to identify each hole. · Illustration_

**01  Draw**  
For gaps of 0.10, 0.20, 0.30 and 0.40 mm per side, draw bores of 6.20, 6.40, 6.60 and 6.80 mm. Match the depth the pin will enter. Leave room for walls between holes.

**02  Match**  
Copy the final orientation, seam, walls and filament. A vertical test hole tells you little about a horizontal bore with a roof to bridge. Condition nylon before judging fit.

**03  Record**  
Work from tight to loose. Never force the pin. Mark where it first slides freely and where it starts to wobble too much. Repeat your pick twice. Write the profile revision on the strip.

> Testing an insert? Make a separate boss from the supplier’s pilot drawing. A smooth sliding fit tells you nothing about grip.

[33 Fit, clearance and holes](#page-33) · [37 Finish, join and add hardware](#page-37) · [50 A pin through a bore](#page-50)

[Contents](#contents)

## Sources and image credits

The 3D illustrations show idealized geometry with some exaggerated features. Photographs and slicer examples are credited to Prusa Research and the OrcaSlicer wiki.

- [theMouse](https://3dprinting.stackexchange.com/questions/10276)
- [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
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
