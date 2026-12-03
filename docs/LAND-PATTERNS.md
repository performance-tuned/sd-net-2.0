# land patterns

KiCad has no footprint for these three parts > all drawn from the manufacturers' recommended land patterns. KiCad's six full-size SD sockets (TE, Hirose, Kyocera) don't match the SD-006M's contacts, tabs or pegs

mm, each footprint's own frame, Y positive down

## SD-006M

SOFNG full-size SD socket, push-push, LCSC C125615 > datasheet p.2, "CIRCUIT BOARD SIZE (Vertical view)"

| dimension | value |
|---|---|
| contact row → peg holes | 24.60 |
| peg hole spacing | 24.20, at ±12.10 |
| peg hole diameter | 1.60 non-plated (spec 1.50) |
| GROUND1 → peg holes, Y | 2.10 |
| GROUND2 above GROUND1 | 1.20 |
| contact pad | 1.1989 × 2.1996 (spec 1.20 × 2.00) |
| shell tab pad | 1.999 × 2.3012 (spec 1.70 × 2.00) |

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

row isn't evenly pitched > 2.50 across #4–#6, 2.43 #6–#7, 1.70 #7–#8, 3.25 #8–WP

shell tabs aren't mirrored > right tab sits further out & 1.20 nearer the contact row

pads drawn oversize on purpose > contacts +0.20 long, tabs +0.30 both ways, for solder fillet

body 29.0 × 28.5 × 2.9. front corners overhang the edge by up to 1.14 over the last 1.3 of its length

## USB-AM90

Shou Han right-angle USB-A plug, LCSC C404965 > drawing A/0, 2018.07.10, PCB layout view

| dimension | value |
|---|---|
| signal pin spacing | 2.50 / 2.00 / 2.50, spanning 7.00 |
| signal hole diameter | 1.00 |
| pin row → peg & tab row | 2.00 |
| locating peg spacing | 4.50, at ±2.25 |
| locating peg diameter | 1.00 non-plated |
| shell tab spacing | 11.70, at ±5.855 |
| shell tab opening | 0.90 × 2.25 plated slot (spec 0.86 × 2.20) |

no mounting posts > two flat 0.86 tabs in plated slots are the only anchor for a board hanging ~75 mm off a USB port. slots +0.04 over spec for plating

pegs are tight > 0.85 peg in a 1.00 hole, 0.05–0.075 radial. hold the 2.00 pin-row offset or the plug binds instead of seating

## LED-12-215SYGC

Everlight 12-215SYGC/S530-E2/TR8 yellow-green chip LED, LCSC C131283

| dimension | value |
|---|---|
| body | 2.0 × 1.0 × 0.8, an 0804 |
| pad | 0.8992 × 0.8001 at ±1.0503 |
| polarity | pad 1 cathode, on −x |

0804 isn't a metric chip size > terminals sit 0.60–1.00 out from centre, a 0603 land doesn't reach. silkscreen bar outside pad 1 > placed chip LEDs have no readable marking

## U1

stock `Package_SO:SSOP-16_3.9x4.9mm_P0.635mm` > 1.65 × 0.40 pads, 0.635 pitch, rows at ±2.625

KiCad stores pad angles absolutely & U1 sits at 270 degrees > its board copy carries angles the library copy doesn't

**never run Tools > Update Footprints from Library**  
positions stay rotated, pad shapes don't > 1.65 pads end up across a 0.635 pitch & short. if it happens, restore `hardware/sd-net.kicad_pcb` from git & rerun DRC
