# Bench beacon • two independent exercises

Open Workshop.pdf at printed pages 95 and 125–126 for the light. The Arduino sketch is a separate exercise for pages 101 and 104. The beacon uses a switched alkaline pack and needs no controller.

![Beacon parts](project.jpg)

## Check your hardware
Read the stripes on the example 470 Ω resistor from the end opposite the gold band. Yellow 4, violet 7, brown ×10, gold ±5%. A disconnected resistor in that range reads 446.5–493.5 Ω before meter error. Follow your LED drawing to identify polarity.

![Resistor color bands](led.jpg)

## Make the enclosure
1. Slice gauge.stl in millimeters. Confirm 52 × 13 × 2.4 mm in preview. The three round openings away from the hex are 5.1, 5.3 and 5.5 mm. Check the actual lens AND the retaining flange. The other openings check a nominal 3.5 mm passage and a 5.8 mm across-flats nut trap.
2. For custom sizes, change led, nutAF, nutDepth and screw in Beacon.scad. Set part to "base", "lid" or "gauge" individually. Render in OpenSCAD and export STL. The supplied parts are design examples and have not been physically fitted.
3. Slice the base (64 × 36 × 18 mm) flat, cavity up. Preview the underside pockets. Print the lid (64 × 36 × 2.4 mm) flat. Check posts and holes before mounting anything.
4. Dry assemble with two M3 × 20 mm pan heads and matching nuts. With no washers the nominal 20.4 mm stack leaves screw tips recessed 0.4 mm. A nut seated 2.7 mm into the bottom gives about 2.3 mm of nominal engagement before thread chamfers. Check engagement, head clearance and the actual stack on your build.
5. Follow the low-voltage wiring and test sequence on pages 95 and 126. Use the external switched three-AA holder. Keep the circuit disconnected while soldering or modifying it. The cable stop is intended for a stationary desk lamp. If the cable slips, fit a positive retainer before use.

## Button exercise
Open Button/Button.ino in Arduino IDE and select Arduino Uno R3. Use a normally open momentary button from D2 to GND. This sketch uses the built-in LED and internal pull-up. The on-board LED can flash during bootloader activity. Once the sketch starts, expect the LED off until the first accepted press. A tap toggles blinking. Holding the button should produce just one toggle.
