# Reproducing data in "Global variation in vegetation carbon use efficiency inferred from eddy covariance observations" with a random number generator

**Summary**

- All 5,000 cells of sheet `Fig.2f` ("Bootstrap" 1–1000; columns `stand age`, `MAT`, `PAR`, `MAP`, `PFTs`) of the paper's Source Data workbook are reproduced at their printed 4 decimals by one stream: MATLAB's `rng(0); z = randn(1000,1)`, rescaled as `a + b*z` with a different `a` and `b` for each column.
- The paper describes these values as "the variable importance obtained by bootstrapping CUEEC 1,000 times in the random forest" (Fig. 2 legend). It does not say they are normal draws from a seeded generator.
- The five columns are the same 1,000 draws rescaled: any two correlate at r = 1.000000, each a linear function of the others to within 4-decimal rounding. The sheet is the Source Data of Fig. 2f (bars of variable importance).

## Paper

Xiangzhong Luo, Ruiying Zhao, Housen Chu, Alessio Collalti, Simone Fatichi, Trevor F. Keenan, Xinchen Lu, Ngoc Nguyen, I. Colin Prentice, Wu Sun, Kailiang Yu, Liyao Yu. "Global variation in vegetation carbon use efficiency inferred from eddy covariance observations." *Nature Ecology & Evolution* 9(8), 1414–1425 (2025). DOI: [10.1038/s41559-025-02753-0](https://doi.org/10.1038/s41559-025-02753-0). Europe PMC: [PMC12328238](https://europepmc.org/article/PMC/PMC12328238).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

`Fig2f_bootstrap_variable_importance.csv` is sheet `Fig.2f` of `41559_2025_2753_MOESM4_ESM.xlsx` ("Source Data Figs. 1–3"), transcribed unchanged: a `Bootstrap` index 1–1000 and five columns of 4-decimal numbers (the sheet's number format is `0.0000`).

What the paper says about them:

- Fig. 2 caption: "The effect of PFTs on CUE (e) and the relative importance of the abiotic and biotic factors in determining CUE using a random forest approach (f)." The legend ends: "The error bars in f represent 1 s.d. of the variable importance obtained by bootstrapping CUEEC 1,000 times in the random forest."
- Source data label: "Fig. 2. The biotic and abiotic dependence of CUE."
- Data availability: "Source data are provided with this paper."
- Methods, workflow: "using MATLAB (v.2021b)"; the random forest used "the 2,737 records of CUEEC". Fig. 2f is annotated n = 2,737.
- Nothing in the article says that the sheet's values were simulated, drawn from a distribution or generated with a seed. The text reports no numerical importance values.

## Finding

```matlab
rng(0);                       % MATLAB default Mersenne Twister
z = randn(1000, 1);           % one stream of 1,000 standard normal draws
standage = 1.6489388605 + 0.3539373311*z;     % sheet column 'stand age'
MAT      = 2.9531430086 + 0.615790999 *z;     % 'MAT'
PAR      = 2.5040426765 + 0.3881273422*z;     % 'PAR'
MAP      = 2.2981642349 + 0.3084121738*z;     % 'MAP'
PFTs     = 2.6527140734 + 0.6203746503*z;     % 'PFTs'
% each printed with 4 decimals
```

- **Same draws in every column.** Row *i* of all five columns uses `z(i)`: one normal sample with five offsets (1.65, 2.95, 2.50, 2.30, 2.65) and five scales (0.354, 0.616, 0.388, 0.308, 0.620).
- **Stream position.** Draws 1–1000 from the start of the stream (`z(1) = 0.5377`, `z(2) = 1.8339`), in row order, nothing skipped.
- **Distribution.** Normal, not uniform. No clipping: all values are positive (smallest 0.5050, 0.9629, 1.2496, 1.3014, 0.6476).
- **`a` and `b` are not round numbers.** They are the least-error fit over the 1,000 rows, written to 10 decimals (room left: check 4; origin: "Not explained").
- **Derived columns.** None; every column is a direct rescaling of `z`.

How to run: `python replay.py` prints, as its last line,

`5000 of 5000 published cells (Fig.2f, five columns, 1,000 rows) reproduced at 4 decimals.`

and writes `compare.csv`. `octave --no-gui --quiet replay.m` prints the same line (in MATLAB, `replay.m` calls `randn` itself).

## Published vs generated values

`generated` is `a + b*z` rounded to 4 decimals (`compare.csv` holds the exact double and the difference for all 5,000 cells).

<table>
<tr><th rowspan="2">Bootstrap</th><th colspan="2">stand age</th><th colspan="2">MAT</th><th colspan="2">PAR</th><th colspan="2">MAP</th><th colspan="2">PFTs</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>1.8392</td><td>1.8392</td><td>3.2842</td><td>3.2842</td><td>2.7127</td><td>2.7127</td><td>2.4640</td><td>2.4640</td><td>2.9863</td><td>2.9863</td></tr>
<tr><td>2</td><td>2.2980</td><td>2.2980</td><td>4.0824</td><td>4.0824</td><td>3.2158</td><td>3.2158</td><td>2.8638</td><td>2.8638</td><td>3.7904</td><td>3.7904</td></tr>
<tr><td>3</td><td>0.8494</td><td>0.8494</td><td>1.5622</td><td>1.5622</td><td>1.6273</td><td>1.6273</td><td>1.6015</td><td>1.6015</td><td>1.2514</td><td>1.2514</td></tr>
<tr><td colspan="11">… rows 4–999: see <code>compare.csv</code> …</td></tr>
<tr><td>1000</td><td>1.2431</td><td>1.2431</td><td>2.2471</td><td>2.2471</td><td>2.0591</td><td>2.0591</td><td>1.9446</td><td>1.9446</td><td>1.9414</td><td>1.9414</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Transcription.** 1,000 rows × 5 columns, every cell at most 4 decimals, equal to the workbook sheet (when `sources/` is present).
2. **One sequence rescaled.** The smallest Pearson correlation between any two columns is 1.000000. Regressing `MAT`, `PAR`, `MAP`, `PFTs` on `stand age` leaves residuals of at most 0.00014, i.e. rounding at 4 decimals (`MAT` = 0.0843 + 1.7398 × `stand age`, and so on).
3. **Shape.** All five columns have skewness 0.095, excess kurtosis 0.275, 69.1% within 1 s.d. and 95.3% within 2 s.d.: those of the same 1,000 normal draws (the sample mean of these `z` is −0.033, so a column's mean differs slightly from its `a`, e.g. 1.6374 vs 1.6489).
4. **Room in the fit.** The largest |published − generated| per column is 0.00004984 (`stand age`), 0.00004985 (`MAT`), 0.00004987 (`PAR`), 0.00004998 (`MAP`) and 0.00004986 (`PFTs`), against a half-step of 0.00005. Two fitted parameters per column leave only 1.7e-8 to 1.6e-7 of room; what is not fitted is the 1,000-value pattern of `z`, shared by all five columns.
5. **Check of the `randn` port.** `replay.py` re-implements MATLAB's `randn` (see Technical notes) and compares it with the first 16,000 values of `rng(0); randn(16000,1)` captured from MATLAB R2026b (`matlab_randn_rng0_first16000.csv`): largest difference 1.26e-08.
6. **No other sheet matched.** The screen tested 3,030 sequences from the whole workbook (all sheets) against 26,489 streams and filed only these five columns (`screen/screen_summary.json`).

## Whether the published figure is plotted from these values

Panel f of Fig. 2 (read by eye from the PDF, not by a script) shows bars of about 1.65, 2.95, 2.5, 2.3 and 2.65 for stand age, MAT, PAR, MAP and PFTs, with error bars of about 0.35, 0.6, 0.4, 0.3 and 0.6. These agree with each column's `a` and `b`, and equally with its own mean and s.d.; the figure cannot tell them apart.

## Technical notes

- `rng(0)` is MT19937 seeded with 5489. MATLAB's `randn` is a 256-layer ziggurat driven by the generator's 32-bit words. `replay.py` takes the words from `np.random.RandomState(5489)` and applies: first word of a pair → `u = (word − 2³¹)/2³¹`; top byte of the second word → layer; accept if `|u·x[layer]|` is inside the next layer; otherwise a wedge test or the tail, each taking further 53-bit uniforms. The layer table uses `r = 3.6541528853610088`, `v = 0.00492867323399`.
- This is a reconstruction checked against MATLAB output (check 5), not MATLAB's source. It differs from MATLAB by up to 1.26e-8 in `z`, for an unexplained reason (see Not explained); at 4 decimals that is irrelevant (check 4: room 1.7e-8 in the tightest column, `MAP`, against a port error of at most 0.308 × 1.26e-8 = 3.9e-9).
- In Octave, `randn` is a different algorithm. `replay.m` loads the Mersenne Twister state from `mt19937_seed5489_state.txt` and ports the same ziggurat from Octave's `rand` doubles (slightly further from MATLAB's `randn` than the NumPy port); it reproduces the same 5,000 cells.
- The reference values come from MATLAB R2026b; the authors state v.2021b. That `rng(0); randn` is unchanged between them was not checked.

## Not explained

- **Where `a` and `b` come from.** They are not round numbers, so the recipe's scale and offset are unexplained. One possibility is that they are the mean and s.d. of the authors' real bootstrap importances for each variable, but this is only a guess, and nothing in the repo tests it.
- **Why the sheet holds normal draws.** The legend says the error bars are 1 s.d. of importance obtained by bootstrapping 1,000 times. Whether these rows were meant as the bootstrap results, a stand-in, or an input to the plotting code is not established.
- **The ≤1.26e-8 residual** between the NumPy port and MATLAB's `randn`.
- **Other sheets.** No other sheet or column was reproduced (check 6); that is a statement about the screen's 24 stream types and 1,104 seeds, not a proof that those cells are measured.

## Open checks

- The authors' code and data (GitHub `lxzswr/CUE_fluxnet`, Zenodo record 15188212, cited in the Data and Code availability statements) were not downloaded. They may show how Fig. 2f was produced and whether the real bootstrap values exist.
- No earlier version (preprint, thesis) of this work was searched for.
- Run `replay.m` in MATLAB itself (done only in Octave here).

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.

The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41559_2025_2753_MOESM4_ESM.xlsx [Fig.2f], column 'stand age' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 0–999 | — of 1000 |
| F1B2 | 41559_2025_2753_MOESM4_ESM.xlsx [Fig.2f], column 'MAT' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 0–999 | — of 1000 |
| F1B3 | 41559_2025_2753_MOESM4_ESM.xlsx [Fig.2f], column 'PAR' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 0–999 | — of 1000 |
| F1B4 | 41559_2025_2753_MOESM4_ESM.xlsx [Fig.2f], column 'MAP' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 0–999 | — of 1000 |
| F1B5 | 41559_2025_2753_MOESM4_ESM.xlsx [Fig.2f], column 'PFTs' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 0–999 | — of 1000 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `Fig2f_bootstrap_variable_importance.csv` | sheet `Fig.2f` transcribed (1,000 rows × 5 columns) |
| `replay.py` | NumPy replay (with the `randn` port); writes `compare.csv`; exit 1 on any mismatch |
| `replay.m`, `mt19937_seed5489_state.txt` | MATLAB / Octave replay and the Octave state file |
| `matlab_randn_rng0_first16000.csv` | 16,000 values of `rng(0); randn(16000,1)` captured from MATLAB R2026b (reference for the port) |
| `checks.py` | consistency checks (correlations, shape, fit margins) |
| `compare.csv` | published, generated, diff for every cell |
| `screen/screen_summary.json` | excerpt of the screen's run record |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Acknowledgements). "X. Luo, R.Z. and L.Y. are supported by the NUS Presidential Young Professorship awarded to X. Luo (no. A-0003625-03-00) and a Tier 2 Academic Research Fund from Singapore Ministry of Education (grant no. MOE-T2EP50222-0006). A.C. is supported by the National Recovery and Resilience Plan, Mission 4 Component 2 Investment 1.4—call for tender no. 3138 of 16 December 2021, rectified by decree no. 3175 of 18 December 2021 of the Italian Ministry of University and Research funded by the European Union—Next Generation EU under award number CN_00000033, concession decree no. 1034 of 17 June 2022 adopted by the Italian Ministry of University and Research, CUP B83C22002930006, project title ‘National Biodiversity Future Centre’. S.F. acknowledges the support of Singapore’s Ministry of Education under its Tier 2 Academic Research Fund (grant no. MOE-000379-00/MOE-000379-01)."
