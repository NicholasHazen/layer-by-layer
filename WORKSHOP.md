# Workshop • Edition 7

[Complete binder](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Layer-by-Layer.pdf) · [Workshop PDF](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Workshop.pdf) · [Project kit](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Workshop-kit.zip) · [Book research](BOOKS.md) · [A–Z](#p128)

## P85

**What’s on your bench?**

[Print the two-sided index](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Desk-index.pdf) · [Cut out your own tabs and bookmarks](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Bench-cards.pdf)

### My print failed

[Match a photo (58)](ATLAS.md#photo-index) · [Spaghetti or nest (5)](README.md#page-5) · [First layer lifts (8)](README.md#page-8) · [PETG stuck to sheet (20)](README.md#page-20) · [Lift or flared base (9)](README.md#page-9) · [Threads between parts (10)](README.md#page-10) · [Walls peel apart or have gaps (11)](README.md#page-11) · [Layers jump (12)](README.md#page-12) · [Bridges sag (13)](README.md#page-13) · [Top has holes (14)](README.md#page-14) · [Part splits (15)](README.md#page-15)

### I need a better profile

[Pick a material (16)](README.md#page-16) · [Set temperature (17)](README.md#page-17) · [Choose infill (22)](README.md#page-22) · [Test melt capacity (29)](README.md#page-29) · [Translate a setting (72)](ATLAS.md#p72) · [Check my machine (80)](ATLAS.md#p80) · [MMU3 error codes (81)](ATLAS.md#p81) · [Improve finish (91)](#p91) · [Find lost speed (92)](#p92) · [Rank profiles (94)](#p94)

### I’m designing a part

[Check a fit (33)](README.md#page-33) · [Support a sideways peg (5)](README.md#page-5) · [Reduce bending (76)](ATLAS.md#p76) · [Heat and creep (77)](ATLAS.md#p77) · [Make a latch last (78)](ATLAS.md#p78) · [Design a case (87)](#p87) · [Measure hole pitch (88)](#p88) · [Stack clearances (89)](#p89) · [Edit CAD safely (90)](#p90) · [Select hardware (108)](#p108)

### I need to wire it

[Choose a resistor (95)](#p95) · [Use a meter (96)](#p96) · [Read a breadboard (97)](#p97) · [Size a supply (98)](#p98) · [Make a harness (99)](#p99) · [Repair solder (100)](#p100) · [Read a button (101)](#p101) · [Sensors share an address (102)](#p102) · [Drive a motor (103)](#p103)

### I’m in the shop

[Choose a process (107)](#p107) · [Locate a hole (109)](#p109) · [Measure laser kerf (110)](#p110) · [Set router feed (111)](#p111) · [Allow wood movement (112)](#p112) · [Bond a joint (113)](#p113) · [Make a cast copy (114)](#p114) · [Sew a circuit (115)](#p115) · [Size gears (116)](#p116)

### I want a working build

[Blink without delay (104)](#p104) · [Lay out a board (105)](#p105) · [Trace a reset or reboot (106)](#p106) · [Try a master study (117)](#p117) · [Sketch motion (120)](#p120) · [Build the beacon (125)](#p125) · [Verify wiring (126)](#p126) · [Browse books (127)](#p127) · [Find a term (128)](#p128)

## P86

**Workshop contents**

### Design & speed

- [87 · A case that opens twice](#p87)
- [88 · Measure something awkward](#p88)
- [89 · Will these parts always slide?](#p89)
- [90 · Build a drawing that can change](#p90)
- [91 · Spend time where light lands](#p91)
- [92 · How much room does 240 mm/s need?](#p92)
- [93 · Buy minutes with a wider line](#p93)
- [94 · Pick the winning profile](#p94)

### Electronics

- [95 · Light one LED on purpose](#p95)
- [96 · Use the meter without guessing](#p96)
- [97 · Read a breadboard from below](#p97)
- [98 · Budget the supply and the return](#p98)
- [99 · Make a harness you can repair](#p99)
- [100 · Judge a solder joint](#p100)
- [101 · Give a button a definite state](#p101)
- [102 · One I²C sensor or two?](#p102)
- [103 · Switch a small DC motor](#p103)
- [104 · Keep the controls responsive](#p104)
- [105 · From prototype to circuit board](#p105)
- [106 · Trace a reset or a dead light](#p106)

### Shop methods

- [107 · Choose the process by the edge](#p107)
- [108 · Choose a fastening strategy](#p108)
- [109 · A fixture for the second hole](#p109)
- [110 · Fit a laser-cut tab](#p110)
- [111 · Plan a router path](#p111)
- [112 · Let wood move](#p112)
- [113 · Glue that holds at the edge](#p113)
- [114 · Cast a flexible copy](#p114)
- [115 · Sew a soft circuit](#p115)
- [116 · Trade speed for torque](#p116)

### Master studies

- [117 · Make the invisible legible](#p117)
- [118 · Build the ugly hinge first](#p118)
- [119 · Earn a place in the tool chest](#p119)
- [120 · Collect motions, then mechanisms](#p120)
- [121 · Turn a chair into a joint library](#p121)
- [122 · Make the firmware confess](#p122)
- [123 · Design for a stranger’s hand](#p123)
- [124 · Make a swatch before a garment](#p124)

### Project

- [125 · Build a bench beacon](#p125)
- [126 · Wire, close and verify](#p126)

## P87

### A case that opens twice

The plug on the bench fits beautifully. Will the fat one in the kitchen drawer fit too? Try both before you decide where the board belongs.

![The slot runs straight toward the round locator. That buys room for a small error in peg spacing.](workshop/locator.png)

*The slot runs straight toward the round locator. That buys room for a small error in peg spacing.*

**Sketch three outlines**  Measure the board and its hole centers from two adjoining edges. Draw the tallest parts on both faces. Finally, sketch the plugs in place, the curve of each cable and a fingertip reaching in to press the latch.

**Give the board a seat**  Rest it on flat shoulders. One round hole locates the board. The second peg can slide along the slot while the sides resist rotation. Leave clearance around the screws. Try paper templates at the shortest and longest hole spacings. Both should sit flat and resist a gentle twist.

**Print the awkward corner**  Keep just the port, two posts and a strip of lid. Seat the board, plug in a cable and close the lid. Now take it all apart. If the captive nut makes a break for the floor, change its pocket or the order of assembly.

> Check the space above the tallest part with both board and posts at their upper limits. Leave some breathing room.

[Prusa • Design](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135) · [Protolabs • FDM](https://www.hubs.com/knowledge-base/how-design-parts-fdm-3d-printing/)

[Page 88](#p88) · [Page 89](#p89) · [Page 125](#p125) · [All tasks](#p85)

## P88

### Measure something awkward

The hole centers are right there, plain as day, and there’s nowhere to put the calipers. You can get the pitch from two measurements at the edges.

- **Outside span** · 42.20 mm
- **Inside gap** · 35.80 mm
- **Center pitch** · 39.00 mm

**Take the long and short spans**  Imagine a line through both centers. Measure from far edge to far edge, then across the narrow gap on that same line. Average the two. The radii cancel even for unequal holes. Here (42.20 + 35.80) / 2 = 39.00 mm.

**Watch where the jaws touch**  Use the inside jaws for the wide span and the outside jaws on the web if they reach. Beware of bevels and flared rims. A handy dodge is to fit two snug pins, measure over both and subtract half the sum of their diameters.

**See how well it repeats**  Clean and zero the jaws. Measure lightly from both faces. If readings wander by 0.15 mm, that last 0.01 mm on the display won’t settle a 0.05 mm fit. Print a two-hole strip before committing to the whole plate.

> Pencil a mark on the reference face and edge. Write down the spread as well as the dimension you chose.

[Engineers Black Book](https://www.engineersblackbook.com/)

[Page 33](README.md#page-33) · [Page 51](README.md#page-51) · [Page 90](#p90) · [All tasks](#p85)

## P89

### Will these parts always slide?

Swap the drawers. Does the bottom one stick in the top opening? A good fit is lovely. A whole batch of drawers that fit anywhere is even better.

- **Tongue** · 9.90 ± 0.10
- **Groove** · 10.35 ± 0.15
- **Total gap** · 0.20–0.70 mm

**Check the two extremes**  All dimensions are in mm. The narrowest groove and fattest tongue leave 10.20 − 10.00 = 0.20 total clearance. At the other extreme, 10.50 − 9.80 = 0.70. Only a centered tongue shares that gap equally between the two sides.

**Choose where it rubs**  A short raised strip can guide a long drawer. Recess the middle so a slight bow clears. Bevel the entrance and keep the seam, brim scar and elephant’s foot away from the sliding faces.

**Mix up the samples**  Print test strips in their working orientations at the center and edges of the bed. Mark each location before lifting them. Try every pairing cold and again in use. These example limits describe what the design needs. Measure what your printer delivers.

> If one pair rattles while another binds, shorten the contact or reduce the variation. A wider groove adds rattle.

[Protolabs • FDM](https://www.hubs.com/knowledge-base/how-design-parts-fdm-3d-printing/)

[Page 33](README.md#page-33) · [Page 51](README.md#page-51) · [Page 88](#p88) · [All tasks](#p85)

## P90

### Build a drawing that can change

The new board is six millimeters wider. Of course it is. Which holes should move with it, and which socket has to stay put?

- **Board width** · 38 mm
- **Side gap** · 0.5 mm each
- **Wall** · 2.4 mm each

**Name the dimensions**  For a centered tray, inside width = board + 2 × gap. Add both walls and you get 43.8 mm outside. Drive the lid from that same expression. Now change the board to 44 mm. Both pieces should grow to 49.8 mm outside.

**Pin down what stays put**  If the case must plug into a fixed socket, locate the connector from a named reference plane. Lay out the holes from the board origin. Attach sketches to stable planes where you can. A rounded edge can vanish on the next rebuild.

**Give the model a stretch**  Take one dimension to each useful extreme. Slice a view through the corners, check the wall left around each port and run an interference check. Export the mesh in millimeters. Measure a familiar span in the slicer before you hit Print.

> Keep the CAD file, matching export and a photo of the fit together. A mesh forgets why the holes are there.

[MIT • Fabrication](https://fab.cba.mit.edu/classes/863.23/) · [Prusa • Design](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135)

[Page 87](#p87) · [Page 89](#p89) · [Page 125](#p125) · [All tasks](#p85)

## P91

### Spend time where light lands

Take the part to the desk where it’ll sit. Under the lamp, every step on that shallow dome may show. Would twice as many layers do anything for the upright lettering?

![Look under the roof. The same number of layers makes a thinner skin when you reduce layer height.](workshop/skin.jpg)

*Look under the roof. The same number of layers makes a thinner skin when you reduce layer height.*

**Follow the light**  Try adaptive layers on the curve. For tiny type, zoom in on the preview. Does every stroke get a path? Check line width. On a tall flat face, look for the seam, vibration and changes of speed before spending time on finer layers.

**Keep the roof intact**  Six solid layers at 0.20 mm give you 1.20 mm. Drop to 0.15 mm and you’ll need eight to match it. Check minimum shell thickness and variable heights. In preview, find the first strands that bridge the infill and see how far they reach.

**Make two little proofs**  Crop a sample that keeps the curve, label and one mating edge. Print both settings with the same orientation and spool. Photograph them in low side light. Gauge the edge and compare the full job’s time estimates.

> Pick the quickest one that fits and looks good from the chair. Save the photo with the preset.

[Prusa • Design](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135) · [Prusa • Flow limits](https://help.prusa3d.com/article/max-volumetric-speed_127176)

[Page 21](README.md#page-21) · [Page 26](README.md#page-26) · [Page 47](README.md#page-47) · [All tasks](#p85)

## P92

### How much room does 240 mm/s need?

Watch the nozzle round a tiny corner. By the time it gets going, it’s already time to brake. Let’s work out how much straight track it needs.

- **Acceleration** · 3,000 mm/s²
- **Target** · 240 mm/s
- **Run needed** · 19.2 mm

**Do the distance check**  Start and end at rest with equal, constant acceleration and braking. Total distance = v²/a. Here that’s 9.6 mm to speed up and another 9.6 mm to slow down. On an 8 mm straight, peak speed is √(a × length), about 155 mm/s.

**Find the hold-up**  Compare speed, volumetric flow and layer time in preview. A steady flow ceiling on long runs points to melt capacity. Tiny islands may need cooling time. Time a few typical layers at the printer too. Firmware limits can be invisible in preview.

**Choose your experiment**  On small repeats, simplify hidden detail or round sharp turns where the fit allows. On long walls, test the filament’s flow limit. If you see echoes, inspect the motion system and follow the printer’s tuning guide.

> Corner speed, look-ahead, smoothing and axis limits change the result. Stay within the machine’s acceleration limits.

[Klipper • Resonance](https://www.klipper3d.org/Resonance_Compensation.html) · [Prusa • Flow limits](https://help.prusa3d.com/article/max-volumetric-speed_127176)

[Page 24](README.md#page-24) · [Page 29](README.md#page-29) · [Page 47](README.md#page-47) · [All tasks](#p85)

## P93

### Buy minutes with a wider line

One less lap around a big box sounds like an easy win. Can the hot end keep up? Read each bead size as width × layer height, both in mm.

- **Narrow path** · 0.45 × 0.20 mm
- **Wide path** · 0.60 × 0.25 mm
- **Tested cap** · 12 mm³/s

**Ask how fast it can melt**  Estimate flow in mm³/s as width × layer height × speed. At the example cap, the narrow path can run at about 133 mm/s and the wide one at 80 mm/s. Rounded bead models differ. Check flow preview with a proven profile for your nozzle.

**Count the laps**  A straight 1.8 mm wall might take four 0.45 mm lines or three 0.60 mm lines. Count the paths in preview, including any gap fill. If both jobs run at the melt limit, the same volume takes about the same time to extrude.

**Inspect the fiddly bits**  Check roof thickness, fine vertical detail and small holes. Count the lines around a screw boss and in a narrow rib. Print the widest fast section and look for dull streaks. Check that the layers still hold together.

> Wider lines help when turns and travel eat the time. At the flow limit, ask where you can safely use less plastic.

[Prusa • Flow limits](https://help.prusa3d.com/article/max-volumetric-speed_127176) · [Protolabs • FDM](https://www.hubs.com/knowledge-base/how-design-parts-fdm-3d-printing/)

[Page 24](README.md#page-24) · [Page 29](README.md#page-29) · [Page 72](ATLAS.md#p72) · [All tasks](#p85)

## P94

### Pick the winning profile

The 43-minute part looks terrific. Then you try to slide the tab in. It won’t go. Write down what a keeper has to do before you fall for the time estimate.

- **A • 64 min** · 10.06 mm
- **B • 49 min** · 10.01 mm
- **C • 43 min** · 9.86 mm

**Give the slot a job**  Our slot has to take a 9.95 mm gauge and refuse a 10.15 mm one. We also want a clean roof and no visible echoes at arm’s length. All three samples look good. Only A and B pass both gauge checks.

**Change one speed at a time**  Keep A as your control. For B, speed up hidden paths. For C, speed up the outer walls too. Repeat A and B with the same dry spool. Swap bed positions. Try a cold start and a warm plate. Log starts, keepers, actual minutes and grams on 56.

**Let one reject settle it**  Run four full jobs each on A and B, one part per job. Say A gets four keepers in 4 × 64 = 256 min, or 64 min each. B takes 4 × 49 = 196 min. With one reject that’s 196 ÷ 3 = 65.3 min per keeper. A wins. If all four B parts pass, B wins at 49 min each.

> Include scrap when you divide time and grams by keepers. Zero keepers? Mark the batch failed. Save the project, photos and settings.

[Prusa • Flow limits](https://help.prusa3d.com/article/max-volumetric-speed_127176) · [Klipper • Resonance](https://www.klipper3d.org/Resonance_Compensation.html)

[Page 27](README.md#page-27) · [Page 31](README.md#page-31) · [Page 91](#p91) · [All tasks](#p85)

## P95

### Light one LED on purpose

Trace the drawing with a fingertip. Start at pack positive, close the switch on paper and follow the line home. Leave the glue capped and the leads long.

![Follow the top wire to the right. The bar on the LED symbol marks the cathode, toward negative.](workshop/loop.png)

*Follow the top wire to the right. The bar on the LED symbol marks the cathode, toward negative.*

**Pick a red LED**  Choose one rated for at least 10 mA continuous. Add a 470 Ω, ¼ W resistor and a switched holder for three alkaline AAs. With 4.5 V from the pack and 2.0 V across the LED, expect (4.5 − 2.0) / 470 ≈ 5.3 mA.

**Allow for fresh cells**  Try 4.95 V at the pack, a low LED drop of 1.8 V and a resistor 5% below nominal. That gives about 7.1 mA and 0.022 W in the resistor. Check those limits for your parts. Each parallel LED branch needs its own resistor.

**Try it on the breadboard**  Cells out, mark the cathode from the part drawing. Build the loop on 97. Wire switched positive through 470 Ω to the anode and the cathode to negative. Check the path. Fit cells and switch on. In DC volts, measure across the LED, then across the resistor.

> Expect about 2.0 V and 2.5 V. Dark with almost no drop across the resistor? Little current flows. Trace the loop on 96. Remove the cells before changing any wires.

[Adafruit • LEDs](https://learn.adafruit.com/all-about-leds/forward-voltage-and-kvl) · [Adafruit • Meters](https://learn.adafruit.com/multimeters/overview)

[Page 96](#p96) · [Page 97](#p97) · [Page 126](#p126) · [All tasks](#p85)

## P96

### Use the meter without guessing

Does this wire go where you think it goes? Is there voltage when it gets there? Same meter, same probes, two different jobs. Start with the circuit switched off.

- **Black lead** · COM
- **Red lead** · V / Ω
- **Live check** · DC volts

**Start with the beep**  On these isolated low-voltage builds, remove power and discharge capacitors before continuity or resistance tests. Touch the tips together to hear the beep and check lead resistance. It beeps below a set resistance. A joint can still fail under load.

**Check voltage in parallel**  Select DC volts and a range above the expected supply. Clip black to pack negative and touch red to switched positive. Repeat with the LED lit. To read the resistor’s drop, put a tip at each end. Mind the pad next door.

**Get current from the drop**  Across 470 Ω, a 2.35 V drop means 0.005 A, or 5 mA. You can leave the circuit intact. For a direct reading, use a correctly fused current input in series. Across a supply, current mode can cause a short.

> Put the red lead back in V/Ω before you put the meter away. Odds are you’ll reach for volts first tomorrow.

[Adafruit • Meters](https://learn.adafruit.com/multimeters/overview) · [Adafruit • LEDs](https://learn.adafruit.com/all-about-leds/forward-voltage-and-kvl)

[Page 95](#p95) · [Page 98](#p98) · [Page 106](#p106) · [All tasks](#p85)

## P97

### Read a breadboard from below

There’s a neat trick hiding under all those holes. Each little strip of spring metal grips several leads and connects them. Find the strips and the drawing gets easier.

![This is a top view. Each shaded strip links its holes underneath. Check how yours is wired.](workshop/bread.png)

*This is a top view. Each shaded strip links its holes underneath. Check how yours is wired.*

**Map the hidden strips**  Power off, check A10 to E10, E10 to F10 and A10 to A11. On a common board only the first pair connects. Check each long power rail from end to end. Some have a gap right in the middle.

**Make three connections**  Run switched positive to A10. Put the 470 Ω resistor from E10 to E14. Fit the LED anode at B14 and cathode at B17. Take D17 to negative. Notice how each pair of leads shares a strip even with empty holes between.

**Trace the loop**  Compare the three strips with page 95. Both resistor legs in one strip would bypass the resistor. Check the resistor and return paths before powering up. Fit stranded wire with suitable pins and keep heavy loads off the board.

> Take a photo straight down and mark the three connections. Then you can put the loose jumper back where it belongs.

[Adafruit • Breadboard](https://learn.adafruit.com/breadboards-for-beginners/breadboards) · [Adafruit • Meters](https://learn.adafruit.com/multimeters/overview)

[Page 95](#p95) · [Page 96](#p96) · [Page 100](#p100) · [All tasks](#p85)

## P98

### Budget the supply and the return

Does the display reboot the instant the lights go white? Before you open the code, follow the cable the two share. A supply can look fine at idle.

- **Controller** · 0.08 A
- **12 pixels × 60 mA** · 0.72 A
- **Total at 5 V** · 0.80 A / 4 W

**What runs at the same time?**  Here we’ve allowed 60 mA per older RGB NeoPixel at full white. Check the figures for your model and include startup peaks. A regulated 5 V, 1.5 A supply gives you some room for startup here, provided the wiring, connectors and protection all suit the load.

**Count the trip back**  At 0.80 A a 0.40 Ω loop, plugs included, drops 0.32 V. That leaves 4.68 V at the load from a 5.00 V source. Heat loss is I²R, about 0.26 W. A poor contact can put much of that heat in one tiny spot.

**Catch the change**  Feed the lights from a rated distribution point. Keep their load off the controller pin. Measure DC volts at the source, controller and last pixel with the lights off, then as they switch to full white. See 96 for probes. A meter can miss a brief dip. Try the reset test on 106.

> Voltage good at the source but low at the far end? Check the plugs. Shorten the run or use thicker wire. Check wire rating, protection and drop separately. Keep heavy loads off thin jumpers.

[Adafruit • Pixels](https://learn.adafruit.com/adafruit-neopixel-uberguide/powering-neopixels) · [Adafruit • Wiring](https://learn.adafruit.com/wires-and-connections)

[Page 96](#p96) · [Page 106](#p106) · [Page 103](#p103) · [All tasks](#p85)

## P99

### Make a harness you can repair

A neatly laced harness can look magnificent with the lid off. Try opening the lid with everything plugged in. That’s when you find out where you needed another inch.

- **Fixed run** · Solid or stranded
- **Moving lid** · Flex-rated cable
- **Service joint** · Keyed pair

**Find an actual pair**  Match pin count, spacing, current rating, mating cycles and room for a finger on the latch. Check the housing, terminal, wire gauge, insulation diameter and crimp die as a set. One maker can sell dozens of incompatible plugs.

**Spend one terminal on practice**  Strip to the terminal drawing. On a two-wing crimp, the front wings grip the strands and the rear pair support the insulation. Check for nicked strands and stray copper. Verify latch engagement and pull strength to the supplier’s spec.

**Give the hinge some slack**  Anchor the jacket before the joint. Leave a gentle loop clear of screw paths. Label both ends by pin number looking into the mating face. Test each wire end to end and check for unwanted connections to its neighbors.

> With power off, open the lid fully ten times. Watch the tightest bend. If it’s at a solder joint, add an anchor.

[Adafruit • Wiring](https://learn.adafruit.com/wires-and-connections)

[Page 96](#p96) · [Page 100](#p100) · [Page 125](#p125) · [All tasks](#p85)

## P100

### Judge a solder joint

A bright bead can sit on the lead with a sliver of daylight under it. Look where the solder meets the pad. That’s the interesting bit.

![In section, trace the solder from lead to pad. Alloy and cooling affect the sheen.](workshop/joint.png)

*In section, trace the solder from lead to pad. Alloy and cooling affect the sheen.*

**Free up both hands**  Disconnect all power. Clamp the board, use local fume extraction and wear eye protection. Pick electronics flux and a clean, tinned tip wide enough to touch lead and pad. Use the recommended heat for board and alloy.

**Watch the solder spread**  Heat lead and pad together. Feed solder to the hot surfaces and watch it flow onto both. Withdraw the solder, then the iron. Hold still until the joint sets. Look for a smooth curve into the pad. Lead-free joints can look dull.

**Know when to stop**  Use a loupe. If the solder missed an edge, add flux and reheat. Wick up bridges with suitable braid and lift braid and iron together. If a pad shifts, stop and inspect its trace. Verify continuity and isolation before restoring power.

> Anchor the wire. Solder creeps up between strands and stiffens them. The first bend beyond that stiff spot takes the strain.

[Adafruit • Solder](https://learn.adafruit.com/adafruit-guide-excellent-soldering/common-problems)

[Page 96](#p96) · [Page 99](#p99) · [Page 105](#p105) · [All tasks](#p85)

## P101

### Give a button a definite state

A button that counts presses while nobody’s in the room probably has a floating input. A pull-up resistor gives the open switch a steady HIGH between taps.

![D2 reads the junction. The resistor limits current when the button closes the path to ground.](workshop/button.png)

*D2 reads the junction. The resistor limits current when the button closes the path to ground.*

**Find the right legs**  Power off, check which legs of the button connect only when pressed. Two on the same side may already be joined. On an Arduino Uno R3, wire a normally open pair between D2 and GND. Set D2 to INPUT_PULLUP for the internal resistor.

**Expect LOW when pressed**  Power up. Released, D2 should read HIGH, close to the logic supply. Pressed, it should read LOW, near 0 V. On another board check thresholds, safe input voltage and pull-up support before wiring it this way.

**Catch the bounce**  Log raw changes with their times. Restart a timer at each change. Try accepting a state once it holds steady for 20 ms. Count only the change into LOW. Adjust the wait to suit this switch and the shortest tap you care about.

> Try twenty taps and one long hold. Expect twenty counts plus one. If you get another on release, check which changes you count.

[Adafruit • Inputs](https://learn.adafruit.com/adafruit-arduino-lesson-6-digital-inputs/arduino-code) · [Arduino • Debounce](https://raw.githubusercontent.com/arduino/arduino-examples/main/examples/02.Digital/Debounce/Debounce.ino)

[Page 96](#p96) · [Page 104](#p104) · [Page 106](#p106) · [All tasks](#p85)

## P102

### One I²C sensor or two?

Two boards, one address on the scanner. Which one answered? You can’t tell yet. Label them A and B and give each a turn on its own.

![SDA carries data to SD0 or SD1. SCL carries the clock to SC0 or SC1. Power and pull-ups omitted.](workshop/i2c.png)

*SDA carries data to SD0 or SD1. SCL carries the clock to SC0 or SC1. Power and pull-ups omitted.*

**Find a missing sensor**  Power off to wire. Use short leads, common ground and the marked pins. A board that takes 5 V may still use 3.3 V logic. Check VCC, signal limits and pull-up voltages on each branch. Fit a bidirectional level shifter if needed. Pick a shared speed. Scan each board alone for its seven-bit address and check its device ID if available.

**Check the idle lines**  Both should sit high. A low line can mean a short, an unpowered board or a busy device. Check for pull-ups on each branch. Two 4.7 kΩ resistors in parallel give 2.35 kΩ. Check sink current and rise time before adding more.

**Same address? Give each board its own turn**  Use jumpers for different addresses if you can. Both fixed at 0x48? Power off. Wire A to channel 0 and B to 1 of a TCA9548A multiplexer. Power up. For A, write byte 0x01 to the multiplexer at 0x70 (default), send STOP, then read 0x48. For B, write 0x02 to 0x70, send STOP, then read 0x48.

> Leave both temperature sensors plugged in. Alternate readings. Hold a warm finger near A. Its reading should climb first. Let it settle and try B. Did the right one move each time?

[Adafruit • I²C](https://learn.adafruit.com/working-with-i2c-devices/pull-up-resistors) · [Adafruit • TCA9548A](https://cdn-learn.adafruit.com/downloads/pdf/adafruit-tca9548a-1-to-8-i2c-multiplexer-breakout.pdf)

[Page 96](#p96) · [Page 101](#p101) · [Page 106](#p106) · [All tasks](#p85)

## P103

### Switch a small DC motor

Two brief moments decide a lot about a motor circuit. At startup the winding can draw a hefty current. At switch-off that current still needs somewhere to go.

![One direction, brushed DC only. Diode cathode to motor positive. Q is a logic-level N-channel MOSFET.](workshop/motor.png)

*One direction, brushed DC only. Diode cathode to motor positive. Q is a logic-level N-channel MOSFET.*

**Allow for a stuck shaft**  Find stall current at your voltage in the motor data. Choose a protected supply and a driver that can handle startup, steady current and heat. To reverse, use a suitable H-bridge with the winding current path its maker specifies.

**Trace the loop**  Wire motor positive to its rated supply and negative to drain. Tie source to ground shared with the controller. Fit a suitable flyback diode across the motor, anode at drain. Keep this loop short. Follow the driver’s bypass guidance.

**Read the fine print**  Threshold only tells you when conduction starts. Find the on-resistance specified at your actual gate voltage. Match the gate resistor to the controller and switching rate. Add a gate pull-down to ground for reset. A protected module saves some work.

> Secure the motor. Test unloaded with a current limit. It should stay off at reset. Never run a winding from a GPIO pin.

[Adafruit • Motor](https://learn.adafruit.com/adafruit-arduino-lesson-13-dc-motors/transistors)

[Page 98](#p98) · [Page 104](#p104) · [Page 106](#p106) · [All tasks](#p85)

## P104

### Keep the controls responsive

A blinking light is easy. Catching a quick tap while the light is off is the fun part. Let the button and the light each have a turn on every trip through the loop.

- **Read** · Sample D2
- **Decide** · Accept an edge
- **Write** · Update LED

**Look at the clock and keep going**  In C++, test `now - then >= interval` each pass. On the Uno use unsigned long for all three values. Read millis() into now and keep the last event time in then. With short intervals and regular checks, subtraction works across a timer rollover.

**Remember the last press**  Save the raw button reading, when it changed and the last accepted state. Each stable press toggles blink mode. While it’s on, a separate timer flips the built-in LED every 500 ms. One full blink takes a second.

**Listen for trouble**  Try the button alone, then the LED alone. Log changes only. If a print statement changes the result, check for blocked writes or tight timing. Replay the six samples on 122 to catch a press that counts twice.

> Hold the button through reset. The companion sketch should start with the LED off. Release, tap to blink, tap again to stop.

[Arduino • Timing](https://raw.githubusercontent.com/arduino/arduino-examples/main/examples/02.Digital/BlinkWithoutDelay/BlinkWithoutDelay.ino) · [Arduino • Debounce](https://raw.githubusercontent.com/arduino/arduino-examples/main/examples/02.Digital/Debounce/Debounce.ino) · [Making Embedded Systems](https://www.oreilly.com/library/view/making-embedded-systems/9781098151539/)

[Page 101](#p101) · [Page 103](#p103) · [Page 106](#p106) · [All tasks](#p85)

[Project instructions and files](kit)

## P105

### From prototype to circuit board

A connector can pass every electrical check and still face the wall. Lay it on a paper copy of the board and try plugging in the cable before you order copper.

![A board study. Find pin one, room for the plug and the copper a washer might touch.](workshop/pcb.jpg)

*A board study. Find pin one, room for the plug and the copper a washer might touch.*

**Give each wire a name**  In the schematic, name connections by job. Add pin numbers, values, test points and power flags as needed. Compare symbol pins with the data sheet and footprint. Run electrical rules checks and account for every warning.

**Lay out real parts**  Match the footprint to the maker’s dimensioned drawing. Print at 100%, check scale with a ruler and set the parts on the paper. Add screws and washers. Can the driver reach? Try the cable. Check both faces in the case.

**Check what the shop will see**  Put bypass parts close to their pins. Keep fast loops short with a continuous return. Apply the shop’s trace, hole and clearance limits. Refill copper zones and run design rules checks. Open the exported copper, mask, outline and drills in a viewer.

> Keep the board revision, schematic, parts list, shop files and a photo of the first one that works.

[KiCad • First board](https://docs.kicad.org/9.0/en/getting_started_in_kicad/getting_started_in_kicad.html)

[Page 99](#p99) · [Page 100](#p100) · [Page 126](#p126) · [All tasks](#p85)

## P106

### Trace a reset or a dead light

“It worked until I closed the lid.” Leave it half open. Does it still work? A lid can tug a wire, pinch a loop or press a perfectly good reset button.

- **Dead** · Supply first
- **Resets** · Load step
- **Intermittent** · Movement

**Follow a dark LED**  Measure pack voltage, switched positive and the drop across the series resistor. Good supply but no drop? Look for an open loop or a reversed LED. Nearly full supply across the resistor? Look for a short across the LED.

**Does the display reboot when the lights turn white?**  Set the meter to DC volts (96). Clip black to local negative and touch red to positive at each stop. Compare the supply, controller rail and last pixel with lights off and as they turn white. Compare with the device’s voltage range and check cable drop (98). Steady? A meter can miss brief dips. Try minimum capture or suitable isolated low-voltage test gear. Read the reset log if available.

**Close it a little at a time**  Power off, check suspect leads for breaks and unwanted contact as you move the lid. Look for a screw touching copper, a lead tugging on its connector or a wire caught at the rim. Swap in a cable you trust before you edit the code.

> Note the exact angle where it quit. Change one thing and try that angle again. Then fit every screw and give it one more go.

[Adafruit • Meters](https://learn.adafruit.com/multimeters/overview) · [Adafruit • Solder](https://learn.adafruit.com/adafruit-guide-excellent-soldering/common-problems)

[Page 96](#p96) · [Page 98](#p98) · [Page 99](#p99) · [All tasks](#p85)

## P107

### Choose the process by the edge

Sight down the end of the part. Same outline all the way through? A sheet of stock and one cut path might buy you back Saturday afternoon.

- **Flat panel** · Cut sheet
- **Deep recess** · Mill or laminate
- **Curved duct** · Print in sections

**Give the printer the fun bit**  Say you need a flat back, four accurate holes and a grip that fits your palm. Cut the back from stable sheet, buy the fasteners and print the grip. Now three people can try three grip sizes on the very same panel.

**Pick the stock**  Plywood takes ordinary hardware well if you leave enough wood around the edges. Acrylic lets you see inside but can crack under a countersunk head. Aluminum carries heat and electricity. Isolate circuits, deburr cable holes and check the grade suits the process.

**Time the whole job**  A ten-minute cut followed by an hour of sanding loses to a clean twenty-minute cut. Count setup, stock prep, supports, deburring, inserts, finish and assembly. What would a second copy cost? How about a repair?

> Join two offcuts the way you’ll join the real parts. You can tug on that little sample, which is more than you can do with a rendering.

[MIT • Fabrication](https://fab.cba.mit.edu/classes/863.23/) · [Protolabs • CNC](https://www.hubs.com/knowledge-base/how-design-parts-cnc-machining/) · [Protolabs • FDM](https://www.hubs.com/knowledge-base/how-design-parts-fdm-3d-printing/)

[Page 16](README.md#page-16) · [Page 41](README.md#page-41) · [Page 110](#p110) · [All tasks](#p85)

## P108

### Choose a fastening strategy

It’s easy to fall for a screw that goes in nicely the first time. Take the lid off five times. How does it feel going back on for the sixth?

![Three stages of a mounting boss. Ring and head simplified. Take pocket dimensions from the insert maker’s drawing.](workshop/boss.jpg)

*Three stages of a mounting boss. Ring and head simplified. Take pocket dimensions from the insert maker’s drawing.*

**Can you reach the back?**  A through-bolt, washer and retained nut give you replaceable threads. Give a captive nut a way into its pocket and flats to keep it from spinning. If you can only reach the lid from outside, try a threaded insert.

**Read the box**  M3 × 0.5 gives the nominal major diameter (3 mm) and pitch (0.5 mm). Give the cover a clearance hole. Underneath, a tap drill, a pilot for a screw driven into plastic and a pocket for an insert call for three different holes.

**Print a strip of bosses**  Bracket the recommended pocket size with a few near neighbors. Print in the final orientation. Follow the maker’s installation method and leave room for displaced plastic. Slice a spare open. Check the fill around the knurls and the wall left over.

> Try the real washer stack. Reject a cracked boss, a spinning insert, a raised rim or a screw that bottoms out before it clamps the lid.

[SPIROL • Inserts](https://www.spirol.com/resources/white-papers/how-to-design-the-proper-hole-for-heat-ultrasonic-inserts/) · [ISO metric threads](https://www.engineeringtoolbox.com/metric-threads-d_777.html)

[Page 79](ATLAS.md#p79) · [Page 89](#p89) · [Page 109](#p109) · [All tasks](#p85)

## P109

### A fixture for the second hole

One blank, one hole, one pencil mark. Now someone wants nineteen more, all alike. Time for a few well-placed stops.

![Top and side views. The blank rests on three pads, touches two stops along one edge and meets the third at its end.](workshop/fixture.png)

*Top and side views. The blank rests on three pads, touches two stops along one edge and meets the third at its end.*

**Give the blank a home**  Set a rectangular blank on three spaced pads. Snug one long edge against two stops, then slide the end to the third. Leave a little gap in the corner for burrs. Mark the top face so you can’t make a mirror image by mistake.

**Clamp over the pads**  Thin stock bows if you clamp over empty space. Fasten the fixture to the machine. Allow for backing and a clear drill exit. If the bit needs a guide, fit a rated bushing. A printed hole wears out in a hurry.

**Check the first piece**  With the spindle stopped, check chuck and clamp clearance. Protect your eyes, tie back hair and take off gloves. Set speed for the bit and stock from machine data. Measure the hole from both reference edges.

> Lift and reseat the blank three times. Does it land in the same place? Brush the pads clean. One stray chip can tilt the whole batch.

[CCOHS • Drilling](https://www.ccohs.ca/oshanswers/safety_haz/metalworking/drillpresses.html) · [Protolabs • CNC](https://www.hubs.com/knowledge-base/how-design-parts-cnc-machining/)

[Page 88](#p88) · [Page 108](#p108) · [Page 112](#p112) · [All tasks](#p85)

## P110

### Fit a laser-cut tab

Use stock approved for your laser. Rule out PVC and unknown coatings. Start extraction and stay with the cut.

- **Drawn square** · 20.00 mm
- **Loose piece** · 19.84 mm
- **Opening** · 20.16 mm

**Keep the little square**  Cut on the line with compensation off. The beam makes the square smaller and the opening bigger. Subtract the square’s width from the opening and halve the difference. Here the kerf is 0.16 mm. Measure both axes on the same face. Watch for taper and char.

**Cut a comb**  Measure your sheet. If you need a 3.08 mm slot and the beam adds 0.16 mm, draw it 2.92 mm wide. Add slots on either side in 0.05 mm steps. If your software offsets the cut for you, enter finished sizes and let it do the arithmetic.

**Label the keeper**  Try an offcut of the mating sheet in each slot. Circle the one that fits the way you want. Write the sheet lot, face, focus, power and speed right on the comb. Next time a sheet feels a hair thicker, you’ll know where to start.

> Try a whole corner before cutting the set. A comb tooth can flex where a closed slot can’t. Ten snug tabs can split a panel.

[MIT • Laser safety](https://ehs.mit.edu/workplace-safety-program/laser-cutter-safety/) · [Make: Design for CNC](https://www.makershed.com/products/make-design-for-cnc)

[Page 89](#p89) · [Page 107](#p107) · [Page 111](#p111) · [All tasks](#p85)

## P111

### Plan a router path

Roll a coin into the corner of a little box. See that sliver of daylight? That’s the bit of stock a round cutter will leave in your square pocket.

- **Example spindle** · 12,000 rpm
- **2 flutes** · 0.04 mm/tooth
- **Feed** · 960 mm/min

**Make room for the tab**  A 6 mm end mill leaves an inside radius of at least 3 mm. Round the tab, cut a little relief past the corner (a dogbone), or use a smaller cutter if it can reach. A touch more radius gives the tool a smoother ride.

**Work out the feed**  Feed = rpm × cutting edges × chip load. These numbers show the math. Get starting values from the toolmaker for your stock, engagement, stickout and machine rigidity. Too little feed can make the bit rub. Check chip clearance and actual rpm.

**Rehearse the cut**  Simulate with the right units, stock, work origin, tool length, clamps and safe heights. Cut pockets and inside features while the stock has support. Check tabs or other hold-downs before cutting the outline. Use the machine’s prove-out procedure.

> Leave the stock clamped while you check the first pocket for width, depth and corner fit. You still know exactly where zero is.

[PreciseBits • Feeds](https://www.precisebits.com/tutorials/calibrating_feeds_n_speeds.htm) · [Protolabs • CNC](https://www.hubs.com/knowledge-base/how-design-parts-cnc-machining/)

[Page 107](#p107) · [Page 109](#p109) · [Page 110](#p110) · [All tasks](#p85)

## P112

### Let wood move

A solid panel can fit beautifully in February and split in July. The wood changes width with humidity. That printed rail across the grain would rather stay put.

![Fix the center. Slot the ends across the grain. Keep each washer bearing on both sides of its slot all the way along.](workshop/grain.png)

*Fix the center. Slot the ends across the grain. Keep each washer bearing on both sides of its slot all the way along.*

**Read the end grain**  Mark the grain. Wood usually moves little along the fibers, more across them and more along the growth rings than across the rings. Use species data for the moisture range the piece will see. Green-to-oven-dry figures cover quite a different trip.

**Share the travel**  Say the panel gains 4 mm in width from the driest to the dampest season. Fix the middle and each edge travels 2 mm. If you’re building halfway through that range, leave about 1 mm each way at each edge, plus fitting tolerance.

**Let the screws slide**  Lengthen the rail’s end holes in the direction of travel. Span each slot with a flat bearing head or washer that won’t wedge in it. Use sliding fittings or shoulder hardware that holds the rail without pinning it tight. Skip the continuous glue line here.

> Slot a scrap and run the washer from end to end. Check that it bears on solid material and the rail misses its neighbors both ways.

[Wood Database](https://www.wood-database.com/wood-articles/dimensional-shrinkage/) · [The Anarchist’s Tool Chest](https://lostartpress.com/products/the-anarchists-tool-chest)

[Page 89](#p89) · [Page 109](#p109) · [Page 113](#p113) · [All tasks](#p85)

## P113

### Glue that holds at the edge

Stick a strip of tape to the bench. Peel one end up. Now stick it back down and pull along the bench. You’ve just met two very different jobs for the same glue.

- **Peel** · Edge lifts
- **Shear** · Faces slide
- **Remedy** · Return flange

**Put the overlap to work**  A folded lip or shallow rebate seats the parts and helps keep a free edge from peeling up. An offset pull can still bend a single lap joint. Try a balanced double lap if alignment matters.

**Read the small print**  Check both materials, working temperature and cure conditions. Some plastics need a primer or a fastener. Test a hidden spot. Clean and abrade in the maker’s specified order. Follow the safety sheet for ventilation and protective gear.

**Glue two scraps alongside**  Match the surface prep, mix ratio, glue thickness and clamps on the real job. Bring the faces together without squeezing the joint dry. Allow the full cure. Test the scraps under the load and humidity the finished piece will see.

> Where did the break start? A clean break at one face suggests poor adhesion. Torn fibers or glue left on both faces tell a different story.

[WEST • Preparation](https://www.westsystem.com/instruction/epoxy-basics/surface-preparation/) · [WEST • Clamping](https://www.westsystem.com/us/instruction/epoxy-basics/bonding-and-clamping/)

[Page 37](README.md#page-37) · [Page 107](#p107) · [Page 112](#p112) · [All tasks](#p85)

## P114

### Cast a flexible copy

A flat-backed badge takes two pours. The first fills the space around the badge. The second fills the space the badge leaves behind.

- **Box volume** · 60 cm³
- **Silicone mold** · 45 cm³
- **Flexible copy** · 15 cm³

**Try a patch**  Silicone remembers every layer line. Finish the master and test the mold silicone on a small patch. Partly cured resin prints can leave it tacky. Follow both suppliers’ directions for sealing, release, ventilation and protective gear. Use dedicated tools.

**Make the mold**  Fix the badge flat side down in a sealed, leakproof box. Subtract the solid master’s 15 cm³ from 60 cm³ to get 45 cm³ of silicone before waste. Allow a little extra. Follow the stated ratio by weight or volume. Mix, pour, let the mold cure, then remove the master.

**Cast the copy**  Choose a compatible flexible casting compound. Test cure and release on spare mold material. Measure the cavity volume. Here it’s 15 cm³ before waste. Multiply by density in g/cm³ for grams and allow for waste. Mix, pour, cure and demold as both suppliers direct.

> Light the copy from the side. The same missing corner every time suggests trapped air. Bubbles all over? Check the mix and the pour.

[Formlabs • Molds](https://formlabs.com/blog/how-to-make-silicone-molds/)

[Page 37](README.md#page-37) · [Page 107](#p107) · [Page 113](#p113) · [All tasks](#p85)

## P115

### Sew a soft circuit

Lay a sleeve flat and you’ve got a fine place for a circuit. Bend your elbow and half the drawing folds over the other half. Try it on a scrap first.

- **Pack + →** · Optional switch
- **Switch or pack + →** · Module +
- **Module − →** · Pack −

**Sew two paths**  Match a current-limited LED module to a removable low-voltage pack. Fit detachable snaps at pack and module. Sew from pack + through an optional switch to module + and from module − back to pack −. Keep thread tails apart and insulate crossings.

**Test the bare stitching**  Leave pack and module unsnapped. Close the switch if fitted. Use the meter on resistance (96), first flat, then folded. Each path should conduct end to end. An open reading flags a break. The paths must stay isolated. If they conduct across the fold, look for loose threads touching. Opening the switch should break the positive path.

**Try the bend**  Add the two path resistances. At 30 Ω total, 10 mA drops 0.30 V in the thread. Losing too much? Try flexible insulated wire. Reinforce the board edge. Snap in the module, then the pack. Flex the cloth. Check brightness and try the switch if fitted.

> Check the snap spacing in a fold. Bare snaps must never touch the opposite path. Remove the pack and module before washing. Follow care instructions.

[Adafruit • Thread](https://learn.adafruit.com/conductive-thread/overview) · [Make: Wearable Electronics](https://www.makershed.com/products/make-wearable-electronics)

[Page 95](#p95) · [Page 96](#p96) · [Page 99](#p99) · [All tasks](#p85)

## P116

### Trade speed for torque

Put a pencil dot on each gear. Turn the small one three times and watch the big one come around twice. That slower turn buys you more torque.

![24 teeth drive 36. These simplified teeth show the ratio. Generate proper conjugate tooth profiles for working gears.](workshop/gears.jpg)

*24 teeth drive 36. These simplified teeth show the ratio. Generate proper conjugate tooth profiles for working gears.*

**Count the teeth**  For two external gears, output speed = input speed × driver teeth / driven teeth. At 90 rpm a 24-tooth driver turns a 36-tooth gear at 60 rpm the other way. You’d get 1.5× the torque in a lossless pair. Losses trim that figure.

**Mark the centers**  For standard unshifted spur gears, match module and pressure angle. Pitch diameter = module × teeth. With a 1 mm module you get 24 and 36 mm pitch diameters. Half their sum gives the nominal center spacing, 30 mm.

**Try a scrap housing**  Print or cut a strip with both shaft holes. With power off, turn the pair through several revolutions. Mark any tight spot. Once per turn? Check for a gear running off center. Tight all the way? Check spacing and tooth thickness.

> Put a pointer on the output and reverse direction to check backlash. A display can forgive play that spoils a positioning jig.

[KHK • Gear geometry](https://khkgears.net/new/gear_knowledge/gear_technical_reference/calculation_gear_dimensions.html) · [507 Mechanical Movements](https://507movements.com/)

[Page 76](ATLAS.md#p76) · [Page 103](#p103) · [Page 120](#p120) · [All tasks](#p85)

## P117

### Make the invisible legible

In Open Circuits, Windell Oskay and Eric Schlaepfer let us peer inside familiar things. Try the same trick with a print. Which wall would you like to see through?

![A cutaway roof. Follow a single line across the middle sample. Where does it touch down? Where does it cross air?](workshop/skin.jpg)

*A cutaway roof. Follow a single line across the middle sample. Where does it touch down? Where does it cross air?*

**Pick one puzzle**  Find a print with a sunken top. In the slicer, stop at the last infill layer, the first roof layer and the last roof layer. Save or sketch each view. Pin one corner to the same spot on the page so your eye can travel between them.

**Open a window**  Copy the CAD body and cut a window through the roof and side. Compare it with the slicer views. Printing that window adds new perimeter walls. Label the cutaway as a teaching model and keep the original preview handy for the actual paths.

**Borrow a desk lamp**  Set the print on matte paper. Skim a broad light across the face. Turn the print a quarter turn. A ridge gives itself away as its shadow changes. A streak of pigment usually keeps its outline.

> Keep one whole view and one close-up. Try a caption that explains a consequence. Try “The strand sags where it misses the rib.”

[Open Circuits](https://nostarch.com/open-circuits)

[Page 44](README.md#page-44) · [Page 45](README.md#page-45) · [Page 91](#p91) · [All tasks](#p85)

## P118

### Build the ugly hinge first

Adam Savage likes an assembly you can take apart. Let’s see how far we can get with a hinge, a lid and a cable before we even have a box.

- **Round one** · Card + tape
- **Round two** · Two real screws
- **Round three** · Actual cable

**Make it collide**  Cut scraps to the outside sizes of the lid and back. Tape the hinge line. Add a block the size of the fattest plug. Swing the lid and trace the space it needs. If you hear cardboard crunch, you’ve just saved yourself a reprint.

**Change one thing**  Shim the hinge axis outward. Try a lift-off cover alongside it. Time the trip in to the connector, out with the plug and back to a closed case. Count tools, loose parts and hands. Three hands is usually a design problem.

**Now get out the calipers**  Swap the tape for the actual hinge or a small printed corner. Fit the real cable bundle. Watch the bend as you open the lid. When it clears, mark the holes on the mock-up and measure their positions for CAD.

> Photograph the version that jammed. Circle the collision. In six months someone will suggest that very hinge again. It might be you.

[Every Tool’s a Hammer](https://www.simonandschuster.com/books/Every-Tools-a-Hammer/Adam-Savage/9781982113483)

[Page 87](#p87) · [Page 99](#p99) · [Page 125](#p125) · [All tasks](#p85)

## P119

### Earn a place in the tool chest

Christopher Schwarz fits a workshop’s worth of carefully chosen tools into a chest. Try his idea on the square foot of bench beside your vise.

- **Layout** · Square + scribe
- **Hold** · Vise + soft jaws
- **Verify** · Gauge + light

**Watch where you reach**  Make five small brackets alike. Lay out just the tools the first one takes. Each time you reach beyond the mat, jot down what you needed to do. “Hold this upright while I mark it” gives you a better shopping list than “more clamps.”

**Check your favorites**  Flip the square against a straight edge. Do the two marks agree? Close clean caliper jaws and check a known size. Snug up the vise. Look for bruises, a lifted workpiece or crooked jaws. Even a beautifully made tool can be wrong for the job.

**Build the tray last**  Give the tools you use most a spot either hand can find. Protect sharp edges in slots. Trace around the matching gauge so its absence shows up at a glance. Keep measuring faces away from metal chips, grit and glue.

> Make another bracket next week. Which step still goes wrong or takes two setups? Buy or build for that one step, then try again.

[The Anarchist’s Tool Chest](https://lostartpress.com/products/the-anarchists-tool-chest) · [Engineers Black Book](https://www.engineersblackbook.com/)

[Page 88](#p88) · [Page 96](#p96) · [Page 109](#p109) · [All tasks](#p85)

## P120

### Collect motions, then mechanisms

Here’s a puzzle to take browsing through Henry T. Brown’s drawings. Your hand can turn a little wheel all day, but the job calls for a short, gentle push.

![One slider-crank at both ends of its stroke. The pin circles the fixed center. The slider travels in a straight line.](workshop/crank.png)

*One slider-crank at both ends of its stroke. The pin circles the fixed center. The slider travels in a straight line.*

**Draw the push**  Mark both ends of the slider’s travel 30 mm apart. Put the crank center on the slider’s line. Cut a card crank with a 15 mm radius to the pin and a rod with 75 mm between pins. Join with paper fasteners. Fold a channel for the slider.

**Make nine pencil marks**  Start with the crank pointing straight away from the slider. Mark the slider position at 0°, then every 22.5° through 180°. Count both ends. See how the nine marks bunch up near the ends? They span 30 mm.

**Change pencils**  Finish the turn in the same steps with a second color. The return marks should land on the first set. If they miss, check the guide and pin play. Want a pause at one height? Try a cam. For fine travel over many turns, try a screw.

> Before adding power, trace one full turn on paper. Look for collisions and pinch points. What happens if something blocks the slider?

[507 Mechanical Movements](https://507movements.com/) · [KHK • Gear geometry](https://khkgears.net/new/gear_knowledge/gear_technical_reference/calculation_gear_dimensions.html)

[Page 76](ATLAS.md#p76) · [Page 109](#p109) · [Page 116](#p116) · [All tasks](#p85)

## P121

### Turn a chair into a joint library

Pick a chair in Make: Design for CNC and cover up all but one corner. How did those parts get together? Try the joint on a little desk organizer.

- **Locate** · Tab shoulder
- **Lock** · Removable key
- **Release** · Finger clearance

**Draw the way in**  Sketch a tab sticking through a side panel. Slip a removable cross-key through the bit that sticks out. Color the faces that bear weight, the ones that locate the tab and the ones that need breathing room. Add an arrow for each assembly move.

**Cut three cousins**  Measure the sheet. Cut three short slots around that thickness and label them in the waste margin. Try the best fit in a whole corner with the real cutter radius and key. Add the next panel. Can you still get your fingers on the key?

**Save the recipe**  Give every slot the same measured thickness parameter plus your fit allowance. Apply cutter compensation in one place. Save the sample. Pencil the supplier, date, cutting process and which face was up right on the scrap.

> The corner tells you the pieces go together. Keep this study at desk scale. A chair needs structural design and testing before anybody sits down.

[Make: Design for CNC](https://www.makershed.com/products/make-design-for-cnc)

[Page 89](#p89) · [Page 110](#p110) · [Page 111](#p111) · [All tasks](#p85)

## P122

### Make the firmware confess

Borrow a trick from Elecia White’s approach to embedded systems. Give the button the same six readings on every test. Read down each pair. The last number counts presses so far.

- **0 ms LOW • 0** · 5 ms HIGH • 0
- **12 ms LOW • 0** · 31 ms LOW • 0
- **32 ms LOW • 1** · 52 ms LOW • 1

**Catch the first press**  Boot with the button released and stable HIGH. Require 20 ms of quiet. At 12 ms the last bounce restarts the clock. At 31 ms only 19 ms have passed. Count one press at 32 ms. The button is still down at 52 ms, so the count stays at one.

**Lend it a clock**  Put the decision in a function that accepts time and a raw pin level. Call it once for each sample, even when the level stays LOW. Compare the running count after every call. Shift the start to 16 ms before timer rollover and replay with the same gaps.

**Invite the switch back**  Try the same logic on your board. Capture a troublesome press and replay its readings. If the replay passes while the real switch fails, check pin setup, sample spacing, supply noise and the switch itself.

> Keep the trace as a test. Add a button held through reset, a long hold and a quick release. Nobody’s thumb can bounce quite the same way twice.

[Making Embedded Systems](https://www.oreilly.com/library/view/making-embedded-systems/9781098151539/) · [Arduino • Timing](https://raw.githubusercontent.com/arduino/arduino-examples/main/examples/02.Digital/BlinkWithoutDelay/BlinkWithoutDelay.ino)

[Page 101](#p101) · [Page 104](#p104) · [Page 106](#p106) · [All tasks](#p85)

## P123

### Design for a stranger’s hand

Borrow a question from Don Norman’s work. Can a newcomer tell what to do at a glance? Hand them your latest creation. Now put your hands in your pockets.

- **Find** · Which control?
- **Act** · Which direction?
- **Confirm** · What changed?

**Give them one job**  “Show me that this bench is occupied.” Set out two unpowered card mock-ups. Put a switch on the back of one and a labeled rocker beside a big light on the other. Ask where they’d start and how they’d know it worked.

**Resist the urge to help**  Watch the first reach. Do they turn the box over? What do they call the light? If everybody says “power light,” that tiny label has a lot of explaining to do. Enlarge the legend or put the light next to the thing it describes.

**Make the answer obvious**  Try a tactile cue, a mark that shows switch position or two clearly labeled states. Check for glare from the usual angle. Give people a clue besides red and green. Try again with a new pair of hands under the final lighting.

> Record the first unexpected move in one line. You’ll know the change helped when the next person goes straight to the right control.

[The Design of Everyday Things](https://www.nngroup.com/books/design-everyday-things-revised/)

[Page 87](#p87) · [Page 101](#p101) · [Page 125](#p125) · [All tasks](#p85)

## P124

### Make a swatch before a garment

Kate Hartman’s Make: Wearable Electronics starts small and builds up. Fish a cuff out of the scrap bin. How many ways can you close a circuit with it?

- **Touch** · Two fabric pads
- **Press** · Foam spacer
- **Fasten** · Conductive snap

**Sew three switches**  Try two facing pads of conductive cloth on a hinged flap. Put a perforated insulating spacer between a second pair. For the third switch, sew on a metal snap. Label both tails of each switch. Leave the electronics disconnected.

**Give the cuff a wrist**  Measure open and closed resistance on the bench, then around a sleeve. Bend your wrist. Does anything close by accident? How hard do you have to press? Does it release every time? A snap can be quiet on the bench and chatter on a walk.

**Check what the pin sees**  Will the closed switch pull your low-voltage input down to a valid LOW? With a 10 kΩ external pull-up to 3.3 V and 1 kΩ through the switch to ground, the pin sees about 0.30 V. Check your board’s input limits.

> Sew the winner into a removable patch. Pin the other two to a card with your readings. That’s the first page of your own fabric sample book.

[Make: Wearable Electronics](https://www.makershed.com/products/make-wearable-electronics) · [Adafruit • Thread](https://learn.adafruit.com/conductive-thread/overview)

[Page 95](#p95) · [Page 115](#p115) · [Page 122](#p122) · [All tasks](#p85)

## P125

### Build a bench beacon

A strip of tape on the lid gives this little red light a job. “Recording.” “Glue still wet.” “I’ve counted those screws.” The switched battery pack stays outside.

![CAD illustration, 64 × 36 × 20.4 mm. We haven’t built or checked the fit of this design.](workshop/assembled.jpg)

*CAD illustration, 64 × 36 × 20.4 mm. We haven’t built or checked the fit of this design.*

**Raid the parts drawer**  Grab a meter, breadboard and flanged red 5 mm LED rated for at least 10 mA continuous. Add a switched 3 × AA alkaline pack with flexible leads, a 470 Ω, ¼ W resistor, heat shrink, nonconductive glue, two M3 × 20 mm pan heads and two M3 nuts. Choose a clamp that grips both leads and can’t pass through the 8 × 5 mm exit at any angle.

**Print the little gauge**  Start opposite the hex. Try the lens in the 5.1, 5.3 and 5.5 mm holes. It should slip through and stop at the flange. Check the 3.5 mm screw hole and 5.8 mm nut seat across flats. Tune Beacon.scad to your parts before printing the box.

**Slice the shell**  For a cool indoor desk, try PLA, a 0.4 mm nozzle, 0.20 mm layers and three walls. Set the base open side up and the lid flat. Preview the short bridges over the nut pockets underneath. Keep supports out of the screw holes.

> Try the empty box first. Seat the nuts from below. Both screws should catch without poking through. Save the label for last.

[Adafruit • LEDs](https://learn.adafruit.com/all-about-leds/forward-voltage-and-kvl) · [Adafruit • Wiring](https://learn.adafruit.com/wires-and-connections)

[Page 95](#p95) · [Page 108](#p108) · [Page 126](#p126) · [All tasks](#p85)

[Project instructions and files](kit)

## P126

### Wire, close and verify

The meter leads need a little elbow room. Take both readings on the breadboard, while you can still reach every connection.

![Inside the lid, with the base posts outlined. Lay the resistor flat in the 15.6 mm of inside depth.](workshop/wiring.png)

*Inside the lid, with the base posts outlined. Lay the resistor flat in the 15.6 mm of inside depth.*

**Light it in the open**  Cells out, mark the cathode from the LED drawing. Build and check the loop on 97. Fit cells and switch on. In DC volts, measure across the LED, then the resistor. On 4.5 V, expect about 2.0 V and 2.5 V. Pencil both readings inside the lid.

**Make three joints**  Remove cells. Follow the soldering precautions on 100. Slip sleeves on first. Support, solder and inspect each splice. Shrink each sleeve separately away from the shell. Check for shorts. Refit cells and try the light. Remove cells again.

**Close by hand**  Fit the LED from below. Glue the flange and let it cure. Smooth the exit. Clamp both insulated wires inside. Keep slack clear of the posts. The lid should sit flush before the screws go in. Snug them by hand. Tug gently. Reopen to check the slack and joints stayed put.

> Close up. Refit cells. Switch ten times and move the cord gently. Flicker, pinching or slip? Remove cells and fix it. Desk use only. Never use this as a safety signal.

[Adafruit • LEDs](https://learn.adafruit.com/all-about-leds/forward-voltage-and-kvl) · [Adafruit • Solder](https://learn.adafruit.com/adafruit-guide-excellent-soldering/common-problems) · [Adafruit • Meters](https://learn.adafruit.com/multimeters/overview)

[Page 95](#p95) · [Page 97](#p97) · [Page 100](#p100) · [All tasks](#p85)

[Project instructions and files](kit)

## P127

[A shelf worth borrowing from • annotated book research](BOOKS.md)

## P128

### Alphabetical index

- [Acceleration · 92](#p92)
- [Adhesion · 8](README.md#page-8)
- [Adhesives · 113](#p113)
- [AMS · 82](ATLAS.md#p82)
- [Arduino · 104](#p104)
- [Backlash · 116](#p116)
- [Battery · 95](#p95)
- [Beacon · 125](#p125)
- [Bearing faces · 121](#p121)
- [Bending · 76](ATLAS.md#p76)
- [Boss · 108](#p108)
- [Breadboard · 97](#p97)
- [Bridge · 13](README.md#page-13)
- [Button · 101](#p101)
- [CAD · 90](#p90)
- [Caliper · 88](#p88)
- [Casting · 114](#p114)
- [Chip load · 111](#p111)
- [Clamping · 109](#p109)
- [Clearance · 89](#p89)
- [Connector · 99](#p99)
- [Creep · 77](ATLAS.md#p77)
- [Crimp · 99](#p99)
- [Current · 96](#p96)
- [Debounce · 101](#p101)
- [Delamination · 70](ATLAS.md#f21)
- [Diode · 103](#p103)
- [Drying · 19](README.md#page-19)
- [Elephant’s foot · 61](ATLAS.md#f03)
- [Enclosure · 87](#p87)
- [Epoxy · 113](#p113)
- [Extrusion · 67](ATLAS.md#f15)
- [Fatigue · 78](ATLAS.md#p78)
- [Feed rate · 111](#p111)
- [Firmware · 104](#p104)
- [Fixture · 109](#p109)
- [Flow ratio · 31](README.md#page-31)
- [Gears · 116](#p116)
- [Ghosting · 63](ATLAS.md#f07)
- [Grain · 112](#p112)
- [Heat · 77](ATLAS.md#p77)
- [Hinge · 118](#p118)
- [Holes · 33](README.md#page-33)
- [I²C · 102](#p102)
- [Infill · 22](README.md#page-22)
- [Insert · 108](#p108)
- [Jam · 35](README.md#page-35)
- [Jig · 109](#p109)
- [Kerf · 110](#p110)
- [L-shaped test · 5](README.md#page-5)
- [Laser · 110](#p110)
- [Layer height · 91](#p91)
- [Layer shift · 63](ATLAS.md#f07)
- [LED · 95](#p95)
- [Meter · 96](#p96)
- [MMU3 · 81](ATLAS.md#p81)
- [MOSFET · 103](#p103)
- [Motor · 103](#p103)
- [Nozzle · 93](#p93)
- [PCB · 105](#p105)
- [Peg, unsupported · 5](README.md#page-5)
- [PETG stuck · 20](README.md#page-20)
- [Pitch · 88](#p88)
- [PLA · 16](README.md#page-16)
- [Polarity · 95](#p95)
- [Pressure advance · 30](README.md#page-30)
- [Purge · 83](ATLAS.md#p83)
- [Reboot · 106](#p106)
- [Resin · 41](README.md#page-41)
- [Resistor · 95](#p95)
- [Retraction · 32](README.md#page-32)
- [Ringing · 47](README.md#page-47)
- [Seam · 26](README.md#page-26)
- [Sensor · 102](#p102)
- [Slot · 89](#p89)
- [Solder · 100](#p100)
- [Spaghetti · 5](README.md#page-5)
- [Speed · 92](#p92)
- [Stringing · 66](ATLAS.md#f13)
- [Support · 25](README.md#page-25)
- [Switch · 101](#p101)
- [Thread · 108](#p108)
- [Tolerance · 89](#p89)
- [Torque · 116](#p116)
- [Travel · 26](README.md#page-26)
- [Voltage · 96](#p96)
- [Walls peel apart · 11](README.md#page-11)
- [Warping · 9](README.md#page-9)
- [Wire · 99](#p99)
- [Wood · 112](#p112)
- [XY compensation · 75](ATLAS.md#p75)
- [Z reference · 80](ATLAS.md#p80)
