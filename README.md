# Dutch Tutoring Companion

A companion workspace for weekly Dutch lessons: turning tutor lesson PDFs into `.docx` study overviews, Google-Docs-editable practice worksheets, live voice conversation briefs, hands-free spoken Duet drills, Anki Multi-Context flashcards synced via AnkiConnect, and an empirical **Learnable Topic Tracker**.

> **Project Overview & Live Apps:** Published via GitHub Pages at `https://<github-username>.github.io/<repo-name>/` (`docs/index.html` — goal, learning paths, and Learnable Topic Tracker screenshots) and `/duet/` (hands-free mobile Duet PWA).

## Folder Structure

```text
.
├── road_to_B1/                      # Synced with Google Drive ONLY (gitignored)
│   ├── index.docx                   # Running curriculum log, qualitative sub-skill mastery & watchlist
│   ├── qmatrix.xlsx                 # Quantitative Q-Matrix (Active KCs, KC Trend Matrix, Per-Date History, Roadmap, Audit Log)
│   ├── les01/                       # One folder per lesson (PDF + overview + exercises)
│   │   ├── Les_1-_Eduardo_-_...pdf  # Original weekly lesson PDF from tutor
│   │   ├── overzicht_YYYY-MM-DD.docx
│   │   ├── live_voice_prompt.docx   # Live voice conversation brief
│   │   └── oefeningen/              # Editable worksheets (hidden white Antwoordmodel)
│   │       └── oefening_*.docx
│   ├── checkpoints/                 # Delayed zero-hint "Zonder Hulp" mastery checkpoints
│   ├── audio/                       # drills/ (.duet.json), inbox/ (voice/Duet recordings) & tutor/ (TTS replies)
│   └── anki/                        # Anki Multi-Context & Cloze CSV decks, config.json, and manifest.json
├── scripts/                         # CLI tooling (anki_sync.py, docx_tools.py, sheet_tools.py, dutch_tts.py, duet_drill.py)
├── docs/                            # GitHub Pages site: project index page (index.html), tracker screenshots (assets/), and Duet PWA (duet/)
├── tests/                           # Stdlib unittest suite (scripts, PWA JS, live workspace integrity)
├── AGENTS.md                        # Always-on tutoring & Anki conventions for the AI agent
├── research-grounding.md            # Learning-science claims & design rules behind this setup
└── .agents/skills/                  # Reusable workflows (process-lesson, dutch-practice, verify-answers, sync-qmatrix)
```

## One-Time Setup

### 1. Google Drive Sync (`road_to_B1/`)
Point **Google Drive for Desktop** (`Preferences → My Mac → Add folder`) to **`road_to_B1/`** so all lesson folders (`les01/`, `les02/`, ...), `index.docx`, `qmatrix.xlsx`, audio clips, and Anki CSVs sync automatically to Drive (while Git stays clean with only tooling and agent config).

### 2. AnkiConnect & `Dutch Multi-Context` Note Type
To let `scripts/anki_sync.py` push, update, tag, and inspect cards directly in Anki Desktop:

1. Open **Anki** (`/Applications/Anki.app`).
2. Go to **Tools → Add-ons → Get Add-ons...**
3. Enter code **`2055492159`** (AnkiConnect) and click **OK**.
4. Fully quit (`Cmd+Q`) and reopen Anki.
5. Verify the connection and install the rotating-sentence `Dutch Multi-Context` note type:
   ```bash
   python3 scripts/anki_sync.py status
   python3 scripts/anki_sync.py setup-multicontext
   ```

### 3. Neural TTS (`edge-tts`, optional)
`scripts/dutch_tts.py` and `scripts/duet_drill.py` automatically use `.venv/bin/edge-tts` for neural English/Dutch voices (`en-US-AndrewNeural`, `nl-NL-FennaNeural` / `Maarten`) and fall back to macOS `say` (`Samantha` / `Xander`) offline:
```bash
python3 -m venv .venv
.venv/bin/pip install edge-tts
```

### 4. Hands-Free Duet PWA + Google Drive Sign-In (GitHub Pages & Google Cloud Console)
`docs/duet/index.html` is a **100% static page** (no backend, no secrets in Git) that loads `.duet.json` drills straight from `road_to_B1/audio/drills/`, records a mixed `.webm` Duet through your mic with zero earbud echo, and auto-uploads recordings straight into `road_to_B1/audio/inbox/`.

Because browser mic recording and Google OAuth require **HTTPS**, complete these steps once:

1. **Enable GitHub Pages (HTTPS host):**
   - In your GitHub repo (`Settings → Pages → Build and deployment`), set **Source** = `Deploy from a branch`, **Branch** = `main`, **Folder** = `/docs`, and click **Save**.
   - Your PWA will be live at `https://<github-username>.github.io/<repo-name>/duet/`.
2. **Create a private OAuth Web Client ID in Google Cloud Console:**
   - Open [Google Cloud Console](https://console.cloud.google.com/) and create or select any personal project.
   - Go to **APIs & Services → Library**, search for **Google Drive API**, and click **Enable**.
   - Go to **Google Auth Platform → Audience** (OAuth consent screen):
     - Choose **External** user type.
     - Keep Publishing status in **`Testing`** mode (do **not** click *Publish App*—Testing mode requires zero Google app verification!).
     - Under **Test users**, click **+ Add users**, enter the **exact Gmail address** you sign into on Chrome, and click **Save**.
   - Go to **Google Auth Platform → Clients → Create Client → Web application**:
     - Under **Authorized JavaScript origins**, add:
       - `https://<github-username>.github.io`
       - `http://127.0.0.1:8787` *(optional, for local testing via `python3 scripts/duet_drill.py serve`)*
     - Click **Create** and copy the **Client ID** (`....apps.googleusercontent.com`). *(No Client Secret is needed.)*
3. **Connect on Android Chrome:**
   - Open `https://<github-username>.github.io/<repo-name>/duet/?client_id=YOUR_CLIENT_ID` once (this saves your Client ID in your browser's `localStorage` and strips it from the URL).
   - Tap **Sign in to Google Drive** → on Google's unverified Testing-mode screen, tap **Continue** → your `Duet 1`, `Duet 2`, ... drills from `road_to_B1/audio/drills/` load automatically.
   - Tap **⋮ → Add to Home screen** in Chrome to install it as an offline-capable PWA.
4. **Controls & troubleshooting:**
   - **Earbuds / Lock-screen controls:** Play/Pause pauses timer & recorder; **Next** advances to the next beat early (or advances in **Self-paced** mode); **Prev** repeats the current phrase or goes back.
   - **If you see *"Access blocked: has not completed the Google verification process"*:** Check **Google Auth Platform → Audience** and confirm Publishing status is **`Testing`** (not *In production*) and your exact Gmail is saved under **Test users**.
   - **Token lifetime:** Your OAuth token and email login hint are cached in `localStorage` so page reloads stay signed in for ~1 hour; after 1 hour, tapping Sign in skips the account picker.

## Weekly Workflow

1. Drop the new lesson PDF into `road_to_B1/lesXX/` (or directly into `road_to_B1/`).
2. Ask the agent to process the new lesson (`process-lesson` skill):
   - Creates `road_to_B1/lesXX/overzicht_YYYY-MM-DD.docx` and updates `road_to_B1/index.docx`.
   - Creates editable 100%-Dutch worksheets `road_to_B1/lesXX/oefeningen/oefening_<onderwerp>.docx` (with `Antwoordmodel` hidden in white text) and `road_to_B1/lesXX/live_voice_prompt.docx`.
   - Creates a validated Cloze CSV in `road_to_B1/anki/lesXX_<topic>.csv` and pushes new cards to Anki via `scripts/anki_sync.py push`.
3. Complete worksheets directly in Google Docs (`road_to_B1/lesXX/oefeningen/`), verify answers with calibrated light hints (`verify-answers` skill), practice live speaking using `live_voice_prompt.docx`, or drop voice memos in `road_to_B1/audio/inbox/` for pronunciation & grammar coaching.
4. At the end of a study session, run the `sync-qmatrix` skill to sync AnkiWeb telemetry and update `road_to_B1/qmatrix.xlsx` (Tier 1 active KCs, Tier 2 B1 roadmap, and dated Audit History) plus `road_to_B1/index.docx`.

## CLI Reference

### `.docx` Notes & Worksheets (`scripts/docx_tools.py`)
```bash
# Write a formatted .docx directly from Markdown stdin (hides <details> Answer Key in white text)
# Automatically waits for active Google Drive downloads and writes atomically
python3 scripts/docx_tools.py write road_to_B1/les01/oefeningen/oefening_perfectum.docx < draft.md

# Conflict-safe update (pass mtime_ns printed by `read` to avoid clobbering a concurrent Drive sync)
python3 scripts/docx_tools.py write road_to_B1/index.docx --if-unchanged <mtime_ns> < index.md

# Read any .docx document (prints [sync] mtime/mtime_ns on stderr, plain text on stdout)
python3 scripts/docx_tools.py read road_to_B1/les01/oefeningen/oefening_perfectum.docx

# Check Google Drive staging folder and recent .docx modification times
python3 scripts/docx_tools.py check road_to_B1
```

### Q-Matrix Spreadsheet (`scripts/sheet_tools.py`)
```bash
# Read road_to_B1/qmatrix.xlsx as Markdown tables or structured --json (prints [sync] mtime/mtime_ns on stderr)
python3 scripts/sheet_tools.py read road_to_B1/qmatrix.xlsx
python3 scripts/sheet_tools.py read road_to_B1/qmatrix.xlsx --json

# Conflict-safe atomic write from JSON spec (waits for active Google Drive downloads)
python3 scripts/sheet_tools.py write road_to_B1/qmatrix.xlsx --if-unchanged <mtime_ns> --input qmatrix_spec.json

# Check Google Drive staging folder and .xlsx sync timestamps
python3 scripts/sheet_tools.py check road_to_B1
```

### Voice & Conversation Practice (`scripts/dutch_tts.py`)
```bash
# Generate spoken Dutch audio (neural edge-tts Fenna/Maarten + offline macOS Xander fallback)
python3 scripts/dutch_tts.py "Hoi Eduardo! Wat heb je dit weekend gedaan?" --play
python3 scripts/dutch_tts.py "Ik ben gisteren naar de winkel gefietst." --voice maarten --rate +0%

# Build a hands-free 4-beat Duet drill (.duet.json + listen-only .m4a, -25% Dutch pace, 2x NL model, 10.5s+ attempt pause)
python3 scripts/duet_drill.py build drill_spec.json --workers 3
python3 scripts/duet_drill.py serve   # test docs/duet/ locally on http://127.0.0.1:8787/
```

### Anki Sync (`scripts/anki_sync.py`)
```bash
python3 scripts/anki_sync.py status
python3 scripts/anki_sync.py validate
python3 scripts/anki_sync.py setup-multicontext      # install/update rotating-sentence note type (Anki Desktop & AnkiDroid)
python3 scripts/anki_sync.py push road_to_B1/anki/pilot_multicontext.csv --dry-run
python3 scripts/anki_sync.py push road_to_B1/anki/pilot_multicontext.csv
python3 scripts/anki_sync.py adopt road_to_B1/anki/dutch_week1_anki_cloze-v2.csv
python3 scripts/anki_sync.py sync
python3 scripts/anki_sync.py inspect --struggling
python3 scripts/anki_sync.py inspect --sync --by-tag --struggling
```

### Automated Tests (`tests/test_suite.py`)
```bash
python3 -m unittest discover -s tests -v
```
