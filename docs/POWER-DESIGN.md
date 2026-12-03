# power design

5 V in > GL823K makes 3.3 V on chip & feeds its own USB PHY

datasheet refs are GL823K rev 1.05 > not redistributed, request it from Genesys Logic or via LCSC C284879

## nets

**+5V**  
`USB1.1` to `U1.10`. only external supply > C1 10 µF + C3 100 nF

**VDD**  
`U1.9` & `U1.13`. pin 9 is the on-chip 3.3 V regulator out, pin 13 (VDDA) is the USB PHY supply > C2 10 µF + C4 100 nF at pin 9, C5 + C7 100 nF at pin 13

**VCARD**  
`U1.8` to `CARD1.4`. switched card power > C6 100 nF at the socket

## VDDA

pin 13 is the USB PHY supply & needs 3.3 V from outside the chip > tie it to VDD (pin 9). left unfed, D+ never pulls up & the host does not pick up. rev 2.0 left it unfed, rev 2.5 ties it

## card power

pin 8 (PMOS) > switched, current-limited, 200 mA, card only. rev 2.0 had 10 µF on it. reference designs use ~100 nF & bulk on a current-limited switch can trip it at turn-on > removed in rev 2.5

## LED

R1 220 Ω from VDD, cathode to `U1.12` (open drain). 3.3 V supply needs Vf ≤ ~2.4 V > the yellow-green AlInGaP part is 1.7–2.4 V, ~5.5 mA. a 3.3 V InGaN green won't light. shows power & bus activity, not card presence

## card detect

none, on purpose > the controller polls the SD bus. pin 11 is a GPIO with internal pull-up, left open. `CARD1` CD & WP are no-connect. `CARD1.1` is DAT3 > only card detect in SPI mode, this runs 4-bit SD

## clock & ground

no crystal > on-chip clock. `USB1` tabs MH1/MH2 & `CARD1` shell tabs 12/13 to GND
