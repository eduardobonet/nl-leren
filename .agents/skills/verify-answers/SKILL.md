---
name: verify-answers
description: >-
  Use this skill whenever Eduardo asks to check, verify, or grade completed (or
  partially completed) .docx worksheets, ShadowBox sheets, or Zonder Hulp
  checkpoints in road_to_B1/. Enforces Google Drive sync checks, 100% Dutch
  feedback, communication-first triage, and strict anti-spoiler light-hint
  calibration on Round 1.
---

# Verify Dutch Worksheet & Checkpoint Answers

Use this workflow whenever checking Eduardo's answers in any `.docx` worksheet (`road_to_B1/lesXX/oefeningen/*.docx`) or held-out checkpoint (`road_to_B1/checkpoints/*.docx`).

The #1 goal of Round 1 verification is **productive retrieval without spoilers**: give just enough of a pointer for Eduardo to diagnose and repair his own Dutch sentence—never hand him letters, stems, rhyming hints, or pre-assembled word fragments that let him reconstruct the answer mechanically.

## Steps

### 1. Read the file & verify Google Drive sync freshness
- Read the target `.docx` via:
  ```bash
  python3 scripts/docx_tools.py read <path.docx>
  ```
  *(Note: the hidden white-text `Antwoordmodel` at the bottom is extracted automatically; check `[sync] mtime=...` on `stderr`.)*
- **Stale / partial sync check:** Before grading, compare `[sync] mtime` against what Eduardo said he completed. If the last 1–3 items of his claimed section are blank or cut off mid-sentence (for example, missing the final verb), flag that briefly in Dutch (*"Zinnen 29–30 lijken nog niet helemaal gesynct — wacht heel even op Drive als je die al hebt ingevuld"*) rather than grading unsynced blanks as errors.
- If helpful for context, check current priorities in `road_to_B1/qmatrix.xlsx` (`python3 scripts/sheet_tools.py read road_to_B1/qmatrix.xlsx -q`) or `road_to_B1/index.docx`.

### 2. Grade internally & triage by conversational priority
- Compare every completed item against the `Antwoordmodel` (and accept any other 100% natural spoken Dutch phrasing, even if it differs slightly from the key!).
- Separate findings into two buckets:
  1. **Tier 1 (High Priority — Conversational Structure):** word order (V2/V3, inversion), *bijzin* verb-final placement, separable verb split/attachment, tenses & irregulars, `hebben`/`zijn`, reflexives (`me`/`je`/`zich`/`ons` & `het me`), fixed prepositions, core verb conjugation.
  2. **Tier 3 (Low Priority — Polish):** minor typing slips (`Gisterren`, `haard`, `festje`, `en`/`een`, `the`) and `de`/`het` gender slips.
- **Triage rule:** On Round 1, **never** send Eduardo back to fix pure typos or `de`/`het` polish when the grammar/structure is already solid. Mark those sentences ✅ (optionally noting 1–2 obvious typos lightly in parentheses at Round 2 wrap-up).
- **Confidence flags (`?`):**
  - Unmarked Tier 1 errors = highest priority.
  - `?`-marked correct answers = lucky guesses (mark ✅ now, and briefly confirm *waarom* it's right during Round 2 wrap-up so the rule sticks).

### 3. Branch: Normal Worksheet vs. *Zonder Hulp* Checkpoint

#### A. Normal Worksheet / ShadowBox — Round 1 (Light Hints Only, 100% Dutch)
1. **Lead with wins:** List every item that is already grammatically solid (keep it brisk and encouraging).
2. **Batch shared rules cleanly:** If 3+ items miss the exact same underlying rule (e.g., *bijzin* word order across `#31–36`), state the **general rule once** at the top and give a 1-line slot pointer per sentence. Cap hints at ~5–6 focus items per turn so working memory isn't overloaded.
3. **Apply Strict Level 1 Light-Hint Calibration (ANTI-SPOILER GUARDRAILS):**
   - **DO (Level 1 — Pointer + General Category ONLY):**
     - Point to *which word/slot* to re-check and *which general rule category* applies:
       - ✅ *"Zin 25: Kijk naar de volgorde van `me` en `het`."*
       - ✅ *"Zin 26: Twee checks — de tijd van `kunnen` (imperfectum) én dezelfde volgorde-check als bij 25."*
       - ✅ *"Zin 11: Check het werkwoord in het imperfectum (stam + uitgang)."*
       - ✅ *"Zin 12: Twee checks bij `zich afvragen` in het imperfectum — scheidbaar én onregelmatig."*
       - ✅ *"Zin 19: Check of `ergeren` wel of geen `ge-` krijgt in het perfectum."*
       - ✅ *"Zin 20: Check het voltooid deelwoord van `misdragen`."*
       - ✅ *"Zin 21: De vorm `afgevraagd` klopt! Kijk alleen nog naar waar de bijzin `hoe...` in de zin staat."*
       - ✅ *"Zin 29: Je begin klopt helemaal — er mist alleen nog één woord aan het einde."*
       - ✅ *"Zin 40: Check de stam van `bemoeien` en tel even hoe vaak `je` er staat."*
   - **NEVER DO on Round 1 (Banned "Too-Strong Tips"):**
     - ❌ **No spelling/letter giveaways:** Never write out the target stem, vowel length, or diaeresis/letter trick (banned: *"houd de lange `aa` in `schaam`"*, *"de stam is `haast`, houd de `t` erin"*, *"schrijf `eë`"*, *"welke klank zoals in `goed` of `boek`"*).
     - ❌ **No rhyming/parallel irregular giveaways:** Never give a twin irregular verb that directly hands over the target vowel/form (banned: *"denk aan `dragen → droeg`"* for `vragen → vroeg`, *"vergelijk met `heeft zich gedragen`"* for `misdragen`).
     - ❌ **No pre-assembled sentence fragments or exact slot dictation:** Never quote the fixed word order or tell him which exact words to glue where (banned: *"`... hij zich af` vóór `waarom`"*, *"maak eerst het stuk met `vaak` + `afgevraagd` af en plak `hoe...` erachter"*).
     - ❌ **No binary giveaways:** Never rule out one half of a two-option choice so the other option is obvious without thinking (banned: *"eindigt op `s`, zit `s` in SoFTKeTCHuP?"* when he already wrote `-de` — instead just say *"Check `-te`/`-de` via SoFTKeTCHuP"*).
4. **Mandatory Pre-Send Spoiler Self-Check:**
   - Before sending your Round 1 reply, check EVERY hint against this question:
     > *"Could Eduardo mechanically assemble the answer from my hint without recalling the Dutch rule or verb form himself?"*
   - If **yes**, delete the giveaway and strip the hint back to a pure slot/category pointer!
5. Invite Eduardo to do his **Tweede Kans** (in the doc or in chat) — or let him know he can always ask for the full answers right away if stuck.

#### B. *Zonder Hulp* Checkpoint (`road_to_B1/checkpoints/*.docx`)
- **Zero coaching before scoring!** Grade strictly after full submission and record 1st-attempt accuracy per KC cleanly first.
- Celebrate mastered skills eligible for promotion to `beheerst`.
- For misses: either reveal the concise natural answer + Dutch *waarom* (standard checkpoint debrief) OR offer a quick optional *Tweede Kans* with strict Level 1 hints before revealing—always logging the **1st-attempt** score as the official checkpoint result.

### 4. Round 2 — Wrap-Up & Concise Dutch *Waarom* (100% Dutch)
- Re-read the `.docx` via `scripts/docx_tools.py read <path>` (verifying updated `[sync] mtime`!).
- Confirm every item Eduardo fixed on *Tweede Kans*.
- For any item still wrong (or if Eduardo asked for the answers):
  - Show the clean, natural Dutch sentence clearly.
  - Give **1 concise Dutch *waarom* sentence** tied to the decision rule (e.g., *"Na `omdat` gaan alle werkwoorden naar het einde."* / *"Een onregelmatig imperfectum krijgt nooit extra `-de` of `-te`."*).
  - Keep any Tier 3 spelling/`de-het` remarks brief and clearly secondary.
- Note honestly for Q-Matrix scoring whether a fix was:
  - **Unassisted `Tweede Kans`** (counts toward `TK Fixed`), vs.
  - **Google-assisted / `Derde kans` after reveal** (do **not** count as unassisted `TK Fixed`).

### 5. Handoff to `sync-qmatrix`
- At the end of a completed batch or session (or when Eduardo asks to wrap up / sync), run the **`sync-qmatrix`** skill to update **`road_to_B1/qmatrix.xlsx`** (per-KC credit assignment + `Audit History` + AnkiWeb sync) and qualitative sub-skill notes in **`road_to_B1/index.docx`**.
