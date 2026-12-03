# status

## first run

five rev 2.0 boards, built 2026-08/09 > two faults

**missing notch**  
rev 1.5's 12.40 × 1.087 mm notch under the AM90 got lost when the outline was redrawn > plug can't seat. restored at X 82.10–94.50, Y 98.3475–99.4345, measured off a rev 1.5 board. GND via at X 88.0 moved from Y 98.0 to 97.5 for 0.5 mm clearance

**VDDA unfed**  
powered 2026 - 12 - 02 > no enumeration, LED off. VDD 3.5 V, VDDA 0 V, D+/D− 0 V. rev 2.5 ties VDDA to VDD & drops the 10 µF on card power > [`POWER-DESIGN.md`](POWER-DESIGN.md).
first-run boards read `sd - net 2.0` / `phonetucked.dev/sd-net-2-0`, rev 2.5 reads `sd - net 2.5` / `phonetucked.dev/sd-net-2-5`

## verified

- DRC 0 violations, 0 unconnected
- netlist checked against intent > 15 nets
- VDD regulator on hardware > [`POWER-DESIGN.md`](POWER-DESIGN.md)
- land patterns against the manufacturers' drawings > [`LAND-PATTERNS.md`](LAND-PATTERNS.md)

## open

**orientation** > U1 pin 1 & LED1 polarity. CPL is KiCad's convention (mm, Y negative, KiCad rotations) > assembler confirms, sends a photo of the first board to check against `fab/v2.5-kicad/sd-net-2.5-placement-reference.png`. LED1 is side-view, lens up

**VCARD bulk** > 10 µF gone, matching the reference designs. if bulk comes back, check the datasheet value first > too much trips the current-limited switch

**ESD** > no TVS on D+/D−. on-die protection covers handling, not an IEC 61000-4-2 hit. no room between USB1 & U1 > rev 3

**mechanical** > ~75 mm lever off one USB-A plug. a knock goes into the host port through the plug's joints

**diff pair** > 90 Ω target, 0.30 mm / 0.334 mm gap on F.Cu over In1.Cu, 7628 prepreg 0.1855 mm, Dk 4.74 > 89.5 Ω by IPC-2141. 10.11 / 9.50 mm long, ~4 ps skew vs a 500 ps edge > fine over a solid plane. fab check, not a gate

**SD socket overhang** > up to 1.14 mm at the front corners, within tolerance > check against a real part first

## first article

1. AM90 seats flat > shell against the notch, tabs in the slots
2. plug in > enumerates
3. card in > mounts
4. VCARD at `CARD1.4` switches under the controller, not stuck at 3.3 V > most useful single measurement
5. LED on at power, flickers on transfer

