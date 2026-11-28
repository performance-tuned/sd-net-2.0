"""Rev 2.0 connectivity: the netlist the schematic is meant to carry.

The single source of truth for `verify_netlist.py`. Edit the schematic in
KiCad, then update this table to match and re-run `verify_netlist.py`.
"""

# Rev 2.0 netlist. Four separate power nodes -- see docs/POWER-DESIGN.md.
#   +5V   VBUS input          : 10uF C1  + 100nF C4
#   VDD   regulator output    : 10uF C2  + 100nF C5, feeds the LED via R1
#   VDDA  PHY reg output      : 100nF C6 + 100nF C8, kept on its own net
#                               (never tied to VDD -- see POWER-DESIGN.md)
#   VCARD switched card power : 10uF C3  + 100nF C7, both at the socket
NETS = {
    "+5V":      [("USB1", "1"), ("U1", "10"), ("C1", "1"), ("C4", "1")],
    "VDD":      [("U1", "9"), ("C2", "1"), ("C5", "1"), ("R1", "1")],
    "VDDA":     [("U1", "13"), ("C6", "1"), ("C8", "1")],
    "VCARD":    [("U1", "8"), ("CARD1", "4"), ("C3", "1"), ("C7", "1")],
    "GND":      [("U1", "1"), ("U1", "14"), ("USB1", "4"),
                 ("CARD1", "3"), ("CARD1", "6"),
                 ("CARD1", "12"), ("CARD1", "13"),
                 ("USB1", "MH1"), ("USB1", "MH2"),
                 ("C1", "2"), ("C2", "2"), ("C3", "2"),
                 ("C4", "2"), ("C5", "2"), ("C6", "2"),
                 ("C7", "2"), ("C8", "2")],
    "SD_CMD":   [("CARD1", "2"), ("U1", "5")],
    "SD_CLK":   [("CARD1", "5"), ("U1", "4")],
    "SD_DAT0":  [("CARD1", "7"), ("U1", "3")],
    "SD_DAT1":  [("CARD1", "8"), ("U1", "2")],
    "SD_DAT2":  [("CARD1", "9"), ("U1", "7")],
    "SD_DAT3":  [("CARD1", "1"), ("U1", "6")],
    "USB_DP":   [("U1", "15"), ("USB1", "3")],
    "USB_DM":   [("U1", "16"), ("USB1", "2")],
    "LED_A":    [("R1", "2"), ("LED1", "2")],
    "LED_K":    [("LED1", "1"), ("U1", "12")],
}
