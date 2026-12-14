# Workshop • Edition 4

[Complete binder](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Layer-by-Layer.pdf) · [Workshop PDF](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Workshop.pdf) · [Project kit](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Workshop-kit.zip) · [Book research](BOOKS.md) · [A–Z](#p128)

## P85

**What are you trying to do?**

### My print failed

[Match a photo (58)](ATLAS.md#photo-index) · [First layer lifts (8)](README.md#page-8) · [Corners curl (9)](README.md#page-9) · [Threads between parts (10)](README.md#page-10) · [Walls have gaps (11)](README.md#page-11) · [Layers jump (12)](README.md#page-12) · [Bridges sag (13)](README.md#page-13) · [Top has holes (14)](README.md#page-14) · [Part splits (15)](README.md#page-15)

### I need a better profile

[Pick a material (16)](README.md#page-16) · [Set temperature (17)](README.md#page-17) · [Choose infill (22)](README.md#page-22) · [Test melt capacity (29)](README.md#page-29) · [Translate a setting (72)](ATLAS.md#p72) · [Check my machine (80)](ATLAS.md#p80) · [Improve finish (91)](#p91) · [Find lost speed (92)](#p92) · [Rank profiles (94)](#p94)

### I’m designing a part

[Check a fit (33)](README.md#page-33) · [Reduce bending (76)](ATLAS.md#p76) · [Heat and creep (77)](ATLAS.md#p77) · [Make a latch last (78)](ATLAS.md#p78) · [Design a case (87)](#p87) · [Measure hole pitch (88)](#p88) · [Stack clearances (89)](#p89) · [Edit CAD safely (90)](#p90) · [Select hardware (108)](#p108)

### I need to wire it

[Choose a resistor (95)](#p95) · [Use a meter (96)](#p96) · [Read a breadboard (97)](#p97) · [Size a supply (98)](#p98) · [Make a harness (99)](#p99) · [Repair solder (100)](#p100) · [Read a button (101)](#p101) · [Find a sensor (102)](#p102) · [Drive a motor (103)](#p103)

### I’m in the shop

[Choose a process (107)](#p107) · [Locate a hole (109)](#p109) · [Measure laser kerf (110)](#p110) · [Set router feed (111)](#p111) · [Allow wood movement (112)](#p112) · [Bond a joint (113)](#p113) · [Cast a mold (114)](#p114) · [Sew a circuit (115)](#p115) · [Size gears (116)](#p116)

### I want a working build

[Blink without delay (104)](#p104) · [Lay out a board (105)](#p105) · [Trace a reset (106)](#p106) · [Try a master study (117)](#p117) · [Sketch motion (120)](#p120) · [Build the beacon (125)](#p125) · [Verify wiring (126)](#p126) · [Browse books (127)](#p127) · [Find a term (128)](#p128)

## P86

**Workshop contents**

### Design & speed

- [87 · A case that opens twice](#p87)
- [88 · Measure something awkward](#p88)
- [89 · Will these parts always slide?](#p89)
- [90 · Build a drawing that can change](#p90)
- [91 · Spend time where light lands](#p91)
- [92 · Why 250 mm/s never arrives](#p92)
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
- [102 · Find a missing I²C sensor](#p102)
- [103 · Switch a small DC motor](#p103)
- [104 · Keep the controls responsive](#p104)
- [105 · From prototype to circuit board](#p105)
- [106 · It worked until I closed the lid](#p106)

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

A beautiful enclosure can fail the first time you change a cable. Begin with the plug in your hand. Its path through the wall will tell you where the board belongs.

![The posts carry the board. Leave room beside them for the tool that will put it there.](workshop/case.jpg)

*The posts carry the board. Leave room beside them for the tool that will put it there.*

**Draw three outlines**  Measure the board and locate hole centers from two adjacent edges. Add the tallest parts on both faces. Draw a third envelope around the connected plugs, the bend in each lead and the space for a fingertip on each latch.

**Choose what locates**  Seat the board on flat shoulders. Give one feature the job of locating it and a second feature the job of stopping rotation. Leave clearance elsewhere. Four tight printed pegs can turn a small pitch error into a bent board.

**Print the inconvenient corner**  Cut the model down to the port, two posts and a strip of lid. Fit a real cable. Seat the board, close the lid, then remove the board in reverse. A captive nut that falls out halfway needs a pocket or a different assembly order.

> Keep the tallest component below the lid even when the board and posts are at their highest limits.

[Prusa • Design](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135) · [Protolabs • FDM](https://www.hubs.com/knowledge-base/how-design-parts-fdm-3d-printing/)

[Page 88](#p88) · [Page 89](#p89) · [Page 125](#p125) · [All tasks](#p85)

## P88

### Measure something awkward

The jaws of a caliper can touch an edge. They cannot touch the center of a hole. Give them two edges and let the arithmetic find the center.

- **Outside span** · 42.20 mm
- **Inside gap** · 35.80 mm
- **Center pitch** · 39.00 mm

**Work along one line**  For two circular holes, measure the farthest edges along the line joining their centers, then the nearest edges on that same line. Half the sum cancels the radii, even if the holes differ in size. Here (42.20 + 35.80) / 2 = 39.00 mm.

**Know the contact**  Use the inside jaws for the wide span and the outside jaws on the web if accessible. Chamfers, flare and short jaws can move the contact. Alternatively seat two close-fitting pins, measure over both and subtract half the sum of their diameters.

**Control the drawing**  Zero the clean jaws. Repeat from both faces with light pressure. If readings vary by 0.15 mm, a final display digit of 0.01 mm cannot rescue a 0.05 mm clearance. Print a two-hole strip before committing the whole plate.

> Mark the reference face and edge on the part. Record the spread alongside the nominal measurement.

[Engineers Black Book](https://www.engineersblackbook.com/)

[Page 33](README.md#page-33) · [Page 51](README.md#page-51) · [Page 90](#p90) · [All tasks](#p85)

## P89

### Will these parts always slide?

A perfect fit on Monday may be a jam by Friday. Design for the widest tongue meeting the narrowest groove, then check the opposite pair for rattle.

- **Tongue** · 9.90 ± 0.10
- **Groove** · 10.35 ± 0.15
- **Total gap** · 0.20–0.70 mm

**Find both extremes**  All dimensions are in mm. Minimum opening 10.20 minus maximum tongue 10.00 leaves 0.20 total. Maximum opening 10.50 minus minimum tongue 9.80 leaves 0.70. Only a centered tongue divides the gap equally between two sides.

**Put the allowance where it earns its keep**  A short locating land can guide a long drawer. Relieve the middle to escape bowed walls. Add a lead-in at the mouth. Keep the seam, brim scar and elephant’s foot away from the contact strip.

**Prove the envelope**  Print mating strips in the intended orientations at the center and edges of the bed. Label pairs before removal. Try every combination cold and again under service conditions. These example limits are a design requirement, not a printer accuracy claim.

> If the loose pair rattles while the tight pair binds, reduce variation or shorten contact before enlarging the groove.

[Protolabs • FDM](https://www.hubs.com/knowledge-base/how-design-parts-fdm-3d-printing/)

[Page 33](README.md#page-33) · [Page 51](README.md#page-51) · [Page 88](#p88) · [All tasks](#p85)

## P90

### Build a drawing that can change

A useful model answers a question. If the board grows six millimeters wider, which holes move and what must stay exactly where it was?

- **Board width** · 38 mm
- **Side gap** · 0.5 mm each
- **Wall** · 2.4 mm each

**Name the independent dimensions**  For a centered tray, inside width = board + 2 × gap. Outside width adds two walls. Here the result is 43.8 mm. Change the board to 44 mm and expect 49.8 mm outside. Link the lid to the same expression.

**Preserve the interface**  Anchor the connector to a datum plane if the socket location is fixed by another product. Constrain the hole pattern from the board origin. Reference sketches and named planes where possible. A fillet edge can disappear after a rebuild.

**Try to break it**  Change one parameter to its smallest and largest useful value. Section through each corner, inspect remaining wall around cutouts, then run an interference check. Export the mesh with explicit millimeter units and verify one known span in the slicer.

> Save the editable model, the exact exported revision and a photo of its fit together. A mesh forgets your design decisions.

[MIT • Fabrication](https://fab.cba.mit.edu/classes/863.23/) · [Prusa • Design](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135)

[Page 87](#p87) · [Page 89](#p89) · [Page 125](#p125) · [All tasks](#p85)

## P91

### Spend time where light lands

Hold the part where it will live. A shallow dome catches every layer line under a desk lamp. A vertical label might gain almost nothing from twice as many layers.

![Follow the paths under the roof. Changing height also changes the thickness of a fixed layer count.](workshop/skin.jpg)

*Follow the paths under the roof. Changing height also changes the thickness of a fixed layer count.*

**Choose the surface**  For a shallow slope, try adaptive layers near the curve. For small lettering, inspect actual wall paths, line width and missing strokes. For a tall flat face, compare seam placement, vibration and speed changes before lowering layer height.

**Hold thickness steady**  Six solid layers at 0.20 mm make 1.20 mm. At 0.15 mm, allow eight for the same roof. Check minimum shell thickness, variable layers and the first bridge over infill in preview. A thinner layer can leave a weaker roof if you keep the count.

**Run a fair trial**  Cut a small sample containing the highlight, the label and a mating edge. Keep orientation and filament fixed. Photograph both in raking light. Check the mating edge with the same gauge and compare the sliced time for the full job.

> Choose the fastest sample that passes at the viewing distance and fits. Keep the evidence beside the preset.

[Prusa • Design](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135) · [Prusa • Flow limits](https://help.prusa3d.com/article/max-volumetric-speed_127176)

[Page 21](README.md#page-21) · [Page 26](README.md#page-26) · [Page 47](README.md#page-47) · [All tasks](#p85)

## P92

### Why 250 mm/s never arrives

A printer spends much of a small part getting up to speed and slowing down again. A high number in the speed box may describe a journey longer than the part.

- **Acceleration** · 3,000 mm/s²
- **Target** · 240 mm/s
- **Run needed** · 19.2 mm

**Estimate the runway**  For constant acceleration from rest and equal braking to rest, total length = v²/a. Each ramp takes 9.6 mm here. On an 8 mm isolated straight the triangular peak is √(a × length), about 155 mm/s. A corner carried at speed changes both numbers.

**Find the active limit**  Compare speed, volumetric flow and layer time in preview. Long fast lines that plateau at one flow rate point to melt capacity. Short islands may wait for cooling. Preview can omit firmware motion limits, so time a representative group of layers.

**Change the right thing**  For tiny repeated features, simplify invisible detail or soften abrupt turns within tolerance. For long walls, test the material flow limit. For ringing, inspect motion and tune with the machine guide. Stay within its acceleration limits.

> The estimate ignores look-ahead, smoothing and axis limits. Use it to explain a bottleneck, never to override a machine limit.

[Klipper • Resonance](https://www.klipper3d.org/Resonance_Compensation.html) · [Prusa • Flow limits](https://help.prusa3d.com/article/max-volumetric-speed_127176)

[Page 24](README.md#page-24) · [Page 29](README.md#page-29) · [Page 47](README.md#page-47) · [All tasks](#p85)

## P93

### Buy minutes with a wider line

A wider bead can replace a whole trip around the part. It can also empty the hot end’s supply of molten plastic before the corner arrives.

- **Narrow path** · 0.45 × 0.20
- **Wide path** · 0.60 × 0.25
- **Tested cap** · 12 mm³/s

**Calculate a first bound**  Estimate flow in mm³/s as width × layer height × speed. With the illustrative cap above, the narrow path permits about 133 mm/s and the wide one about 80. Rounded bead models differ. Check the actual flow preview and use a validated nozzle profile.

**Count the trips**  A straight 1.8 mm wall could take four 0.45 mm lines or three 0.60 mm lines. Count what the slicer actually emits, including gap fill. At the same flow ceiling, melting the same volume costs roughly the same extrusion time.

**Protect the features**  Keep enough roof thickness, vertical detail and small-hole resolution. Compare path count around a boss and a narrow web. Test the widest fast section for matte streaks and weak bonding before accepting the time saving.

> Try a wider path when turns and travel dominate. When melt rate dominates, look for material you can remove safely.

[Prusa • Flow limits](https://help.prusa3d.com/article/max-volumetric-speed_127176) · [Protolabs • FDM](https://www.hubs.com/knowledge-base/how-design-parts-fdm-3d-printing/)

[Page 24](README.md#page-24) · [Page 29](README.md#page-29) · [Page 72](ATLAS.md#p72) · [All tasks](#p85)

## P94

### Pick the winning profile

The quickest print in this example loses. It makes the slot too small. Decide what counts as success while all the candidates still look equally promising.

- **A • 64 min** · 10.06 mm
- **B • 49 min** · 10.01 mm
- **C • 43 min** · 9.86 mm

**Set a gate**  Imagine a slot that must accept a 9.95 mm gauge and reject a 10.15 mm gauge. Require a clean roof and no visible echo at arm’s length. All three illustrative samples pass the appearance check. Only A and B pass the slot test.

**Run a short tournament**  Keep A as a control. For B, speed up hidden paths while holding outer walls fixed. For C, start from B and raise outer speed. Repeat the finalists with the same dry spool and bed locations swapped. Record actual elapsed time and grams.

**Price a failure**  B saves 15 minutes, about 23% of A’s time. For a batch, divide total elapsed machine time including scrapped jobs by accepted pieces. Check a cold start and a fully warmed plate before adopting the new profile.

> Archive a photo, the acceptance gauges and the project file. Date the result and name the machine, nozzle and material.

[Prusa • Flow limits](https://help.prusa3d.com/article/max-volumetric-speed_127176) · [Klipper • Resonance](https://www.klipper3d.org/Resonance_Compensation.html)

[Page 27](README.md#page-27) · [Page 31](README.md#page-31) · [Page 91](#p91) · [All tasks](#p85)

## P95

### Light one LED on purpose

A circuit is a round trip. Put a finger on the positive terminal, follow every part in turn, and arrive back at the negative terminal. A gap anywhere gives the same result. Darkness.

![Read left to right on top. The bar at the LED symbol marks its cathode, toward the return.](workshop/loop.png)

*Read left to right on top. The bar at the LED symbol marks its cathode, toward the return.*

**Choose the parts**  Use a switched three-cell alkaline AA holder, a red indicator LED rated for at least 10 mA continuous and a 470 Ω, ¼ W resistor. Assume 4.5 V from the pack and 2.0 V forward drop. Current ≈ (4.5 − 2.0) / 470 = 5.3 mA.

**Check the high end**  At an assumed fresh 4.95 V and a low 1.8 V LED drop, even a 5% low resistor gives about 7.1 mA. Its dissipation is about 0.022 W. Verify these bounds against your parts. Give each parallel LED branch its own resistor.

**Build the loop**  Remove cells while wiring. Connect switched positive to the resistor, then to the anode. Connect cathode to pack negative. Check the part drawing for polarity, especially after trimming leads. Insulate bare joints before fitting cells.

> If it stays dark, measure across the resistor. Nearly zero drop means little current flows. Follow the voltage around the loop.

[Adafruit • LEDs](https://learn.adafruit.com/all-about-leds/forward-voltage-and-kvl) · [Adafruit • Meters](https://learn.adafruit.com/multimeters/overview)

[Page 96](#p96) · [Page 125](#p125) · [Page 126](#p126) · [All tasks](#p85)

## P96

### Use the meter without guessing

Voltage asks how far apart two points are electrically. Resistance asks what connects them. Mixing those questions is how a good meter gives a very convincing wrong answer.

- **Black lead** · COM
- **Red lead** · V / Ω
- **Live check** · DC volts

**Start disconnected**  For these isolated low-voltage circuits, remove power and discharge capacitors before resistance or continuity tests. Touch the probes together to learn lead resistance and beep behavior. A beep means below a threshold. It cannot certify a joint under load.

**Measure in parallel**  Use DC volts with a range above the expected supply. Clip black to pack negative and probe the switched rail. Repeat while the LED is on. To measure across the resistor, place a probe at each end. Keep tips from bridging adjacent pads.

**Infer current**  A 2.35 V drop across 470 Ω gives 0.005 A, or 5 mA. This avoids opening the circuit. Direct current measurement requires a correctly fused current input in series. A meter in current mode across a supply can short it.

> Before putting the meter away, return red to V/Ω. A future voltage check should start in the right socket.

[Adafruit • Meters](https://learn.adafruit.com/multimeters/overview) · [Adafruit • LEDs](https://learn.adafruit.com/all-about-leds/forward-voltage-and-kvl)

[Page 95](#p95) · [Page 98](#p98) · [Page 106](#p106) · [All tasks](#p85)

## P97

### Read a breadboard from below

The plastic grid hides little strips of spring metal. Once you can picture those strips, a breadboard becomes a drawing of your circuit that you can rearrange.

![One possible layout, viewed from above. Colored backgrounds show connected groups. Check your actual board.](workshop/bread.png)

*One possible layout, viewed from above. Colored backgrounds show connected groups. Check your actual board.*

**Map it cold**  With power removed, test A10 to E10, E10 to F10 and row 10 to row 11. On a common board the first pair connects and the others stay open. Some long supply rails break halfway along the board. Verify both ends.

**Build three nodes**  Place switched positive at A10 and bridge E10 to E14 with 470 Ω. Put the LED anode at B14 and cathode at B17. Connect D17 to negative. Each lead in a shared group meets electrically, even when the holes are far apart.

**Check the drawing**  Trace the three groups against page 95. Plugging both resistor leads into a single strip bypasses it. Keep stranded ends in compatible pins and heavy loads off the board. Power up only after checking the return and resistor path.

> Before moving a working prototype, photograph it straight down and label the three nodes on the photo.

[Adafruit • Breadboard](https://learn.adafruit.com/breadboards-for-beginners/breadboards) · [Adafruit • Meters](https://learn.adafruit.com/multimeters/overview)

[Page 95](#p95) · [Page 96](#p96) · [Page 100](#p100) · [All tasks](#p85)

## P98

### Budget the supply and the return

If a controller restarts when the lights come on, first consider what the two loads share. A long cable can spend part of the voltage before it reaches the board.

- **Controller** · 0.08 A
- **12 pixels × 60 mA** · 0.72 A
- **Total at 5 V** · 0.80 A / 4 W

**Add simultaneous peaks**  This example budgets 60 mA per older RGB NeoPixel at full white. Models vary. Use the actual data and include startup peaks. A regulated 5 V, 1.5 A supply gives room here if every connector and conductor can support the load and protection is suitable.

**Count both conductors**  A 0.40 Ω loop including plugs loses 0.32 V at 0.80 A. The load sees about 4.68 V from a 5.00 V source. Cable heat is I²R, about 0.26 W. A poor contact can concentrate that loss in one tiny spot.

**Measure under stress**  Use a rated distribution point. Avoid routing LED load through a controller pin. Measure at the source and at the last pixel under full demand. Shorten the run or use a larger conductor if the drop violates the load specification.

> Check wire ampacity, protection and voltage drop separately. Small controller boards and thin jumper leads are poor power distributors.

[Adafruit • Pixels](https://learn.adafruit.com/adafruit-neopixel-uberguide/powering-neopixels) · [Adafruit • Wiring](https://learn.adafruit.com/wires-and-connections)

[Page 96](#p96) · [Page 99](#p99) · [Page 103](#p103) · [All tasks](#p85)

## P99

### Make a harness you can repair

A cable has three jobs. Carry current, put each signal on the right pin and survive the next time somebody opens the lid. The third job usually needs the most room.

- **Fixed run** · Solid or stranded
- **Moving lid** · Flex-rated cable
- **Service joint** · Keyed pair

**Specify the pair**  Choose a connector family by circuits, pitch, current rating under load, mating cycles and latch access. Match the actual housing, terminal, insulation diameter, wire gauge and specified die. A brand name alone does not identify a mating pair.

**Crimp a trial**  Use the terminal drawing for strip length. Where separate wings are provided, the conductor wings capture strands and the rear wings support insulation. Check cut strands, exposed copper, latch engagement and pull retention against the supplier’s criteria.

**Route for movement**  Anchor the jacket before the joint. Leave a smooth loop at the hinge and keep it out of screw paths. Label both ends by pin number, viewed from the mating face. Verify each end to end and check adjacent pins for unintended continuity.

> Open the lid fully ten times with power removed. Watch the smallest bend. A flex point at the solder joint calls for another anchor.

[Adafruit • Wiring](https://learn.adafruit.com/wires-and-connections)

[Page 96](#p96) · [Page 100](#p100) · [Page 125](#p125) · [All tasks](#p85)

## P100

### Judge a solder joint

A bright little ball on the lead can sit above a completely dry pad. Look at the edges of the joint. They tell you where the solder actually went.

![Section sketches. Follow the metal from lead to pad. Finish varies with alloy and cooling.](workshop/joint.png)

*Section sketches. Follow the metal from lead to pad. Finish varies with alloy and cooling.*

**Set up the work**  Disconnect all sources. Hold the board in a fixture, use local fume extraction and eye protection. Choose electronics flux, a clean tinned tip that touches both parts and the temperature recommended for the alloy and board.

**Watch the boundary**  Heat the lead and land together. Feed solder to the heated surfaces until it wets both. Remove the feed, then the iron. Keep the joint still as it solidifies. A gentle fillet is useful evidence. Lead-free solder can be matte.

**Repair with a limit**  Inspect under magnification. Flux and reheat a poorly wetted boundary. Remove bridges with suitable wick, lifting iron and braid together. If the pad moves, stop and inspect the trace. Check continuity and isolation before reconnecting power.

> Support the wire separately. Solder wicking into strands creates a stiff section that can break at the first flexible millimeter.

[Adafruit • Solder](https://learn.adafruit.com/adafruit-guide-excellent-soldering/common-problems)

[Page 96](#p96) · [Page 99](#p99) · [Page 105](#p105) · [All tasks](#p85)

## P101

### Give a button a definite state

An open switch tells a wire nothing. A pull-up gives the wire an answer while the switch is open. Pressing the button changes that answer by connecting it to ground.

![The input senses the junction. The resistor limits current when the switch closes.](workshop/button.png)

*The input senses the junction. The resistor limits current when the switch closes.*

**Wire the example**  On an Arduino Uno R3, configure D2 as INPUT_PULLUP. Put a normally open button between D2 and GND. The internal resistor supplies the pull-up. Test the switch pairs with power off. Two legs on the same side may already be joined.

**Read the inversion**  Released reads HIGH, pressed reads LOW. With the board powered, check for roughly the logic rail when released and near 0 V pressed. For another board, verify its input thresholds, voltage tolerance and pull-up support first.

**Count one press**  Log raw changes with timestamps. When the sample changes, restart a timer. Accept a new stable state after an initial trial of 20 ms unchanged. Count only the transition into LOW. Tune this interval to the switch and the shortest intended tap.

> Try twenty taps and a long hold. Expect twenty separate events plus one for the hold. A second event on release is a logic clue.

[Adafruit • Inputs](https://learn.adafruit.com/adafruit-arduino-lesson-6-digital-inputs/arduino-code) · [Arduino • Debounce](https://raw.githubusercontent.com/arduino/arduino-examples/main/examples/02.Digital/Debounce/Debounce.ino)

[Page 96](#p96) · [Page 104](#p104) · [Page 106](#p106) · [All tasks](#p85)

## P102

### Find a missing I²C sensor

Two wires can carry a conversation among several devices. They also let one unhappy board silence every other participant.

- **Supply** · VCC + GND
- **Data** · SDA
- **Clock** · SCL

**Check levels before connecting**  Read both boards’ data sheets. A regulator on the breakout may protect its power input while signal pins remain 3.3 V only. Check where pull-ups connect. Use a compatible bidirectional level shifter for different logic domains when needed.

**Start with one device**  Power down to wire. Use short leads, common ground and the board’s designated bus pins. Start at a mutually supported speed. Scan for the documented seven-bit address. Check address straps before adding a second identical board.

**Read idle lines**  Both should normally idle high. A stuck low line suggests a short, an unpowered peripheral or a device holding the bus. Two 4.7 kΩ pull-ups in parallel give 2.35 kΩ. Check sink current and rise time against device limits before adding more.

> A scan proves an acknowledgement. Read a known identity register or vary a real stimulus to prove that the data makes sense.

[Adafruit • I²C](https://learn.adafruit.com/working-with-i2c-devices/pull-up-resistors)

[Page 96](#p96) · [Page 101](#p101) · [Page 106](#p106) · [All tasks](#p85)

## P103

### Switch a small DC motor

A motor looks almost like a short circuit when it first starts. When it stops, its winding tries to keep current moving. Design for both ends of the journey.

![One direction, brushed DC only. The diode’s cathode goes to motor positive. Q is a logic-level N-channel MOSFET.](workshop/motor.png)

*One direction, brushed DC only. The diode’s cathode goes to motor positive. Q is a logic-level N-channel MOSFET.*

**Size from stall**  Use the motor’s documented stall current at the chosen voltage. Select a protected supply and a driver rated for startup, running current and thermal conditions. For reversal use a suitable H-bridge with its specified recirculation path.

**Follow the return**  Motor positive goes to the rated rail. Motor negative goes to drain. Source goes to ground shared with the controller. Place a suitable flyback diode across the motor, anode at drain. Keep the switching loop short and follow driver bypass guidance.

**Check the gate**  Choose low on-resistance specified at the actual logic voltage. Threshold voltage only marks the start of conduction. Use a gate resistor suited to the controller and switching rate, plus a gate-to-ground pull-down for reset. A protected module simplifies this.

> Test unloaded with the motor secured and a current limit. Confirm it stays off during reset. Never drive the winding from a GPIO pin.

[Adafruit • Motor](https://learn.adafruit.com/adafruit-arduino-lesson-13-dc-motors/transistors)

[Page 98](#p98) · [Page 104](#p104) · [Page 106](#p106) · [All tasks](#p85)

## P104

### Keep the controls responsive

Blinking once a second is easy. Detecting a short press during the dark half of the blink is the useful trick. Give each job a chance to run every pass.

- **Read** · Sample D2
- **Decide** · Accept an edge
- **Write** · Update LED

**Keep time by subtraction**  For the Uno example, store millis() and the previous timestamp as unsigned long. Test now − then ≥ interval using unsigned arithmetic. This handles one counter rollover for short intervals checked regularly. Avoid waiting inside a delay loop.

**Separate fact from action**  Keep a raw sample, its last change time and an accepted state. A stable press toggles the requested mode. An independent timer updates the built-in LED every 500 ms while enabled. A half-second toggle gives a one-second cycle.

**Make faults visible**  Test input alone first, then light output alone. Log only state changes. If logging changes the behavior, check for blocked writes or timing pressure. Define startup behavior explicitly, including a button held through reset.

> The companion button sketch starts dark. Hold during boot, release, then tap once. Verify a second tap immediately cancels the blink.

[Arduino • Timing](https://raw.githubusercontent.com/arduino/arduino-examples/main/examples/02.Digital/BlinkWithoutDelay/BlinkWithoutDelay.ino) · [Arduino • Debounce](https://raw.githubusercontent.com/arduino/arduino-examples/main/examples/02.Digital/Debounce/Debounce.ino) · [Making Embedded Systems](https://www.oreilly.com/library/view/making-embedded-systems/9781098151539/)

[Page 101](#p101) · [Page 103](#p103) · [Page 106](#p106) · [All tasks](#p85)

[Project instructions and files](kit)

## P105

### From prototype to circuit board

Print the board on paper before spending money on copper. A connector shown from the wrong side can pass every electrical check.

![Illustrative board study. Check pin one, connector access and the copper around mounting hardware on your own layout.](workshop/pcb.jpg)

*Illustrative board study. Check pin one, connector access and the copper around mounting hardware on your own layout.*

**Draw the contract**  Name nets by purpose. Add connector pin numbers, power flags where appropriate, values and test points. Check symbol pin numbers against the data sheet and footprint. Run electrical rules checks and resolve each unexplained warning.

**Fit the real parts**  Choose the footprint from the manufacturer’s mechanical drawing. Print at 100%, verify scale with a ruler and place parts on it. Include screw heads, washers, tool access and cable exit. Check both faces against the enclosure.

**Route and release**  Place bypass components close to the pins they serve. Keep fast current loops short with a continuous return path. Set the fabricator’s widths, hole and clearance limits. Run design rules checks, refill zones and inspect exported copper, mask, outline and drills in a viewer.

> Archive the board revision, schematic, parts list, fabrication package and one photo of the first working assembly.

[KiCad • First board](https://docs.kicad.org/9.0/en/getting_started_in_kicad/getting_started_in_kicad.html)

[Page 99](#p99) · [Page 100](#p100) · [Page 126](#p126) · [All tasks](#p85)

## P106

### It worked until I closed the lid

There is a clue in that sentence. The last successful test and the first failed one differ by a movement, a screw and perhaps a cable pressed against the reset button.

- **Dead** · Supply first
- **Resets** · Load step
- **Intermittent** · Movement

**Divide the path**  For a dark indicator, measure pack voltage, switched positive, then drop across the series resistor. Good input and no drop suggest an open loop or reverse LED. Nearly the entire supply across the resistor suggests a bypassed or shorted LED.

**Catch a restart**  Compare rail voltage at the controller with the high-current load disabled and enabled. A handheld meter may miss short dips. Use a minimum capture function or appropriate isolated low-voltage instrumentation. Check reset cause logs if available.

**Recreate the movement**  Remove power. Close the lid in small steps while checking suspected wires for continuity and unintended contact. Look for a screw touching copper, a taut connector and a pinched loop. Substitute one known-good cable before changing code.

> Write down the failing condition, change one thing and rerun that exact condition. Open, close and retest before declaring victory.

[Adafruit • Meters](https://learn.adafruit.com/multimeters/overview) · [Adafruit • Solder](https://learn.adafruit.com/adafruit-guide-excellent-soldering/common-problems)

[Page 96](#p96) · [Page 99](#p99) · [Page 104](#p104) · [All tasks](#p85)

## P107

### Choose the process by the edge

Look at the part from the end. If you see the same outline all the way through, a sheet and a cut path might save an afternoon of printing.

- **Flat panel** · Cut sheet
- **Deep recess** · Mill or laminate
- **Curved duct** · Print in sections

**Find the expensive feature**  A broad flat back, four precise holes and one sculpted grip suggest a hybrid. Cut the panel from stable sheet, buy the fasteners and print just the grip. A replaceable grip lets you try three hand sizes without remaking the panel.

**Choose the stock**  Plywood holds ordinary shop hardware well with suitable edge distance. Acrylic offers visibility but can crack under a countersunk head. Aluminum spreads heat and conducts electricity. Isolate circuitry and deburr cable passages. Verify stock grade for each process.

**Compare finished time**  Count setup, stock preparation, supports, deburring, inserts, finish and assembly. A ten-minute cut that needs an hour of sanding loses to a clean twenty-minute cut. Price a second copy and a repair separately.

> Make the interface first. Two joined offcuts can settle a material decision that a polished rendering leaves wide open.

[MIT • Fabrication](https://fab.cba.mit.edu/classes/863.23/) · [Protolabs • CNC](https://www.hubs.com/knowledge-base/how-design-parts-cnc-machining/) · [Protolabs • FDM](https://www.hubs.com/knowledge-base/how-design-parts-fdm-3d-printing/)

[Page 16](README.md#page-16) · [Page 41](README.md#page-41) · [Page 110](#p110) · [All tasks](#p85)

## P108

### Choose a fastening strategy

A screw only has to go in once to feel successful. Try taking it out five times. The sixth assembly tells you whether the product can survive a repair.

![Three stages of a mounting boss. The ring and head are simplified. Size the pocket from the actual insert drawing.](workshop/boss.jpg)

*Three stages of a mounting boss. The ring and head are simplified. Size the pocket from the actual insert drawing.*

**Start with access**  If both sides are reachable, a through-bolt, washer and retained nut give replaceable threads. A captive pocket must resist turning while leaving an insertion route. For a removable cover with blind access, consider a threaded insert.

**Read the designation**  M3 × 0.5 means a nominal 3 mm major diameter and 0.5 mm pitch. The cover needs clearance. The receiving part may need a tap drill, a plastic screw pilot or an insert pocket. Those are three different holes.

**Make a boss strip**  Print a row of pockets around the specified starting size in production orientation. Follow the insert maker’s installation method. Allow displaced plastic somewhere to go. Section a spare to inspect fill around the knurls and remaining wall.

> Reject cracks, rotation, a lifted rim or a screw that bottoms out before clamping. Verify screw length with the actual washer stack.

[SPIROL • Inserts](https://www.spirol.com/resources/white-papers/how-to-design-the-proper-hole-for-heat-ultrasonic-inserts/) · [ISO metric threads](https://www.engineeringtoolbox.com/metric-threads-d_777.html)

[Page 79](ATLAS.md#p79) · [Page 89](#p89) · [Page 109](#p109) · [All tasks](#p85)

## P109

### A fixture for the second hole

The first hole is often easy. The interesting problem is putting the next nineteen in the same place without measuring them nineteen times.

![Plan and section. Three pads underneath establish the plane. Two side contacts and an end stop locate the blank.](workshop/fixture.png)

*Plan and section. Three pads underneath establish the plane. Two side contacts and an end stop locate the blank.*

**Locate before clamping**  Set a rectangular blank on three separated pads. Seat one long edge against two stops and slide the end to a third stop. Keep a relief gap in the corner for burrs. Mark the top face to prevent a mirrored second operation.

**Hold against support**  Clamp above the pads so thin stock cannot bow into air. Secure the fixture to the machine and provide backing and exit clearance. Use a rated guide bushing where needed. Printed plastic alone wears quickly against a drill.

**Prove the setup**  With the machine stopped, check chuck and clamp clearance. Use eye protection, secure hair and remove gloves around rotation. Set speed for tool and stock per the machine data. Measure the first piece from both reference edges.

> Reseat the same blank three times and test location before making a batch. A chip under one pad becomes a tilt in every hole.

[CCOHS • Drilling](https://www.ccohs.ca/oshanswers/safety_haz/metalworking/drillpresses.html) · [Protolabs • CNC](https://www.hubs.com/knowledge-base/how-design-parts-cnc-machining/)

[Page 88](#p88) · [Page 108](#p108) · [Page 112](#p112) · [All tasks](#p85)

## P110

### Fit a laser-cut tab

The laser takes a narrow ribbon of material with it. That ribbon makes the loose piece smaller and the opening larger. Cut them together and you can measure the loss.

- **Drawn square** · 20.00 mm
- **Loose piece** · 19.84 mm
- **Opening** · 20.16 mm

**Find kerf**  On an uncompensated centerline cut, estimate kerf as half the difference between opening and piece. Here it is 0.16 mm. Measure both axes at the same face. Taper, char and soft material can make a single number misleading.

**Make a comb**  Measure actual sheet thickness. For a 3.08 mm finished slot, start with 2.92 mm drawn if the tool adds 0.16 mm to the opening. Try neighboring widths in 0.05 mm steps. If software already offsets the path, specify finished size there instead.

**Keep a sample**  Use only positively identified material approved for that laser, with working extraction and continuous attendance. Exclude PVC and unknown coatings. Mark the sheet lot, face, focus, power and speed on the winning comb.

> Assemble a full corner. A comb tooth can flex more than a closed slot, and ten tight joints can split a panel.

[MIT • Laser safety](https://ehs.mit.edu/workplace-safety-program/laser-cutter-safety/) · [Make: Design for CNC](https://www.makershed.com/products/make-design-for-cnc)

[Page 89](#p89) · [Page 107](#p107) · [Page 111](#p111) · [All tasks](#p85)

## P111

### Plan a router path

Your drawing contains an inside corner. Your cutter contains a circle. Decide where the extra crescent of material can go before asking the machine to remove it.

- **Example spindle** · 12,000 rpm
- **2 flutes** · 0.04 mm/tooth
- **Feed** · 960 mm/min

**Clear the corners**  A 6 mm end mill leaves at least a 3 mm internal radius. Round the mating tab, add a local dogbone relief beyond the corner, or use a smaller tool where reach permits. Allow a little extra radius for a smooth path.

**Relate speed and feed**  Feed = rpm × cutting edges × chip load. The example is arithmetic only. Start from toolmaker data for stock, engagement, stickout and machine rigidity. Slowing feed alone can make a cutter rub. Check chip evacuation and actual spindle speed.

**Simulate the setup**  Set units, stock, work origin, tool length, hold-downs and safe heights. Cut pockets and internal features while the stock is supported. Verify tabs or another retention method before profiling. Follow the machine’s approved prove-out routine.

> Check the first pocket before releasing the stock. Measure width, depth and corner fit while the datum still exists.

[PreciseBits • Feeds](https://www.precisebits.com/tutorials/calibrating_feeds_n_speeds.htm) · [Protolabs • CNC](https://www.hubs.com/knowledge-base/how-design-parts-cnc-machining/)

[Page 107](#p107) · [Page 109](#p109) · [Page 110](#p110) · [All tasks](#p85)

## P112

### Let wood move

A solid panel gets wider and narrower as humidity changes. A rigid printed rail screwed across the grain can turn that quiet movement into a crack.

![One fixed center. End slots run across the grain. Washers must cover the slots throughout the motion.](workshop/grain.png)

*One fixed center. End slots run across the grain. Washers must cover the slots throughout the motion.*

**Read the board**  Mark grain direction. Movement along grain is usually small compared with movement across it. Tangential movement commonly exceeds radial. Use service moisture range and species data. Published green-to-oven-dry shrinkage is a different quantity.

**Design the travel**  Suppose a panel’s total width changes by 4 mm across the expected seasons. With its center fixed, each edge travels 2 mm from one extreme to the other. At midseason allow about 1 mm in each direction at that edge, plus assembly tolerance.

**Keep it free**  Elongate the rail’s end holes along the travel direction. Use bearing heads or washers that span the slots without wedging. Choose a sliding attachment or shoulder hardware that retains without locking the joint. Avoid a continuous glue line across the moving interface.

> Make a slotted offcut. Slide to both extremes and check that the washer still bears on material and the rail clears its neighbors.

[Wood Database](https://www.wood-database.com/wood-articles/dimensional-shrinkage/) · [The Anarchist’s Tool Chest](https://lostartpress.com/products/the-anarchists-tool-chest)

[Page 89](#p89) · [Page 109](#p109) · [Page 113](#p113) · [All tasks](#p85)

## P113

### Glue that holds at the edge

Lift a strip of tape from the end and it peels easily. Pull it along the bench and the whole strip resists. A bonded bracket deserves the same advantage.

- **Peel** · Edge lifts
- **Shear** · Faces slide
- **Remedy** · Return flange

**Change the geometry**  Give the joint overlap. A folded lip or shallow rebate can locate the parts and keep a free edge from peeling. A single lap under offset load still bends. Try a balanced double lap where alignment matters.

**Choose the chemistry**  Check substrate compatibility, service temperature and cure conditions. Some plastics need special primers or mechanical retention. Follow the adhesive’s specified cleaning and abrasion order. Use ventilation and the protection in its safety sheet. Do a hidden spot test.

**Make a witness joint**  Prepare two offcuts with the same surface, mix ratio, bond thickness and clamp arrangement. Follow the full cure schedule. Clamp for contact without starving the joint. Inspect the coupon after a representative load and humidity cycle.

> Clean separation at one face points toward adhesion trouble. A torn surface or split glue line points elsewhere. Record where failure began.

[WEST • Preparation](https://www.westsystem.com/instruction/epoxy-basics/surface-preparation/) · [WEST • Clamping](https://www.westsystem.com/us/instruction/epoxy-basics/bonding-and-clamping/)

[Page 37](README.md#page-37) · [Page 107](#p107) · [Page 112](#p112) · [All tasks](#p85)

## P114

### Cast a flexible copy

Turn the master upside down in your imagination and fill the underside with water. Every place that would keep a little puddle can trap air when the mold fills the other way.

- **Open back** · One-piece mold
- **Captured detail** · Split mold
- **Last high point** · Vent

**Choose a split**  For a flat-backed badge, fix the flat face to a sealed base and build a leakproof wall. For a shape enclosed on both sides, sketch the two withdrawal directions. Place a parting line away from the show face and add registration keys.

**Test the master**  Printed layers transfer faithfully. Finish one small area to the desired sheen and make a compatibility patch. Certain materials and incompletely cured resin prints inhibit some silicones. Follow the supplier’s cure, sealer and release instructions.

**Plan the pour**  Estimate material from box volume less master displacement, then use product density and an allowance for waste. Check whether the ratio is by volume or mass. Use dedicated tools, appropriate PPE and ventilation. Pour as specified and wait for full demold time.

> Inspect a first casting under side light. A recurring void in one spot suggests a trapped pocket. Distributed bubbles suggest mixing or pouring.

[Formlabs • Molds](https://formlabs.com/blog/how-to-make-silicone-molds/)

[Page 37](README.md#page-37) · [Page 107](#p107) · [Page 113](#p113) · [All tasks](#p85)

## P115

### Sew a soft circuit

Cloth changes shape every time you pick it up. The real schematic of a wearable includes the crease at your elbow and the moment you pull it over your head.

- **Flat** · Measure Ω
- **Bent** · Repeat Ω
- **Worn** · Check isolation

**Start on a swatch**  Use sewable pads and a current-limited LED module compatible with your removable low-voltage source. A bare LED needs a resistor. Stitch two separate paths on stable fabric. Use several snug passes through each pad and secure loose tails away from neighbors.

**Count the resistance**  Measure the full outgoing and return paths disconnected from the electronics. If two traces total 30 Ω, then 10 mA costs 0.30 V. Fold the cloth and repeat. Use flexible insulated wire for higher current if the thread consumes too much voltage.

**Design for care**  Keep opposing stitches apart even when folded. Insulate unavoidable crossings. Reinforce the transition from rigid board to cloth and make the battery pack removable. Remove power before cleaning and follow the component care instructions.

> Flex the sample while checking for shorts without power. Then test brightness and switching across the full motion before sewing the garment.

[Adafruit • Thread](https://learn.adafruit.com/conductive-thread/overview) · [Make: Wearable Electronics](https://www.makershed.com/products/make-wearable-electronics)

[Page 95](#p95) · [Page 99](#p99) · [Page 101](#p101) · [All tasks](#p85)

## P116

### Trade speed for torque

A gearbox makes a bargain. A smaller driver can make a larger wheel turn more forcefully, but the larger wheel must take longer to get around.

![24 teeth drive 36. These schematic teeth show the ratio. Generate true conjugate tooth profiles for real gears.](workshop/gears.jpg)

*24 teeth drive 36. These schematic teeth show the ratio. Generate true conjugate tooth profiles for real gears.*

**Count teeth**  For a single external pair, output speed = input speed × driver teeth / driven teeth. At 90 rpm a 24-tooth driver turns a 36-tooth gear at 60 rpm in the opposite direction. Ideal torque rises by 1.5×. Losses reduce it.

**Set the centers**  For unshifted standard spur gears with matching module and pressure angle, pitch diameter = module × teeth. At module 1 mm the pair has 24 and 36 mm pitch diameters. Nominal center distance is half their sum, 30 mm.

**Test the housing**  Print or cut a short center-distance fixture before building the case. Check free rotation over multiple revolutions with power off. Mark the tight spot. Once per turn suggests runout. Uniform binding suggests center distance or tooth thickness.

> Check backlash on reversal with a pointer on the output. A freely turning display and a reversing positioner need different compromises.

[KHK • Gear geometry](https://khkgears.net/new/gear_knowledge/gear_technical_reference/calculation_gear_dimensions.html) · [507 Mechanical Movements](https://507movements.com/)

[Page 76](ATLAS.md#p76) · [Page 103](#p103) · [Page 120](#p120) · [All tasks](#p85)

## P117

### Make the invisible legible

Windell Oskay and Eric Schlaepfer make an ordinary component worth a second look. Borrow their question for a print. What would someone understand if one wall could disappear?

![A modeled roof with a deliberate opening. Use a view like the center sample to show where each road lands.](workshop/skin.jpg)

*A modeled roof with a deliberate opening. Use a view like the center sample to show where each road lands.*

**Choose one mystery**  Take a part with a sunken top. In slicer preview, stop at the final infill layer, the first roof layer and the last roof layer. Export or sketch the same view three times. Keep one corner in the same position on the page.

**Give it depth**  Create a second CAD body with a window cut through the roof and side. Compare the section to preview. A physically printed window gains new perimeter walls, so label it a teaching model. The preview is the record of the original paths.

**Light like an investigator**  Put the print on matte paper. Bring a broad light almost level with the surface. Turn the part a quarter turn. A ridge casts a shadow that travels with the light. A pigment change usually keeps its outline.

> Keep two frames, one whole and one close. A caption should name the feature and explain what changes because of it.

[Open Circuits](https://nostarch.com/open-circuits)

[Page 44](README.md#page-44) · [Page 45](README.md#page-45) · [Page 91](#p91) · [All tasks](#p85)

## P118

### Build the ugly hinge first

Adam Savage makes a compelling case for reversible assembly. Here is a good place to practice it. Make the hinge, the cable and the lid before you make the box.

- **Round one** · Card + tape
- **Round two** · Two real screws
- **Round three** · Actual cable

**Find the expensive doubt**  Cut two scraps to the outside dimensions of a lid and back. Tape the proposed hinge line. Add a block the size of the largest plug. Mark the volume the lid sweeps as it opens. A cardboard collision is excellent news this early.

**Invite one change**  Move the hinge axis outward with temporary spacers. Try a removable cover beside it. Time how long it takes to reach the connector, unplug it and close the case. Count tools, loose parts and hands required.

**Spend precision late**  Replace the tape with the actual hinge or a small printed corner. Load it with the cable bundle and inspect the bend. Mark the preferred hole locations on the successful mock-up, then measure those features into CAD.

> Keep a photo of the rejected hinge with the collision circled. It can save a second design meeting six months later.

[Every Tool’s a Hammer](https://www.simonandschuster.com/books/Every-Tools-a-Hammer/Adam-Savage/9781982113483)

[Page 87](#p87) · [Page 99](#p99) · [Page 125](#p125) · [All tasks](#p85)

## P119

### Earn a place in the tool chest

Christopher Schwarz builds a chest around a deliberately limited kit of working tools. Try scaling that idea down to the square foot beside your vise.

- **Layout** · Square + scribe
- **Hold** · Vise + soft jaws
- **Verify** · Gauge + light

**Choose one recurring job**  Make five identical small brackets. Lay out only the tools the first one actually needs. Each time you reach beyond the mat, write down the missing action. “Hold this vertical” tells you more than a shopping list headed “clamps.”

**Test quality in use**  Flip a square against a straight reference edge and compare the marks. Close clean caliper jaws, then check a known dimension. With the vise snug, look for bruising, lift and jaw skew. A tool can be beautifully made and unsuitable for this job.

**Build the tray afterward**  Place frequent tools where either hand can return them. Give sharp tools protected slots. Leave an empty outline for the gauge that belongs with the part. Separate measuring surfaces from swarf, abrasives and adhesive.

> Repeat the job next week. Buy or build for the operation that still fails or causes repeated setup, then test again.

[The Anarchist’s Tool Chest](https://lostartpress.com/products/the-anarchists-tool-chest) · [Engineers Black Book](https://www.engineersblackbook.com/)

[Page 88](#p88) · [Page 96](#p96) · [Page 109](#p109) · [All tasks](#p85)

## P120

### Collect motions, then mechanisms

Henry T. Brown’s illustrated collection rewards browsing by motion. Give yourself a small design problem before opening it. Turn continuous rotation into a short, gentle push.

![Slider-crank at the two ends of travel. The crank pin moves around the fixed center. The slider stays on the line.](workshop/crank.png)

*Slider-crank at the two ends of travel. The crank pin moves around the fixed center. The slider stays on the line.*

**Sketch the output**  Draw the slider line and mark two stops 30 mm apart. For a centered slider-crank, a crank radius of 15 mm gives a 30 mm stroke. Choose a connecting rod much longer than the radius for the first card model. Try 75 mm between pins.

**Build a paper mechanism**  Use a card crank, a strip with two pivot holes, paper fasteners and a folded channel. Turn it by hand. Trace the slider at eight equal angles. The pencil marks crowd near each end. Equal angular steps produce unequal travel.

**Compare a second idea**  A cam can pause at one height. A screw gives precise travel over many turns. A crank repeats a stroke. Choose by the output motion, allowable side force and what happens when the input stops.

> Before adding power, sweep a full revolution on paper and check for collisions, pinch points and a blocked output.

[507 Mechanical Movements](https://507movements.com/) · [KHK • Gear geometry](https://khkgears.net/new/gear_knowledge/gear_technical_reference/calculation_gear_dimensions.html)

[Page 76](ATLAS.md#p76) · [Page 109](#p109) · [Page 116](#p116) · [All tasks](#p85)

## P121

### Turn a chair into a joint library

The furniture in Make: Design for CNC invites a change of scale. Before thinking about a whole chair, examine one corner and ask which features make it possible to assemble.

- **Locate** · Tab shoulder
- **Lock** · Removable key
- **Release** · Finger clearance

**Dissect a corner**  Draw a tab passing through a side panel with a removable cross-key outside. Color the bearing faces, the locating faces and the surfaces that need clearance. Add arrows for each insertion direction. Make a small tabletop organizer as the test object.

**Cut a family**  Measure the sheet and make three short slots around its thickness. Label them in the waste margin. Transfer the best slot to a full corner with the real cutter radius and key. Test whether the key can still come out beside the next panel.

**Keep the dependency**  Drive all slots from one measured thickness parameter plus the selected fit. Keep tool compensation in one place. Save the actual sample with the stock supplier, date and process, including which face was up.

> A fitting corner proves assembly. Load-bearing furniture also needs structural design and testing. Keep this study at organizer scale.

[Make: Design for CNC](https://www.makershed.com/products/make-design-for-cnc)

[Page 89](#p89) · [Page 110](#p110) · [Page 111](#p111) · [All tasks](#p85)

## P122

### Make the firmware confess

Elecia White treats embedded behavior as a system design problem. Try making a troublesome button explain itself without relying on a human finger to repeat the same bounce.

- **0 ms** · LOW
- **5 ms** · HIGH
- **12 ms onward** · LOW

**Define the contract**  Begin released and stable HIGH. With a 20 ms stability requirement, the last transition starts a new interval at 12 ms. There should be no accepted press at 31 ms and exactly one by the first sample at or after 32 ms if LOW persists.

**Separate the clock**  Put the decision in a function that takes time and a raw level. Feed the sequence above from a table. On failure print the sample, previous stable state, change time and actual event. No switch is needed for this test.

**Put the board back**  Use the same logic with a real input. Capture a failing trace and replay it through the table. If replay succeeds while hardware fails, compare pin configuration, sample spacing, supply noise and the physical switch.

> Save the failing trace as a permanent test. Add boot-held, long hold, quick release and a timer rollover to the set.

[Making Embedded Systems](https://www.oreilly.com/library/view/making-embedded-systems/9781098151539/) · [Arduino • Timing](https://raw.githubusercontent.com/arduino/arduino-examples/main/examples/02.Digital/BlinkWithoutDelay/BlinkWithoutDelay.ino)

[Page 101](#p101) · [Page 104](#p104) · [Page 106](#p106) · [All tasks](#p85)

## P123

### Design for a stranger’s hand

Don Norman’s work makes a useful workshop test possible. Put the object in front of somebody who has never seen it. Keep your hands in your pockets.

- **Find** · Which control?
- **Act** · Which direction?
- **Confirm** · What changed?

**Set one ordinary task**  Try “show that this bench is occupied.” Place two unpowered card mock-ups side by side. One has a switch at the back. The other has a labeled rocker next to a large indicator. Ask where the person would start and how they would tell it worked.

**Watch the hesitation**  Note the first reach, any turn of the object and the words used to describe the light. If everyone calls it a power light, a tiny technical label may be fighting the form. Try a larger legend or move the light beside the thing it represents.

**Redesign the feedback**  Add a tactile cue, a persistent position mark or a second readable state. Keep glare out of the normal view. Do not rely on a red versus green distinction alone. Repeat with a fresh observer and the final lighting.

> Keep a one-line record of the first wrong action. A design change earns its place when that action disappears.

[The Design of Everyday Things](https://www.nngroup.com/books/design-everyday-things-revised/)

[Page 87](#p87) · [Page 101](#p101) · [Page 125](#p125) · [All tasks](#p85)

## P124

### Make a swatch before a garment

Make: Wearable Electronics pairs material experiments with larger builds. Turn a spare cuff into a small library of ways to close a circuit.

- **Touch** · Two fabric pads
- **Press** · Foam spacer
- **Fasten** · Conductive snap

**Sew three switches**  Use two conductive fabric pads facing one another. Try a hinged flap, a perforated insulating spacer between pads and a sew-on metal snap. Give each pair two labeled tails. Leave the electronics disconnected.

**Record real behavior**  Measure open and closed resistance while flat and around a sleeve. Write down accidental closures during bending, how much pressure feels comfortable and whether release is reliable. A quiet snap on the bench may chatter on a moving wrist.

**Choose the input**  For a compatible low-voltage pull-up input, check that closed resistance produces a valid LOW. With a 10 kΩ external pull-up to 3.3 V and 1 kΩ closed to ground, the input is about 0.30 V. Compare with the actual input limits.

> Sew the winning sample into a removable patch. Keep the other two, with measurements, as the beginning of a material reference.

[Make: Wearable Electronics](https://www.makershed.com/products/make-wearable-electronics) · [Adafruit • Thread](https://learn.adafruit.com/conductive-thread/overview)

[Page 95](#p95) · [Page 115](#p115) · [Page 122](#p122) · [All tasks](#p85)

## P125

### Build a bench beacon

A small red light can mean “recording” or “please let this glue cure.” Give it a label only when you know what you need it to say. The power pack stays outside.

![Rendered directly from the supplied base, lid and gauge geometry. Overall box size is 64 × 36 × 20.4 mm.](workshop/project.jpg)

*Rendered directly from the supplied base, lid and gauge geometry. Overall box size is 64 × 36 × 20.4 mm.*

**Collect the parts**  Use the page 95 circuit with a flanged red 5 mm LED, switched 3 × AA alkaline holder and 470 Ω, ¼ W resistor. Add flexible insulated leads, heat shrink, a small cable tie, compatible nonconductive adhesive, two M3 × 20 mm pan-head screws and two M3 nuts.

**Print the gauge first**  From the end opposite the hex, try 5.1, 5.3 and 5.5 mm holes. The LED lens should pass while the flange stays behind. Check the 3.5 mm screw hole and 5.8 mm across-flats nut seat. Adjust Beacon.scad for your hardware before printing.

**Slice the shell**  Try PLA for a cool indoor desk, 0.4 mm nozzle, 0.20 mm layers and three walls. Place the open base upward and the lid flat. Inspect the short bridges over the underside nut pockets. Keep supports out of the screw bores where possible.

> Dry fit the unpowered assembly. Check the cable through the 8 × 5 mm notch and confirm both screws engage without protruding.

[Adafruit • LEDs](https://learn.adafruit.com/all-about-leds/forward-voltage-and-kvl) · [Adafruit • Wiring](https://learn.adafruit.com/wires-and-connections)

[Page 95](#p95) · [Page 108](#p108) · [Page 126](#p126) · [All tasks](#p85)

[Project instructions and files](kit)

## P126

### Wire, close and verify

Make the lamp work in the open first. When you know what a good circuit measures, the last two screws become a useful experiment.

![The switch lives in the external holder. No controller, charger or connection to mains power is needed.](workshop/loop.png)

*The switch lives in the external holder. No controller, charger or connection to mains power is needed.*

**Wire on the lid**  Remove cells. Feed the LED through from underneath, mark polarity and secure the flange with a small compatible adhesive bead. Let it cure. Sleeve the leads separately. Solder switched positive through 470 Ω to the anode and negative to the cathode.

**Dress and test**  Allow room for the joints to lie sideways without stressing the LED body. Shrink the sleeves away from the printed plastic. Inspect for bridges and bare ends. Fit cells and switch on. Compare the voltage drops to page 95, then remove cells again.

**Close in stages**  Smooth the notch and protect the jacket. Fit an internal stop larger than the notch around a sleeved pair, without crushing insulation. Seat the nuts from below. Close with the loop clear of the posts. Tighten gently by hand and inspect the underside.

> Reinstall cells. Cycle the switch ten times and gently move the cable. Reject flicker, exposed wire or a shifting cord. This is a desk indicator, never a safety signal.

[Adafruit • LEDs](https://learn.adafruit.com/all-about-leds/forward-voltage-and-kvl) · [Adafruit • Solder](https://learn.adafruit.com/adafruit-guide-excellent-soldering/common-problems) · [Adafruit • Meters](https://learn.adafruit.com/multimeters/overview)

[Page 95](#p95) · [Page 99](#p99) · [Page 106](#p106) · [All tasks](#p85)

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
- [Pitch · 88](#p88)
- [PLA · 16](README.md#page-16)
- [Polarity · 95](#p95)
- [Pressure advance · 30](README.md#page-30)
- [Purge · 83](ATLAS.md#p83)
- [Resin · 41](README.md#page-41)
- [Resistor · 95](#p95)
- [Retraction · 32](README.md#page-32)
- [Ringing · 47](README.md#page-47)
- [Seam · 26](README.md#page-26)
- [Sensor · 102](#p102)
- [Slot · 89](#p89)
- [Solder · 100](#p100)
- [Speed · 92](#p92)
- [Stringing · 66](ATLAS.md#f13)
- [Support · 25](README.md#page-25)
- [Switch · 101](#p101)
- [Thread · 108](#p108)
- [Tolerance · 89](#p89)
- [Torque · 116](#p116)
- [Travel · 26](README.md#page-26)
- [Voltage · 96](#p96)
- [Warping · 9](README.md#page-9)
- [Wire · 99](#p99)
- [Wood · 112](#p112)
- [XY compensation · 75](ATLAS.md#p75)
- [Z reference · 80](ATLAS.md#p80)
