# A shelf worth borrowing from

There’s a good way to judge a workshop book. Look for the page that won’t lie flat because somebody tucked a drill gauge, a scrap of veneer or a folded sketch inside. That’s the page we hope you find here.

These eleven books informed the exercises below. We used public previews, excerpts, indexes, author sites and publisher descriptions. The exercises are our own. None of the authors has endorsed them.

### [Open Circuits](https://nostarch.com/open-circuits)

Look under the roof of a print and follow the first strand across the gap. [See page 117](WORKSHOP.md#p117).

### [Every Tool’s a Hammer](https://www.simonandschuster.com/books/Every-Tools-a-Hammer/Adam-Savage/9781982113483)

Let a piece of cardboard tell you where the hinge belongs. [See page 118](WORKSHOP.md#p118).

### [The Anarchist’s Tool Chest](https://lostartpress.com/products/the-anarchists-tool-chest)

Decide which tools have earned the space beside your vise. [See page 119](WORKSHOP.md#p119).

### [507 Mechanical Movements](https://507movements.com/)

Draw a circle, then see how to turn it into a back-and-forth stroke. [See page 120](WORKSHOP.md#p120).

### [Make: Design for CNC](https://www.makershed.com/products/make-design-for-cnc)

Take a good corner joint with you to the next project. [See page 121](WORKSHOP.md#p121).

### [Making Embedded Systems](https://www.oreilly.com/library/view/making-embedded-systems/9781098151539/)

Catch a button misbehaving. Replay the bounce without the button. [See page 122](WORKSHOP.md#p122).

### [The Design of Everyday Things](https://www.nngroup.com/books/design-everyday-things-revised/)

Hand your invention to a friend. Resist the urge to explain it. [See page 123](WORKSHOP.md#p123).

### [Make: Wearable Electronics](https://www.makershed.com/products/make-wearable-electronics)

Try three switches on an old cuff before you commit a whole sleeve. [See page 124](WORKSHOP.md#p124).

### [The Art of Electronics](https://artofelectronics.net/)

Find out why closing the lid makes the light go out. [See page 106](WORKSHOP.md#p106).

### [Engineers Black Book](https://www.engineersblackbook.com/)

Give the chart you use most a page of its own. [See page 85](WORKSHOP.md#p85).

### [Drawing on the Right Side of the Brain](https://www.drawright.com/)

Look at the shape of the gap between two edges. [See page 117](WORKSHOP.md#p117).

## Why the book opens three ways

“Why are there hairs all over my print?” is a perfectly good question. A book that only files the answer under *retraction* makes you learn the vocabulary before you can ask it.

So there are three ways in. Start with a [picture](ATLAS.md#photo-index), a [job](WORKSHOP.md#p85), or a [word you already know](WORKSHOP.md#p128). The photographs borrow a lesson from *Open Circuits*. Get close enough to see the interesting bit, then step back far enough to see where it belongs.

The workshop studies start small on purpose. A swatch lets you spend a cuff on a bad idea and keep the shirt. A cardboard hinge shows where the cable catches while you can still move the hinge with a thumb.

## Edition 7

A sheet of paper did the trick. In the [Edition 6 workbench trial](https://github.com/NicholasHazen/layer-by-layer/blob/3d3fe33375bde9bc0982e2a323b31c79688ec733/reviews/edition-6/README.md), a maker’s photograph showed paper slipping down between the walls of a little blue print. The nearest picture in the book showed holes straight through a wall. Turn to [F25](ATLAS.md#f25) and you can now see the difference.

- **At the rim** · [Page 11](README.md#page-11) starts with one question. Do the paths touch in preview? Follow the answer to the next check, then try the same slip of paper on a cooled sample.
- **Under a peg** · The orange lines in the [drawing on 5](README.md#page-5) tell you where the plastic lands. [25](README.md#page-25) and [74](ATLAS.md#p74) show how to test the actual underside and choose a support gap.
- **At the plate** · “Print won’t release” goes to [20](README.md#page-20). “Print not sticking” goes to [F01](ATLAS.md#f01). Both questions sound much the same when you’re muttering at the machine.
- **At the bench** · [102](WORKSHOP.md#p102) shows how to select two sensors with the same address, then tell them apart with a warm finger. If lights switching to white restart the display, [106](WORKSHOP.md#p106) tells you where to put the probes.
- **In the indexes** · Go straight from [85](WORKSHOP.md#p85) to the [MMU3 codes](ATLAS.md#p81). Follow [33](README.md#page-33) to [89](WORKSHOP.md#p89) before making 24 lids. Follow [115](WORKSHOP.md#p115) to [96](WORKSHOP.md#p96) to check the stitches in a sleeve.

### Replace just the sheets that changed

For Edition 6, [print the 42-page packet](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Edition-7-Update.pdf) on 21 sheets of US Letter, double-sided, flipping on the long edge. The packet includes the back of each changed page and skips sheets where only the edition mark changed. Swap by the corner numbers. Keep 85–86 up front and keep your filled logs. If you still use Edition 5, [the full book](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Layer-by-Layer.pdf) lets you print the latest pages in one pass.

The [standalone atlas](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Photo-Atlas.pdf) includes pages 57–84, followed by three double-sided sheets. The first pairs the wall check on 11 with plate release on 20. The second pairs the peg drawing on 5 with the first layer on 8. The third pairs supports on 25 with travel and retraction on 32. These pages retain the binder numbers so the printed references work across copies.

### How the revisions fared

Sixteen fresh AI readers each tried one of eight workshop jobs in a proof copy. One reader per job saw printed pages, one used offline search. All 16 gave a usable procedure. The two sensor readers could select each board and verify which one responded. Both wall readers found the paper test. The wall photograph was deliberately the same one added to the atlas, so this checked retrieval with an exact match.

The peg readers found a way to test the underside but both wondered about a successful L-shaped test. We added a comparison on 5 and tried that job with two more readers. Both explained why the first lines could land differently. Their feedback helped us separate sag from sticking on 74. See the [prompts, routes, timings and answers](quality/bench-trials.csv).

The first 16 readers took a median of 7.2 seconds to propose a check and 12.7 seconds to submit an answer. Times include reading, tool calls and writing. Each reader had eight lookups or 150 seconds. The test used one rendered page at a time or the offline reader in Chromium at 390 × 844 through a helper that listed results and opened cards. These timings describe agents. We haven’t timed people, used a physical iPhone or tested hardware.

We replayed [85 search queries](quality/search.csv) offline at 375 × 812. Of 59 phrases with an intended first result, [Edition 6](quality/edition-6-search.csv) put 38 first and Edition 7 put all 59 first. The cases target known trouble spots. The [file checks](quality/check_edition.py) also follow all 25 photo links and their return trips in both PDFs, compare the replacement sheets with the book and reopen the 46 form fields after editing.

## Edition 6

A peel of plastic under one corner can tell you more than a glorious tangle on top. In this round we kept the page numbers and worked on the moments when two fixes look equally tempting. The [full editorial review](https://github.com/NicholasHazen/layer-by-layer/blob/92f74197528a2471c4f77139ae922d0d613fb491/reviews/edition-5/README.md) lists 26 changes.

- **At the printer** · Start with [spaghetti](README.md#page-5) on the new [desk index](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Desk-index.pdf). Compare the gap under a [lifted corner](ATLAS.md#f03) with the lip on a [flared foot](ATLAS.md#f04). Try the [seam test](ATLAS.md#f15) before changing flow across a whole wall.
- **At the keyboard** · The [reader](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Offline-reader.zip) understands I2C, I²C and “filament not sticking.” It includes three writable logs with text export. The [PDF logs](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Workshop-Logs.pdf) have independent trial results and spaces for the number of parts started and accepted.
- **In the slicer** · The [flow row](ATLAS.md#p73) shows which box takes 98 and which takes 0.98. The [purge matrix](ATLAS.md#p83) includes the step that unlocks the cells. Try the [four-print comparison](WORKSHOP.md#p94) with one reject and see which profile wins.
- **At the drawing board** · The pin drawing now has positive clearance on both sides. Look for the load arrow on [76](ATLAS.md#p76), the sag record on [77](ATLAS.md#p77), the grip check on [78](ATLAS.md#p78) and the slot direction on [87](WORKSHOP.md#p87). The speed example uses 240 mm/s throughout.
- **At the workbench** · We moved the stock check ahead of the first laser cut, separated the two pours for a badge and added a switch test for the folded swatch. Try the [nine pencil marks](WORKSHOP.md#p120) and the [six button samples](WORKSHOP.md#p122). The PDF now preserves the case of min, mA and ms.
- **At the soldering station** · Take the [two voltage readings](WORKSHOP.md#p126) before the sleeves hide the joints. The [beacon kit](kit) includes an assembly rendering and a wiring diagram with the three splices, cable stop and slack. The illustration is a design example. We haven’t assembled the lamp or tested its fit.

The [Edition 5 update packet](https://raw.githubusercontent.com/NicholasHazen/layer-by-layer/main/docs/Edition-6-Update.pdf) pairs each changed page with its reverse for duplex printing. It omits sheets that only changed in typography or edition marks. Keep 85–86 up front. Save any filled logs before replacing a digital copy. Old values that were already overwritten cannot be recovered from the blank forms.

### What we checked

We compared the printed headings with the source, followed all 24 photo links and their return trips in both PDFs, and filled and reopened the logs with PyMuPDF and pypdf. All 46 fields have independent names and appearances. The [file checks](quality/check_edition.py) run on copies in memory.

We ran [58 offline search queries](https://github.com/NicholasHazen/layer-by-layer/blob/a9339b228432925a11182c07087586d21caf1505/quality/search.csv) in Chromium at 375 × 812. All 33 with a specified first destination reached it. These software checks preceded the [timed agent trials](https://github.com/NicholasHazen/layer-by-layer/blob/3d3fe33375bde9bc0982e2a323b31c79688ec733/reviews/edition-6/README.md).

## Give the index a workout

Put sheet 85–86 behind the cover sheet. Give someone the object and the question. Keep the third column to yourself. Start at the cover and stop the clock when they point to the first thing they would actually do.

| Ask | Hand over | Watch for |
|---|---|---|
| “This is what I found this morning.” | Two tangles, one with loose first lines and one with a toppled support | They turn the print over, then check contact on 8 or the missing support on 5. |
| “Why do these both jam?” | A lifted block and a flared one, a straightedge and calipers | They look for daylight before measuring the flat lip on 9. |
| “Should I turn up the flow?” | A seam with holes and a porous wall | They move the seam on a copy for F15 and check the feed path for F16. |
| “Why does this print take a slip of paper?” | An open box with separated wall lines and a sample with holes through a face | They pick F25, compare paths at the rim and repeat the paper test on a cooled sample. |
| “The scanner sees only one.” | Two identical fixed-address boards and a compatible multiplexer | They select each channel separately, then warm one sensor at a time to verify the mapping. |
| “Where did my sensor go?” | A phone with the reader open and a card marked I2C | They reach 102 and check one board at a time. |
| “Where would the probes go?” | A loose beacon circuit and dummy cells | They point to both ends of the resistor before assembly and remove the dummy cells before soldering. |
| “Save these four results for tomorrow.” | Both PDFs and the words smooth, ridged, thin and best | They close and reopen the files. Each result is still beside its own letter. |

For a small pilot, try three newcomers and two experienced makers. Alternate paper and phone for the print questions. Aim for four of five people to find the first check within 30 seconds for each of the first six tasks. For the last two, watch the sequence and check every result. Write down the first page or search, elapsed seconds, wrong turns and the exact words people used. Those words belong in the next index.

## Technical evidence

Tap the source names at the foot of each workshop page for the technical background. The worked numbers are examples. Check them against your hardware. The gear, circuit board and mounting boss illustrations simplify the details. The beacon picture uses the STL geometry in the kit. The cord, electronics and hardware are illustrative. The electrical projects cover isolated low-voltage circuits only. We checked the files digitally and haven’t built or bench-tested the hardware.

- [Adafruit • Breadboard](https://learn.adafruit.com/breadboards-for-beginners/breadboards) · 97
- [Adafruit • I²C](https://learn.adafruit.com/working-with-i2c-devices/pull-up-resistors) · 102
- [Formlabs • Molds](https://formlabs.com/blog/how-to-make-silicone-molds/) · 114
- [Arduino • Timing](https://raw.githubusercontent.com/arduino/arduino-examples/main/examples/02.Digital/BlinkWithoutDelay/BlinkWithoutDelay.ino) · 104, 122
- [PreciseBits • Feeds](https://www.precisebits.com/tutorials/calibrating_feeds_n_speeds.htm) · 111
- [Arduino • Debounce](https://raw.githubusercontent.com/arduino/arduino-examples/main/examples/02.Digital/Debounce/Debounce.ino) · 101, 104
- [Prusa • Design](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135) · 87, 90, 91
- [CCOHS • Drilling](https://www.ccohs.ca/oshanswers/safety_haz/metalworking/drillpresses.html) · 109
- [Klipper • Resonance](https://www.klipper3d.org/Resonance_Compensation.html) · 92, 94
- [Prusa • Flow limits](https://help.prusa3d.com/article/max-volumetric-speed_127176) · 91, 92, 93, 94
- [KHK • Gear geometry](https://khkgears.net/new/gear_knowledge/gear_technical_reference/calculation_gear_dimensions.html) · 116, 120
- [WEST • Clamping](https://www.westsystem.com/us/instruction/epoxy-basics/bonding-and-clamping/) · 113
- [Protolabs • FDM](https://www.hubs.com/knowledge-base/how-design-parts-fdm-3d-printing/) · 87, 89, 93, 107
- [SPIROL • Inserts](https://www.spirol.com/resources/white-papers/how-to-design-the-proper-hole-for-heat-ultrasonic-inserts/) · 108
- [WEST • Preparation](https://www.westsystem.com/instruction/epoxy-basics/surface-preparation/) · 113
- [MIT • Laser safety](https://ehs.mit.edu/workplace-safety-program/laser-cutter-safety/) · 110
- [Adafruit • Wiring](https://learn.adafruit.com/wires-and-connections) · 98, 99, 125
- [Adafruit • LEDs](https://learn.adafruit.com/all-about-leds/forward-voltage-and-kvl) · 95, 96, 125, 126
- [Adafruit • Meters](https://learn.adafruit.com/multimeters/overview) · 95, 96, 97, 106, 126
- [Protolabs • CNC](https://www.hubs.com/knowledge-base/how-design-parts-cnc-machining/) · 107, 109, 111
- [MIT • Fabrication](https://fab.cba.mit.edu/classes/863.23/) · 90, 107
- [Adafruit • TCA9548A](https://cdn-learn.adafruit.com/downloads/pdf/adafruit-tca9548a-1-to-8-i2c-multiplexer-breakout.pdf) · 102
- [KiCad • First board](https://docs.kicad.org/9.0/en/getting_started_in_kicad/getting_started_in_kicad.html) · 105
- [Adafruit • Pixels](https://learn.adafruit.com/adafruit-neopixel-uberguide/powering-neopixels) · 98
- [Adafruit • Thread](https://learn.adafruit.com/conductive-thread/overview) · 115, 124
- [Adafruit • Solder](https://learn.adafruit.com/adafruit-guide-excellent-soldering/common-problems) · 100, 106, 126
- [Adafruit • Inputs](https://learn.adafruit.com/adafruit-arduino-lesson-6-digital-inputs/arduino-code) · 101
- [ISO metric threads](https://www.engineeringtoolbox.com/metric-threads-d_777.html) · 108
- [Adafruit • Motor](https://learn.adafruit.com/adafruit-arduino-lesson-13-dc-motors/transistors) · 103
- [Wood Database](https://www.wood-database.com/wood-articles/dimensional-shrinkage/) · 112


## Type and illustration

The cover and little workshop robot are AI-generated illustrations. The fault atlas keeps the [original photographs and their credits](ATLAS.md). The lettering uses Fraunces, Source Sans 3, Source Serif 4, IBM Plex Mono, Barlow Condensed and Caveat. See the [font licenses](type-licenses).
