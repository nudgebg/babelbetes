# Verification Investigations

Findings of the output verification and the open investigations they lead to (see [validation-plan.md](../validation-plan.md)).

## Investigations from the SPL (2026-11-19)

All findings of SPL013 "Output Verification - First Screening" that need an investigation, in the
order of the SPL. "→" points to the detailed sections below; points without a reference have no details yet.

**First step**

- [ ] Review the study docs (`docs/data_sets/`) against all findings → *Findings explained by the study docs* (started).

**Hard limits**

- [ ] T1DEXI(P): CGM values outside 40–400 mg/dL, probably unhandled magic numbers → *Explained or plausibly explained*, *To do* (doc findings).
- [ ] IOBP2 and T1DEXI: basal rates above 35 U/h → *Explained or plausibly explained* (T1DEXI), *Not explained by the docs* (IOBP2).
- [ ] Overlapping boluses in several studies; some are legitimate (normal bolus during a square/dual wave bolus) → *Overlapping boluses: device behaviour*, *Other open points*.

**Bolus/basal ratio**

- [ ] Flair: much higher ratios, likely auto-mode micro-boluses replacing the basal → *Contradictions between docs, SPL and output* (Flair crossover).
- [ ] Strong outliers in other studies (ratios > 10 in T1DEXIP, < 0.1 in Loop); possible causes: days without bolus, incomplete basal data, extraction errors → *Explained or plausibly explained* (Loop, T1DEXIP).

**TDD**

- [ ] Patients with a large day-to-day spread (σ* up to ~10) in IOBP2, Loop and T1DEXI: therapy changes or data problems? → *Explained or plausibly explained* (Loop, T1DEXI); IOBP2 no details yet.

**CGM rate of change**

- [ ] Loop: by far the highest mean ROC → *CGM rate of change*, *Hypotheses derived from the docs* (overlapping traces).
- [ ] DCLP3 and ReplaceBG: a few outlier patients.

**Irregular CGM sampling**

- [ ] DCLP3/5: about 100 irregular hours in most patients → *Hypotheses derived from the docs* (adjusted timestamps).
- [ ] Loop, T1DEXI and ReplaceBG: a few strong outlier patients (e.g. Loop 936, T1DEXI 1120); possible causes: time zone shifts, cloud artefacts, timing tolerance → *Hypotheses derived from the docs* (Loop overlapping traces).

**Missing data and zero doses**

- [ ] DCLP3: about 10% of patients without CGM → *Contradictions between docs, SPL and output* (DCLP3).
- [ ] T1DEXI(P): about 20% of patients without bolus → *Explained or plausibly explained* (MDI share).
- [ ] Flair: ~25% zero-basal days, the SPL expectation of ~50% is wrong → *Contradictions between docs, SPL and output* (Flair crossover).
- [ ] DCLP5: a few zero-dose days.

**Data completeness**

- [ ] Flair: many days with a missing stream → *Not explained by the docs* (auto-mode hypothesis).
- [ ] PEDAP: record lengths vary (extension period) → *PEDAP: which data is in the output*.
- [ ] DCLP5: insulin data months before all streams are available (device setup?) → *Not explained by the docs*.
- [ ] ReplaceBG and Loop: ragged ends → *Explained or plausibly explained*, *Loop: CGM-only data before the first insulin data*.
- [ ] Clip the data to the actual study duration → *Official study dates in the raw data*.

## Findings explained by the study docs (2026-11-19)

Review of our own study pages in `docs/data_sets/` against the findings of the first screening
(see SPL013 "Output Verification - First Screening").

### Explained or plausibly explained

| Finding | What the docs say |
|---|---|
| Loop: ragged starts, CGM-only days | Up to 3 months of personal CGM data were collected before enrollment ([LOOP.md](../data_sets/LOOP.md), Q&A); patients without any Loop data are excluded, enrolled patients keep their pre-enrollment CGM. See "Loop: CGM-only data" below. |
| Loop: bolus/basal ratio < 0.1, TDD spread | Our Loop TDDs are much higher than JAEB's ("TDD Validation"). It is open whether a basal rate runs until the next event or only for its `Duration` ("Basal Durations"); ~10% of days have < 20 h basal coverage and are forward filled ("Basal Gaps"). This inflates basal and lowers the ratio. Some days have only boluses or no data at all ("TDDs" in the 2025-07-11 update). |
| Loop: most overlapping boluses | Temporal bolus duplicates with different amounts, and an open question about bolus duplicates shifted by one hour ("Boluses", "Open questions"). |
| T1DEXI(P): CGM outside 40–400 mg/dL | 0.15% of values < 41 and 0.22% > 400 ([T1DEXI.md](../data_sets/T1DEXI.md), "Glucose Data"). Unlike ReplaceBG, IOBP2, DCLP and Loop, no replacement of the special values (39 → 40, 401 → 400) is documented: probably unhandled magic numbers. |
| T1DEXI: basal > 35 U/h, TDD outliers | Extremely long durations (> 1 day) cause wrong high basal deliveries and "should probably be removed"; the conversion of MDI basal injections (no duration) to rates is called "sub-optimal" ("Corrupt data?", "Summary"). |
| T1DEXIP: bolus/basal ratio > 10 | Some MDI patients have duplicated bolus injection logs, e.g. patient 436 with > 400 U on one day ([T1DEXIP.md](../data_sets/T1DEXIP.md), "Duplicates"). |
| T1DEXI(P): ~20% without bolus | MDI share is 88/493 (18%) in T1DEXI and 37/245 (15%) in T1DEXIP, which matches. But the docs also describe MDI bolus injections, so it is not yet confirmed that the patients without bolus are the MDI users. |
| Flair: CGM gaps within a day | Missing in the raw data; sensor change + warmup explain about a third of the gaps ≥ 2 h. See "Flair: CGM gaps" below. Note: these gaps are *not* what the data completeness grid shows (see "Not explained by the docs"). |
| ReplaceBG: ragged ends | Run-in up to 10 weeks, study 26 weeks, but "significant amounts of data beyond, especially for pump data" ([REPLACE_BG.md](../data_sets/REPLACE_BG.md), "Datetimes"). |
| PEDAP, DCLP: overlapping boluses | Extended bolus starts are reconstructed backwards from completion; an extended part still running when the next bolus starts is normal for dual wave boluses (see open point on excluding them). |
| Overlapping boluses in general | Pumps allow a normal bolus during a running extended/square bolus, see "Overlapping boluses: device behaviour" below. |

### Contradictions between docs, SPL and output

- **Flair crossover:** Flair compares *two AID algorithms* (670G PID vs. AHCL), so both arms run in closed loop.
  The SPL expectation of "~50% zero-basal days" is therefore wrong; in auto mode we would expect zero basal on
  most days in both arms. The observed ~25% points to much time in manual mode, or to the known weakness that
  basal is only set to 0 at an `AutoModeStatus=True` event ([FLAIR.md](../data_sets/FLAIR.md), "Closed Loop Mode").
  The explanation of the high bolus/basal ratio (micro-boluses replace basal) still holds.
- **DCLP3 without CGM:** [DCLP3.md](../data_sets/DCLP3.md) ("Incomplete Patients") says the 13 patients without CGM
  (112 of 125) are dropped. They are still in the output (13/125 ≈ 10%, the missing-CGM share we see). Either the
  documented exclusion is not applied or the doc is outdated.
- **Loop CGM special values:** The docs say values of 1, 10 and 20 mg/dL should be removed (LOOP.md, 2025-07-11
  update). The output has no Loop values < 40; whether they were removed or clipped to 40 is not documented.

### Hypotheses derived from the docs

- **Loop extreme ROC (max ~930 mg/dL/min) and irregular-hour outliers:** The data contains two CGM sources,
  the personal CGM (`DexInternalDtTm` only exists in its downloads, LOOP.md Q&A) and Tidepool uploads, plus 35%
  duplicates of which 4% have the same time but different values ("CGM Duplicates"). Two overlapping traces offset
  by seconds would create tiny gaps, i.e. huge ROC values and irregular sampling.
- **DCLP3/5 ~100 irregular hours:** CGM uses `DataDtTm_adjusted` where available, otherwise `DataDtTm`. Adjustments
  range from hours to years and move the data to the right spot only "mostly" ([DCLP3.md](../data_sets/DCLP3.md),
  [DCLP5.md](../data_sets/DCLP5.md), "Datetime Adjustments"). A mix of adjusted and unadjusted timestamps within one
  trace would create exactly such irregular gaps.

### Overlapping boluses: device behaviour (2026-11-19)

Source: an AI-generated answer quoting the Medtronic user guides; **the quotes are not yet verified against the
manuals themselves.**

- **Normal bolus during a square/dual wave bolus is allowed** on Medtronic MiniMed pumps:
  - MiniMed 780G System User Guide, chapter on dual wave bolus: "A normal bolus can be delivered while the Square
    portion of a Dual Wave bolus is being delivered, as needed."
  - MiniMed 640G and 670G user guides: "Note: Your pump allows you to deliver a Normal bolus while a Square Wave
    bolus or the Square portion of a Dual Wave bolus is being delivered."
- **Only in manual mode:** In SmartGuard (780G) and auto mode (670G), dual wave and square boluses are disabled;
  only normal boluses are possible. This matches [FLAIR.md](../data_sets/FLAIR.md) ("Extended bolus are not
  possible during closed loop mode").
- **Stopping:** According to the German 780G user guide, "Bolus stopp" cancels a running normal bolus and the
  running square part of a dual wave bolus at the same time. The recorded delivered amounts should reflect this.

Consequences for the overlap check:

- An overlap where the earlier bolus is an extended/square part is expected behaviour, not an error.
- An overlap of two normal boluses (no extended part involved) is still suspicious, as is any overlap during
  auto mode/SmartGuard, where extended boluses should not exist.
- Studies with Medtronic pumps: Flair (670G/AHCL) and T1DEXI(P) (630G, 670G, 770G users per T1DEXI.md); Loop
  probably as well (Loop runs on older Medtronic pumps and Omnipod; the pump models are not documented in
  LOOP.md). Tandem (DCLP3/5, PEDAP) and Omnipod are not covered by this information yet.

### Not explained by the docs

- Flair: many whole days with a missing stream in the data completeness grid. The grid marks a stream as present
  if it has at least one sample that day, so gaps within a day (like the CGM gaps above) are not visible; only
  whole days without a stream are. Hypothesis: auto-mode days on which micro-boluses replace the basal and no
  basal events are reported ([FLAIR.md](../data_sets/FLAIR.md), "Closed Loop Mode"); such days count as 2 streams
  although nothing is missing.
- IOBP2 basal rates > 35 U/h (the docs only mention that the iLet supports MDI users, no basal limit).
- DCLP5 data before enrollment.

### To do

- [ ] T1DEXI(P): check for 39/401 special values and replace them with 40/400 as in the other studies.
- [ ] T1DEXI: remove extremely long basal durations; review the MDI basal injection to rate conversion; then recheck basal > 35 U/h and TDD outliers.
- [ ] T1DEXI(P): confirm that the patients without bolus are the MDI users (`DX.xpt`).
- [ ] T1DEXIP: handle duplicated MDI bolus logs (e.g. patient 436).
- [ ] Loop: test the overlapping-trace hypothesis: look for CGM readings seconds apart in the patients with extreme ROC and irregular hours; compare with the two CGM sources.
- [ ] Loop: decide how basal durations and gaps are handled (forward fill vs. `Duration`) and check the effect on the bolus/basal ratio and the TDD comparison with JAEB.
- [ ] Loop: check the bolus duplicates shifted by one hour against the overlapping boluses.
- [ ] Loop: document whether CGM values of 1/10/20 mg/dL are removed or clipped.
- [ ] DCLP3/5: check whether the irregular gaps sit at transitions between adjusted and unadjusted timestamps.
- [ ] DCLP3: clarify the exclusion of the 13 patients without CGM (code vs. doc).
- [ ] Flair: count which stream is missing on the incomplete days of the completeness grid; if it is almost always basal, these are auto-mode days, not data gaps.
- [ ] Flair: check time in auto mode per patient and the zero-basal logic at `AutoModeStatus` events; correct the SPL statement on the expected share of zero-basal days.
- [ ] IOBP2: find out whether the iLet has a basal limit and where rates > 35 U/h come from.
- [ ] DCLP5: find out where the data before enrollment comes from.

## Data completeness

### Expected study duration (first draft)

Expected days per patient, to judge record length in the coverage checks.
Sources marked ⚠ are from memory of the publications and still need to be verified against the study protocols.

| Study | Protocol duration | Source | Days/patient from docs | Expected per patient |
|---|---|---|---|---|
| DCLP3 | 26 weeks (6 month RCT) | ⚠ publication | 19,700 / 112 ≈ 176 | ~180 |
| DCLP5 | 16 week RCT + 12 week extension (crossover of control group) | ⚠ publication | 19,200 / 100 ≈ 192 | ~110–200 |
| Flair | crossover 2 × 12 weeks + run-in | ⚠ publication | – | ~170–180 |
| IOBP2 | 13 weeks | docs | 30,000 / 343 ≈ 87 | ~90 |
| Loop | observational, 6 months (+ up to 3 months prior CGM) | ⚠ publication / docs (CGM) | – | ~180, CGM up to ~270 |
| PEDAP | 13 week RCT + 13 week extension | ⚠ publication, **contradicted by data, see below** | – | ~90–180 |
| ReplaceBG | 2–10 week run-in + 26 weeks | docs | 253 (CGM) | ~200–250 |
| T1DEXI | 4 weeks | ⚠ publication | 13,413 / 493 ≈ 27 | ~28 |
| T1DEXIP | ~10 days | docs | 2,500 / 245 ≈ 10 | ~10 |

### PEDAP: which data is in the output (2026-11-19)

`pedap.py` reads only Tandem files (`PEDAPTandemBolusDelivered`, `PEDAPTandemBASALDELIVERY`,
`PEDAPTandemCGMDATAGXB`); CGM also comes from the pump, not from Dexcom Clarity.
Output compared with `PtRoster.txt` (`TrtGroup`, `RandDt`):

| Group | Patients in output | First data day after RandDt (median, range) | Last data day after RandDt (median, max) |
|---|---|---|---|
| CLC | 66 of 68 | 4 (0–15) | 312 (453) |
| SC | 33 of 34 | 92 (84–116) | ~260 (448) |

- The standard care phase is **not** in the output: SC patients only have data from ~day 92, after switching
  to Control-IQ. Excluding SC periods ([PEDAP.md](../data_sets/PEDAP.md), section "Drop Non-Tandem Patients")
  is therefore not needed.
- Data runs much longer than 13 + 13 weeks (CLC median 312 days, up to 453). Unclear whether the study had a
  longer continuation phase or pump uploads continued after study end.
- 7 roster patients have no `TrtGroup` (probably screen failures); none of them is in the output.

### Official study dates in the raw data (2026-11-19)

Record start/end in the output is only the first/last data day, which shows ragged ends (run-in data before
randomization, trailing uploads after study end). The raw data has official dates per patient, but they are
not in the BabelBetes output:

| Study | File | Columns | Note |
|---|---|---|---|
| DCLP3 | `PtRoster_a.txt` | `EnrollDt`, `RandDt`, `trtGroup` | file is UTF-16 encoded |
| DCLP5 | `PtRoster.txt` | `EnrollDt`, `RandDt`, `Phase2StartDt`, `trtGroup` | phase 2 = extension, separates the core period directly |
| Flair | `PtRoster.txt` | `EnrollDt`, `RandDt`, `TrtGroup` | crossover; period changes in `FLAIRVisitInfo.txt` |
| IOBP2 | `IOBP2PtRoster.txt` | `EnrollDt`, `RandDt`, `VisitSchedStartDt`, `TransRandDt`, `TransTrtGroup` | `Trans…` = transition phase |
| Loop | `PtRoster.txt` | `EnrollDt`, `VisitSchedStartDt` | observational, no randomization |
| PEDAP | `PtRoster.txt` | `EnrollDt`, `RandDt`, `TrtGroup` | checked, see above |
| ReplaceBG | `HPtRoster.txt` | `RandDtDaysAfterEnroll` | relative to enrollment only, matches the arbitrary start date (2015-01-01) of the extraction |
| T1DEXI / T1DEXIP | `DM.xpt` (SDTM) | probably `RFSTDTC` / `RFENDTC` | not verified, raw data is only available zipped (Deflate64) |

All studies except T1DEXI/T1DEXIP also have `VisitInfo` (visit dates) and `PtFinalStat` (withdrawals,
`WithdrawDt`), which give the official end per patient.

### Loop: CGM-only data before the first insulin data (2026-11-19)

In the coverage plot most Loop patients start with CGM as the only stream. Cause is the study design
([LOOP.md](../data_sets/LOOP.md), Q&A): "If available, CGM data from the participant's personal CGM was
collected for the 3 months prior to enrollment."

First timestamp per stream in the output (845 patients with CGM, bolus and basal):

- CGM is the first stream for 634 patients (75%), basal for 171, bolus for 40.
- CGM lead before the first bolus/basal:

| CGM lead | Patients |
|---|---|
| ≤ 0 days | 211 |
| 0–1 day | 233 |
| 1–30 days | 118 |
| 30–80 days | 100 |
| 80–100 days | 110 |
| > 100 days | 73 |

- The cluster at 80–100 days matches the 3-month retrospective CGM. Leads < 1 day are just stream order.
- Consequence: with the first data point as reference, this pre-enrollment CGM counts as study time and
  explains the ragged starts of Loop.

### Flair: CGM gaps (from [FLAIR.md](../data_sets/FLAIR.md), 2025-07-11)

- Many days have fewer than 288 CGM samples; the data is missing in the raw data, not a BabelBetes problem.
- Missing samples occur throughout the study, not only at start/end.
- About one third of the gaps ≥ 2 h can be explained by sensor change + warmup (Guardian Sensor 3: 2 h warmup,
  7 days maximum wear). The rest (2–10 h and longer) is unexplained.
- Not yet checked: the protocol PDF in the raw data (could not be read, no PDF tools installed).

### To do

- [ ] Verify the protocol durations marked ⚠ against the study protocols / publications.
- [ ] PEDAP: find out why data extends to ~450 days after randomization (protocol, `PEDAPVisitInfo.txt`, `PEDAPPtFinalStat.txt`).
- [ ] Extract official study dates (randomization, phase starts, end/withdrawal) as a new BabelBetes output type (like `age`), so the verification does not need to read raw files.
  - [ ] T1DEXI/T1DEXIP: unpack and check which date columns `DM.xpt` has.
- [ ] Use the official dates to classify ragged ends: data before randomization (run-in) vs. data after the last visit (trailing uploads).
- [ ] Coverage plot: highlight the expected core period per patient (pragmatic: first 91 days from the first data day for PEDAP; better: from the official dates).
- [ ] Coverage check: account for studies with extension/crossover phases (DCLP5, PEDAP), where a bimodal record length is expected.
- [ ] Update the study docs:
  - [ ] Add study duration and expected days per patient to every study page in `docs/data_sets/`.
  - [ ] PEDAP.md: state that the output contains CLC from randomization and SC only after the switch to Control-IQ; the SC phase is not in the data.
  - [ ] PEDAP.md: document the data beyond the expected study end.
  - [ ] LOOP.md: document the CGM-only period before enrollment (up to ~3 months, 75% of patients start with CGM) and its effect on record start.
  - [ ] FLAIR.md: link the CGM gap findings to the coverage check; check the protocol for CGM wear / data upload requirements.
- [ ] Loop: decide on the record start for the coverage check (first insulin data or `EnrollDt` / `VisitSchedStartDt` instead of the first CGM reading).

## CGM rate of change

The per-patient mean rate of change (`roc`) of Loop is far higher than in all other studies. So far we only
note this as surprising. Hypothesis: the mean is driven by a few huge outliers (single readings with extreme
jumps), not by a generally higher rate of change.

- [ ] Compare `roc` (mean) with `roc_med` (median) and `roc_max` (maximum) per patient and study, e.g. as ECDFs.
- [ ] If the median of Loop is in line with the other studies, inspect the extreme jumps: noise, overlapping or interleaved sensors, very short gaps, artefacts.
- [ ] Possible cause to check: Loop is the only system without retrospective correction (Dexcom backfill/smoothing) of the CGM data.
- [ ] Decide which statistic the mean vs. RoC population check should use (median is robust against single jumps).

## Other open points

- [ ] Overlapping bolus check: exclude dual wave boluses or not?
  - [ ] Verify the Medtronic quotes (see "Overlapping boluses: device behaviour") in the original user guides; find the equivalent rules for Tandem t:slim X2 and Omnipod.
  - [ ] Split the overlap check: overlaps with an extended/square part (expected) vs. overlaps of two normal boluses (suspicious); flag overlaps during auto mode/SmartGuard separately.
  - [ ] Look at the remaining overlaps per study again, in particular Loop, PEDAP and ReplaceBG.
  - [ ] Update the study docs (FLAIR.md, T1DEXI.md, LOOP.md, and the Tandem studies once verified) with the device rules for overlapping boluses.
- [ ] Validation plan §5 still treats zero-dose days as a soft check.
- [ ] Check device limits (Libre up to 500 mg/dL, Tandem 35 U/h).
- [ ] Plan: update to the new CGM metrics (irregular hours only, hour jumps dropped).
- [ ] Document known characteristics (study patterns that were checked and are fine) in the study docs.
