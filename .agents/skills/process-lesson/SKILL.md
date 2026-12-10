---
name: process-lesson
description: >-
  Use this skill whenever a new Dutch lesson PDF is added to road_to_B1/ (or
  road_to_B1/lesXX/) or when the user asks to process a weekly lesson into .docx
  overview notes, practice exercises, live voice prompts, and Anki cards.
---

# Process Weekly Dutch Lesson

Follow this workflow to turn a raw lesson PDF into a clean lesson folder `road_to_B1/lesXX/` with structured `.docx` study materials (Google Drive only, no `.md` files inside `road_to_B1/`) and synced Anki cards.

## Steps

1. **Inspect existing state & review telemetry**
   - Check `road_to_B1/` and `road_to_B1/lesXX/` for the new PDF/DOCX file (if it was dropped at the root of `road_to_B1/`, move it into `road_to_B1/lesXX/`).
   - Read the running curriculum index, qualitative mastery table, and quantitative Q-Matrix sheet:
     ```bash
     python3 scripts/docx_tools.py read road_to_B1/index.docx
     python3 scripts/sheet_tools.py read road_to_B1/qmatrix.xlsx -q
     ```
     to see the lesson number, previous sub-skill states (`nieuw` / `met hulp` / `zelfstandig` / `beheerst`), weakest Tier 1 KCs in `qmatrix.xlsx`, and active items in `Aandachtspunten & Lastige Gevallen`.
   - Read `road_to_B1/anki/manifest.json` and `road_to_B1/anki/config.json` to see existing card sets and the target deck.
   - If AnkiConnect is reachable, run:
     ```bash
     python3 scripts/anki_sync.py inspect --by-tag --struggling
     ```
     Use weak tags and struggling cards to choose spiral-review items for the worksheet and live voice brief.

2. **Read the lesson PDF/DOCX thoroughly**
   - Use `read_file` on the PDF (review both OCR and rendered page images so formatted tables or typos are caught accurately) or `scripts/docx_tools.py read` if the tutor provided a `.docx`.
   - Gently correct any typos from the raw class notes in the structured overview.

3. **Create structured `.docx` lesson overview (no `.md` files)**
   - Pipe structured Markdown directly into `python3 scripts/docx_tools.py write road_to_B1/lesXX/overzicht_YYYY-MM-DD.docx` containing:
     - Lesson metadata (number, date, topic)
     - Conversation highlights & useful expressions (`Het gesprek`)
     - Vocabulary table (`Vocabulair`) with Dutch, explanation/translation, and usage/gender (`de`/`het`) notes
     - Grammar breakdown (`Grammatica`) with concise rules, examples, exceptions, AND a compact **"Hoe kies je?"** (2–4 step decision checklist) for each tricky contrast (grounded in the tutor's real examples and *Code+ Deel 3* keys—these same cues become your hint prompts during coaching)
     - Homework & next-lesson preview (`Huiswerk / Volgende les`)
   - Update `road_to_B1/index.docx` via `scripts/docx_tools.py write road_to_B1/index.docx --if-unchanged <mtime_ns>` (using the `mtime_ns` printed by `scripts/docx_tools.py read` in Step 1 so a concurrent Google Drive sync is never clobbered):
     - Add the new lesson row to `Lessenoverzicht`.
     - Add the lesson's decision-level sub-skills to the `Vaardigheden & Beheersing` table (starting at `nieuw` or `met hulp`).
     - Log any new tricky traps under `Aandachtspunten & Lastige Gevallen`.

4. **Create weekly `.docx` practice worksheet & live voice brief (100% in Dutch)**
   - Pipe the worksheet Markdown directly into `python3 scripts/docx_tools.py write road_to_B1/lesXX/oefeningen/oefening_<onderwerp>.docx`. **Write the entire worksheet in clear A2/B1 Dutch** (instructions, hints, exercises, and hidden white-text `Antwoordmodel` — no English instructions or EN->NL translations).
   - Include a one-line confidence tip at the top: *"Zet een `?` achter een zin als je twijfelde (dan weten we wat extra aandacht nodig heeft)."*
   - Follow a **Worked → Faded → Interleaved** progression:
     1. **Deel 1 — Voorbeeld & Half-ingevuld (Worked → Faded):** 1–2 solved examples explicitly showing the decision steps (*bijv. 1. signaalwoord? → 2. woordvolgorde? → 3. werkwoord vast of los?*), followed by 2–3 partially scaffolded items.
     2. **Deel 2 — Zelfstandig oefenen (Nieuwe stof):** Short, focused practice on the week's core grammar/vocab with light or no rule reminders.
     3. **Deel 3 — Gemengde Oefening (Interleaving + ~30% Spiraalherhaling):** **No rule header and no tense/grammar labels!** Blindly mix the new structures with ~30% items drawn from earlier lessons, `Aandachtspunten & Lastige Gevallen`, and weak Anki tags so Eduardo must choose the right structure from natural context and time signals alone.
     4. **Deel 4 — Kies & Leg uit (ShadowBox-oordeel):** 2–3 realistic Dutch mini-scenarios, each with 3 plausible responses (1 natural, 1 subtle grammar trap, 1 grammatically okay but unnatural/wrong nuance). Ask Eduardo to pick/rank the best option **and write 1 Dutch sentence explaining *waarom***.
     5. **Deel 5 — Korte vrije schrijf- of spreekopdracht (Zonder spiekbriefje):** A realistic 4–6 sentence writing or voice-note prompt with **no** word bank or grammar checklist (scaffolding fully faded).
     - Place a `<details><summary>Antwoordmodel</summary>...</details>` block at the bottom (automatically rendered in invisible white text on a new page for agent grading), including brief native rationales for Deel 4.
   - Pipe a tailored **Live Voice Conversation Brief** (in Dutch) directly into `python3 scripts/docx_tools.py write road_to_B1/lesXX/live_voice_prompt.docx`, ready to copy-paste into Gemini Live / ChatGPT Voice. Include:
     - The week's grammar/vocab + 1–2 active watchlist/struggling-tag items.
     - Explicit coaching instructions: keep natural recasts for minor slips so conversation flows, **and** for the week's 2–3 focus patterns, pause briefly with a 1-shot hint (*"Probeer die zin met `omdat` nog één keer — waar komt het werkwoord?"*) so Eduardo self-corrects rather than only hearing the answer.

5. **Create & validate Anki cards (`Dutch Multi-Context` or `Cloze`)**
   - Create `road_to_B1/anki/lesXX_<topic>.csv`:
     - Prefer **`#notetype:Dutch Multi-Context`** (`#tags column:10`, columns `Item,Meaning,GrammarNote,S1..S6,Tags`) for core reusable verbs, reflexive/separable chunks, and personal vocabulary—each item gets 4–6 short, low-cue rotating sentences (`sentence | translation | Dutch note | categories`) with `[[answer::hint]]` blanks so FSRS tracks the **item** without phrase-memorization.
     - Use classic **`#notetype:Cloze`** (`#tags column:3`) for one-off contrastive drills or targeted worksheet error fixes.
   - Follow these card-quality rules:
     - Natural, short, low-cue spoken Dutch sentences (avoid vivid giveaway nouns that act as sentence-memory crutches).
     - **Never spoil the Dutch target or grammar rule in the front hint**: use neutral `hebben / zijn` for auxiliary choice/conjugation, plain meaning hints for verbs/vocab (no Dutch verb spelling like `(op-ge-staan)`), and keep all grammar explanations/category pills on the Back.
     - Quote any CSV field containing a comma.
     - Tag with `lesX` plus consistent lowercase/hierarchical tags (e.g., `les3 multicontext item::opzetten cat::separable cat::word-order`) so `anki_sync.py inspect --by-tag` tracks mastery cleanly per item and per skill.
   - Register the new CSV in `road_to_B1/anki/manifest.json` with `"status": "pending"`.
   - Validate offline:
     ```bash
     python3 scripts/anki_sync.py validate
     ```
     Fix any validation errors before proceeding.

6. **Sync to Anki via AnkiConnect**
   - Preview and push:
     ```bash
     python3 scripts/anki_sync.py push road_to_B1/anki/lesXX_<topic>.csv --dry-run
     python3 scripts/anki_sync.py push road_to_B1/anki/lesXX_<topic>.csv
     ```
   - If Anki Desktop / AnkiConnect is not open, leave the CSV validated and `"status": "pending"` in `road_to_B1/anki/manifest.json`, and tell Eduardo the exact command to run once Anki is open.

7. **Optional — Generate a hands-free spoken Duet drill**
   - Offer (or build when requested) a **12–14 item** interleaved Duet bundle (`road_to_B1/audio/drills/Duet_N.duet.json` + `_listen_only.m4a`) via `python3 scripts/duet_drill.py build <spec.json> --workers 3`, following the **Duet Conventions** in `AGENTS.md` (~70% new lesson + weakest Tier 1 KCs from `qmatrix.xlsx`, ~30% spiral review, clean sequential `Duet N` name, `-25%` Dutch pace, 2× Dutch model playback, `10.5s+` attempt pause).
