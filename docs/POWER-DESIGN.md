# power design

GL823K runs off one external supply > everything else comes from inside the chip

section and table numbers are from the GL823K datasheet rev 1.05. it's Genesys Logic's and isn't included here > get it from the vendor or through LCSC C284879

## nets

four nets, each decoupled on its own, nothing linking them outside the chip

- `+5V` > `USB1.1` to `U1.10`. the only external supply. C1 10 uF + C4 100 nF
- `VDD` > `U1.9`. regulator output, decouple only. C2 10 uF + C5 100 nF
- `VDDA` > `U1.13`. regulator output for the USB PHY, decouple only, tight loop. C6 + C8 100 nF
- `VCARD` > `U1.8` to `CARD1.4`. switched output. C3 10 uF + C7 100 nF at the socket

## VDD and VDDA are outputs

the datasheet lists one supply: table 5.2 gives +4.75 to +5.25 V, table 5.3 has one entry, `V5`. VDD and VDDA aren't in the electrical tables. section 4.6 describes an on-chip 5 V to 3.3 V band-gap regulator, section 4.7 on-chip MOSFETs for card power. so feeding VDD or VDDA from outside would fight the regulator

**confirmed on hardware 2026-08-02**\
only 5 V applied > VBUS 5.17 V > 3.3 V node reads 3.38 V, with nothing external on it

the datasheet has no reference circuit or decoupling values. the topology comes from the tables, the capacitor values are my call

## VDD and VDDA aren't tied together

each is decoupled at its own pin. if they're joined inside, an outside link adds nothing. if they're separate, an outside link would push digital and card noise into the USB PHY rail

## card power

`PMOS` (pin 8) is a switched, current-limited 200 mA output for the card only, not a rail. the card's capacitors sit at the socket so inrush stays away from VDD and VDDA

## LED

`R1` 220 R from VDD, so the LED runs on 3.3 V and needs a forward voltage of ~2.4 V or less. the part is yellow-green AlInGaP, 1.7 to 2.4 V, ~5.5 mA. a pure green InGaN at 3.3 V won't light. cathode goes to `U1.12` (open-drain). shows power and activity, not card presence

## card detect

none, on purpose. the controller finds cards by polling the SD bus (the datasheet lists non-card-detect support). pin 11 is a GPIO with a pull-up and no card-presence function. `CARD1.CD` and `CARD1.WP` are no-connect. `CARD1.1` is DAT3 > it only doubles as card detect in SPI mode, and this runs 4-bit SD

## ground

`USB1` shell tabs `MH1` and `MH2` and `CARD1` shell tabs `CARD1.12` and `CARD1.13` go to GND
