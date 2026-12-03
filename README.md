# sd - net 2.5

full-size USB SD card reader > triangular, four layers > a single Genesys Logic GL823K with a USB-A plug soldered straight to the board > no cable

![sd - net rev 2.0 board, first run](docs/images/sd-net-2.0-board.jpg)
*rev 2.0, first run*

[![CERN-OHL-S-2.0](https://img.shields.io/badge/license-CERN--OHL--S--2.0-green)](LICENSE) [![OSHWA US002843](https://img.shields.io/badge/OSHWA-US002843-a5c626)](https://certification.oshwa.org/us002843.html)

rev 2.0 is certified open source hardware by the Open Source Hardware Association > UID [US002843](https://certification.oshwa.org/us002843.html) > certified 2026 - 08 - 07. rev 2.5 isn't certified yet

hardware (`hardware/`, `fab/`) > CERN-OHL-S-2.0  
documentation (`docs/`) > CC-BY-SA-4.0

| spec | rev 2.5 |
|---|---|
| controller | Genesys Logic GL823K, SSOP-16, LCSC C284879 |
| board | 116.12 × 64.98 mm, 4 layers, 1.6 mm, ENIG |
| finish | black soldermask, white legend |
| placements | 12, of which 11 SMT and 1 through-hole |
| interface | USB 2.0 high speed, SD 4-bit mode |

boards are exclusively given away > not sold

shoutout to [PCBWay](https://www.pcbway.com/) who sponsored the rev 2.0 run > five boards, fabricated and assembled

## topology

```mermaid
flowchart LR
    host["host computer<br/>USB-A port"] --> usb1["USB-A plug<br/>AM90 (USB1)"]
    usb1 -- "D+ / D−<br/>USB 2.0 HS" --> u1["card reader<br/>GL823K (U1)"]
    u1 -- "CLK, CMD<br/>DAT0–3" --> card1["SD socket<br/>SD-006M (CARD1)"]
    u1 -- "LED_K" --> led1["activity LED<br/>12-215SYGC (LED1)"]
```

```mermaid
flowchart LR
    vbus["+5V<br/>USB VBUS"] -- "pin 10" --> u1["GL823K (U1)"]
    u1 -- "pin 9<br/>on-chip 3.3 V" --> vdd["VDD"]
    vdd -- "tied in rev 2.5" --> vdda["VDDA<br/>pin 13, USB PHY"]
    u1 -- "pin 8<br/>switched, 200 mA" --> card["VCARD<br/>SD socket"]
```

## specifications

**supply**  
5 V from VBUS. GL823K makes its own 3.3 V on VDD (pin 9), and VDDA (pin 13, USB PHY) is tied to it. card power is a separate switched output with 100 nF at the socket. three nets, seven capacitors, no external regulator > [`docs/POWER-DESIGN.md`](docs/POWER-DESIGN.md)

**footprints**
KiCad has none for the SD slot, USB plug or LED. all three are drawn from the datasheets > [`docs/LAND-PATTERNS.md`](docs/LAND-PATTERNS.md)

**outline**  
isosceles > symmetric about the axis the apex arc and all three connectors sit on > both sides 70.175 mm at 48.007 degrees

**no crystal** > the GL823K-HCY04 has an on-chip clock  
**no card detect** > the controller polls the SD bus making the socket's CD and WP no-connect

## currently

rev 2.5 is the current design > not fabbed yet

the first run (rev 2.0) powered up, however, two faults:
- VDDA was left unconnected & USB PHY had no supply 
- files were missing the USB notch

rev 2.5 ties VDDA to VDD, restores the notch and drops the 10 µF on card power. 

design is DRC clean > 0 violations and 0 unconnected > netlist checked against intent. status in [`docs/STATUS.md`](docs/STATUS.md)

## interactive BOM

[![sd - net 2.5 interactive BOM](docs/images/ibom.png)](https://htmlpreview.github.io/?https://github.com/performance-tuned/sd-net-2.0/blob/main/fab/v2.5-kicad/ibom.html)

`fab/v2.5-kicad/ibom.html`

## files

| path | |
|---|---|
| `hardware/` | KiCad 10 project: schematic, PCB, footprints, 3D models |
| `fab/v2.5-kicad/` | gerbers, drill, BOM, pick-and-place, assembly drawing, interactive BOM |
| `docs/` | power design, land patterns, status |

`fab/v2.5-kicad/` uploads as-is > its README has the stackup, slots and impedance target

> [!WARNING]
> do not run Tools > Update Footprints from Library in the PCB editor. KiCad stores pad angles absolutely & U1 sits at 270 degrees > updating from the library strips those angles and shorts the part

created by 1 - PT.
