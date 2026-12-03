# sd - net 2.5 > fabrication package

open-source USB SD card reader > CERN-OHL-S-2.0 > https://github.com/performance-tuned/sd-net-2.5

| | |
|---|---|
| board | **116.12 × 64.98 mm**, shaped outline, not a rectangle |
| layers | 4 |
| thickness | 1.6 mm |
| copper | 1 oz (35 µm) outer & inner |
| finish | **ENIG** |
| soldermask | **black** |
| silkscreen | **white** |
| min track / clearance | 0.20 / 0.20 mm |
| min via | 0.60 mm pad, 0.30 mm drill |
| placements | **12**, 7 line items |

## files

| file | |
|---|---|
| `sd-net-2.5-gerber.zip` | gerbers + Excellon drill, flat, Protel extensions |
| `sd-net-2.5-bom.csv` | BOM with MPN, manufacturer & LCSC numbers |
| `sd-net-2.5-cpl.csv` | pick-and-place |
| `sd-net-2.5-assembly.pdf` | assembly drawing > legend, outlines, designators |
| `sd-net-2.5-placement-reference.png` | render of the finished board |
| `sd-net-2.5-schematic.pdf` | schematic, reference only |
| `ibom.html` | interactive BOM > open in a browser |

## when quoting

**1. outline isn't rectangular**  
isosceles triangle > 13.54 mm arc across the apex, 4.85 mm fillets on the bottom corners. please include any routing charge

bottom edge has a **12.40 × 1.087 mm notch** under `USB1`, X 82.10–94.50, in `Edge.Cuts` > keep it when profiling, the plug won't fit without it

**2. one through-hole part, populated please**  
`USB1` is an AM90 right-angle USB-A **male plug**, 6 joints > please quote the hand-soldering as a line item rather than shipping it loose. every board should arrive with `USB1` fitted. everything else is SMT

**3. two plated slots**  
`USB1` MH1/MH2 are **0.90 × 2.25 mm plated slots**, not round holes > they carry the mechanical load, please don't swap in round drills

in the drill file, not the gerbers > `sd-net-PTH.drl`, Excellon G85 routed slots on tool `T2C0.900`, each 1.350 mm along Y from Y −95.855, at X 94.155 (MH1) & X 82.445 (MH2). copper on all four layers, 1.70 × 3.05 mm obround, mask opened, on GND > the two oval pads either side of the four round USB pins. also marked in `sd-net-PTH-drl_map.pdf`. if your CAM wants M15/M16 or a separate rout layer, say so & a new drill file follows

**4. four holes must NOT be plated**  
`sd-net-NPTH.drl` > 2 × Ø1.00 mm (USB pegs) & 2 × Ø1.60 mm (SD pegs). plated, neither connector seats

**5. impedance, courtesy check**  
`USB_DP` / `USB_DM` on F.Cu > 90 Ω differential, 0.30 mm wide, 0.334 mm gap, over In1.Cu, standard 4-layer 1.6 mm (7628 prepreg, 0.1855 mm, Dk 4.74). ~10 mm long, not critical. the pair runs a 1.475 mm corridor > a different width or gap needs a layout change, so please flag it

**6. check the CPL rotations**  
KiCad native > mm, Y negative, KiCad rotation frame. `U1` is SSOP-16 where pin 1 matters & `LED1` is polarised > if your tooling uses a different rotation origin, please ask rather than assume

## two requests

**five boards first.** this outline hasn't been built. the first run (rev 2.0) lost the `USB1` notch & left the USB PHY supply unconnected, so none enumerated. rev 2.5 fixes both > better to find problems on five

**a photo of the first assembled board** before the rest > compare with `sd-net-2.5-placement-reference.png`. orientation is the biggest remaining risk & a photo catches it

## about

boards are **given away, not sold** > open hardware, CERN-OHL-S-2.0. happy to credit PCBWay wherever it's published
