---
name: sync-qmatrix
description: >-
  Use this skill whenever the user finishes Anki reviews, completes a worksheet
  or checkpoint batch, or asks to sync Anki and update their Q-Matrix /
  Empirical KC Scorecard in road_to_B1/qmatrix.xlsx (and qualitative summary in
  road_to_B1/index.docx) with the current date.
---

# Sync Anki & Update Q-Matrix (`road_to_B1/qmatrix.xlsx`)

Use this workflow at the end of a study session (after Anki reviews and/or worksheet practice) to pull fresh AnkiWeb telemetry, score newly completed worksheet/checkpoint items per Knowledge Component (KC), and safely update the **Empirical KC Scorecard (Q-Matrix)** spreadsheet in **`road_to_B1/qmatrix.xlsx`** plus the qualitative curriculum summary in **`road_to_B1/index.docx`**.

## Steps

1. **Check Drive sync state & read current `qmatrix.xlsx` + `index.docx`**
   - Inspect local Google Drive sync timestamps for spreadsheets and `.docx` files:
     ```bash
     python3 scripts/sheet_tools.py check road_to_B1
     python3 scripts/docx_tools.py check road_to_B1
     ```
   - Read the current Q-Matrix workbook and capture its exact `mtime_ns` (printed on `stderr` in `[sync] ... mtime_ns=...`):
     ```bash
     python3 scripts/sheet_tools.py read road_to_B1/qmatrix.xlsx --json
     ```
   - Read the running curriculum index and capture its `mtime_ns`:
     ```bash
     python3 scripts/docx_tools.py read road_to_B1/index.docx
     ```
   - Check the latest timestamp row in the `Audit History` tab of `qmatrix.xlsx` to identify every worksheet or checkpoint modified since the last audit (or newly graded in the current conversation).

2. **Sync AnkiWeb & pull live per-tag telemetry**
   - Trigger an AnkiWeb sync first (so mobile/AnkiDroid reviews are pulled into Anki Desktop) and inspect tag mastery and struggling cards in one command:
     ```bash
     python3 scripts/anki_sync.py inspect --sync --by-tag --struggling
     ```
   - *(Note: Run sandboxed first; if localhost `127.0.0.1:8765` is blocked by the sandbox, retry with `BypassSandbox: true` using the identical `toolSummary`.)*
   - Record key tag deltas: lapses, struggling card count (`lapses >= 2`), average interval, new vs. mature counts, and the top struggling cards.

3. **Score newly completed items (Per-KC Credit Assignment)**
   - For each modified worksheet or checkpoint, read it via `python3 scripts/docx_tools.py read <path>` (check `[sync]` `mtime` to confirm Drive finished syncing).
   - Score **only** items newly completed since the latest `Audit History` timestamp (never double-count earlier batches!).
   - Assign credit/penalties independently to each underlying KC:
     - **`1st Pass` / `Opps`**: add exact integer deltas (`1st Pass %` is calculated by live spreadsheet formula `=IF(E{row}>0,D{row}/E{row},"")` + cached value).
     - **`TK Fixed` / `TK Opps` (`Tweede Kans` recovery)**: count unassisted hint-based self-corrections only (do **not** count `Derde kans (met hulp)` after answer reveal or Google-assisted lookups as unassisted recovery—log those in `TK Notes`).
     - **`? Flags`**: increment when Eduardo marks `?`; log unmarked Tier 1 errors as highest priority and `?`-marked passes as lucky guesses.
     - **Communication-first weighting**: keep Tier 1 `High` conversational KCs (word order, *bijzin*, separable verbs, tenses/irregulars, `hebben`/`zijn`, reflexives + fixed prepositions) prioritized above Tier 3 `Low (polish)` (`KC_VOCAB_DEHET`).
     - **Empirical KC splitting**: if performance diverges sharply across sub-contexts of a KC (e.g., *perfectum* vs. *imperfectum* SoFTKeTCHuP, or main-clause vs. *bijzin* reflexive placement), call it out in `Recent / CP1` or split into a dedicated KC row when warranted.

4. **Update `road_to_B1/qmatrix.xlsx` with conflict-safe write**
   - Build the updated JSON workbook spec (in scratch) with today's date (`YYYY-MM-DD`):
     - **Tab 1 (`Tier 1 - Active KCs`):**
       - Update every affected KC row (`1st Pass`, `Opps`, `Recent / CP1`, `TK Fixed`, `TK Opps`, `TK Notes`, `? Flags`, `Spoken (1st-Pass)`, `Anki Signal`, `Last Updated = YYYY-MM-DD`).
       - Keep Tier 1 `High` rows sorted weakest-first (ascending `1st Pass %`), keeping `KC_VOCAB_DEHET` (`Low (polish)`) at the bottom before the two `TOTAL` summary rows (`TOTAL (Tier 1 High)` and `TOTAL (All KCs)`).
       - Preserve live Excel/Google Sheets formulas (`IF(E{r}>0,D{r}/E{r},"")`, `IF(I{r}>0,H{r}/I{r},"")`, and `SUM(...)` on both total rows) AND update their cached `"v"` values so plain readers match Google Sheets immediately.
     - **Tab 2 (`KC Trend (Matrix)` — wide `KC × Date` chart-ready view):**
       - Append a new date column (e.g., `YYYY-MM-DD` or `YYYY-MM-DD (Spoken)`) referencing the new rows in `KC History (By Date)` via live formula `'KC History (By Date)'!K{row}` (with cached `"v"`), and update the final `Delta (Latest - Prev)` formula column to compare the latest two date columns!
     - **Tab 3 (`KC History (By Date)` — tidy per-date × per-KC time-series log):**
       - Append one dated row per active KC (`Date`, `Timestamp`, `KC Code`, `Priority`, `Modality` [`Written` or `Spoken`], `Batch Pass`, `Batch Opps`, `Batch %`, `Cum Pass`, `Cum Opps`, `Cum %`, `Cum TK Fix`, `Cum TK Opps`, `Cum TK %`, `? Flags`, `Anki Signal`, `Source / Batch`) with live `%` formulas so Written and Spoken KC mastery can be filtered, pivoted, or plotted separately over time!
     - **Tab 4 (`Tier 2 - B1 Roadmap`):** Preserve planned B1 KCs (promote a row to Tab 1 only when actively introduced in lessons).
     - **Tab 5 (`Audit History`):** Append a new dated session-level snapshot row (`Timestamp = YYYY-MM-DD HH:MM`, `Batch / Scope Audited`, `Modality`, `Total Opps`, `Tier 1 High 1st %`, `All KCs 1st %`, `? Flags`, `AnkiWeb Synced`, `Top Bottleneck`, `Key Highlights`).
   - Write atomically with conflict protection using the `qmatrix.xlsx` `mtime_ns` captured in Step 1:
     ```bash
     python3 scripts/sheet_tools.py write road_to_B1/qmatrix.xlsx --if-unchanged <qmatrix_mtime_ns> --input <scratch_json>
     ```

5. **Sync qualitative summary in `road_to_B1/index.docx` (if anything changed)**
   - Update **Lesson Log** (worksheet completion status), **Sub-Skill Mastery** (`Status`, `Last Practiced`, `Notes & Focus` — never promote to `beheerst` without a delayed, zero-hint *Zonder Hulp* checkpoint pass), the one-line `Last full audit` summary pointing to `road_to_B1/qmatrix.xlsx`, and **Watchlist & Recurring Traps** (only when traps or sub-skill notes actually changed).
   - Write conflict-safely using the `index.docx` `mtime_ns` captured in Step 1:
     ```bash
     python3 scripts/docx_tools.py write road_to_B1/index.docx --if-unchanged <index_mtime_ns> --input <scratch_md>
     ```

6. **Deliver a concise Dutch wrap-up**
   - Reply in clear, encouraging Dutch (100% Nederlands) with:
     1. **AnkiWeb sync & telemetry highlights** (synced timestamp, notable tag shifts, top struggling cards).
     2. **Q-Matrix highlights** (new total opportunities, Tier 1 High 1st-pass %, biggest wins, and the #1 structural focus point right now).
     3. **Concrete next step** (which micro-sprint, worksheet section, or Anki tag to hit next) + clickable links to `road_to_B1/qmatrix.xlsx` and `road_to_B1/index.docx`.
