# land patterns

KiCad has no footprint for any of these three parts > `tools/gen_footprints.py` generates all three from the dimensions below, taken from each manufacturer's recommended land pattern

KiCad's six full-size SD sockets (TE, Hirose, Kyocera) don't match the SD-006M's contacts, shell tabs or pegs. full-size SD sockets aren't interchangeable

millimetres, in each footprint's own frame, Y positive down

## SD-006M

SOFNG full-size SD socket, push-push, LCSC C125615 > datasheet page 2, "CIRCUIT BOARD SIZE (Vertical view)"

| dimension | value |
|---|---|
| contact row → peg holes | 24.60 |
| peg hole spacing | 24.20, at ±12.10 |
| peg hole diameter | 1.60 non-plated (specified 1.50) |
| GROUND1 → peg holes, Y | 2.10 |
| GROUND2 above GROUND1 | 1.20 |
| contact pad | 1.1989 × 2.1996 (specified 1.20 × 2.00) |
| shell tab pad | 1.999 × 2.3012 (specified 1.70 × 2.00) |

contact X positions from pad 9:

| contact | offset from #9 |
|---|---|
| #1 | 2.50 |
| #2 | 5.00 |
| CD | 6.43 |
| #3 | 8.30 |
| #4 | 10.00 |
| #5 | 12.50 |
| #6 | 15.00 |
| #7 | 17.43 |
| #8 | 19.13 |
| WP | 22.38 |

the pitch isn't even. the shell tabs aren't mirrored > the right one sits further out and 1.20 mm closer to the contact row

pads are bigger than specified on purpose (contacts +0.20 long, shell tabs +0.30 both ways) for solder fillet

body is 29.0 × 28.5 × 2.9 mm. the two front corners overhang the board edge by up to 1.14 mm over the last 1.3 mm, before the outline widens past 28.5 mm

## USB-AM90

Shou Han right-angle USB-A plug, LCSC C404965 > drawing A/0, 2018.07.10, PCB layout view

| dimension | value |
|---|---|
| signal pin spacing | 2.50 / 2.00 / 2.50, spanning 7.00 |
| signal hole diameter | 1.00 |
| pin row → peg and tab row | 2.00 |
| locating peg spacing | 4.50, at ±2.25 |
| locating peg diameter | 1.00 non-plated |
| shell tab spacing | 11.70, at ±5.855 |
| shell tab opening | 0.90 × 2.25 plated slot (specified 0.86 × 2.20) |

no mounting posts. the two flat 0.86 mm shell tabs in plated slots are the only thing holding a board that hangs ~75 mm off the port. slots are 0.04 mm over spec to allow for plating

pegs are tight > 0.85 mm in 1.00 mm leaves 0.05 to 0.075 mm a side. hold the 2.00 mm offset from the pin row or the plug binds instead of sitting flat

## LED-12-215SYGC

Everlight 12-215SYGC/S530-E2/TR8 yellow-green chip LED, LCSC C131283

| dimension | value |
|---|---|
| body | 2.0 × 1.0 × 0.8, an 0804 |
| pad | 0.8992 × 0.8001 at ±1.0503 |
| polarity | pad 1 is the cathode, on -x |

0804 isn't a standard metric size, so no stock land fits. the terminals sit 0.60 to 1.00 mm from centre, which a 1.6 mm 0603 land doesn't reach

silkscreen bar outside pad 1, since the LED itself has no readable marking once placed

## U1

stock `Package_SO:SSOP-16_3.9x4.9mm_P0.635mm` > 1.65 × 0.40 pads, 0.635 mm pitch, rows at ±2.625

KiCad stores pad angles absolutely, with placement rotation baked in. `U1` sits at 270 degrees, so its pads carry angles the library copy doesn't

**don't run `Tools > Update Footprints from Library`. it strips those angles and shorts the board**\
pad positions stay rotated but the shapes don't, so the 1.65 mm pads end up across the 0.635 mm pitch. if it happens, restore `hardware/sd-net.kicad_pcb` from git and re-run DRC

## regenerating

the generator builds each courtyard from the pad extents, so a pad change moves the courtyard too. board instances keep their own copy. after re-running, sync pad positions and both `fp_rect` entries in each instance, then refill zones with `kicad-cli pcb drc --refill-zones --save-board`, or stale fill shows up as clearance errors
