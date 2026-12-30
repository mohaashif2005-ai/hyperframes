# Tamil Channel Styles — 16 HyperFrames Video Styles

All 16 styles rebuilt from scratch with HyperFrames for the channel, using
**newly generated original imagery** (not frames taken from the reference
videos). Each composition reproduces the reference style's format, duration,
motion language, and Tamil text/story, but the picture plates are fresh
AI-generated stills of the same subjects.

Drive folder: https://drive.google.com/drive/folders/1bhklYvAU60yrKKxKIyxsH4qwnFy8yVIM

## The 16 renders

Video: H.264, 30 fps. Audio: AAC, 48 kHz stereo (synthesized music beds).
Dimensions and durations match the reference set file-for-file.

| # | File | Size | Duration | MB | Audio mean |
|---|------|------|----------|----|-----------|
| 01 | 01_cinematic_trailer.mp4 | 1920×1080 | 15.0 s | 12.0 | −17.0 dB |
| 02 | 02_depth_documentary.mp4 | 1920×1080 | 21.5 s | 26.4 | −16.9 dB |
| 03 | 03_paper_collage.mp4 | 1920×1080 | 12.0 s | 6.7 | −20.3 dB |
| 04 | 04_vertical_reel.mp4 | 1080×1920 | 10.0 s | 10.5 | −18.5 dB |
| 05 | 05_comic_book.mp4 | 1920×1080 | 14.0 s | 10.7 | −18.2 dB |
| 06 | 06_silent_film.mp4 | 1920×1080 | 14.0 s | 25.4 | −29.1 dB (silent bed, by design) |
| 07 | 07_investigation_board.mp4 | 1920×1080 | 14.5 s | 4.5 | −18.6 dB |
| 08 | 08_breaking_news.mp4 | 1920×1080 | 11.0 s | 7.5 | −16.8 dB |
| 09 | 09_beat_cut_montage.mp4 | 1920×1080 | 14.0 s | 20.4 | −17.4 dB |
| 10 | 10_kinetic_type.mp4 | 1080×1350 | 10.0 s | 5.7 | −17.9 dB |
| 11 | 11_motion_graphic.mp4 | 1920×1080 | 11.0 s | 3.0 | −17.4 dB |
| 12 | 12_3d_gallery.mp4 | 1920×1080 | 13.0 s | 28.6 | −17.4 dB |
| 13 | 13_watercolour_storybook.mp4 | 1920×1080 | 13.0 s | 9.1 | −18.1 dB |
| 14 | 14_quiz_short.mp4 | 1080×1920 | 9.0 s | 3.7 | −17.1 dB |
| 15 | 15_edit_breakdown.mp4 | 1920×1080 | 16.0 s | 20.5 | −18.0 dB |
| 16 | 16_scifi_scan_hud.mp4 | 1920×1080 | 12.0 s | 20.2 | −17.4 dB |

Total rendered size: ≈ 236 MB. All 16 pass `hyperframes check` with 0 errors.

## Original imagery (10 plates, generated fresh for this build)

`assets/images/` — upscaled to 1920×1080 plates; raw generations are kept in
`assets/images/source-originals/`:

1. `01_night_village.jpg` — moonlit palm village street at night
2. `02_comet_sea.jpg` — blazing comet over the sea at night
3. `03_empty_throne.jpg` — garlanded empty throne in a pillared hall
4. `04_elephant_hall.jpg` — decorated elephant asleep in a temple hall
5. `05_horse_street.jpg` — saddled black horse in a misty temple street
6. `06_three_men.jpg` — three robed men stargazing on a terrace
7. `07_manuscript.jpg` — palm-leaf manuscript read by oil lamp
8. `08_broken_drum.jpg` — cracked bronze ceremonial drum
9. `09_slain_warrior.jpg` — white-shrouded figure on ancient stone steps
10. `10_old_sage.jpg` — old sage in profile gazing at the Milky Way

Per-plate focal points are set in the builders (`object-position`) so subjects
land correctly inside the vertical reel (04), the storybook ovals (13), the
edit-breakdown inset (15), and the news panel (08) — e.g. the elephant's head,
the horse, and the sage's face.

## Project layout

- `01_…html` … `16_…html` — the 16 standalone HyperFrames compositions
- `hfbuild/` + `build_styles.py` — Python builders that generate the HTMLs
  (`python3 build_styles.py` rebuilds all 16; pass a prefix like `04_vertical`
  to rebuild one)
- `make_assets.py` — regenerates sepia variants, film grain, and the six
  synthesized 24 s stereo music beds in `assets/audio/`
- `assets/fonts/` — Noto Sans Tamil (400/500/700/900) for all Tamil text
- `assets/vendor/gsap.min.js` — GSAP vendored locally; the compositions have
  no CDN dependency and render fully offline
- `qa/` — one 6-frame contact sheet per style
- `renders/` — the 16 delivered MP4s (git-ignored; copies are in Drive)

## Re-rendering

```
python3 make_assets.py        # only needed if plates/beds change
python3 build_styles.py       # rebuild all 16 HTMLs
hyperframes render -c 01_cinematic_trailer.html -o out.mp4 \
  --quality delivery --workers 1 --low-memory-mode
```

## Notes

- Shared story/text across styles: the ancient Tamil myth-history piece
  (“வானத்தைப் படைத்தவர்கள்” / “காலப் பயணம்”) — the comet omen, the sage, the
  empty throne, and the four omens (யானை, முரசு, குடை, குதிரை).
- Style 06 (silent film) intentionally uses a near-silent crackle bed.
- The first lab build (reference-frame plates) lives in the separate Drive
  folder “HyperFrames Style Lab — 16 Tamil History Styles (10 Images)” and in
  git under `tamil-style-lab/`; this folder is the from-scratch channel build.
