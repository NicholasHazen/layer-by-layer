# A lamp for the bench

An inch of tape gives this little red light a job. “Recording.” “Glue still wet.” “I’ve counted those screws.” Pick a message you’d like the rest of the room to see.

![Illustration of the assembled beacon with its label, LED, screws and cable exit](assembled.jpg)

**This is a CAD illustration. We haven’t built the lamp or checked the fit of the parts.** Try the gauge before committing to a whole box. This is a stationary desk indicator. Never rely on it as a safety signal.

The printed page numbers below match the binder and Workshop.pdf. The button sketch at the end is a separate experiment. The lamp needs no code.

## Set out the parts

- One flanged 5 mm red LED rated for at least 10 mA continuous, one 470 Ω, ¼ W resistor and a switched external holder with two flexible insulated leads for three alkaline AA cells. Leave the cells out.
- A breadboard, suitable contacts for the holder leads and a multimeter. A loose strand of copper can reach surprisingly far. Use proper pins or adapters for stranded leads.
- Three lengths of heat shrink, a small amount of nonconductive adhesive compatible with the LED and case, two M3 × 20 mm pan-head screws and two M3 nuts.
- A positive cord stop, such as an insulating two-piece clamp sized for the pair of insulated wires. It must grip both wires without damaging them, fit inside the box and stay captive behind the closed 8 × 5 mm exit in every orientation. A little zip tie can turn sideways and slip through.
- Soldering gear, a fixture for the two sides of a splice, eye protection and local fume extraction. Read page 100 before heating the iron.

Find the gold band and start at the other end. Yellow gives you 4, violet gives you 7 and brown multiplies by ten. Gold allows ±5%, so the loose resistor should read 446.5–493.5 Ω before meter error. Check in resistance mode with the resistor out of circuit.

![Two LEDs and a resistor with yellow, violet, brown and gold bands](led.jpg)

## Give the hardware a vote

![CAD illustration of the open base, lid and hole gauge](project.jpg)

1. Slice **gauge.stl** in millimeters. Check for 52 × 13 × 2.4 mm in preview. Starting at the end opposite the hex, try the LED in the 5.1, 5.3 and 5.5 mm holes. The lens should slip through and the flange should stay behind. Check the 3.5 mm screw passage and the 5.8 mm nut seat across flats.
2. If the fit needs work, change `led`, `nutAF`, `nutDepth` or `screw` in **Beacon.scad**. Set `part` to `"gauge"`, `"base"` or `"lid"` one at a time. Render in OpenSCAD and export each STL. Changing a value in the source leaves the supplied STLs untouched.
3. Print the **base** (64 × 36 × 18 mm) open side up and the **lid** (64 × 36 × 2.4 mm) flat. For a cool indoor desk, try PLA, a 0.4 mm nozzle, 0.20 mm layers and three walls. Preview the bridges over the nut pockets underneath. Keep the bores clear.
4. Seat the nuts from below and try the screws. Without washers, the nominal 20.4 mm stack leaves the tips recessed 0.4 mm. A nut seated 2.7 mm into the bottom gives about 2.3 mm of nominal engagement before thread chamfers. Check the actual thread engagement, head clearance and tips. Smooth the cable exit. Try the stop and leads with the lid closed. If the stop can slide along the leads or pass through the exit at any angle, change it before going on.
5. **Prove the circuit on the breadboard first.** Leave the glue capped. With cells out, identify the cathode from the LED drawing and mark that side of the flange while both leads are long. Check the connected strips as on page 97. Run switched positive to A10. Put the resistor from E10 to E14, the LED anode at B14 and its cathode at B17. Connect D17 to pack negative. Trace the loop against page 95. Every trip through the LED must also go through the resistor.

## Take two readings while the leads are in reach

Put the black meter lead in **COM** and red in **V/Ω**. Select **DC volts** above the pack voltage. After checking the wiring, fit the cells and switch on. Keep the tips from touching each other or adjacent leads. Use the exposed component leads on the board.

| Measure across | Red probe | Black probe | Example with a 4.5 V pack |
| --- | --- | --- | --- |
| LED | Anode, B14 | Cathode, B17 | 2.0 V |
| Resistor | E10 | E14 | 2.5 V |

Pencil the two readings inside the lid. They should add up to about the switched supply measured under load. Divide the resistor reading by 470 Ω for current in amperes. At 2.5 V that’s about 5.3 mA. Page 95 checks the high end with fresh cells.

Dark with nearly no voltage across the resistor? Very little current is flowing. Check the switched supply in DC volts as on page 96. Switch off and **remove the cells** before checking polarity, moving wires or changing meter functions. If the resistor takes nearly all the voltage, switch off, remove the cells and look for a bypass across the LED. Get a working breadboard circuit before cutting the leads.

## Three splices under the lid

![Inside the lid with three separate sleeved splices, the resistor lying flat, a slack loop, both post positions and the cable stop](wiring.png)

1. Take a photo of the working layout. Switch off and **remove the cells** before you dismantle it. Allow for the flange, a sideways resistor and a loose bend in each wire. Inside depth is 15.6 mm. Trial-fit the parts and mark where the wires will run. Support the leads with pliers when forming them and keep bends away from the LED body. Follow the component drawings for bend and heat limits.
2. Slip a sleeve onto each joint’s lead **before** soldering. Park it back from the heat. Support both sides of the overlap with a fixture. Follow page 100. Heat both conductors, feed electronics solder to the joint and hold still as it cools. Join switched positive to one resistor end, the other end to the anode and the cathode to pack negative. Leave no sharp whiskers. Keep the tip and the heat for shrinking well away from the printed parts.
3. Inspect each joint for wetting, stray strands and bridges. Cover each splice separately. Check for bare metal that could touch another lead or a screw. Check for unintended shorts with the pack empty. Refit cells and try the light in the open. Switch off and remove the cells again.
4. Slip the lens through from under the lid. Secure the flange with a small bead of adhesive. Let it cure as directed. Fit the stop inside behind the notch, grip the insulated leads without crushing them and leave slack between the stop and the joints. Route the loop clear of both posts. The lid should sit flush under its own weight. If a screw has to pull it down, open it and find what’s in the way.
5. With the cells still out, seat the nuts underneath and snug the screws by hand. Check the tips and gently tug the cord. Open the box again to inspect the loop. The stop should take the pull, the slack should still be there and the joints should stay put. Check for pinched insulation. Correct any movement or damage and repeat before fitting cells.
6. Close the box, refit the cells and cycle the switch ten times. Move the cable gently. Any flicker or slipping? Switch off, remove the cells and repair the fault. Once the light passes, give it its label.

## Button exercise

For pages 101, 104 and 122, open **Button/Button.ino** in Arduino IDE and select Arduino Uno R3. Connect a normally open momentary button from D2 to GND. The sketch uses the built-in LED and internal pull-up. The LED can flash during bootloader activity. Once the sketch starts, expect the LED off until the first accepted press. Tap once to start the blink and again to stop it. Now hold the button down. You should get just one change of mode, however patient you are.
