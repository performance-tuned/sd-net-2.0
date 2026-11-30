# power design

GL823K takes a single external supply > everything else on the board is generated inside the chip

section and table numbers below refer to the GL823K datasheet rev 1.05. that document is Genesys Logic's and isn't redistributed here > request it through the vendor, or through LCSC part C284879

## supply topology

four nets, each with its own decoupling, no external connection between them

: `+5V` : `USB1.1` to `U1.10`. the only external supply. C1 10 uF + C4 100 nF
: `VDD` : `U1.9`. regulator output. decouple only. C2 10 uF + C5 100 nF
: `VDDA` : `U1.13`. regulator output feeding the USB PHY. decouple only, keep
  the loop tight. C6 + C8 100 nF
: `VCARD` : `U1.8` to `CARD1.4`. switched output. C3 10 uF + C7 100 nF, placed
  at the socket

## why VDD and VDDA aren't supplied externally

the datasheet lists exactly one supply. table 5.2 gives an operating range of +4.75 V to +5.25 V and table 5.3 lists one entry > `V5`. neither VDD nor VDDA shows up anywhere in the electrical characteristics. section 4.6 describes an on-chip 5 V to 3.3 V band-gap regulator supplying the USB PHY and PMOS, and section 4.7 describes on-chip power MOSFETs for memory card power

so VDD and VDDA are outputs. driving them from an external rail would fight the internal regulator

**confirmed on hardware 2026-08-02**  
only 5 V applied > VBUS measured 5.17 V > the 3.3 V node reads 3.38 V, within the tolerance you'd expect from a band-gap reference. nothing external supplies that node, so the regulator is producing it

rev 1.05 datasheet has no typical application circuit and no recommended decoupling values. the topology above follows from the electrical tables > the capacitor values are my own engineering judgement

## why VDD and VDDA aren't tied to each other

decouple each one separately at its own pin and run no external link between them. this holds either way the inside is arranged:

: if they're internally common, an external link is redundant and leaving it out
  costs nothing
: if they're internally separate, an external link defeats that isolation and
  couples digital and card-interface switching noise into the USB 2.0 PHY rail

## card power

`PMOS`, pin 8, is a switched current-limited output rated 200 mA. it's not a supply rail > it drives the card only

bulk and high-frequency capacitance for the card sits at the socket, not at the controller, so card inrush gets absorbed locally and never reaches VDD or VDDA

## clock

no external crystal. the GL823K has an on-chip clock source > no 12 MHz oscillator needed

## LED

`R1`, 220 R, is fed from VDD, so the LED runs on 3.3 V and needs a forward voltage at or below roughly 2.4 V. the specified part is a yellow-green AlInGaP device at 1.7-2.4 V > about 5.5 mA. a pure green InGaN LED with a 3.3 V forward voltage won't light on this rail

the cathode returns to `U1.12`, an open-drain output. the LED shows power and bus activity > not card presence

## card detect

no card-detect connection, on purpose. the datasheet feature list advertises support for a non-SD-card-detect design > the controller finds cards by polling the SD bus. pin 11 is a general purpose I/O with an internal pull-up and no documented card-presence function

`CARD1.CD` and `CARD1.WP` are left unconnected with explicit no-connect markers. `CARD1.1` is used as DAT3 > that contact only doubles as card detect in SPI mode, and this design runs 4-bit SD mode

## grounding

`USB1` shell tabs `MH1` and `MH2`, and SD socket shell tabs `CARD1.12` and `CARD1.13`, are tied to GND
