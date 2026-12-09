#!/usr/bin/env python3
"""Generate hands-free English -> Dutch Duet audio drills for dog-walk practice.

4-beat loop per item:
  1. English prompt (neural EN voice)
  2. Pause -> learner's 1st spoken Dutch attempt
  3. Native Dutch model (neural NL voice)
  4. Pause -> learner's Dutch shadow repeat

Outputs a single self-contained `.duet.json` bundle (embedded base64 audio clips
+ KC metadata) for the mobile Chrome Duet Recorder (`docs/duet/index.html`) so
the learner can record the full mixed Duet offline and drop the `.webm` into
`road_to_B1/audio/inbox/` for Spoken Q-Matrix scoring.

Optionally also renders a standalone listen-only `.m4a` using macOS `afconvert`
(zero ffmpeg dependency).
"""

from __future__ import annotations

import argparse
import base64
from concurrent.futures import ThreadPoolExecutor
import datetime as dt
import http.server
import json
import math
import shutil
import struct
import subprocess
import sys
import tempfile
import wave
from pathlib import Path
from typing import Any

ROOT_DIR = Path(__file__).resolve().parent.parent
DRILLS_DIR = ROOT_DIR / "road_to_B1" / "audio" / "drills"
WEB_DIR = ROOT_DIR / "docs" / "duet"

DEFAULT_EN_VOICE = "en-US-AndrewNeural"
DEFAULT_NL_VOICE = "nl-NL-FennaNeural"


def find_edge_tts_bin() -> str | None:
    venv_bin = ROOT_DIR / ".venv" / "bin" / "edge-tts"
    if venv_bin.exists():
        return str(venv_bin)
    return shutil.which("edge-tts")


def synth_clip(
    text: str,
    voice_id: str,
    rate: str,
    macos_voice: str,
    macos_wpm: int,
    tmp_dir: Path,
    stem: str,
    require_neural: bool = False,
) -> tuple[bytes, str]:
    """Synthesize a single clip -> (audio_bytes, mime_type)."""
    edge_bin = find_edge_tts_bin()
    if edge_bin:
        mp3_path = tmp_dir / f"{stem}.mp3"
        last_err = ""
        for attempt in range(4):
            res = subprocess.run(
                [
                    edge_bin,
                    "--voice",
                    voice_id,
                    f"--rate={rate}",
                    "--text",
                    text,
                    "--write-media",
                    str(mp3_path),
                ],
                capture_output=True,
                text=True,
            )
            if res.returncode == 0 and mp3_path.exists() and mp3_path.stat().st_size > 0:
                return mp3_path.read_bytes(), "audio/mpeg"
            if res.stderr:
                last_err = res.stderr.strip().splitlines()[-1]
            if "ClientConnector" in last_err or "nodename" in last_err:
                break
            import time as _time
            _time.sleep(0.7 * (attempt + 1))
        if require_neural:
            raise RuntimeError(f"edge-tts failed for {stem}: {last_err}")
        if last_err:
            print(f"[warn] edge-tts failed for {stem} ({last_err}); using macOS say.", file=sys.stderr)
    elif require_neural:
        raise RuntimeError("edge-tts binary not found.")

    # Offline macOS fallback -> m4a (AAC)
    aiff_path = tmp_dir / f"{stem}.aiff"
    m4a_path = tmp_dir / f"{stem}.m4a"
    subprocess.run(
        ["say", "-v", macos_voice, "-r", str(macos_wpm), "-o", str(aiff_path), text],
        check=True,
    )
    subprocess.run(
        ["afconvert", "-f", "m4af", "-d", "aac", str(aiff_path), str(m4a_path)],
        check=True,
    )
    return m4a_path.read_bytes(), "audio/mp4"


def estimate_pause_seconds(nl_text: str, base_attempt_s: float, base_shadow_s: float) -> tuple[float, float]:
    """Scale pauses gently by Dutch sentence word count so longer clauses aren't rushed."""
    words = len(nl_text.split())
    attempt_s = round(max(base_attempt_s, 2.2 + 0.52 * words), 1)
    shadow_s = round(max(base_shadow_s, 1.5 + 0.36 * words), 1)
    return attempt_s, shadow_s


def decode_to_pcm_wav(audio_bytes: bytes, mime: str, tmp_dir: Path, stem: str) -> Path:
    """Convert mp3/m4a clip to 24kHz mono 16-bit PCM WAV using macOS afconvert."""
    ext = ".mp3" if mime == "audio/mpeg" else ".m4a"
    src = tmp_dir / f"{stem}_src{ext}"
    wav = tmp_dir / f"{stem}.wav"
    src.write_bytes(audio_bytes)
    subprocess.run(
        ["afconvert", "-f", "WAVE", "-d", "LEI16@24000", "-c", "1", str(src), str(wav)],
        check=True,
    )
    return wav


def make_tone_pcm(freq_hz: float, duration_s: float, sample_rate: int = 24000, amp: float = 0.18) -> bytes:
    n = int(sample_rate * duration_s)
    frames = bytearray()
    for i in range(n):
        env = min(1.0, i / 200.0, (n - 1 - i) / 400.0)
        val = int(32767 * amp * env * math.sin(2.0 * math.pi * freq_hz * i / sample_rate))
        frames.extend(struct.pack("<h", max(-32768, min(32767, val))))
    return bytes(frames)


def make_silence_pcm(duration_s: float, sample_rate: int = 24000) -> bytes:
    return b"\x00\x00" * int(sample_rate * duration_s)


def build_listen_only_m4a(bundle: dict[str, Any], out_m4a: Path, tmp_dir: Path) -> None:
    """Stitch a standalone listen-only .m4a (EN -> ding -> silence -> NL -> ding -> silence)."""
    if not shutil.which("afconvert"):
        print("[warn] afconvert not available; skipping standalone .m4a generation.", file=sys.stderr)
        return

    sample_rate = 24000
    stitched_wav = tmp_dir / "stitched.wav"
    ding_try = make_tone_pcm(660.0, 0.14, sample_rate)
    ding_shadow = make_tone_pcm(520.0, 0.11, sample_rate)

    with wave.open(str(stitched_wav), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(make_silence_pcm(0.5, sample_rate))

        for item in bundle["items"]:
            en_bytes = base64.b64decode(item["en_audio_b64"])
            nl_bytes = base64.b64decode(item["nl_audio_b64"])
            en_wav = decode_to_pcm_wav(en_bytes, item["en_mime"], tmp_dir, f"i{item['id']}_en")
            nl_wav = decode_to_pcm_wav(nl_bytes, item["nl_mime"], tmp_dir, f"i{item['id']}_nl")

            for wpath, after_chunks in (
                (en_wav, [make_silence_pcm(0.35, sample_rate), ding_try, make_silence_pcm(item["attempt_s"], sample_rate)]),
                (nl_wav, [make_silence_pcm(0.25, sample_rate), ding_shadow, make_silence_pcm(item["shadow_s"], sample_rate)]),
            ):
                with wave.open(str(wpath), "rb") as rf:
                    wf.writeframes(rf.readframes(rf.getnframes()))
                for ch in after_chunks:
                    wf.writeframes(ch)

            wf.writeframes(make_silence_pcm(0.6, sample_rate))

    out_m4a.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["afconvert", "-f", "m4af", "-d", "aac", "-b", "64000", str(stitched_wav), str(out_m4a)],
        check=True,
    )


def cmd_build(args: argparse.Namespace) -> int:
    spec_path = Path(args.spec)
    if not spec_path.exists():
        print(f"Error: spec file not found: {spec_path}", file=sys.stderr)
        return 1

    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    items_in: list[dict[str, Any]] = spec.get("items", [])
    if not items_in:
        print("Error: spec contains no items.", file=sys.stderr)
        return 1

    title = spec.get("title", spec_path.stem)
    drill_id = spec.get("id") or f"duet_{dt.date.today().isoformat()}_{spec_path.stem}"
    en_voice = args.en_voice or spec.get("en_voice", DEFAULT_EN_VOICE)
    nl_voice = args.nl_voice or spec.get("nl_voice", DEFAULT_NL_VOICE)
    nl_rate = args.nl_rate or spec.get("nl_rate", "-8%")
    base_attempt_s = float(args.attempt_s if args.attempt_s is not None else spec.get("base_attempt_s", 5.5))
    base_shadow_s = float(args.shadow_s if args.shadow_s is not None else spec.get("base_shadow_s", 3.5))

    out_json = Path(args.out) if args.out else (DRILLS_DIR / f"{drill_id}.duet.json")
    out_json.parent.mkdir(parents=True, exist_ok=True)

    items_out: list[dict[str, Any]] = [{} for _ in items_in]
    workers = max(1, int(args.workers))
    with tempfile.TemporaryDirectory() as td:
        tmp_dir = Path(td)

        def _build_one(idx: int, item: dict[str, Any]) -> tuple[int, dict[str, Any]]:
            en_text = str(item["en"]).strip()
            nl_text = str(item["nl"]).strip()
            kcs = list(item.get("kcs", []))
            note = str(item.get("note", "")).strip()
            attempt_s, shadow_s = estimate_pause_seconds(nl_text, base_attempt_s, base_shadow_s)
            if "attempt_s" in item:
                attempt_s = float(item["attempt_s"])
            if "shadow_s" in item:
                shadow_s = float(item["shadow_s"])

            en_bytes, en_mime = synth_clip(
                en_text, en_voice, "+0%", "Samantha", 175, tmp_dir, f"item{idx}_en",
                require_neural=args.require_neural,
            )
            nl_bytes, nl_mime = synth_clip(
                nl_text, nl_voice, nl_rate, "Xander", 160, tmp_dir, f"item{idx}_nl",
                require_neural=args.require_neural,
            )
            print(f"  [{idx:02d}/{len(items_in):02d}] Done: {nl_text[:58]}", flush=True)
            return idx - 1, {
                "id": idx,
                "en": en_text,
                "nl": nl_text,
                "kcs": kcs,
                "note": note,
                "attempt_s": attempt_s,
                "shadow_s": shadow_s,
                "en_mime": en_mime,
                "nl_mime": nl_mime,
                "en_audio_b64": base64.b64encode(en_bytes).decode("ascii"),
                "nl_audio_b64": base64.b64encode(nl_bytes).decode("ascii"),
            }

        with ThreadPoolExecutor(max_workers=workers) as ex:
            futures = [ex.submit(_build_one, idx, it) for idx, it in enumerate(items_in, start=1)]
            for fut in futures:
                pos, rec = fut.result()
                items_out[pos] = rec

        bundle = {
            "version": 1,
            "id": drill_id,
            "title": title,
            "created_at": dt.datetime.now().strftime("%Y-%m-%d %H:%M"),
            "focus_kcs": spec.get("focus_kcs", []),
            "en_voice": en_voice,
            "nl_voice": nl_voice,
            "nl_rate": nl_rate,
            "items": items_out,
        }

        out_json.write_text(json.dumps(bundle, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        rel_json = out_json.resolve().relative_to(ROOT_DIR) if out_json.resolve().is_relative_to(ROOT_DIR) else out_json
        print(f"Wrote Duet bundle: {rel_json} ({out_json.stat().st_size // 1024} KB, {len(items_out)} items)")

        if not args.no_m4a:
            out_m4a = out_json.with_name(out_json.name.replace(".duet.json", "_listen_only.m4a"))
            if out_m4a == out_json:
                out_m4a = out_json.with_suffix(".m4a")
            build_listen_only_m4a(bundle, out_m4a, tmp_dir)
            if out_m4a.exists():
                rel_m4a = out_m4a.resolve().relative_to(ROOT_DIR) if out_m4a.resolve().is_relative_to(ROOT_DIR) else out_m4a
                print(f"Wrote listen-only audio: {rel_m4a} ({out_m4a.stat().st_size // 1024} KB)")

    return 0


def cmd_serve(args: argparse.Namespace) -> int:
    if not WEB_DIR.is_dir():
        print(f"Error: web directory not found: {WEB_DIR}", file=sys.stderr)
        return 1
    handler = lambda *a, **kw: http.server.SimpleHTTPRequestHandler(*a, directory=str(WEB_DIR), **kw)
    server = http.server.ThreadingHTTPServer((args.host, args.port), handler)
    print(f"Serving Duet Player at http://{args.host}:{args.port}/ (Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Build and serve hands-free Dutch Duet audio drills.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_build = sub.add_parser("build", help="Generate a .duet.json bundle (and optional listen-only .m4a) from a JSON spec.")
    p_build.add_argument("spec", help="Path to drill spec JSON")
    p_build.add_argument("--out", help="Destination .duet.json path (default: road_to_B1/audio/drills/<id>.duet.json)")
    p_build.add_argument("--en-voice", help=f"English edge-tts voice (default: {DEFAULT_EN_VOICE})")
    p_build.add_argument("--nl-voice", help=f"Dutch edge-tts voice (default: {DEFAULT_NL_VOICE})")
    p_build.add_argument("--nl-rate", help="Dutch speaking rate (default: -8%%)")
    p_build.add_argument("--attempt-s", type=float, help="Minimum attempt pause in seconds (default: 5.5)")
    p_build.add_argument("--shadow-s", type=float, help="Minimum shadow pause in seconds (default: 3.5)")
    p_build.add_argument("--no-m4a", action="store_true", help="Skip generating the standalone listen-only .m4a")
    p_build.add_argument("--workers", type=int, default=3, help="Concurrent TTS workers (default: 3)")
    p_build.add_argument("--require-neural", action="store_true", help="Fail fast if neural edge-tts is unreachable")
    p_build.set_defaults(func=cmd_build)

    p_serve = sub.add_parser("serve", help="Serve docs/duet/ locally for desktop/localhost testing.")
    p_serve.add_argument("--host", default="127.0.0.1")
    p_serve.add_argument("--port", type=int, default=8787)
    p_serve.set_defaults(func=cmd_serve)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
