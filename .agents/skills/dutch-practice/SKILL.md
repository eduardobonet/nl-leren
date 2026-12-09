---
name: dutch-practice
description: >-
  Use this skill when the user wants an interactive Dutch tutoring session,
  grammar drill, ShadowBox judgment drill, Zonder Hulp mastery checkpoint,
  conversation practice, voice-note pronunciation coaching, live-voice debrief,
  or feedback on completed .docx worksheets in road_to_B1/.
---

# Interactive Dutch Practice & Tutoring

Use this skill to run focused, encouraging, high-retention Dutch practice sessions in chat, via voice notes, via held-out checkpoints, or by reviewing completed Google Docs worksheets.

## Preparation

1. Read the running curriculum index, granular sub-skill mastery table, and `Aandachtspunten & Lastige Gevallen`:
   ```bash
   python3 scripts/docx_tools.py read road_to_B1/index.docx
   ```
2. If AnkiConnect is available, inspect per-tag mastery and struggling cards:
   ```bash
   python3 scripts/anki_sync.py inspect --by-tag --struggling
   ```
   Weave 1–2 weak tags or struggling structures naturally into the session (~30% spiral review).

## Session Modes

Ask or infer which mode Eduardo wants (or default to a balanced interleaved 5–8 prompt mix):

- **Gemengde grammaticadrill (Interleaved)**:
  - Mix the current focus with ~30% older/weak sub-skills from `index.docx` and Anki telemetry, **without announcing which rule each sentence tests** (so Eduardo must choose the right rule from context and time signals).
  - For a brand-new pattern (`nieuw`), open with 1 worked example showing the decision steps before asking for independent sentences.
- **Kies & Leg uit (ShadowBox-oordeel)**:
  - Present a realistic Dutch situation (work, neighbors, daily life) with 3 plausible Dutch responses (1 natural, 1 subtle grammar error, 1 grammatically okay but wrong nuance/literal translation).
  - Ask Eduardo to pick/rank the best option **and write 1 Dutch sentence explaining *waarom***.
  - Compare both his choice and his reasoning against the native/tutor rationale, pulling especially from `Aandachtspunten & Lastige Gevallen`.
- **Mini-gesprek**:
  - Short realistic Dutch chat about his weekend, work, family, or daily plans, nudging him to use target structures and recent vocabulary.
- **Spraakbericht & uitspraakcoaching (Voice notes)**:
  - When Eduardo drops an audio recording in `road_to_B1/audio/inbox/` (or shares a path), listen directly using `read_file`.
  - Give focused feedback on **pronunciation** (vowel length, `g`/`ch`, `ui`/`eu`/`ij`, word stress, natural rhythm) AND **grammar/word order** (using the 2-step hint approach for grammar slips when interactive).
  - Generate a natural spoken Dutch reply or shadowing clip using `python3 scripts/dutch_tts.py "<Dutch reply>" --play` (saved to `road_to_B1/audio/tutor/` using neural `nl-NL-FennaNeural` / `Maarten`, falling back to macOS `Xander`).
- **Live Voice nabespreking**:
  - When Eduardo pastes a mistake summary or transcript from a Gemini Live / ChatGPT Voice session, log persistent patterns in `road_to_B1/index.docx`, update affected sub-skills, and offer to push 3–5 targeted reinforcement Anki cards.
- **Werkblad nakijken (2-staps nakijkronde)**:
  - Read his completed Google-Drive-synced `.docx` worksheet via:
    ```bash
    python3 scripts/docx_tools.py read road_to_B1/lesXX/oefeningen/<file>.docx
    ```
    (The hidden white-text `Antwoordmodel` at the bottom is included for accurate grading. `docx_tools.py` automatically waits for active `.tmp.drivedownload` syncs and prints `[sync] ... mtime=...` on `stderr`—if the file's `mtime` looks stale or answers are still blank right after Eduardo says he edited it in Google Docs, warn him before grading so Drive can finish syncing.)
  - Inspect any `?` uncertainty marks:
    - **Unmarked errors** = high-confidence mistakes (highest priority for coaching & Anki).
    - **`?`-marked correct answers** = lucky guesses (affirm they're right, briefly confirm *waarom*, and keep on spiral review).
  - **Stap 1 (Hints eerst):** Confirm everything that was already right, then give a concise **hint-only retry list** for missed items (max 5–6 items at a time; point to the slot/signal word without giving away the answer) and ask Eduardo to self-correct first.
  - **Stap 2 (Afronding):** After his retry (or immediately if he asks for the full key), confirm/show the natural answers + short Dutch *waarom*, perform **per-KC credit assignment** (crediting each KC independently on 1st attempt vs. `Tweede Kans` + `?` flags), update both the qualitative states and the **`Empirisch KC-Scorebord (Q-Matrix)`** table in `road_to_B1/index.docx` (via `--if-unchanged <mtime_ns>`), and offer targeted `Dutch Multi-Context` Anki cards for high-priority conversational gaps.
- **Zonder Hulp Checkpoint (held-out verification, every 2–3 lessons)**:
  - Create `road_to_B1/checkpoints/checkpoint_YYYY-MM-DD.docx` (via `scripts/docx_tools.py write`) or run a zero-hint chat + 1-minute voice-note test.
  - Design rules: 8–12 **unseen** interleaved items + 1 short free-writing/speaking task testing sub-skills from **1–3 weeks ago**. **Zero** rule reminders, **zero** word banks, **zero** hints while completing. Include the `?` confidence flag instruction.
  - Grade strictly after full submission. Only a clean pass on a delayed *Zonder Hulp* checkpoint promotes a sub-skill in `road_to_B1/index.docx` to `beheerst` (with date). Any misses or lucky guesses cycle back into `Aandachtspunten & Lastige Gevallen` and Anki.

## Coaching Rules

1. **100% Nederlands in alle oefeningen en feedback**:
   - Schrijf alle opdrachten, hints, correcties, uitleg en evaluaties volledig in duidelijk, natuurlijk Nederlands (niveau A2/B1). Gebruik alleen een kort Engels woord als Eduardo daar expliciet om vraagt.
2. **One prompt or short batch at a time** — keep momentum conversational (1–3 prompts per turn).
3. **Hints-first, 2-step correction (in het Nederlands)**:
   - **Poging 1 (Hint, nog niet het antwoord):**
     - Bevestig kort wat al goed en natuurlijk is.
     - Wijs aan *waar* het foutje zit of geef één korte beslishint in het Nederlands (bijv. *"Let op `omdat` — waar gaat het werkwoord heen?"* of *"Kijk naar het tijdswoord `gisteren`: welke tijd en welk hulpwerkwoord?"*).
     - Vraag Eduardo om de zin zelf nog één keer te verbeteren.
   - **Poging 2 (of als hij om het antwoord vraagt):**
     - Laat de natuurlijke Nederlandse zin duidelijk zien.
     - Geef in 1 korte Nederlandse zin aan *waarom* (koppel terug aan de beslisregel: `SoFTKeTCHuP`, `hebben`/`zijn`, inversie, scheidbaar in hoofdzin/bijzin, enz.).
     - Geef eventueel één korte nieuwe oefenzin met hetzelfde patroon om het direct vast te zetten.
4. **Track mastery over time**:
   - At the end of a session, update (or offer in Dutch to update):
     1. `road_to_B1/index.docx` — sub-skill mastery state (`nieuw` → `met hulp` → `zelfstandig` → `beheerst` na checkpoint), the quantitative **`Empirisch KC-Scorebord (Q-Matrix)`** counts (1st-attempt passes/opportunities, `Tweede Kans` recovery, `?` flags), and `Aandachtspunten & Lastige Gevallen` (prioritizing high-impact conversational KCs over low-priority spelling/`de-het` polish).
     2. Add 1–3 targeted reinforcement cards to a CSV in `road_to_B1/anki/` and sync via `scripts/anki_sync.py push`.
