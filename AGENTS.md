# Dutch Tutoring Companion — Agent Rules

This repository is Eduardo's personal Dutch tutoring companion. It turns weekly Dutch lesson PDFs into structured `.docx` notes, Google-Docs-editable practice worksheets, live voice conversation briefs, voice-note practice, and Anki Cloze flashcards managed via AnkiConnect.

## Project Structure

### Synced to Google Drive ONLY (gitignored): `road_to_B1/`
All personal study records and generated content live inside `road_to_B1/` (notes & exercises in **`.docx`**, quantitative Q-Matrix in **`.xlsx`** — no `.md` files in `road_to_B1/`), organized with **one folder per lesson (`les01/`, `les02/`, ...)**:
- `road_to_B1/index.docx` — Running curriculum log, qualitative sub-skill mastery tracker (`nieuw` / `met hulp` / `zelfstandig` / `beheerst`), held-out checkpoints, and `Aandachtspunten & Lastige Gevallen` watchlist across all lessons.
- `road_to_B1/qmatrix.xlsx` — Google-Sheets-friendly quantitative **Empirical KC Scorecard (Q-Matrix)** with 5 tabs (`Tier 1 - Active KCs` with live `%`/`SUM` formulas, `KC Trend (Matrix)` wide `KC × Date` chart view, `KC History (By Date)` per-date × per-KC time-series log, `Tier 2 - B1 Roadmap`, and `Audit History`), managed via `scripts/sheet_tools.py`.
- `road_to_B1/lesXX/` — Everything for Lesson `XX` in one folder:
  - Original weekly lesson PDF from Eduardo's tutor (read-only source record).
  - `overzicht_YYYY-MM-DD.docx` — Structured lesson summary, grammar/vocab overview, and compact **"Hoe kies je?"** decision checklists.
  - `live_voice_prompt.docx` — Weekly Dutch live voice conversation brief for Gemini Live / ChatGPT Voice.
  - `oefeningen/oefening_<onderwerp>.docx` — Practice worksheets in an `oefeningen/` subfolder (100% Dutch, worked → faded → interleaved progression, with hidden white-text `Antwoordmodel` for agent grading).
- `road_to_B1/checkpoints/` — Periodic held-out **"Zonder Hulp" checkpoints** (`checkpoint_YYYY-MM-DD.docx`, zero hints/rule reminders) used to verify delayed unassisted mastery before marking sub-skills `beheerst`.
- `road_to_B1/audio/` — Voice note & hands-free Duet practice: `drills/` for generated `.duet.json` / `_listen_only.m4a` spoken KC drills (`scripts/duet_drill.py`), `inbox/` for Eduardo's Dutch recordings & mixed Duet `.webm` sessions (listened to via `read_file` for Spoken Q-Matrix scoring), and `tutor/` for spoken Dutch audio replies & shadowing clips (`scripts/dutch_tts.py`).
- `road_to_B1/anki/` — Anki Cloze CSV files (source of truth), `config.json` (deck & AnkiConnect settings), and `manifest.json` (tracks synced CSVs and Anki note IDs to prevent duplicates).

### Tracked in Git (reusable tooling & agent configuration)
- `AGENTS.md`, `README.md`, `research-grounding.md`, `.gitignore`, `.agents/skills/` — Agent rules, evidence-based pedagogical grounding, and reusable tutoring workflows.
- `scripts/anki_sync.py` — Stdlib-only Python CLI to validate CSVs, install/update the rotating-sentence `Dutch Multi-Context` note type (`setup-multicontext`), push/update/tag cards via AnkiConnect, adopt manually imported CSVs, trigger AnkiWeb sync (`sync` / `inspect --sync`), and inspect deck/card review stats.
- `scripts/docx_tools.py` — Stdlib-only Python CLI to write formatted `.docx` documents directly from Markdown input (`write <out.docx>`, rendering `<details>` Answer Keys in invisible white text, with atomic writes, active Google Drive download waits, and `--if-unchanged <mtime_ns>` conflict checks), read `.docx` documents back (`read <in.docx>`, printing `[sync]` `mtime`/`mtime_ns` to `stderr`), and inspect Drive sync status (`check [path]`).
- `scripts/sheet_tools.py` — Stdlib-only Python CLI to read/write Google-Sheets-friendly `.xlsx` workbooks (`road_to_B1/qmatrix.xlsx`) with live formulas, frozen headers, auto-filter, active Google Drive download waits, atomic writes, and `--if-unchanged <mtime_ns>` conflict checks (`read`, `write`, `check`).
- `scripts/dutch_tts.py` — Spoken Dutch TTS CLI using neural `edge-tts` (`nl-NL-FennaNeural` / `nl-NL-MaartenNeural`) with automatic offline fallback to macOS `Xander` (`nl_NL`).
- `scripts/duet_drill.py` & `docs/duet/` — Hands-free 4-beat English → Dutch Duet drill generator (`EN prompt → your NL try → native NL → your NL shadow`) + offline-capable mobile Chrome PWA recorder (`docs/duet/index.html`) that mixes prompts and mic audio into one `.webm` for Spoken Q-Matrix auditing.

## Core Workflows & Skills

- **New weekly lesson PDF**: Use the `process-lesson` skill (`.agents/skills/process-lesson/SKILL.md`).
- **Verify / grade completed `.docx` worksheets or checkpoints**: Use the `verify-answers` skill (`.agents/skills/verify-answers/SKILL.md`).
- **Interactive practice / speaking / grammar drills / voice coaching**: Use the `dutch-practice` skill (`.agents/skills/dutch-practice/SKILL.md`).
- **End-of-session Anki sync & Q-Matrix update**: Use the `sync-qmatrix` skill (`.agents/skills/sync-qmatrix/SKILL.md`).

## Anki Conventions

- **Single deck**: All cards go into the configured deck in `road_to_B1/anki/config.json` (default: `Dutch`) and are organized using space-separated tags (e.g., `les1 perfectum irregular`).
- **CSV formats (2 supported note types)**:
  1. **`Dutch Multi-Context` (preferred for reusable items/verbs & personal vocab — prevents phrase-memorization):**
     ```csv
     #separator:comma
     #html:false
     #notetype:Dutch Multi-Context
     #tags column:10
     ```
     - Columns 1–3: `Item` (unique target word/chunk), `Meaning`, `GrammarNote`.
     - Columns 4–9 (`S1`–`S6`): 2–6 short, natural, low-cue Dutch sentences (`sentence | translation | Dutch note | comma-separated categories`), using `[[answer::hint]]` blanks. FSRS tracks **1 card per item** while rotating randomly (without consecutive repeats) across the sentence pool on Anki Desktop and AnkiDroid via `sessionStorage`/`localStorage`.
     - Column 10 (`Tags`): Space-separated lowercase/hierarchical tags (`les3 multicontext item::opzetten cat::separable cat::word-order`).
  2. **Classic `Cloze` (for single targeted error fixes or contrastive drills):**
     ```csv
     #separator:comma
     #html:false
     #notetype:Cloze
     #tags column:3
     ```
     - Column 1 (`Text`): Natural spoken Dutch sentence with `{{c1::target::hint}}` (and optional `{{c2::...}}`).
     - Column 2 (`Back Extra`): Clear translation + concise Dutch grammar/usage explanation in parentheses.
     - Column 3 (`Tags`): Space-separated lowercase tags starting with the lesson tag (`les1`, `les2`, etc.) followed by grammar/topic tags.
  - **Shared non-spoiling hint rules (applies to BOTH formats)**:
    - Quote CSV fields containing commas. Keep carrier sentences short and low-cue (avoid vivid giveaway story nouns).
    - For `hebben`/`zijn` auxiliary blanks, ALWAYS use the neutral hint `hebben / zijn` (never write `have`, `am`, `zijn`, `hebben`, `activity`, `destination`, or `change` in the front hint).
    - For verb/participle blanks, use only a concise meaning cue (never include the Dutch infinitive or participle spelling like `(op-ge-staan)` or `(aan-ge-komen)` in the front hint).
    - For word-order conjunction blanks (`want` vs `omdat`), use only `because` (never spoil `normal order` / `bijzin` in the front hint).
    - Never put grammar category pills on the card front (in `Dutch Multi-Context`, categories render on the Back only).
- **No duplicates**:
  - Always run `python3 scripts/anki_sync.py validate` before pushing.
  - Never re-upload sets marked `"status": "already_synced"` in `road_to_B1/anki/manifest.json` (such as `dutch_week1_anki_cloze-v2.csv`) unless explicitly asked to update or adopt them.
  - Use `scripts/anki_sync.py push` (which tracks note IDs in `road_to_B1/anki/manifest.json` and checks existing notes in AnkiConnect) instead of raw manual imports.

## Duet Conventions (Hands-Free Spoken Drills)

- **Bundle size & naming**: Keep each drill to **12–14 items** (split larger batches into multiple bundles) with clean sequential titles and filenames (`Duet 1`, `Duet 2`, ... → `road_to_B1/audio/drills/Duet_N.duet.json` + `Duet_N_listen_only.m4a`). Check existing files in `road_to_B1/audio/drills/` so numbers continue cleanly.
- **Audio & pacing defaults**: Build via `python3 scripts/duet_drill.py build <spec.json> --workers 3` (neural EN + NL voices, **`-25%`** Dutch speed, **2× Dutch model playback** with `0.9s` gap, and **`10.5s+`** attempt pause scaled by sentence length). Keep English prompts natural and clean—avoid parenthetical grammar tags like `(perfectum)` in spoken prompts.
- **Interleaved KC weighting**: Interleave items (no identical patterns back-to-back), weighting **~70%** toward the weakest Tier 1 Written/Spoken KCs in `road_to_B1/qmatrix.xlsx` and **~30%** spiral review.
- **Reviewing Duet recordings (`road_to_B1/audio/inbox/`)**: Listen directly via `read_file`, score **1st spoken Dutch attempts** separately from shadow repeats, give **100% Dutch** grammar + pronunciation feedback (noting `h`/`g`, vowel length, rhythm), and log results via `sync-qmatrix` with `Modality = Spoken`.

## Tutoring Style & Language Policy

- **Exercises and reviews: 100% Dutch (`Nederlands`); meta-tracking (`index.docx`) may use English**:
  - Write **all practice worksheets and checkpoints** (`road_to_B1/lesXX/oefeningen/oefening_*.docx`, `road_to_B1/checkpoints/checkpoint_*.docx`) completely in clear, natural A2/B1-level Dutch — instructions, prompts, hints, and the hidden white-text `Antwoordmodel` (use Dutch context/prompts instead of English translations).
  - Conduct **all worksheet reviews, corrections, interactive drills, voice-note feedback, and live-voice debriefs** completely in clear, encouraging Dutch.
  - Meta/tracking documents like `road_to_B1/index.docx` (curriculum log, KC scorecard, roadmap, and notes) may be written in English whenever it makes them clearer and faster to scan, keeping Dutch target examples in Dutch.
  - Explain *waarom* simply in Dutch (bijv. *inversie / werkwoord op plaats 2*, *SoFTKeTCHuP*, *hebben of zijn*, *scheidbare werkwoorden*, *bijzin -> werkwoorden aan het einde*).
- **Calibrated light hints, 2-step correction (anti-spoiler)**:
  - Never jump straight to the corrected sentence on a first mistake during chat drills, voice coaching, or worksheet reviews.
  - Follow the `verify-answers` skill's **Level 1 pointer-hint rules**: affirm what worked, point ONLY to *which word/slot* and *which general rule category* to re-check—**never** give away target stems/letters (`schaam`, `haast`, `eë`), rhyming irregular pairs (`dragen → droeg`), or pre-assembled word order fragments on Round 1.
  - Reveal the full natural Dutch correction + brief *waarom* explanation only after a second attempt (or if Eduardo explicitly asks for the answer).
- **Worked → Faded → Interleaved practice**:
  - New grammar worksheets progress from 1–2 worked examples (showing explicit decision steps) → 2–3 faded examples → unlabeled interleaved production with **~30% spiral review** of earlier lessons and weak watchlist/Anki patterns (no rule headers or tense labels in the mixed section).
  - Include **ShadowBox ("Kies & Leg uit")** decision-point scenarios (choose/rank 3 Dutch options and explain *waarom* in 1 Dutch sentence) to train judgment on tricky contrasts and rare traps.
- **Confidence flags (`?`)**:
  - Invite Eduardo to add `?` after answers he was unsure about on worksheets and checkpoints.
  - Prioritize **unmarked errors** (high-confidence mistakes / fossilization risks) and **`?`-marked correct answers** (lucky guesses) for Anki cards and next-week spiral review.
- **Granular mastery, communication-first prioritization & held-out verification**:
  - Track qualitative sub-skill states in `road_to_B1/index.docx` (`nieuw` → `met hulp` → `zelfstandig` → `beheerst`) **and** maintain the quantitative **Empirical KC Scorecard (Q-Matrix)** in `road_to_B1/qmatrix.xlsx` (via `scripts/sheet_tools.py` & `sync-qmatrix`, updating per-KC 1st-attempt passes/opportunities, `Tweede Kans` recovery, `?` flags, Anki signals, and `Audit History`).
  - **Prioritize conversational fluency over polish:** Not every KC carries equal weight. Focus drills, Anki cards, and `beheerst` gates on high-impact conversational KCs (verb placement/V2, *bijzin* & separable verbs, irregular verbs & tenses including imperfectum SoFTKeTCHuP, `hebben`/`zijn`, reflexives + fixed prepositions, active spoken vocab). Treat minor spelling typos and `de`/`het` gender slips as **low-priority polish**—note them lightly when helpful, never let them block mastery or dominate practice.
  - Only promote a sub-skill to `beheerst` after Eduardo passes a delayed, zero-hint **Zonder Hulp Checkpoint** (`road_to_B1/checkpoints/`).
  - Check `python3 scripts/anki_sync.py inspect --by-tag --struggling` when AnkiConnect is reachable to let real review telemetry guide spiral review.
- Keep explanations concise, practical, and focused on natural spoken Dutch (avoid overly academic jargon when a clear rule + example works better).
- Note subtle spoken-Dutch tips (e.g., `bordspel` for board game, `eten`/`gegeten` vs `drinken`/`gedronken`, Dutch particles like `even`, `maar`, `lekker`).
