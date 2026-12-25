#!/usr/bin/env python3
"""Build the assembly EDL for Film 001 from SHOTS.txt + AUDIO.md + SCRIPT.md.

Run from the film folder:  python3 ../../tools/make_edl.py
(or from anywhere: it resolves paths relative to this file.)

Method (v1, audio-led):
  * Parse SCRIPT.md into a spoken-token stream (trailer + chapters 1-17),
    recording [no narration] / (pause) markers as token offsets.
  * Parse AUDIO.md clip bullets; each clip's opening quoted anchor locates
    its span in the stream (clips sorted by filename = film order).
  * Parse SHOTS.txt; each shot cue is located in the stream sequentially
    and assigned to the clip whose span contains the cue start.
  * Timeline: clips in film order at their measured MP3 durations
    (mutagen if available, else 64 kbps estimate), a silent 25 s title
    segment after the trailer, and GAP_DEFAULT-second gaps where a
    script silence marker falls on a clip boundary. Shots assigned to a
    clip share its window proportionally to their storyboard seconds.
  * cti-* shots form the title segment. c17-27..45 are post-film
    production-note pseudo-shots (end screen / hook / thumbnails /
    voices notes): excluded from the timeline, listed in the EDL with
    POSTFILM_EXCLUDED so they are not lost.

Outputs EDL.csv and ASSEMBLY.md in the film folder.
"""

import bisect
import csv
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.join(HERE, "..", "projects", "001-nymeria")
SHOTS_TXT = os.path.join(PROJ, "SHOTS.txt")
SCRIPT_MD = os.path.join(PROJ, "SCRIPT.md")
AUDIO_MD = os.path.join(PROJ, "AUDIO.md")
REGISTER = os.path.join(PROJ, "REGISTER.csv")
IMAGES = os.path.join(PROJ, "images")
AUDIO_DIR = os.path.join(PROJ, "audio")
EDL_OUT = os.path.join(PROJ, "EDL.csv")
ASSEMBLY_OUT = os.path.join(PROJ, "ASSEMBLY.md")

GAP_DEFAULT = 2.0          # seconds for a [no narration] beat on a clip boundary
POSTFILM_FROM = "c17-27"   # first post-film pseudo-shot


def tokens_of(text):
    text = text.replace("’", "'").replace("‘", "'")
    text = re.sub(r"\[no narration\]", " ", text, flags=re.I)
    text = text.replace("(book)", " ")
    return re.findall(r"[a-z0-9']+", text.lower())


def find_seq(hay, needle, start=0, end=None):
    """First index >= start where needle occurs in hay (as subsequence)."""
    if not needle:
        return None
    end = len(hay) if end is None else end
    first = needle[0]
    i = start
    while i < end:
        try:
            i = hay.index(first, i, end)
        except ValueError:
            return None
        if hay[i:i + len(needle)] == needle:
            return i
        i += 1
    return None


def parse_script():
    """Return (tokens, token_section, silences) from SCRIPT.md spoken lines."""
    tokens, sections, silences = [], [], []
    section = None
    with open(SCRIPT_MD, encoding="utf-8") as f:
        lines = f.read().splitlines()
    for raw in lines:
        line = raw.strip()
        if not line:
            continue
        if set(line) == {"_"} and len(line) >= 3:
            section = "post"
            continue
        if line.startswith("T. Trailer"):
            section = "trailer"
            continue
        if line.startswith("Title. Title sequence"):
            section = "title"
            continue
        m = re.match(r"^(\d{1,2})\.\s+[^.!?]{2,60}$", line)
        if m and 1 <= int(m.group(1)) <= 17:
            section = f"ch{int(m.group(1)):02d}"
            continue
        if section in (None, "title", "post"):
            continue
        if line.startswith("*") or line.startswith(">"):
            continue
        if line.lower() in ("[no narration]", "(pause)"):
            silences.append(len(tokens))
            continue
        dm = re.match(r'^[A-Z][A-Z ]+:\s*"(.*)"\s*(?:\(book\))?$', line)
        text = dm.group(1) if dm else re.sub(r"\(book\)\s*$", "", line)
        for tok in tokens_of(text):
            tokens.append(tok)
            sections.append(section)
    return tokens, sections, silences


def parse_audio_md():
    """Return clip dicts (file, speaker, anchor tokens) in filename order."""
    with open(AUDIO_MD, encoding="utf-8") as f:
        raw_lines = f.read().splitlines()
    entries, cur = [], None
    for line in raw_lines:
        if line.startswith("- a") and ".mp3" in line:
            if cur:
                entries.append(cur)
            cur = line.strip()
        elif cur:
            if line.startswith("Drive IDs:") or line.startswith("## "):
                entries.append(cur)
                cur = None
            elif line.startswith("- "):
                entries.append(cur)
                cur = None
            else:
                cur += " " + line.strip()
    if cur:
        entries.append(cur)

    clips = []
    seen = set()
    for entry in entries:
        fm = re.search(r"(a\d+-[\w-]+\.mp3)", entry)
        if not fm or fm.group(1) in seen:
            continue
        seen.add(fm.group(1))
        parts = entry.split("—")
        speaker = parts[1].strip() if len(parts) > 2 else "narrator"
        rest = "—".join(parts[2:]) if len(parts) > 2 else entry
        qm = re.search(r'"([^"]+)"', rest)
        anchor_text = qm.group(1) if qm else ""
        anchor_text = anchor_text.split("...")[0].split("…")[0]
        clips.append({
            "file": fm.group(1),
            "speaker": speaker,
            "anchor": tokens_of(anchor_text),
        })
    # A02 was documented as inline prose rather than bullets: recover its
    # clips from the A02 section (quoted anchors, plus four paraphrased
    # entries whose script openings are known).
    full = open(AUDIO_MD, encoding="utf-8").read()
    overrides = {
        "a02-04-ch02-narr.mp3": "Her name was Nymeria and she was the princess of Ny Sar",
        "a02-08-ch02-narr.mp3": "Think about how quiet it got",
        "a02-09-ch02-narr.mp3": "She looked round at her own captains",
        "a02-10-ch02-narr.mp3": "So she went home and she opened the armoury",
    }
    for path in sorted(glob.glob(os.path.join(AUDIO_DIR, "a02-*.mp3"))):
        name = os.path.basename(path)
        if name in seen:
            continue
        seen.add(name)
        idx = full.find(name[:6])  # prose uses short codes, e.g. "a02-01"
        seg = full[idx:idx + 260] if idx >= 0 else ""
        qm = re.search(r'"([^"]+)"', seg)
        anchor_text = overrides.get(name) or (qm.group(1).split("...")[0] if qm else "")
        speaker = "narrator"
        for suf, spk in (("-garin", "Garin"), ("-nymeria", "Nymeria"),
                         ("-sira", "Sira"), ("-dav", "Dav")):
            if suf in name:
                speaker = spk
        clips.append({"file": name, "speaker": speaker,
                      "anchor": tokens_of(anchor_text)})
    clips.sort(key=lambda c: c["file"])
    return clips


def mp3_duration(path):
    try:
        from mutagen.mp3 import MP3
        return float(MP3(path).info.length), False
    except Exception:
        return os.path.getsize(path) * 8 / 64000.0, True


def clip_chapter(name):
    m = re.search(r"-(trailer|ch(\d+))-", name)
    if not m:
        return "trailer"
    return "trailer" if m.group(1) == "trailer" else f"ch{int(m.group(2)):02d}"


def main():
    tokens, tok_sections, silences = parse_script()
    clips = parse_audio_md()

    # --- locate clip spans in the spoken stream ---
    cursor = 0
    unmatched_anchors = []
    for clip in clips:
        start = None
        anchor = clip["anchor"]
        for k in range(len(anchor), 0, -1):
            start = find_seq(tokens, anchor[:k], cursor)
            if start is not None:
                if k < len(anchor):
                    clip["anchor_shortened"] = True
                break
        if start is None:
            start = cursor
            unmatched_anchors.append(clip["file"])
            clip["anchor_unmatched"] = True
        clip["tok_start"] = start
        cursor = start + 1
    for i, clip in enumerate(clips):
        clip["tok_end"] = clips[i + 1]["tok_start"] if i + 1 < len(clips) else len(tokens)
        path = os.path.join(AUDIO_DIR, clip["file"])
        clip["seconds"], clip["est_duration"] = mp3_duration(path) if os.path.exists(path) else (0.0, True)
        clip["chapter"] = clip_chapter(clip["file"])
    starts = [c["tok_start"] for c in clips]

    # silence markers falling exactly on clip boundaries -> gap after that clip
    boundary_gaps = {}
    internal_silences = 0
    starts_set = set(starts)
    for off in silences:
        if off in starts_set:
            idx = starts.index(off) - 1
            if idx >= 0:
                boundary_gaps[idx] = boundary_gaps.get(idx, 0) + GAP_DEFAULT
        else:
            internal_silences += 1

    # --- parse shots ---
    shots = []
    for line in open(SHOTS_TXT, encoding="utf-8"):
        line = line.rstrip("\n")
        if not line.strip():
            continue
        sid, dur, cue = line.split("\t", 2)
        shots.append({"shot": sid, "storyboard": float(dur), "cue": cue})

    local_images = {os.path.basename(p)[4:-5] for p in glob.glob(os.path.join(IMAGES, "001-*.webp"))}
    local_images |= {os.path.basename(p)[4:-4] for p in glob.glob(os.path.join(IMAGES, "001-*.png"))}
    registered = set()
    with open(REGISTER, encoding="utf-8") as f:
        for row in csv.reader(f):
            if row and re.match(r"^(ctr|cti|c\d\d)-", row[0]):
                registered.add(row[0])

    def sid_num(sid):
        return int(sid.split("-")[1])

    film_shots, title_shots, postfilm_shots = [], [], []
    for s in shots:
        if s["shot"].startswith("cti-"):
            title_shots.append(s)
        elif s["shot"].startswith("c17-") and sid_num(s["shot"]) >= 27:
            postfilm_shots.append(s)
        else:
            film_shots.append(s)

    # --- locate film shot cues in the stream (sequential) ---
    cursor = 0
    est_shots = []
    for s in film_shots:
        cue = re.sub(r"^[A-Z][A-Z ]+:\s*", "", s["cue"])
        ctoks = tokens_of(cue)
        pos, used = None, 0
        for k in (len(ctoks), 8, 6, 4, 3):
            if k <= 0:
                continue
            pos = find_seq(tokens, ctoks[:k], cursor)
            if pos is not None:
                used = k
                break
        s["tok_start"] = pos if pos is not None else cursor
        s["tok_len"] = len(ctoks)
        s["estimated"] = pos is None or used < len(ctoks)
        if s["estimated"]:
            est_shots.append(s["shot"])
        if pos is not None:
            cursor = pos + 1
        ci = bisect.bisect_right(starts, s["tok_start"]) - 1
        s["clip_idx"] = max(ci, 0)
        s["spans"] = (s["tok_start"] + len(ctoks)) > clips[s["clip_idx"]]["tok_end"]

    # --- timeline ---
    rows = []
    clip_rows = []
    clip_cursor = 0.0
    timeline = {}   # clip_idx -> (in, out)
    title_in = None

    def emit_shot(s, t_in, t_out, clip_label, speaker, flags):
        rows.append({
            "shot": s["shot"],
            "segment": s["shot"].split("-")[0],
            "storyboard_s": f"{s['storyboard']:.1f}",
            "assigned_s": f"{t_out - t_in:.2f}",
            "clip": clip_label,
            "speaker": speaker,
            "timeline_in": f"{t_in:.2f}",
            "timeline_out": f"{t_out:.2f}",
            "image_local": "yes" if s["shot"] in local_images else "DRIVE_ONLY",
            "flags": flags,
        })

    shots_by_clip = {}
    for s in film_shots:
        shots_by_clip.setdefault(s["clip_idx"], []).append(s)

    clips_without_shots = []
    for idx, clip in enumerate(clips):
        gap = boundary_gaps.get(idx, 0.0)
        window = clip["seconds"] + gap
        t_in = clip_cursor
        t_out = t_in + window
        timeline[idx] = (t_in, t_out)
        clip_rows.append({
            "clip": clip["file"], "speaker": clip["speaker"],
            "start": f"{t_in:.2f}", "seconds": f"{clip['seconds']:.2f}",
            "gap_after": f"{gap:.1f}", "window_out": f"{t_out:.2f}",
        })
        assigned = shots_by_clip.get(idx, [])
        if not assigned:
            clips_without_shots.append(clip["file"])
        total_w = sum(s["storyboard"] for s in assigned) or 1.0
        t = t_in
        for s in assigned:
            dur = window * s["storyboard"] / total_w
            flags = []
            if s["shot"] not in local_images:
                flags.append("DRIVE_ONLY")
            if s["shot"] not in registered:
                flags.append("NO_REGISTER")
            if s.get("estimated"):
                flags.append("ESTIMATED_CUE")
            if s.get("spans"):
                flags.append("SPANS_CLIP")
            if gap and s is assigned[-1]:
                flags.append("SILENCE_GAP_AFTER")
            emit_shot(s, t, t + dur, clip["file"], clip["speaker"], ";".join(flags))
            t += dur
        clip_cursor = t_out
        # title segment goes right after the trailer clips (a01-04...)
        if clip["file"] == "a01-04-trailer-narr.mp3" and title_shots:
            title_in = clip_cursor
            for s in title_shots:
                flags = []
                if s["shot"] not in local_images:
                    flags.append("DRIVE_ONLY")
                flags.append("TITLE_SILENT")
                emit_shot(s, clip_cursor, clip_cursor + s["storyboard"],
                          "TITLE_SILENT", "", ";".join(flags))
                clip_cursor += s["storyboard"]

    total_runtime = clip_cursor
    for s in postfilm_shots:
        flags = ["POSTFILM_EXCLUDED"]
        if s["shot"] not in local_images:
            flags.append("DRIVE_ONLY")
        rows.append({
            "shot": s["shot"], "segment": s["shot"].split("-")[0],
            "storyboard_s": f"{s['storyboard']:.1f}", "assigned_s": "",
            "clip": "POSTFILM", "speaker": "", "timeline_in": "", "timeline_out": "",
            "image_local": "yes" if s["shot"] in local_images else "DRIVE_ONLY",
            "flags": ";".join(flags),
        })

    with open(EDL_OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    clips_out = os.path.join(os.path.dirname(EDL_OUT), "CLIPS.csv")
    with open(clips_out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(clip_rows[0].keys()))
        w.writeheader()
        w.writerows(clip_rows)

    # --- ASSEMBLY.md summary ---
    def fmt(t):
        return f"{int(t // 60)}:{int(t % 60):02d}"

    seg_order = ["ctr", "cti"] + [f"c{i:02d}" for i in range(1, 18)]
    seg_stats = {}
    for r in rows:
        if not r["assigned_s"]:
            continue  # post-film pseudo-shots: excluded from the table
        seg = r["segment"]
        st = seg_stats.setdefault(seg, {"shots": 0, "storyboard": 0.0, "timeline": 0.0})
        st["shots"] += 1
        st["storyboard"] += float(r["storyboard_s"])
        if r["assigned_s"]:
            st["timeline"] += float(r["assigned_s"])
    clip_stats = {}
    for c in clips:
        st = clip_stats.setdefault(c["chapter"], {"clips": 0, "seconds": 0.0})
        st["clips"] += 1
        st["seconds"] += c["seconds"]

    lines = [
        "# Film 001 — assembly EDL summary (v1, audio-led)",
        "",
        f"Generated by `production/tools/make_edl.py`. Runtime (audio-led): "
        f"**{fmt(total_runtime)}** ({total_runtime:.1f} s) vs storyboard estimate "
        f"{fmt(sum(s['storyboard'] for s in shots))} for all 490 listed shots.",
        "",
        f"- Film shots on timeline: {len(film_shots)} (+ {len(title_shots)} title shots)",
        f"- Post-film pseudo-shots excluded: {len(postfilm_shots)} "
        f"({postfilm_shots[0]['shot']}..{postfilm_shots[-1]['shot']} — end-screen/hook/"
        f"thumbnail/voices production notes, not film shots)",
        f"- Audio clips: {len(clips)} "
        f"({fmt(sum(c['seconds'] for c in clips))} of speech)",
        f"- Local images: {len(local_images)} of 490 shots; "
        f"{sum(1 for s in shots if s['shot'] not in local_images)} shots are "
        f"Drive-only and must be downloaded before render (flagged DRIVE_ONLY in EDL.csv).",
        f"- Boundary silence gaps inserted: {len(boundary_gaps)} x {GAP_DEFAULT:.1f} s; "
        f"internal [no narration] beats inside combined clips: {internal_silences} "
        f"(insert edit gaps at those sentence boundaries: ch16 a16-04, ch17 a17-06/07/08).",
        f"- Clips with no shot assigned: {len(clips_without_shots)} "
        f"({', '.join(clips_without_shots) if clips_without_shots else 'none'})",
        "- For clips with no shot: hold the previous shot's frame across "
        "them in the render (short dialogue beats whose shot cue starts "
        "in the preceding clip).",
        f"- Shot cues matched by shortened anchor: {len(est_shots)} "
        f"({', '.join(est_shots[:20])}{'...' if len(est_shots) > 20 else ''})",
        f"- Clip anchors unmatched: {len(unmatched_anchors)} "
        f"({', '.join(unmatched_anchors) if unmatched_anchors else 'none'})",
        "",
        "## Per-segment timing",
        "",
        "| segment | shots | clips | audio (s) | storyboard (s) | timeline (s) |",
        "|---|---|---|---|---|---|",
    ]
    for seg in seg_order:
        if seg not in seg_stats:
            continue
        ch = "trailer" if seg == "ctr" else ("title" if seg == "cti" else "ch" + seg[1:])
        cs = clip_stats.get(ch, {"clips": 0, "seconds": 0.0})
        st = seg_stats[seg]
        lines.append(
            f"| {seg} | {st['shots']} | {cs['clips']} | {cs['seconds']:.1f} | "
            f"{st['storyboard']:.1f} | {st['timeline']:.1f} |"
        )
    lines += [
        "",
        "## Notes for the edit",
        "",
        "- Boneway sentence (ch15) assembles from fragments in this order: "
        "a15-05a -> a15-05b1a -> a15-05b1b-he -> a15-05b1c-herhusband -> "
        "a15-05b2 -> a15-06 (see EDL clip spans; edit as one continuous line).",
        "- Title segment (cti-01..03) is silent music/25 s per SCRIPT.md; "
        "no narration clips exist for it.",
        "- c17-27..33 end-screen text was never recorded (optional pickup "
        "if an end-screen voiceover is wanted); c17-34..45 are production "
        "notes only. All 19 are excluded from the timeline above.",
        "- Shot pacing is audio-led v1: shots share their clip window by "
        "storyboard-second weights. Expect to add holds/slow zooms where "
        "the storyboard durations exceed the recorded delivery.",
        "- Next steps: (1) download the Drive-only images, (2) spot-check "
        "ESTIMATED_CUE / SPANS_CLIP rows against the script, (3) generate "
        "the HyperFrames composition from EDL.csv and render a preview.",
        "",
    ]
    with open(ASSEMBLY_OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"EDL rows: {len(rows)} (film {len(film_shots)} + title {len(title_shots)} "
          f"+ postfilm {len(postfilm_shots)})")
    print(f"runtime {fmt(total_runtime)} ({total_runtime:.1f}s); "
          f"audio {fmt(sum(c['seconds'] for c in clips))}; "
          f"boundary gaps {len(boundary_gaps)}, internal silences {internal_silences}")
    print(f"unmatched anchors: {len(unmatched_anchors)}; estimated cues: {len(est_shots)}; "
          f"clips without shots: {len(clips_without_shots)}")
    if clips_without_shots:
        print("  no-shot clips:", ", ".join(clips_without_shots))
    print(f"wrote {EDL_OUT} and {ASSEMBLY_OUT}")


if __name__ == "__main__":
    sys.exit(main())
