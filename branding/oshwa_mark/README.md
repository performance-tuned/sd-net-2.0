# Open-source-hardware logo — silkscreen artwork

Prepared for **sd - net** (the plain gear needs no number).

Black (single silkscreen color) version of the classic open-source-hardware gear,
recolored from the OSHWA teal `#0099B0` to pure black.

`oshw_gear_13mm.svg` is the file to import into KiCad. Its real-world
dimensions (13.0 × 13.661 mm) are stamped in, so `File → Import → Graphics`
sizes it correctly instead of guessing a DPI.

**Target size: 13 mm wide, 10 mm absolute floor.** An earlier version of this file
said 8–12 mm, which was wrong: the artwork is not gear-only, it carries the
"open source hardware" wordmark underneath, and the wordmark is what sets the
minimum. At 13 mm total the wordmark's two lines are roughly 2.2 mm each. Go
much below 10 mm and the thin strokes drop under PCBWay's 0.15 mm silkscreen
minimum, where they print broken or vanish.

Place on a copper-free area — silkscreen over exposed copper gets clipped.
The plain gear logo is free to use on any design that meets the open-source-hardware
definition — no registration or UID required.
