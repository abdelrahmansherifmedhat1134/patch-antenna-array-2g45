"""Plot the measured S11 of both boards and print resonance, match and -10 dB bandwidth."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent
F0 = 2.45  # design frequency (GHz)
BOARDS = [
    ("First board (designed for er = 4.4)", "s11-v1-er4.4.csv", "tab:red"),
    ("Second board (designed for er = 4.9)", "s11-v2-er4.9.csv", "tab:blue"),
]


def crossing(f, s, i, j, level=-10.0):
    """Frequency where S11 crosses `level` between samples i and j."""
    return f[i] + (level - s[i]) * (f[j] - f[i]) / (s[j] - s[i])


def summarize(f, s):
    band = np.flatnonzero((f >= 2.2) & (f <= 2.7))
    k = band[np.argmin(s[band])]
    lo = hi = k
    while s[lo] <= -10:
        lo -= 1
    while s[hi] <= -10:
        hi += 1
    return f[k], s[k], crossing(f, s, lo, lo + 1), crossing(f, s, hi - 1, hi)


fig, ax = plt.subplots(figsize=(8, 4.5))
for label, name, color in BOARDS:
    f, s = np.loadtxt(ROOT / "measurements" / name, skiprows=3, usecols=(0, 1), unpack=True)
    f = f / 1e9
    fr, smin, f1, f2 = summarize(f, s)
    print(f"{label}: resonance {fr:.4f} GHz, minimum {smin:.2f} dB, "
          f"S11 at {F0} GHz {np.interp(F0, f, s):.2f} dB, "
          f"-10 dB band {f1:.4f}-{f2:.4f} GHz ({(f2 - f1) * 1e3:.1f} MHz)")
    ax.plot(f, s, color=color, lw=2, label=label)
ax.axhline(-10, color="gray", ls="--", lw=1)
ax.axvline(F0, color="gray", ls=":", lw=1)
ax.annotate("2.45 GHz target", (F0, -23.4), xytext=(6, 0), textcoords="offset points", color="dimgray")
ax.set(xlim=(2.2, 2.7), ylim=(-24, 1), xlabel="Frequency (GHz)", ylabel="Measured S11 (dB)")
ax.grid(alpha=0.3)
ax.legend(loc="lower left", frameon=False)
fig.tight_layout()
fig.savefig(ROOT / "figures" / "measured-s11.png", dpi=160)
