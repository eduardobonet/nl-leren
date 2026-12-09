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

1. Read the running curriculum index, qualitative sub-skill states, `Aandachtspunten & Lastige Gevallen`, and quantitative Q-Matrix sheet:
   ```bash
   python3 scripts/docx_tools.py read road_to_B1/index.docx
   python3 scripts/sheet_tools.py read road_to_B1/qmatrix.xlsx -q
   ```
2. If AnkiConnect is available, inspect per-tag mastery and struggling cards:
   ```bash
   python3 scripts/anki_sync.py inspect --by-tag --struggling
   ```
   Weave 1–2 weak Tier 1 KCs from `road_to_B1/qmatrix.xlsx` or struggling Anki structures naturally into the session (~30% spiral review).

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
- **Spraakbericht, Duet-opname & uitspraakcoaching (Voice notes & Spoken Duet)**:
  - When Eduardo drops an audio recording or mixed **Duet `.webm` session** in `road_to_B1/audio/inbox/` (or shares a path), listen directly using `read_file`.
  - For **Duet sessions** (generated via `scripts/duet_drill.py`), grade each item's **1st spoken Dutch attempt** separately from his shadow repeat, perform **per-KC Spoken credit assignment** (comparing against Written mastery in `road_to_B1/qmatrix.xlsx`), and log results via `sync-qmatrix` with `Modality = Spoken`.
  - Give focused Dutch feedback on **pronunciation** (vowel length `KC_PRON_VOWELS`, `g`/`ch`, `ui`/`eu`/`ij`, word stress, natural rhythm) AND **grammar/word order** (using calibrated Level 1 light hints when interactive).
  - Generate a natural spoken Dutch reply or shadowing clip using `python3 scripts/dutch_tts.py "<Dutch reply>" --play` (saved to `road_to_B1/audio/tutor/` using neural `nl-NL-FennaNeural` / `Maarten`, falling back to macOS `Xander`).
- **Live Voice nabespreking**:
  - When Eduardo pastes a mistake summary or transcript from a Gemini Live / ChatGPT Voice session, log persistent patterns in `road_to_B1/index.docx`, update affected sub-skills, and offer to push 3–5 targeted reinforcement Anki cards.
- **Werkblad nakijken (2-staps nakijkronde)**:
  - **Use the dedicated `verify-answers` skill (`.agents/skills/verify-answers/SKILL.md`)** for full worksheet and checkpoint verification! It enforces Google Drive sync/cutoff checks, communication-first triage, and strict **Level 1 anti-spoiler pointer hints** on Round 1 (no spelling/stem/rhyming/word-order giveaways), followed by a clean Round 2 Dutch *waarom* wrap-up and handoff to `sync-qmatrix` (`road_to_B1/qmatrix.xlsx` + `road_to_B1/index.docx`).
- **Zonder Hulp Checkpoint (held-out verification, every 2–3 lessons)**:
  - Create `road_to_B1/checkpoints/checkpoint_YYYY-MM-DD.docx` (via `scripts/docx_tools.py write`) or run a zero-hint chat + 1-minute voice-note test.
  - Design rules: 8–12 **unseen** interleaved items + 1 short free-writing/speaking task testing sub-skills from **1–3 weeks ago**. **Zero** rule reminders, **zero** word banks, **zero** hints while completing. Include the `?` confidence flag instruction.
  - Grade strictly after full submission. Only a clean pass on a delayed *Zonder Hulp* checkpoint promotes a sub-skill in `road_to_B1/index.docx` to `beheerst` (with date). Any misses or lucky guesses cycle back into `Aandachtspunten & Lastige Gevallen` and Anki.

## Coaching Rules

1. **100% Nederlands in alle oefeningen en feedback**:
   - Schrijf alle opdrachten, hints, correcties, uitleg en evaluaties volledig in duidelijk, natuurlijk Nederlands (niveau A2/B1). Gebruik alleen een kort Engels woord als Eduardo daar expliciet om vraagt.
2. **One prompt or short batch at a time** — keep momentum conversational (1–3 prompts per turn).
3. **Calibrated light hints, 2-step correction (in het Nederlands — zie `verify-answers`)**:
   - **Poging 1 (Level 1 pointer-hint, géén spoilers):**
     - Bevestig kort wat al goed en natuurlijk is.
     - Wijs alleen aan *welk woord/onderdeel* en *welke algemene regelcategorie* aandacht nodig heeft (bijv. *"Let op de bijzin-volgorde na `omdat`"*, *"Check de tijd van `kunnen`"*, *"Kijk naar de volgorde van `me` en `het`"*). Geef op poging 1 **nooit** doelletters, stammen, rijmende onregelmatige werkwoorden of voorgekauwde zinsdelen weg!
     - Vraag Eduardo om de zin zelf nog één keer te verbeteren.
   - **Poging 2 (of als hij om het antwoord vraagt):**
     - Laat de natuurlijke Nederlandse zin duidelijk zien.
     - Geef in 1 korte Nederlandse zin aan *waarom* (koppel terug aan de beslisregel: `SoFTKeTCHuP`, `hebben`/`zijn`, inversie, scheidbaar in hoofdzin/bijzin, enz.).
     - Geef eventueel één korte nieuwe oefenzin met hetzelfde patroon om het direct vast te zetten.
4. **Track mastery over time**:
   - At the end of a session, run the `sync-qmatrix` skill (or offer in Dutch) to update:
     1. `road_to_B1/qmatrix.xlsx` — quantitative per-KC counts (`1st Pass`, `Opps`, `TK Fixed`/`Opps`, `? Flags`, `Anki Signal`, and `Audit History`).
     2. `road_to_B1/index.docx` — qualitative sub-skill mastery state (`nieuw` → `met hulp` → `zelfstandig` → `beheerst` na checkpoint) and `Aandachtspunten & Lastige Gevallen` (prioritizing Tier 1 conversational KCs over low-priority spelling/`de-het` polish).
     3. Add 1–3 targeted reinforcement cards to a CSV in `road_to_B1/anki/` and sync via `scripts/anki_sync.py push`.
