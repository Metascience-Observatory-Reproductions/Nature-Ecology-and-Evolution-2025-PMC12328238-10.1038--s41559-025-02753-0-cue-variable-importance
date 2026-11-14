"""Consistency checks on the Fig. 2f 'Bootstrap' sheet that need no random-number generator.

Run:  python checks.py      (needs numpy; the optional check 1 also needs openpyxl and sources/)
"""

import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "Fig2f_bootstrap_variable_importance.csv", encoding="utf-8")))
cols = ["stand age", "MAT", "PAR", "MAP", "PFTs"]
P = np.array([[float(r[c]) for c in cols] for r in rows])
n = len(P)

print("1. Transcription")
print(f"   {n} rows x {len(cols)} columns; Bootstrap index runs 1..{rows[-1]['Bootstrap']}: "
      f"{[int(r['Bootstrap']) for r in rows] == list(range(1, n + 1))}")
print(f"   every cell has at most 4 decimals: {bool(np.all(np.abs(P - np.round(P, 4)) < 1e-12))}")
xl = HERE / "sources" / "41559_2025_2753_MOESM4_ESM.xlsx"
try:
    import openpyxl
    ws = openpyxl.load_workbook(xl, data_only=True)["Fig.2f"]
    X = np.array([[float(v) for v in r[1:6]] for r in list(ws.iter_rows(values_only=True))[1:]])
    print(f"   equal to sheet 'Fig.2f' of the supplementary workbook: {bool(np.array_equal(X, P))}")
except Exception as e:                                       # sources/ is not committed
    print(f"   (workbook comparison skipped: {type(e).__name__})")

print("2. The five columns are one sequence rescaled")
C = np.corrcoef(P.T)
print(f"   smallest Pearson correlation between two columns: {C[np.triu_indices(5, 1)].min():.6f}")
for c in range(1, 5):
    b, a = np.polyfit(P[:, 0], P[:, c], 1)
    print(f"   {cols[c]:>5} = {a:.4f} + {b:.4f} x 'stand age'; largest residual {np.abs(P[:, c] - (a + b * P[:, 0])).max():.5f} "
          f"(printed step 0.0001)")
print("   (The residuals of 0.0001 are rounding at 4 decimals. Importances of different variables taken from the same")
print("   random-forest runs are not generally exact linear functions of one another.)")

print("3. Distribution of each column")
print(f"   {'column':>9} {'mean':>8} {'sd':>8} {'skew':>7} {'ex.kurt':>8} {'min':>7} {'max':>7} {'share within 1 sd':>18} {'within 2 sd':>12}")
for c, name in enumerate(cols):
    v = P[:, c]
    m, s = v.mean(), v.std(ddof=1)
    zz = (v - m) / s
    print(f"   {name:>9} {m:8.4f} {s:8.4f} {(zz**3).mean():7.3f} {(zz**4).mean() - 3:8.3f} {v.min():7.4f} {v.max():7.4f} "
          f"{(np.abs(zz) < 1).mean():18.3f} {(np.abs(zz) < 2).mean():12.3f}")
print("   (a normal sample has skew 0, excess kurtosis 0, 68.3% within 1 sd, 95.4% within 2 sd)")
sd_over_mean = P.std(axis=0, ddof=1) / P.mean(axis=0)
print(f"   sd / mean per column: {np.round(sd_over_mean, 3).tolist()}")

print("4. Fit margins (from compare.csv, written by replay.py)")
cmp_ = HERE / "compare.csv"
if cmp_.exists():
    rr = list(csv.DictReader(open(cmp_, encoding="utf-8")))
    for c in cols:
        d = np.array([abs(float(r[f"{c}_published"]) - float(r[f"{c}_generated"])) for r in rr])
        print(f"   {c:>9}: largest |published - generated| = {d.max():.8f}; room below half a printed step = {5e-5 - d.max():.2e}")
    print("   The two parameters per column (a, b) are fitted, so the match leaves only 1e-8 to 1e-7 of room;")
    print("   what is not fitted is the 1,000-value pattern of z, shared by all five columns.")
else:
    print("   run replay.py first")

print("5. Paper's own numbers")
print("   The article text reports no numerical value of the random-forest variable importance, only the bar chart in Fig. 2f")
print("   ('Variable Importance' axis, n = 2,737) and the legend sentence on 1 s.d. of 1,000 bootstrap runs.")
