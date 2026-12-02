# sd - net 2.0

full-size USB SD card reader > triangular, four layers > a single Genesys Logic GL823K with a USB-A plug soldered straight to the board > no cable

[![CERN-OHL-S-2.0](https://img.shields.io/badge/license-CERN--OHL--S--2.0-green)](LICENSE) [![OSHWA US002843](https://img.shields.io/badge/OSHWA-US002843-a5c626)](https://certification.oshwa.org/us002843.html)  
rev 2.0 is certified open source hardware by the [Open Source Hardware Association](https://certification.oshwa.org/us002843.html) > UID US002843 > certified 2026-08-07

hardware, everything in `hardware/` and `fab/` > CERN-OHL-S-2.0 > distribute a variant and its design files must be shared under the same terms  
documentation, everything in `docs/` > CC-BY-SA-4.0 > credit the source, share adaptations alike  
software, the generators in `tools/` > GPL-3.0 > see `tools/LICENSE`


| spec | rev 2.0 |
| --- | --- |
| controller | Genesys Logic GL823K, SSOP-16, LCSC C284879 |
| board | 116.12 × 64.98 mm, 4 layers, 1.6 mm, ENIG |
| finish | black soldermask, white legend |
| placements | 13, of which 12 SMT and 1 through-hole |
| interface | USB 2.0 high speed, SD 4-bit mode |

boards are exclusively given away > not sold.

shoutout to [PCBWay](https://www.pcbway.com/) who sponsored the rev 2.0 run > five boards, fabricated and assembled

## specifications

**supply**
5 V from VBUS, that's it. VDD and VDDA come off the chip's own regulator. card power is switched separately so inrush stays off the USB rail. more in [`docs/POWER-DESIGN.md`](docs/POWER-DESIGN.md)

**land patterns**
KiCad has no footprint for any of the three parts > SD-006M (SD slot) > AM90 (USB) > Everlight 12-215SYGC/S530-E2/TR8 (LED). i drew all three from the datasheets, 3D models too. every value is in [`docs/LAND-PATTERNS.md`](docs/LAND-PATTERNS.md). the board hangs 75 mm off a USB port, so the plug's shell tabs sit in plated slots

**outline**
isosceles > symmetric about the axis the apex arc and all three connectors sit on > both sides 70.175 mm at 48.007 degrees

## currently

design is DRC clean. 0 violations, 0 unconnected
measured 3.38 V on the supply

**first run never powered**
the files were missing the USB notch, the plug can't seat. fixed in this repo, not fabbed yet.
status in [`docs/STATUS.md`](docs/STATUS.md)

## files

| path | what |
| --- | --- |
| `hardware/` | KiCad 10 project: schematic, PCB, footprints, 3D models |
| `fab/v2.0-kicad/` | gerbers, drill, BOM, pick-and-place. use this one |
| `fab/v2.0-pcbway/` | same board, formatted for PCBWay |
| `docs/` | power, land patterns, status |
| `tools/` | generators and checks |
| `branding/` | OSHW mark for the silkscreen |

## building

`fab/v2.0-kicad/` uploads as-is. to regenerate:

    ./tools/gen_fab.py
    ./tools/gen_footprints.py
    ./tools/gen_3dmodels.py
    ./tools/verify_netlist.py

**do not run `Tools > Update Footprints from Library` in the PCB editor.** KiCad stores pad angles absolutely & `U1` sits at 270 degrees > updating from the library strips those angles and shorts the part

## license

`hardware/`, `fab/` > CERN-OHL-S-2.0
`docs/` > CC-BY-SA-4.0
`tools/` > GPL-3.0

## created by 1 - PT.
