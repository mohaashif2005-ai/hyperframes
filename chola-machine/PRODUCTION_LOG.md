# PRODUCTION LOG — The Chola Machine (Tamil master)

## Deliverable
- **Drive master (delivery encode):** `The_Chola_Machine_Tamil_15m23_1080p.mp4`
  id `1CFXScS4XLKy1-5yTV2EwQ09HDGKnKj8t`, 79,495,091 bytes, in production folder
  `1mQvWZv6i-Qw0OlU9rrqiJ17iObdWAEdT`. H.264 1920×1080 @30fps + AAC 48kHz, **923.0s (15:23)**.
- Local archive masters (sandbox `build/renders/`, git-ignored): `chola_machine_master.mp4`
  (1.40 GB, segment-concat) and CRF24 delivery (133 MB). Re-encode anytime from archive master.
- CRF28 chosen because Drive connector upload limit is 100 MB (CRF24 was 133 MB).

## Build chain
1. Tooling: ffmpeg/ffprobe (npm installers), Chromium 158 (@sparticuz/chromium, brotli-extracted),
   HyperFrames CLI 0.10.81 via `skills/hyperframes/scripts/plugin-cli.mjs`.
2. `build/build_film.py` — template-driven from SCRIPT tables; 5 segments
   (seg0 Cold Open+Title · seg1 Ch1 · seg2 Ch2 · seg3 Ch3 · seg4 Ch4+ending), Style 01 letterbox on seg0/seg4.
3. VO: spoken-Madras-Tamil translation `VO_TA.md`, voice-09 (user-selected), 13 chunks
   (`build/audio/vo_*.mp3`), joined per segment. Scales vs English-script timing:
   seg0 ×1.177 · seg1 ×1.093 · seg2 ×1.130 · seg3 ×1.205 · seg4 ×1.028 (`build/timings.json`).
4. Renders (`build/render_all.sh`, workers 2, delivery): seg0 71.8s · seg1 186.9s · seg2 198.9s ·
   seg3 207.3s · seg4 258.1s. All `hyperframes check` ok=True, 0 errors.
5. Mux (`build/mux_film.sh`): VO loudnorm I=-16 TP=-1.5 per segment, beds at 0.11
   (dark_pad seg0/3/4, water seg1, pulse seg2), concat copy. NB: sandbox ffmpeg is a 2018 build —
   `amix normalize`/`apad whole_dur`/`bc` unsupported; script uses apad+atrim, volume=1.9 compensation, python fade calc.

## QA results
- Master volumedetect: mean **−16.8 dB**, max **−1.2 dB** (no clipping).
- Checkpoint frames verified: HUD laser novelty, title sequence, raft/tonnage beats,
  dancers roster, Chapter 3 card (midpoint), ramp legend/audit, bronze study panel, end-title pull.
- All generated plates carry `[AI-ILLUSTRATIVE]` on-screen tags; none presented as evidence.
- Known minor notes: seg2 town plate (img20) shows a timber derrick (period lifting gear, AI plate);
  delivery CRF28 may show slight sky gradient banding on large screens (archive master retained for re-encode).

## Script governance
Bible Stage 4 score 94/110 (`STAGE4_AUDIT.md`); Visual Handoff `VISUAL_HANDOFF.md`;
facts F1–F22 (`FACT_LEDGER.md`) — disputed items labeled in VO (quarry, ramp, 1025 motives, Kallanai date).
