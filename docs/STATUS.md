# Status and open items

Everything below distinguishes what has been verified from what has not.

## History of the first run

Five rev 2.0 boards were fabricated and assembled in 2026-08 and 2026-09. They
were built from files that had lost the `USB1` edge notch: rev 1.5 has a
12.40 × 1.087 mm notch in the bottom edge under the AM90, and it did not survive
redrawing the outline in KiCad. Without it the plug's shell cannot seat, so
**none of the five boards has been powered or tested.**

The notch is restored in the current files, X 82.10 to 94.50, from the edge at
Y -99.4345 inward to Y -98.3475. The GND stitching via at X 88.0 moved from
Y 98.0 to Y 97.5 to keep 0.5 mm from the new edge. The geometry was taken from
the fabricated rev 1.5 board, which has an AM90 soldered to it.

The first-run boards also carry a `phonetucked.dev/sd-net-2-0` legend under the
OSHW mark. It was briefly removed from the files and has been restored, so apart
from the notch and the via, the first-run boards match the current design.

**The outline as it stands in `hardware/` and `fab/` has not been fabricated.**

## Verified

: DRC 0 violations, 0 unconnected, with `missing_courtyard` and
  `track_not_centered_on_via` enabled
: Netlist checked against intent by `tools/verify_netlist.py`, 15 nets
: Supply topology confirmed on hardware at 3.38 V, see `POWER-DESIGN.md`
: All three land patterns measured against the manufacturers' drawings, see
  `LAND-PATTERNS.md`
: No external crystal required, the controller has an on-chip clock source
: Fabrication package regenerates byte-identical apart from embedded timestamps
: From the first-run bare boards: the `USB1` plated slots, the four unplated
  NPTH holes, the `CARD1` pad row and the shaped outline all came out as drawn

## Not verified

**Nothing in this design has run.** DRC and netlist checks confirm the design
matches its intent; they say nothing about whether the intent is correct.

## Open items

### Assembly orientation

`U1` is an SSOP-16 where pin 1 must be correct, and `LED1` is polarised. The
pick-and-place file uses KiCad's native convention: millimetres, Y negative,
rotations in KiCad's frame.

Ask the assembler to confirm the rotation convention rather than assume it, and
to send a photograph of the first assembled board for comparison against
`fab/v2.0-kicad/sd-net-2.0-placement-reference.png`.

`LED1` is a side-view part mounted top view, lens up.

### VCARD inrush

Rev 1.5 failed because roughly 30 uF sat on a regulator output and the rail
cycled. Rev 2.0 splits the rails, but `VCARD` still presents C3 10 uF plus
C7 100 nF to the controller's switched, current-limited output. If the limit
trips while charging C3, the symptom would look like rev 1.5.

DC bias derating leaves roughly 6 to 7 uF effective on C3 at 3.3 V, and the
controller probably soft-starts the switch. Neither is confirmed. The GL823K
datasheet settles both and gives the recommended `VCARD` bulk value. Check it
before the next run.

### ESD protection

There is no TVS on `USB_DP` and `USB_DM`. The controller's on-die protection
covers handling during assembly, not a system-level IEC 61000-4-2 discharge at
the connector. This does not affect function.

A TVS only helps at the connector, and the space between `USB1` and `U1` is
taken by C4, C5 and C6. Adding one means moving the decoupling bank and
disturbing the tight `VDDA` placement. Deferred to rev 3.

### Mechanical

The board is 116.12 × 64.98 mm hanging off a single USB-A plug, roughly 75 mm of
overhang measured from inside the host port. Static load is not the problem;
a knock is, and the plug's six joints pass it into the host port.

The shell tabs sit in correctly sized plated slots rather than oversized round
holes, which is what carries that load. The lever arm is unchanged.

### Differential pair impedance

`USB_DP` and `USB_DM` are intended as a 90 R differential pair: 0.30 mm wide,
0.334 mm gap on F.Cu, referenced to In1.Cu, solved with IPC-2141 against a
standard 4-layer 1.6 mm stackup, 7628 prepreg at 0.1855 mm after lamination,
Dk 4.74. That gives 89.5 R; the gap was specified as 0.346 mm (90.0 R) but is
routed at 0.334 mm. The coupled gap holds for the first 5.9 mm from U1, then
the pair fans out to the USB1 pins and the gap widens to 1.70 mm.

This is a first-order closed-form approximation rather than a 2D field solve.
The routed pair measures 10.11 mm and 9.50 mm, roughly 63 ps of flight time
against USB 2.0's 500 ps rise time. That is under the tr/6 critical length of
about 13 mm, but over the stricter tr/10 figure of about 8 mm. Short enough,
over a solid reference plane, rather than electrically short. Intra-pair skew is
about 4 ps.

Worth asking a fab to check against their production stackup, but not a gate. If
a different width or gap is required, note the pair threads a 1.475 mm corridor
with 0.265 mm either side, so widening it needs C6 to move.

The four-layer stackup is what makes this buildable: on two layers, 50 R
single-ended needs roughly a 2.7 mm trace, which does not fit the corridor.

### SD socket overhang

The socket body overhangs the board edge by up to 1.14 mm at its two front
corners. Within the tolerance of the modelled body position, so it needs
checking against a physical part rather than correcting blind.

## First article checks

1. Confirm the AM90 seats flat, with the shell against the notch and the tabs
   down in the slots.
2. Plug into a host and confirm the device enumerates.
3. Insert a card and confirm it mounts.
4. Measure `VCARD` at `CARD1` pin 4. It must come up under the controller's
   control rather than sitting hard-tied to the 3.3 V rail. This is the single
   most informative measurement on the board.
5. Confirm the LED lights on power and flickers during transfer. It indicates
   power and access, not card presence.

## Order quantity

Order five, not thirty. Every open item above is cheap to discover on five
boards and expensive to discover on thirty.
