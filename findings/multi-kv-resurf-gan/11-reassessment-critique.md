# Reassessment critique: charge-balanced lateral GaN, 3.3-10 kV

Worked from the folder only; no searches.

## Check of the reassessment against the folder
- **Time credited correctly, with one weak prop.** The withdrawal was on rule 2 and the table marks only that row "yes". But the Power Integrations 1700 V to 2200 V step ([EE World](https://www.eeworldonline.com/a-cascode-architecture-gets-gan-switching-to-2200-v/)) is a cascode extension of a shipping product, announced and not shipped. It is no precedent for TRL 3 to a qualified 10 kV part.
- **One concession is quietly reopened.** The narrowed claim keeps "monolithic bidirectional switches above 3.3 kV". The round-1 concession of no shown advantage over simpler GaN at 3.3 kV was made with the bidirectional figure itself (5.6 against about 11 mΩ·cm², "does not obviously pay for a narrow-window critical etch", [01-reply.md](01-reply.md), answer 5). The bidirectional switch belongs with the conceded 3.3 kV claim, not with the surviving one.
- **The claim moves to where the evidence is thinnest.** At 6.5-10 kV the folder holds devices of at most 200 mA and a hot-breakdown figure of 4.5 kV at 150 °C of unknown geometry. The reassessment says this honestly ("survives for lack of a counter-example").
- **Variant switch.** Counting the EPFL epitaxy-defined route improves criterion 6 only by leaving the primary paper; the reply called it "a different device", and its dynamic data are for a normally-on part. Widening to the device class also brings Sanken's 1200-1700 V PSJ parts closer under rule 1.
- **Incumbent accounted for.** SiC at 10 kV, 20 A sampling since March 2026 is stated, and criterion 8 is marked worse. Agreed.
- **Not too harsh anywhere.** Time was the stated obstacle but never the main one.

## Strongest remaining reason it is not in industrial use by 2039
Nobody is building it, and the three cheapest milestones (test conditions, a 1 A dielectric-passivated device, hard-switching data) have not been done since January 2025 although they need no company. A maker would have to commit by about 2031 to a part whose die-level advantage over a 10 kV SiC MOSFET, by then with years of field data, has never been shown, and which has no avalanche capability. The POWDEC history (3.1 kV breakdown rated 1200 V after a decade) is the base rate.

**Verdict:** DOUBTFUL
Rule 1: passes (at 3.3 kV and above; POWDEC / Sanken catalogue never verified)
