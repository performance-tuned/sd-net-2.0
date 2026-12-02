# status

## first run

five rev 2.0 boards were built in 2026-08 and 2026-09 from files that had lost the `USB1` edge notch (12.40 × 1.087 mm, under the AM90). it got lost redrawing the outline in KiCad. without it the plug can't seat

the notch is back > X 82.10 to 94.50, Y 99.4345 to 98.3475, taken off the built rev 1.5 board. the GND via at X 88.0 moved from Y 98.0 to Y 97.5 to stay 0.5 mm off the edge. otherwise the first run matches the current files

**the current outline has not been fabricated**

## verified

- DRC 0 violations, 0 unconnected (`missing_courtyard` and `track_not_centered_on_via` on)
- netlist matches intent > `tools/verify_netlist.py`, 15 nets
- supply measured at 3.38 V > `POWER-DESIGN.md`
- all three land patterns measured against the manufacturers' drawings > `LAND-PATTERNS.md`
- fab package regenerates byte-identical apart from timestamps
- first-run bare boards: `USB1` slots, NPTH holes, `CARD1` pads and outline came out as drawn

## not verified

nothing has run. DRC and the netlist check only say the design matches what i meant, not that what i meant is right

## open

**assembly orientation**\
`U1` pin 1 and `LED1` polarity have to be right. the pick-and-place uses KiCad's convention (mm, Y negative). ask the assembler to confirm rotations and send a photo of the first board to compare with `fab/v2.0-kicad/sd-net-2.0-placement-reference.png`. `LED1` is side-view, lens up

**VCARD inrush**\
rev 1.5 died from ~30 uF on a regulator output. rev 2.0 splits the rails, but `VCARD` still puts C3 10 uF + C7 100 nF on the controller's current-limited switch. if that trips, it'll look like rev 1.5 again. C3 is more like 6 to 7 uF at 3.3 V and the switch probably soft-starts, but neither is confirmed. **check the GL823K datasheet before the next run**

**ESD**\
no TVS on `USB_DP` / `USB_DM`. doesn't affect function. no room between `USB1` and `U1` without moving C4 to C6 > rev 3

**mechanical**\
the board hangs ~75 mm off one USB-A plug. a knock goes straight through the plug's joints into the host port. the shell tabs in plated slots carry the load

**diff pair**\
`USB_DP` / `USB_DM` target 90 R > 0.30 mm wide, 0.334 mm gap on F.Cu over In1.Cu, IPC-2141 on a standard 4-layer 1.6 mm stackup (7628, 0.1855 mm, Dk 4.74) gives 89.5 R. closed-form estimate, not a field solve. lengths 10.11 / 9.50 mm, ~4 ps skew, short enough for USB 2.0. ask the fab to check against their stackup. widening it means moving C6

**SD socket**\
the socket overhangs the edge by up to 1.14 mm at the front corners. check against a real part before changing anything

## first board checks

1. AM90 sits flat, shell against the notch, tabs in the slots
2. plugs in and enumerates
3. a card mounts
4. `VCARD` at `CARD1` pin 4 comes up under the controller's control, not tied to 3.3 V. **most useful measurement on the board**
5. LED on with power, flickers on transfer
