# Layer by Layer · Edition 6 at the bench

**[Six-page field report](Bench-trial.pdf) · [30 individual runs](Runs.csv) · [Timed event log](Lookups.csv) · [Book tested](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/a9339b228432925a11182c07087586d21caf1505/docs/Layer-by-Layer.pdf)**

**A reader found the right page in 4.6 seconds and still couldn’t finish the job.** Page 102 shows how to test either temperature sensor alone. The job required both to stay connected. All four readers who tried that problem stopped at the same missing step.

I would finish page 102 and add a wall-separation example on page 11 before changing the navigation. For display resets and stuck PETG, the book already has useful instructions. Readers need the words they used at the bench to get them there.

## What happened

Thirty fresh AI readers each took one job. The primary comparison used 12 problems and 24 readers. For each problem one saw the printed pages and one used the offline search. Six additional readers repeated three selected cases. Those repeats are kept out of the headline figures.

| Primary measure | Binder | Offline | Both |
|---|---:|---:|---:|
| Direct answers | 10 of 12 | 10 of 12 | 20 of 24 |
| Partial guidance | 1 | 1 | 2 |
| Blocked | 1 | 1 | 2 |
| Median first check, all runs | 8.4 s | 7.5 s | 8.0 s |
| Median answer, direct cases only | 13.2 s | 14.3 s | 13.3 s |
| Median lookups, all runs | 3 | 4 | 4 |

At ten seconds, 20 readers had suggested a check. Only three had answered the whole question. On the sensor job, a quick first check meant repeating a test the maker had already passed.

| Elapsed time | Proposed a check | Gave a complete answer |
|---|---:|---:|
| 10 s | 20 | 3 |
| 15 s | 24 | 13 |
| 20 s | 24 | 17 |
| 30 s | 24 | 20 |

Counts are cumulative across the 24 main runs. The four incomplete attempts also ended within 30 seconds. These are elapsed agent times including tool calls and writing. They cannot predict a person’s speed or establish that one format is faster.

## Twelve jobs side by side

Each pair of seconds shows **first action / answer or stop**. For partial or blocked cases, the second time is when the reader stopped. Tap a job for the prompt, the two paths and what the book could support.

| Job | Binder | Offline | Coverage |
|---|---:|---:|---|
| [Lines at the windows](#band) | 7.2 / 13.2 | 8.6 / 18.0 | Direct |
| [Paper between walls](#wall) | 13.8 / 27.6 | 10.2 / 26.3 | Partial |
| [Loose strands under a peg](#peg) | 8.2 / 25.1 | 10.1 / 25.0 | Direct |
| [Two sensors at 0x48](#twin) | 8.7 / 20.0 | 7.4 / 24.1 | Blocked |
| [Display resets on white](#reset) | 8.9 / 18.3 | 12.9 / 29.1 | Direct |
| [Interchangeable lids](#groove) | 7.1 / 11.5 | 7.6 / 17.5 | Direct |
| [Laser-cut slot](#slot) | 7.0 / 10.6 | 4.6 / 7.7 | Direct |
| [PETG stuck to the sheet](#sheet) | 9.2 / 15.3 | 9.0 / 14.5 | Direct |
| [Thin walls at speed](#speed) | 7.0 / 13.4 | 6.5 / 14.2 | Direct |
| [A cuff that goes dark](#swatch) | 7.7 / 13.0 | 6.9 / 12.1 | Direct |
| [Seasonal wood movement](#drawer) | 8.6 / 11.9 | 4.8 / 7.9 | Direct |
| [MMU3 code 04103](#mmu) | 9.5 / 13.3 | 4.4 / 7.6 | Direct |

## What to change first

### 1. Finish the fixed-address case · pp. 102

Add the channel-selection example and an A/B test. Route “I2C same address” to it.

**Suggested copy**

> Both boards answer at 0x48 and neither can change address? With power off, put them on separate channels of a compatible I²C multiplexer. Select only one channel at a time before reading 0x48. Label the boards A and B. Warm A gently and check that its reading rises first. Let it settle, then repeat with B. Check supply, logic levels and pull-ups for every segment.

The [Adafruit multiplexer guide](https://cdn-learn.adafruit.com/downloads/pdf/adafruit-tca9548a-1-to-8-i2c-multiplexer-breakout.pdf) supports this proposed addition. Readers had access only to the book. A board with configurable addresses may need no multiplexer.

**Retest**<br>
Two new readers should identify both channels and prove which board responds without unplugging either.

### 2. Give the paper test a home · pp. 11, 43, 67, 72, 85

Add a rim photo beside F16 or a small inset on 11. Label “walls peel apart” separately from holes through a wall. Link the phrase from both indexes.

**Suggested copy**

> Can you slip paper between two intact walls? Look straight down at the open rim. In preview, count the wall paths at that height. If a gap is drawn in, check wall thickness, line widths and how the slicer fits the last line. If the paths meet on screen, check the feed and profile on 11. Print a short open box in the same orientation. Once cool, try the same paper at the same spot without forcing it.

“Wall separation” returned only page 75. The word “separation” describes the support gap there. “Wall” appears in the infill-overlap row. Neither setting targets the joint between neighboring perimeters.

**Retest**<br>
Given both photos, identify the gap correctly, inspect paths first and name a repeatable test on a cooled sample.

### 3. Route the symptom to the test · pp. 20, 85, 98, 106

Add “PETG stuck” and “print won’t release” to 20, “reboot” and “reboots white” to 106 and 98. Keep “print not sticking” going to F01.

**Suggested copy**

> Does the display reboot when the lights turn white? Compare the voltage at the source and the controller with the lights off, then as they switch on. A brief dip can slip past a meter. See 106 for the reset check and 96 for probe placement.

**Retest**<br>
Open the diagnostic card in two lookups or fewer. Check the opposite adhesion complaint still opens F01.

### 4. Shorten the peg detour · pp. 5, 25, 62, 74

Add a small first-layer sketch of a bridge with two landings beside a peg that starts in air. Link F05 to 25 and the Cura term on 74.

**Retest**<br>
Find the first unsupported path, propose a local test and reach the Cura control in four lookups.

### 5. Add three short cross-references · pp. 33, 85, 96, 115

Link 33 to 89 for mixed-batch fit, 115 to 96 for the meter and the machine row on 85 to the MMU codes on 81.

**Retest**<br>
Use a new set of lid tolerances, a folded circuit and a printed error code. Check that the next step is visible on the first relevant page.

## Repeat attempts

These three jobs were selected after the first round. Two new readers per job used the same book and prompts. The repeat cases help distinguish a persistent problem from one reader’s detour.

### Paper between walls

All four wall readers used the entire eight-lookup allowance. The repeat readers found a better first move on 72 and 21. Both inferred the paper test. The repeat offline reader spent one lookup trying to open a stale result. The test helper rejected it. That lost lookup is a limitation of the test.

**R01 · Binder** · 11.6 s to first check, 25.2 s to stop, 8 lookups<br>
58 → 59 → 57 → 72 → 85 → 11 → 67 → 70<br>
First check — p72 Count four paths in preview and check inner and outer line widths.

**R02 · Offline** · 15.4 s to first check, 26.1 s to stop, 8 lookups<br>
“gaps between walls” → “paper” → photos → F16 → “wall thickness” → p21 → “44” (p44) → p15 (unavailable)<br>
First check — p21 Zoom into sliced wall and check widths, continuity and gaps between lines.

### Two sensors at 0x48

Across all four runs the sensor page arrived in 4.6–7.4 s. Every reader was still limited to testing boards separately. Both offline readers got zero hits for “I2C same address” and recovered with “I2C”.

**R03 · Binder** · 7.4 s to first check, 17.3 s to stop, 4 lookups<br>
85 → 102 → 128 → 106<br>
First check — 102 Power off, connect each alone, warm one sensor and watch readings.

**R04 · Offline** · 10.7 s to first check, 26.4 s to stop, 8 lookups<br>
“i2c same address” (0) → “i2c” (p102) → “address” (p102) → “bus” → “sensor” → “106” (p106) → “101” (p101) → “96” (p96)<br>
First check — p102 Warm each board separately and verify its reading at 0x48.

### Display resets on white

Both repeat readers found the loaded measurement and the transient check. Both offline attempts across the two rounds initially got no hits for “reboots white”. The repeat reader recovered with “voltage”. The task label “Trace a reset” worked on paper.

**R05 · Binder** · 9.3 s to first check, 18.0 s to answer, 4 lookups<br>
85 → 106 → 96 → 98<br>
First check — 106 Compare controller rail voltage with lights off and full white.

**R06 · Offline** · 12.1 s to first check, 20.1 s to answer, 6 lookups<br>
“reboots white” (0) → “reboot” (0) → “voltage” → p98 → p96 → p106<br>
First check — p98 Measure source and last pixel voltage at full white brightness.

## How the test worked

Each reader started with an empty conversation, one problem and no page hints. The comparison used [Edition 6 at a9339b2](https://github.com/NicholasHazen/layer-by-layer/tree/a9339b228432925a11182c07087586d21caf1505). The binder helper showed one complete page image at a time, starting at the cover. Readers followed printed destinations or adjacent pages. There was no text search. The [offline reader](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/a9339b228432925a11182c07087586d21caf1505/docs/Offline-reader.zip) ran in Chromium at 390 × 844 with the network disabled. Its own search returned rankings. The test helper displayed ten titles at a time, opened cards as text with images and allowed the task, photo and A–Z indexes. A search that opened a single result counted once.

A monotonic clock started as the problem and cover or home screen were returned together. Each reader logged a short physical or numerical action once the book supported one, then a short answer or a statement of what was missing. The end time includes reading, model generation, tool calls and typing. The book was preloaded. Setup and the later debrief were excluded. Readers had eight lookups or 150 seconds. There were 101 primary lookups and 38 repeat lookups, excluding the start, action and end markers.

**Direct** means the book supported the requested decision and check, including applying a formula to new numbers. **Partial** means the reader assembled clues and supplied a missing diagnostic or pass criterion. **Blocked** means the central job remained impossible from the directions. An additional agent checked responses against the book. Classification was an editorial judgment after the trial. The CSV retains the submitted wording.

Three jobs adapt real photo questions outside the book. The other nine are constructed workshop scenarios with concrete constraints. The answers describe proposed checks. No physical repair, user study, iPhone measurement or printer trial took place. All readers were AI agents of the same model family, and similar paths may reflect shared tendencies. Use the times to choose which tasks to retest with people.

## Field notes by job

<a id="band"></a>

### Lines at the windows · Direct

> On my Ender 3 V2 the red circles on this photo show fine horizontal marks level with the model's windows and roof. Ignore the blue circle. Is this a slipped layer or something else? Find the closest picture and a check that will tell me which before I touch the machine.

[Specimen photograph](https://i.sstatic.net/zBMK5.jpg) by [user8636931](https://3dprinting.stackexchange.com/questions/15590/layershifting-near-windows) · 3D Printing Stack Exchange · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The question is paraphrased.

**[Book pages 58, 63–64](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/a9339b228432925a11182c07087586d21caf1505/docs/Layer-by-Layer.pdf#page=58)** · Both picked F10 for marks at a change in shape. They compared F07 and traced a vertical edge. A true shift moves everything above the step. With an unbroken edge, compare the marked heights with speed and layer time in preview. A photograph alone cannot establish the cause.

**T01 · Binder** · 7.2 s to first check, 13.2 s to answer, 3 lookups<br>
58 → 64 → 63<br>
First check — F10 p64 Check speed and layer-time previews at the marked heights.

**T02 · Offline** · 8.6 s to first check, 18.0 s to answer, 4 lookups<br>
“horizontal lines” → F10 → “layer shift” → F07<br>
First check — F10 p64 Compare marked heights with slicer speed and layer-time previews.

[Back to the comparison](#twelve-jobs-side-by-side)

<a id="wall"></a>

### Paper between walls · Partial

> I can slip a piece of paper all the way down between the four walls of my PLA print. The floor is solid. Do the pictures match this? What should I check first, and how would I tell if my fix worked?

[Specimen photograph](https://i.sstatic.net/FAJNf.jpg) by [theMouse](https://3dprinting.stackexchange.com/questions/10276/how-to-fix-wall-separation-in-3d-prints-gaps-in-between-wall-perimeters) · 3D Printing Stack Exchange · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The question is paraphrased.

**[Book pages 11, 21, 67, 72](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/a9339b228432925a11182c07087586d21caf1505/docs/Layer-by-Layer.pdf#page=11)** · Both recognized that F16 shows a porous face. The photo shows intact faces with a gap between neighboring wall lines. The first checks addressed general extrusion. The search reader also inspected the four paths on 21. Both proposed repeating the paper test, a sensible inference from the question. Neither found a matching card or a specific decision rule.

**T03 · Binder** · 13.8 s to first check, 27.6 s to stop, 8 lookups<br>
58 → 59 → 85 → 11 → 67 → 128 → 43 → 45<br>
First check — p11 Check slicer nozzle size, filament diameter and flow ratio.

**T04 · Offline** · 10.2 s to first check, 26.3 s to stop, 8 lookups<br>
“gaps between walls” → photos → F16 → “wall separation” (p75) → “walls” → p11 → p21 → “44” (p44)<br>
First check — F16 p67 check for spool drag or a blocked filament path

[Back to the comparison](#twelve-jobs-side-by-side)

<a id="peg"></a>

### Loose strands under a peg · Direct

> Only the first few strands under the little sideways peg on this PLA part turn into a nest. The rest is firmly attached. I've turned it for the picture. My L-shaped test piece was fine. What should I look at in Cura and what small change or test would you try next?

[Specimen photograph](https://i.sstatic.net/lawtn.jpg) by [rgov](https://3dprinting.stackexchange.com/questions/12119/overhanging-section-of-part-turns-into-spaghetti) · 3D Printing Stack Exchange · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The question is paraphrased.

**[Book pages 5, 13, 25, 62, 74](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/a9339b228432925a11182c07087586d21caf1505/docs/Layer-by-Layer.pdf#page=5)** · Both looked one layer above the last good line, in the original orientation. Does that first path land anywhere? If it starts in air, add local support and test just the underside. A bridge needs two landings. Both found a workable test, but only the binder reader got as far as Cura’s Support Top Distance on 74.

**T05 · Binder** · 8.2 s to first check, 25.1 s to answer, 7 lookups<br>
85 → 5 → 13 → 25 → 72 → 73 → 74<br>
First check — 5 In Cura Preview inspect what supports the peg’s first stray line.

**T06 · Offline** · 10.1 s to first check, 25.0 s to answer, 8 lookups<br>
“peg” → “nest” → F05 → p5 → “overhang” → p13 → p25 → “Cura”<br>
First check — F05 Check for a toppled support or peg starting in midair.

[Back to the comparison](#twelve-jobs-side-by-side)

<a id="twin"></a>

### Two sensors at 0x48 · Blocked

> I need two identical I2C temperature boards on one controller. Each works alone at 0x48. Wired together, my scan still shows one address and I can't tell which one I'm reading. The boards have no address jumpers. How do I get two independent readings and prove which is which?

**[Book pages 102](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/a9339b228432925a11182c07087586d21caf1505/docs/Layer-by-Layer.pdf#page=102)** · Both readers got back to testing one board at a time, which the question already said worked. Page 102 mentions jumpers and explains why a single scan result proves little. It stops before showing how to talk to each fixed-address board independently with both connected.

**T07 · Binder** · 8.7 s to first check, 20.0 s to stop, 5 lookups<br>
85 → 102 → 128 → 104 → 106<br>
First check — 102 Power off to isolate each board, then test its response to warmth.

**T08 · Offline** · 7.4 s to first check, 24.1 s to stop, 8 lookups<br>
“I2C same address” (0) → “I2C” (p102) → “address” (p102) → “106” (p106) → “101” (p101) → “96” (p96) → “sensor” → “bus”<br>
First check — p102 Power off, connect one sensor, scan and warm it to verify.

[Back to the comparison](#twelve-jobs-side-by-side)

<a id="reset"></a>

### Display resets on white · Direct

> My desk display reboots the instant all the little lights go white. The 5 V supply appears fine at idle. I have a multimeter. Where exactly should I measure, under what conditions, and what if the numbers look steady?

**[Book pages 96, 98, 106](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/a9339b228432925a11182c07087586d21caf1505/docs/Layer-by-Layer.pdf#page=96)** · Both compared the supply, controller rail and last pixel with the lights off and switching to white. Both knew an ordinary meter can miss a dip. They suggested minimum capture, suitable isolated test equipment or a reset log. The acceptable voltage depends on the device.

**T09 · Binder** · 8.9 s to first check, 18.3 s to answer, 4 lookups<br>
85 → 106 → 96 → 98<br>
First check — 106 Compare controller rail voltage with lights off and switching to white.

**T10 · Offline** · 12.9 s to first check, 29.1 s to answer, 8 lookups<br>
“reboots white” (0) → “white” → p98 → p122 → “restart” → “meter” → p96 → p106<br>
First check — p98 Measure voltage at source and last pixel under full white load.

[Back to the comparison](#twelve-jobs-side-by-side)

<a id="groove"></a>

### Interchangeable lids · Direct

> I'm making interchangeable sliding lids. The tongue measures 11.90 ± 0.15 mm and the groove 12.25 ± 0.10 mm. Each lid needs at least 0.08 mm of clearance per side when centered. Do all combinations pass? What quick physical check should I run before printing 24?

**[Book pages 33, 51, 89](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/a9339b228432925a11182c07087586d21caf1505/docs/Layer-by-Layer.pdf#page=33)** · Both rejected the batch. The narrow groove and wide tongue leave 12.15 − 12.05 = 0.10 mm total, only 0.05 mm per side against a 0.08 mm requirement. They would mix and test strips from different bed locations. The binder took two turns. Searching “clearance” took the other reader through general fit before “tolerance” led to 89.

**T11 · Binder** · 7.1 s to first check, 11.5 s to answer, 2 lookups<br>
85 → 89<br>
First check — p89 Print working-orientation tongue and groove strips at bed center and edges.

**T12 · Offline** · 7.6 s to first check, 17.5 s to answer, 5 lookups<br>
“clearance” → p33 → “51” (p51) → “tolerance” → p89<br>
First check — p33 Print a labeled clearance ladder matching rail shape, orientation, walls and seam.

[Back to the comparison](#twelve-jobs-side-by-side)

<a id="slot"></a>

### Laser-cut slot · Direct

> At the makerspace I cut a 20 mm square out of approved plywood on a laser. The plug is 19.82 mm across, the opening 20.18. I want a slot that finishes at 3.10 mm. What should I draw with compensation off? What changes if the software offsets the cut for me? How can I check before wasting a sheet?

**[Book pages 110](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/a9339b228432925a11182c07087586d21caf1505/docs/Layer-by-Layer.pdf#page=110)** · Both calculated (20.18 − 19.82) ÷ 2 = 0.18 mm kerf. Both drew 2.92 mm with offsets off or 3.10 mm with software compensation, then proposed a comb and a whole corner. The 2.92 mm result happens to match the book’s example, but both gave the new kerf correctly.

**T13 · Binder** · 7.0 s to first check, 10.6 s to answer, 2 lookups<br>
85 → 110<br>
First check — p110 Halve the opening minus plug width to get 0.18 mm kerf.

**T14 · Offline** · 4.6 s to first check, 7.7 s to answer, 1 lookup<br>
“laser slot” (p110)<br>
First check — p110 Check both axes on same face, halve opening minus plug for kerf.

[Back to the comparison](#twelve-jobs-side-by-side)

<a id="sheet"></a>

### PETG stuck to the sheet · Direct

> I just switched from PLA to PETG. My first part stuck so hard on a smooth PEI spring sheet that I was afraid I'd peel off the coating. I also have a textured PEI sheet. What should I do on the next print, and how should I take it off?

**[Book pages 8, 17, 20](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/a9339b228432925a11182c07087586d21caf1505/docs/Layer-by-Layer.pdf#page=8)** · Both chose compatible textured PEI and checked the maker’s guidance on separators and release temperature. Cool the plate, flex if permitted and stop if the coating lifts. The desk index lists first-layer lift but lacks a release entry. “PETG stuck” returned nothing. “PETG” let the reader open 20.

**T15 · Binder** · 9.2 s to first check, 15.3 s to answer, 4 lookups<br>
85 → 128 → 8 → 20<br>
First check — p8 Let the first layer cool before attempting to peel it off.

**T16 · Offline** · 9.0 s to first check, 14.5 s to answer, 4 lookups<br>
“PETG stuck” (0) → “PETG” → p20 → “17” (p17)<br>
First check — p20 Check maker’s PETG chart and fit the compatible textured PEI sheet.

[Back to the comparison](#twelve-jobs-side-by-side)

<a id="speed"></a>

### Thin walls at speed · Direct

> I widened the lines on my storage bins. At 0.60 mm wide, 0.24 mm high and a requested 110 mm/s, the long walls start looking thin. This spool previously topped out at 10 mm³/s. Can it keep up? Give me a speed to try and a way to verify the diagnosis.

**[Book pages 11, 24, 29](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/a9339b228432925a11182c07087586d21caf1505/docs/Layer-by-Layer.pdf#page=11)** · Both calculated 0.60 × 0.24 × 110 = 15.84 mm³/s against a 10 mm³/s limit. Both chose 60 mm/s for a trial, about 8.64 mm³/s. They would check the flow preview and compare a slower wall with the same spool. A slicer limit can keep actual demand below the requested rate.

**T17 · Binder** · 7.0 s to first check, 13.4 s to answer, 3 lookups<br>
85 → 29 → 24<br>
First check — p29 Compare a long wall with a slower one using the same spool.

**T18 · Offline** · 6.5 s to first check, 14.2 s to answer, 4 lookups<br>
“volumetric flow” → p29 → “24” (p24) → “11” (p11)<br>
First check — p29 Compare the long wall with one printed slower, holding temperature constant.

[Back to the comparison](#twelve-jobs-side-by-side)

<a id="swatch"></a>

### A cuff that goes dark · Direct

> The LED on my sewn cuff works flat but cuts out every time I bend my elbow. It's a low-voltage LED module with a removable battery. How can I tell a broken stitched path from the two threads touching in the fold? I have a meter.

**[Book pages 96, 115](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/a9339b228432925a11182c07087586d21caf1505/docs/Layer-by-Layer.pdf#page=96)** · Both disconnected the pack and module before checking resistance flat and folded. An open end-to-end path suggests a break. New conduction between the two paths suggests unwanted contact. Both went to 96 for the meter. A direct link there from 115 would save a lookup.

**T19 · Binder** · 7.7 s to first check, 13.0 s to answer, 3 lookups<br>
85 → 115 → 96<br>
First check — 115 Unsnap pack and module, close switch, meter each path flat and folded.

**T20 · Offline** · 6.9 s to first check, 12.1 s to answer, 3 lookups<br>
“led” → p115 → p96<br>
First check — p115 Unplug pack and module. Check each path flat and folded.

[Back to the comparison](#twelve-jobs-side-by-side)

<a id="drawer"></a>

### Seasonal wood movement · Direct

> I'm fastening a solid wood top to a metal frame. I expect the full width across the grain to change by 6 mm between seasons. I'm fitting it halfway through that range. Where should I fix it and how much movement should I leave at each outside screw? In which direction?

**[Book pages 112](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/a9339b228432925a11182c07087586d21caf1505/docs/Layer-by-Layer.pdf#page=112)** · Both fixed the center and slotted the ends across the grain. A 6 mm seasonal width change means each edge moves 3 mm over the year. At midseason leave 1.5 mm each way, plus fitting allowance. Both checked that the washers would span the slots.

**T21 · Binder** · 8.6 s to first check, 11.9 s to answer, 2 lookups<br>
85 → 112<br>
First check — 112 Mark the grain, fix the center and slot the frame across the grain.

**T22 · Offline** · 4.8 s to first check, 7.9 s to answer, 1 lookup<br>
“wood movement” (p112)<br>
First check — p112 Mark the grain and fix the top at the center of its width.

[Back to the comparison](#twelve-jobs-side-by-side)

<a id="mmu"></a>

### MMU3 code 04103 · Direct

> My Prusa MMU3 keeps stopping on one spool change, error 04103. I was about to start a long multicolor job. Which end should I check first, how can I tell whether one slot is at fault, and when is it reasonable to restart?

**[Book pages 81](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/a9339b228432925a11182c07087586d21caf1505/docs/Layer-by-Layer.pdf#page=81)** · Both followed 04103 downstream to the extruder, checked the tip position and compared one trusted spool in two compatible slots. They required a clear path, sensor changes, a steady purge and repeated swaps on a small two-color block before restarting. Typing the exact code opened 81 immediately.

**T23 · Binder** · 9.5 s to first check, 13.3 s to answer, 3 lookups<br>
85 → 128 → 81<br>
First check — p81 Record slot, load/unload, code and tip location before retracting. Check downstream.

**T24 · Offline** · 4.4 s to first check, 7.6 s to answer, 1 lookup<br>
“04103” (p81)<br>
First check — p81 Record slot, operation and code. Locate tip before retracting at extruder end.

[Back to the comparison](#twelve-jobs-side-by-side)

## A check with real makers

Give a fresh reader only the problem and the part. Hide the page numbers and suggested changes. Record the first thing they try, when they can justify it, whether it solves the whole job and the words they actually search for. For the two-sensor test, ask them to identify A and B while both remain connected. For the wall test, ask them to show the difference between a porous face and two intact walls that peel apart. Stop the clock separately for finding the instructions and completing the physical test.
