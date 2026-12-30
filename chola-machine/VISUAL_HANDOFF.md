# VISUAL HANDOFF SHEET — The Chola Machine (Stage 5, Bible §12 step 15)

Build: 1920×1080, 30 fps. Mandatory: **Style 01 hook/intro → Title Sequence → chapters → Style 01 climax/end-title**.
Image inventory: 59 plates on Drive (batches 01–06, img01–img59) + animated viz/maps/docs below.
Coverage math: 59 heroes + ~30 viz/map/doc/text units; each plate yields 2–3 shots via reframing (push-in / crop / split) with motion layers → ~170 visual changes for 13:51 (~12/min ✓ user density). Top-up batches 07+ continue during build if a beat needs a fresh hero.
Global label rule: every generated plate carries on-screen `[AI-ILLUSTRATIVE]` tag at first use per scene; never presented as evidence. Documents/maps/viz built to Fact Ledger values only.

## Cold Open + Title Sequence (0:00–1:10) — Style 01 → Title Sequence
- img01 dawn aerial (subject frame 1) · img02 kalasam close-up (number slam 70–81 T / 66 M) · img01 pull-back (BUT… slam) · img18 HUD scan plate (2010 laser) · montage img01/img07/img30/img10 (promise nouns)
- Title Sequence cards ×4 over img01 dusk: 01 STONE MOUNTAIN · 02 PAYROLL IN STONE · 03 THE FLEET · 04 THE RAMP THAT WASN'T (Style 01 end-title language + Style 16 HUD ticks). Audio: dark_pad → big hit.

## Ch1 Thirteen Storeys of Stone (1:01–3:52) — Styles 12 → 16 → 10 → 11
- Shots: img01 card · MAP Kaveri floodplain strata cutaway (bore-hole drill) · img02 finial slam · DT tier-build diagram (13 tiers stack) · DATA tonnage counter + whale-vs-block icons (DT2) · img19 delta pan · MAP quarry route NW (Sittannavasal, disputed X on alluvium) · img03 quarry · img59 monsoon barges + img05 haulage beat-cut ("by water") · img51 raft slabs top-down + img17 cutaway (raft lock) · DATA settlement graph −60 cm / <4 cm (img18 HUD inset) · img13 courses settling · img11 ramp LEGEND-labeled plant · img43 river-lift preview · img06 raft aerial recap · img07 inscription wall handoff push-in.
- DT visuals: tier diagram; whale/block scale icons. Audio: airy → water bed.

## Ch2 The Payroll Carved in Stone (3:52–6:48) — Styles 07 → 03 → 11
- Shots: img07 card push-in · Style 07 board: inscription rubbings pin up (img52 rubbing close-up) · DATA name counter 600+ (img21 scribe) · beat-cut job vignettes img21/img23 · img22 procession (400/212 counters) · MAP survey grid sweep + img24 surveyors (DT census) · name cards Kuruvan Ulagalandan / Irayiravan Pallavarayan over img24/img25 · img53 treasury weighing (12.5% counter) · DT coin→lamp diagram over img26 lamps corridor · DATA paddy counter ~600 t + img27/img54 kitchen feeding hall · Purpose Flip pull-back img20 town (EMPLOYER·LANDLORD·BANK) · img26/img01 perpetuity hold · ledger recap lines · img30 harbour dusk → img10 fleet flash handoff.
- DT visuals: survey grid; coin→flame income diagram. Audio: ledger ticks → drums → warm swell.

## Ch3 The Fleet That Crossed an Ocean (6:48–9:40) — Styles 02 → 12 → 07 → 16
- Shots: img10 fleet slam (MIDPOINT) · TEXT theory-break slam · img55 Kandalur harbour dawn (c.988) · img32 Anuradhapura → img33 Polonnaruwa → img56 palace lake (993) · MAP influence bloom + img34 atoll + img57 dhonis (Maldives/Nagapattinam) · DT monsoon wind map plate img36 (animated arrows SW out / NE home) · img35 vihara dawn → hard cut dark (1006 friends-first) · img37 raid approach · Style 07 stele board list pin-up (Sri Vijaya, Pannai, Malaiyur, Kadaram…) · img38 war gate → img39 captured king restrained · 4× DISPUTED theory cards over img40 China court · MAP straits choke-point + img10 return (raid-not-occupation; 1015/1033/1077 counters) · 4-icon machine recap lock · img11 ramp accused-frame handoff.
- DT visual: monsoon timetable arrows. Audio: war drums low → wind bed → hush.

## Ch4 The Ramp That Probably Wasn't (9:40–13:51) — Styles 15 → 16 → 11 → 02 → 01
- Shots: img11 evidence-frame card (Style 15) · img11 tilt + img12 short-ramp (legend strongest) · DATA volume bars legend-ramp vs Sarapallam pit + img41 pit aerial + img42 sand-mountain scale (FALSE BREAK 10:03) · MAP river route quarry→landing→tower + img16 barges → img43 short-ramp lift match cut · TEXT rope slam + img12 rollers · img44 laser scanner HUD sweep (70.5 T) + img18 inset · BRIDGE flash img50/img45 (still-running loop) · img45 Kallanai aerial · DT anicut cross-flow diagram (speed bump) over img45/img46 channels · DATA 329 m / ~1M acres counters · img47 engineers (1804 crest +0.69 m; logic copied) · DT lost-wax 3-step strip img48 wax → img49 moulds → img09 pour · img58 finished bronze hero + DATA 2016 ~82% copper stamps · CLIMAX montage img03→16→22→10→02 ("receipt") · golden holds img50 temple today / img45 dam / img58 casters · img03 quarry revisit (honest open thread, Style 16 ticks) · DATA recap numbers lock over img01 dusk · Style 01 end-title: sea-over-temple teaser (Sunken City pull).
- DT visuals: anicut cross-section; lost-wax strip. Final line silence beat at 13:28 area; single sub invite in pull line only.
- Audio: scales ticks → scanner ticks → river bed → furnace glow → full swell → silence → out-hit.

## Production checklist before build
1. Reinstall sandbox tooling (ffmpeg/chromium/HyperFrames CLI) — absent since prior sandbox; vendored GSAP + Noto Tamil fonts reused from `tamil-channel-styles/assets`.
2. Voiceover record at ~145 wpm skeleton; retime rows to recorded gaps (pron flags in scripts are the TTS/record guide).
3. On-screen source lines for doc/viz plates (SII Vol. II counts; UNESCO 59.82 m vs ASI 66 m tip; F18 crest +0.69 m).
4. Thumbnail from img02 finial glow: "70+ TONNES?" / "NO CRANES. NO EXCUSES." (payable range).
5. QA: `hyperframes check` 0 errors, volume pass (mean ≈ −18 dB, no clipping), frame snapshots at each checkpoint above.
