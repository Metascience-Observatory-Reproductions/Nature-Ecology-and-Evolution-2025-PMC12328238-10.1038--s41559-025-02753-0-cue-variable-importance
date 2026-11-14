"""Regenerate the 'Bootstrap' sheet of Fig. 2f (Source Data, Luo et al., Nat. Ecol. Evol. 2025)
from MATLAB's default random stream, with NumPy only.

Paper: Luo et al., "Global variation in vegetation carbon use efficiency inferred from eddy
covariance observations", Nature Ecology & Evolution 9, 1414-1425 (2025).
https://doi.org/10.1038/s41559-025-02753-0

Recipe (MATLAB):   rng(0);  z = randn(1000, 1);  column = a + b * z      (the same z for all five columns)
rng(0) is MATLAB's default Mersenne Twister (seed 5489 in MT19937 terms). MATLAB's randn turns the
Mersenne Twister's 32-bit words into normal draws with a Marsaglia-Tsang style ziggurat (256 layers).
NumPy has no such function, so this script ports that transformation from the MT words
(`np.random.RandomState(5489)` gives the same words as MATLAB). The port is checked against 16,000
values of `rng(0); randn(16000,1)` captured from MATLAB R2026b (matlab_randn_rng0_first16000.csv):
it must agree to 1e-6 or the script stops. The port differs from MATLAB by up to ~1e-8 in the
last bits, which is far below the 4-decimal precision of the published cells (see README).

Run:  python replay.py      (needs only numpy; exits non-zero if any cell fails to reproduce)
"""

import csv
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sci = lambda d: "0" if d == 0 else f"{d:.2e}"   # published minus generated

# --- value = a + b * z for each column (least maximal error fit over the 1,000 rows; not round numbers) ---
PARAMS = {
    'stand age': (1.6489388605, 0.3539373311),
    'MAT': (2.9531430086, 0.615790999),
    'PAR': (2.5040426765, 0.3881273422),
    'MAP': (2.2981642349, 0.3084121738),
    'PFTs': (2.6527140734, 0.6203746503),
}
STEP = 1e-4          # the published values are printed with 4 decimals
TOL = STEP / 2

# --- MATLAB's randn from the Mersenne Twister words --------------------------------------------
N = 256                                   # ziggurat layers
R = 3.6541528853610088                    # start of the tail
V = 0.00492867323399                      # area of every layer
f = lambda x: math.exp(-0.5 * x * x)
X = [0.0] * (N + 1)
X[N] = V / f(R)
X[N - 1] = R
for i in range(N - 2, 0, -1):
    X[i] = math.sqrt(-2.0 * math.log(V / X[i + 1] + f(X[i + 1])))


def matlab_randn(n, seed_words=5489):
    """n normal draws as `rng(0); randn(n,1)` gives them (to ~1e-8)."""
    rs = np.random.RandomState(seed_words)
    words = rs.randint(0, 2**32, size=6 * n + 100, dtype=np.uint32).tolist()   # the MT19937 output words
    pos = 0

    def uniform53():                      # MATLAB's rand: two words, 27 + 26 bits
        nonlocal pos
        a, b = words[pos], words[pos + 1]
        pos += 2
        return ((a >> 5) * 67108864.0 + (b >> 6)) / 9007199254740992.0

    out = []
    while len(out) < n:
        a, b = words[pos], words[pos + 1]
        pos += 2
        u = (a - 2147483648) / 2147483648.0   # first word, as a number in [-1, 1)
        j = (b >> 24) + 1                     # layer: top byte of the second word
        x = u * X[j]
        if abs(x) < X[j - 1]:                 # inside the rectangle below: accept
            out.append(x)
        elif j == N:                          # base layer: the tail beyond R
            while True:
                e1 = -math.log(uniform53()) / R
                e2 = -math.log(uniform53())
                if e2 + e2 >= e1 * e1:
                    break
            out.append(R + e1 if u > 0 else -(R + e1))
        elif f(X[j]) + uniform53() * (f(X[j - 1]) - f(X[j])) < f(x):   # wedge
            out.append(x)
    return np.array(out)


# --- check the port against MATLAB's own output ------------------------------------------------
ml = np.loadtxt(HERE / "matlab_randn_rng0_first16000.csv", skiprows=1)
zall = matlab_randn(len(ml))
port_err = float(np.abs(zall - ml).max())
print(f"randn port vs MATLAB R2026b rng(0); randn({len(ml)},1): max |difference| = {port_err:.2e}")
if port_err > 1e-6:
    print("the NumPy port of randn does not agree with MATLAB; stopping")
    sys.exit(2)
z = zall[:1000]

# --- compare with the published sheet ---------------------------------------------------------
pub = list(csv.DictReader(open(HERE / "Fig2f_bootstrap_variable_importance.csv", encoding="utf-8")))
cols = list(PARAMS)
out = []
tally = {c: 0 for c in cols}
worst = {c: 0.0 for c in cols}
for i, r in enumerate(pub):
    row = {"Bootstrap": r["Bootstrap"]}
    for c in cols:
        a, b = PARAMS[c]
        g = a + b * z[i]
        p = float(r[c])
        d = p - g
        ok = abs(d) <= TOL
        tally[c] += ok
        worst[c] = max(worst[c], abs(d))
        row[f"{c}_published"] = r[c]
        row[f"{c}_generated"] = repr(float(g))
        row[f"{c}_diff"] = sci(d)
    out.append(row)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, list(out[0]))
    w.writeheader()
    w.writerows(out)

for c in cols:
    print(f"{c}: {tally[c]} of {len(pub)} cells reproduced at 4 decimals (largest |published - generated| = {worst[c]:.6f}; half a printed step is {TOL:.6f})")
n_ok, n = sum(tally.values()), len(pub) * len(cols)
print(f"\n{n_ok} of {n} published cells (Fig.2f, five columns, 1,000 rows) reproduced at 4 decimals.")
sys.exit(0 if n_ok == n else 1)
