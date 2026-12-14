# Added source: Hiraki et al. 2021, membrane InGaAsP EAM on Si

- **Supplied by:** the user, 14 December 2026, after the brief was issued, because none of the brief's sources is a readable paper on the membrane device itself.
- **Reference:** T. Hiraki, T. Aihara, Y. Maeda, T. Fujii, T. Tsuchizawa, K. Takahata, T. Kakitsuka, S. Matsuo, "50-GHz-Bandwidth Membrane InGaAsP Electro-Absorption Modulator on Si Platform", *Journal of Lightwave Technology* 39 (16), 5300-5306, 15 August 2021. https://doi.org/10.1109/JLT.2021.3082710 (open access, CC BY 4.0). NTT Device Technology Labs and Waseda University.
- **Copy:** `sources/hiraki-2021-jlt-membrane-eam.pdf`.
- **Read status:** read in full by the orchestrator (all 7 pages, including figures). It is the only paper on the membrane device in this folder that anyone in the review has read in full.
- **Standing under the project rules:** published 2021, so it predates the recency rule (primary paper 2022 or later) and counts as background, not as the primary result. It does not change the debate outcome or the score.

## What the paper shows

| Item | Value | Where in the paper |
|---|---|---|
| Device | Electro-absorption modulator only; no laser on the chip (light from an external tunable laser) | Sec. III, Fig. 12 |
| Structure | 600 nm wide InGaAsP multiple-quantum-well core (six wells) buried in a 230 nm thick InP layer, with n-InP and p-InP on either side (lateral p-i-n diode); InGaAs contact layers and metal on top of the doped regions | Sec. II, Fig. 1(a) |
| Coupling to silicon | Sits 100 nm (SiO2) above a silicon waveguide 220 nm thick and 440 nm wide; light moves between them as a III-V/Si "supermode"; 40 µm InP tapers with about 100 nm tip | Sec. II, Fig. 1 |
| Length and electrode | 300 µm absorption length, lumped electrode, no 50-ohm termination | Sec. II, III |
| Fabrication | Si waveguides on SOI; oxide deposited and polished; InP wafer with the well layer bonded by oxygen-plasma-assisted bonding and its substrate removed; well layer patterned into the core; core buried by epitaxial regrowth of 230 nm intrinsic InP on the thin InP template; InGaAs contact layer grown; donors by silicon ion implantation and acceptors by zinc diffusion; dry etch of tapers and mesas; metal | Sec. II, Fig. 4 |
| Wavelength | 1560-1620 nm characterised; data transmission at 1570 and 1600 nm (C/L band, not O band) | Figs. 6-9, 13-15 |
| On-chip loss | Less than 4 dB above 1590 nm at both 25 and 50 °C | Fig. 7 |
| Static extinction ratio at 3 V | About 5.9 dB at 25 °C (1570 nm) and 5.2 dB at 50 °C (1590 nm) | Fig. 8 |
| Bandwidth | About 50 GHz at 2 V bias, 1570 nm, 8.3 dBm fibre input; over 50 GHz up to 10 dBm input with bias above 2 V | Figs. 10, 11 |
| Data rates | 56 Gb/s NRZ (extinction 4.8 dB at 25 °C, 6.7 dB at 50 °C) and 112 Gb/s PAM4, at 25 and 50 °C | Figs. 13-15 |
| Drive | RF swing from the amplifier about 2 V (the paper notes the voltage at the device could be larger because the electrode is unterminated); DC bias 1.7 to 2.5 V | Sec. III |
| Temperature | 25 to 50 °C only | throughout |

## What it adds to the review

- **Structure and process are now verified from a full text.** The lateral-junction membrane geometry, its dimensions and the bond-then-regrow process, which the debate knew only from NTT summaries, are described and drawn in a peer-reviewed paper. The brief's schematic can use the real dimensions.
- **Why the capacitance is low is stated by the authors:** the membrane lateral diode gives a small RC time constant, so a 300 µm lumped electrode reaches about 50 GHz without termination, where a conventional vertical-junction InP modulator on silicon needs a travelling-wave electrode.
- **The authors' stated reason for the thin membrane:** the InP layer is below its critical thickness for epitaxial growth on a silicon substrate, which is what allows regrowth and integration with a laser by the same process.

## What it does not show

- **Not the 0.5 V result.** In 2021 the device needed about 2 V of swing and 1.7 to 2.5 V of bias. The 0.5 V, 400-448 Gb/s result (OFC 2026) is still known only from an abstract.
- **No integrated laser** in this paper; laser integration is cited to other NTT work.
- **Not the O band, not above 50 °C, no reliability or yield data, one laboratory.** The debate's open questions on these points stand.
- **No comparison** with ring modulators, VCSELs or copper at the 64 Gb/s chiplet level.

## Reading across 2021 to 2026

Taken with the folder's other sources, the paper gives a measured starting point for the trend the brief describes: about 2 V swing at 112 Gb/s in 2021 (this paper, read in full) against 0.5 V at 400-448 Gb/s reported in 2026 (abstract only). The two are different devices at different wavelengths, so this is context, not a like-for-like measurement.
