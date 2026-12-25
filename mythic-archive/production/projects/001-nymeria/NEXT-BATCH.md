# Film 001 — The Night the River Burned: working notes

Rebuilt 24 Dec 2026 after the original workspace was lost. The script, shot
list and tools were regenerated; the 225 finished pictures survive in Google
Drive folder "Images" (id 1OyZ7Vh8qE1jHSge2xpQLGT3415YO79g4). Everything now
also lives in the private GitHub repo `mohaashif2005-ai/mythic-archive` and
must be pushed there after every batch (see mythic-archive/BACKUP.md).

## Progress

- 490 shots total, film length about 40:11, average shot 4.7 s.
- Made so far: chapters 1–7 complete, chapter 8 shots 01–16, trailer (ctr)
  01–10, title (cti) 01–03. About 268 shots still to make.
- Next batch is **23**: c08-17 first, then c08-18 to c08-26.

## Batch 23 plan

1. **c08-17** — the tired faces on deck as the sails shrink. The first try
   (held back from batch 22) had a boy holding Sira's toy turtle and buttons
   on a woman's tunic. Regenerate fresh: refugees on the green barge deck,
   watching distant sails get smaller; only Sira may hold the toy turtle;
   hand-woven wool clothes, no buttons, no lapels, no modern clothes.
2. **c08-18 .. c08-26** — the sails stop shrinking; red-sailed slavers appear
   (dark red sails, following since the river, empty holds); "Slavers.";
   they take every boat that had turned back (c08-22 cue: "They took every
   boat that had turned back" — timer fixed so c08-21 gets 1.7 s); Nymeria
   points at the empty horizon; evening on the barge roof, Sira counts:
   "Two hundred and eleven." (c08-25); red sails already starting to turn
   (c08-26).

## Standing picture rules

- Photorealistic cinematic film stills, 16:9, picture fills the whole frame,
  no black bars, no text, no watermark.
- Characters must match the reference pictures in mythic-archive/ref/.
  Rhoynish people: olive/brown skin, dark curly or braided black hair.
- Clothes: coarse hand-woven wool, earth colours. No buttons, no lapels,
  no denim, no modern clothes, no modern hairstyles.
- Only Sira may hold the toy turtle. Only ONE mermaid carving (on the barge
  tiller) — say so explicitly when the barge reference is used.
- The golden cage is SQUARE.
- City river scenes drift to real places (Rome, Athens, Venice) and "dome in
  the fog" gave St Peter's: avoid domes/towers; a plain wall with no towers
  worked. Keep lamps out of frame ("warm light from below, no lamp visible")
  or specify an open clay saucer lamp with a bare flame — the tool adds
  glass lanterns otherwise.
- Text-only crowds can give modern jackets/trees or the Terracotta Army:
  use references for stone soldiers and boat crowds.
- Reference images come out at ~1376 px wide. Text-only images come out at
  2720 px. Upscale referenced shots to 2720 px (tools/sharpen_small.sh)
  BEFORE packing. Packing moves PNGs out of images/, so never pack early.
- After each batch: sharpen, pack (tools/pack_images.py NN), upload JPGs to
  Drive "Images", show the review sheet, then commit + push the whole
  mythic-archive folder to the private backup repo.

## Timing fixes still to apply in SHOTS.txt (before their batches)

Over 14 s: ctr-04, ctr-10, c17-29. (c04-21 at 15.2 s is a deliberate hold.)
Under 1.5 s: c01-07, c01-15, c02-07, c10-10, c10-28, c10-29, c11-26, c12-04,
c12-05, c12-19, c13-12, c13-23, c15-03, c15-04, c15-14, c16-29, c17-06, c17-16.
Then run tools/shots.py to refresh STORYBOARD.csv.

## Edit-phase notes (later chapters)

- c07-08: thicken fog behind the rowers (owner asked).
- c05-14: raise the water level.
- c08-07: tilt/roll the frame slightly (owner asked).
- c08-11: the lamp swings and goes out during the storm.
- c06-05: warm the white marble to match c06-04.
- c04-09: lift in the grade.
- s02-02: crop top 10%.
- Record Dav, mother, pirate king, Druselka and old man voices plus new
  narration; check character lines run together in nym-1, sira, garin audio.
- Recheck YouTube disclosure policy; no 4K tested yet.

## Open questions for the owner (do not block batches)

Redo c04-08 helmet? Redo c03-05 (plumed helmets)? Correct c02-03 (eight
rulers shown, story has six)? Sira at 12 older? Narrator pace? Thumbnail
A/B/C? Mouth timing in opening v2 (0:33, 1:07–1:15, 1:32)? Pronunciations
not yet approved.
