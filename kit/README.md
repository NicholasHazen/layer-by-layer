# A lamp for the bench

A red light on the bench can mean “recording,” “glue still wet,” or “please leave the tiny screws exactly where they are.” Pick your message and make a label.

The lamp runs from a switched pack of three alkaline AA cells. Turn to pages 95 and 125–126 in Workshop.pdf. The Arduino sketch at the end is a separate button experiment for pages 101 and 104.

![Beacon parts](project.jpg)

## Check your hardware
Find the gold band and start at the other end. Yellow gives you 4, violet gives you 7 and brown multiplies by ten. That’s 470 Ω. Gold allows ±5%, so a loose resistor should read 446.5–493.5 Ω before meter error. Check the LED drawing for polarity while you still have both leads at full length.

![Resistor color bands](led.jpg)

## Make the enclosure
1. Slice gauge.stl in millimeters. Confirm 52 × 13 × 2.4 mm in preview. The three round openings away from the hex are 5.1, 5.3 and 5.5 mm. The lens should slip through. The flange should stay behind. The other openings check a nominal 3.5 mm passage and a 5.8 mm across-flats nut trap.
2. If the hardware disagrees with the drawing, believe the hardware. Change led, nutAF, nutDepth and screw in Beacon.scad. Set part to "base", "lid" or "gauge" individually. Render in OpenSCAD and export STL. The supplied parts are design examples and have not been physically fitted.
3. Slice the base (64 × 36 × 18 mm) flat, cavity up. Preview the underside pockets. Print the lid (64 × 36 × 2.4 mm) flat. Check posts and holes before mounting anything.
4. Dry assemble with two M3 × 20 mm pan heads and matching nuts. With no washers the nominal 20.4 mm stack leaves screw tips recessed 0.4 mm. A nut seated 2.7 mm into the bottom gives about 2.3 mm of nominal engagement before thread chamfers. Check engagement, head clearance and the actual stack on your build.
5. Follow the low-voltage wiring and test sequence on pages 95 and 126. Use the external switched three-AA holder. Keep the circuit disconnected while soldering or modifying it. The cable stop is intended for a stationary desk lamp. If the cable slips, fit a positive retainer before use.

## Button exercise
Open Button/Button.ino in Arduino IDE and select Arduino Uno R3. Use a normally open momentary button from D2 to GND. This sketch uses the built-in LED and internal pull-up. The on-board LED can flash during bootloader activity. Once the sketch starts, expect the LED off until the first accepted press. Tap once to start the blink and again to stop it. Now hold the button down. You should get just one change of mode, however patient you are.
