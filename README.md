# 2.45 GHz 1×2 microstrip patch array: designed, fabricated, measured

A corporate-fed two-element patch antenna array for the 2.4 GHz ISM band on low-cost FR-4, taken from hand calculations through Ansys HFSS to two fabricated boards measured on a vector network analyzer. Major task for ECE432s Antenna Engineering and Propagation, Ain Shams University, Fall 2026.

![Second board on the network analyzer](images/vna-v2-er4.9.jpg)

## The first board missed. The second one hit.

The first board was designed with the textbook FR-4 permittivity, εr = 4.4, and resonated 111 MHz too low. The PCB supplier's laminate is specified at εr = 4.9, so we redesigned for that value and built a second board.

| Measured on a R&S ZVB 20 | First board (εr = 4.4 design) | Second board (εr = 4.9 design) |
|---|---|---|
| Resonance | 2.339 GHz | **2.447 GHz** |
| S11 at 2.45 GHz | −1.69 dB | **−19.19 dB** |
| −10 dB bandwidth | 45.7 MHz | 50.7 MHz (2.422–2.473 GHz) |

![Measured S11 of both boards](figures/measured-s11.png)

HFSS predicted 2.455 GHz for the second board. The measurement is 8 MHz (0.34%) below it.

## Design

- **Elements:** two inset-fed patches, 35.62 × 27.02 mm, spaced 67.3 mm (0.55 λ₀). Board: 134.92 × 71.31 mm, 1.5 mm FR-4, 18 µm copper.
- **Feed:** each patch is matched to 50 Ω first, and quarter-wave 70.7 Ω sections sit next to the T-junction. This avoids 0.58 mm-wide 100 Ω lines, which are sensitive to etching error: the narrowest trace is 1.38 mm.
- **Spacing choice:** 0.70 λ₀ was also simulated. It gives a narrower beam but raises the sidelobes from −15.2 to −12.7 dB, so 0.55 λ₀ was built.
- **Tolerances:** permittivity and ±0.2 mm etching sweeps are in the report.

| Simulated in HFSS | Single patch | 1×2 array |
|---|---|---|
| Peak gain | 3.22 dBi | 5.51 dBi |
| H-plane beamwidth | 82° | 45° |

## Status

| Step | State |
|---|---|
| S11 of both boards | Measured |
| Radiation pattern and gain | Simulated. Chamber measurement data to be added |
| HFSS project files | To be added |

## Files

| Path | Contents |
|---|---|
| [`docs/`](docs) | [Report](docs/project-report.pdf) and [design poster](docs/design-poster.pdf). The report also covers a theory task comparing a small loop with an ideal dipole at 13.56 MHz |
| [`fabrication/`](fabrication) | Gerber files of both boards: top copper, ground plane, outline |
| [`measurements/`](measurements) | Network analyzer S11 exports, 1–4 GHz |
| [`plot_s11.py`](plot_s11.py) | Recomputes the measured table above and redraws the plot (`pip install numpy matplotlib`) |

## Team 36

Yossef Medhat Ali, Amr Hatem Sabry, Abdelrahman Sherif Medhat, Abdelrahman Mohamed Aly and Hussein Magdy Abd-Alalim. Supervised by Prof. Angie Eldamak and Dr. Mahmoud Mabrook.

All five of us worked through every part of the project. In the report's task split, Abdelrahman Sherif led the full-wave HFSS simulation with Hussein, and the MATLAB verification of the loop-antenna study.

**Tools:** AI tools were used to generate the HFSS automation and plotting scripts and to export the Gerber files. The team checked the results by hand calculation, in HFSS and on the network analyzer. The full statement is in the report's appendix.

## License

No license. All rights reserved by the team.
