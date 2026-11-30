# status

whats verified > whats not > whats still open

## the first run

five rev 2.0 boards were fabricated and assembled in 2026-08 and 2026-09 > built from files that had lost the `USB1` edge notch. rev 1.5 has a 12.40 × 1.087 mm notch in the bottom edge under the AM90 and it didn't survive redrawing the outline in KiCad. without it the plug's shell can't seat

notch is restored in the current files > X 82.10 to 94.50, from the edge at Y 99.4345 inward to Y 98.3475. the GND stitching via at X 88.0 moved from Y 98.0 to Y 97.5 to keep 0.5 mm from the new edge. the geometry came off the fabricated rev 1.5 board, which has an AM90 soldered to it

first-run boards also carry the `phonetucked.dev/sd-net-2-0` legend under the OSHW mark. it was briefly pulled from the files and is back > apart from the notch and the via, the first-run boards match the current design

**the outline as it stands in `hardware/` and `fab/` has not been fabricated**

## verified

: DRC 0 violations, 0 unconnected, with `missing_courtyard` and
  `track_not_centered_on_via` enabled
: netlist checked against intent by `tools/verify_netlist.py` > 15 nets
: supply topology confirmed on hardware at 3.38 V > see `POWER-DESIGN.md`
: all three land patterns measured against the manufacturers' drawings > see
  `LAND-PATTERNS.md`
: no external crystal > the controller has an on-chip clock source
: fab package regenerates byte-identical apart from embedded timestamps
: from the first-run bare boards > the `USB1` plated slots, the four unplated
  NPTH holes, the `CARD1` pad row and the shaped outline all came out as drawn

## not verified

**nothing in this design has run.** DRC and the netlist check confirm the design matches its intent > they say nothing about whether the intent is right

## open items

### assembly orientation

`U1` is an SSOP-16 where pin 1 has to be right, and `LED1` is polarised. the pick-and-place file uses KiCad's native convention > millimetres, Y negative, rotations in KiCad's frame

ask the assembler to confirm the rotation convention instead of assuming it, and to send a photo of the first assembled board to compare against `fab/v2.0-kicad/sd-net-2.0-placement-reference.png`

`LED1` is a side-view part mounted top view > lens up

### VCARD inrush

rev 1.5 failed because roughly 30 uF sat on a regulator output and the rail cycled. rev 2.0 splits the rails, but `VCARD` still presents C3 10 uF plus C7 100 nF to the controller's switched, current-limited output. if the limit trips while charging C3, the symptom would look just like rev 1.5

DC bias derating leaves roughly 6 to 7 uF effective on C3 at 3.3 V, and the controller probably soft-starts the switch. neither is confirmed. the GL823K datasheet settles both and gives the recommended `VCARD` bulk value > **check it before the next run**

### ESD protection

no TVS on `USB_DP` and `USB_DM`. the controller's on-die protection covers handling during assembly, not a system-level IEC 61000-4-2 discharge at the connector. doesn't affect function

a TVS only helps at the connector, and the space between `USB1` and `U1` is taken by C4, C5 and C6. adding one means moving the decoupling bank and disturbing the tight `VDDA` placement > deferred to rev 3

### mechanical

the board is 116.12 × 64.98 mm hanging off a single USB-A plug > roughly 75 mm of overhang measured from inside the host port. static load isn't the problem > a knock is, and the plug's six joints pass it straight into the host port

the shell tabs sit in correctly sized plated slots rather than oversized round holes, and that's what carries the load. the lever arm is unchanged

### differential pair impedance

`USB_DP` and `USB_DM` are meant to be a 90 R differential pair > 0.30 mm wide, 0.334 mm gap on F.Cu, referenced to In1.Cu, solved with IPC-2141 against a standard 4-layer 1.6 mm stackup, 7628 prepreg at 0.1855 mm after lamination, Dk 4.74. that gives 89.5 R. the gap was specified as 0.346 mm (90.0 R) but is routed at 0.334 mm. the coupled gap holds for the first 5.9 mm from U1, then the pair fans out to the USB1 pins and the gap widens to 1.70 mm

this is a first-order closed-form approximation, not a 2D field solve. the routed pair measures 10.11 mm and 9.50 mm > roughly 63 ps of flight time against USB 2.0's 500 ps rise time. that's under the tr/6 critical length of about 13 mm but over the stricter tr/10 figure of about 8 mm > short enough, over a solid reference plane, rather than electrically short. intra-pair skew is about 4 ps

worth asking a fab to check against their production stackup, but not a gate. if they want a different width or gap > the pair threads a 1.475 mm corridor with 0.265 mm either side, so widening it means moving C6

the four-layer stackup is what makes this buildable > on two layers, 50 R single-ended needs roughly a 2.7 mm trace, which doesn't fit the corridor

### SD socket overhang

the socket body overhangs the board edge by up to 1.14 mm at its two front corners. that's within the tolerance of the modelled body position > needs checking against a physical part rather than correcting blind

## first article checks

1. AM90 seats flat > shell against the notch, tabs down in the slots
2. plug into a host > device enumerates
3. insert a card > it mounts
4. measure `VCARD` at `CARD1` pin 4. it has to come up under the controller's
   control, not sit hard-tied to the 3.3 V rail. **the single most informative
   measurement on the board**
5. LED lights on power and flickers during transfer. it shows power and access,
   not card presence

## order quantity

order five, not thirty. every open item above is cheap to find on five boards and expensive to find on thirty
