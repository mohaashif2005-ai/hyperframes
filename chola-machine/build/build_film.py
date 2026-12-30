#!/usr/bin/env python3
"""Build HyperFrames segment compositions for The Chola Machine from SCRIPT_CH*.md tables.

Template-driven: each script row's Visual Cue type determines layout
(CHAPTER CARD / TEXT / DATA VIZ / MAP / DOC / DOUBLE TAP / plate+caption).
Timing comes from the script retime (145 wpm); optional per-segment scale
factors (timings.json) rescale scenes to measured VO durations.
Usage: python3 build_film.py [seg0|seg1|seg2|seg3|seg4 ...]  (default all)
"""
import os, sys, re, json, glob, html as H

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)                       # chola-machine/
sys.path.insert(0, os.path.join(ROOT, "..", "tamil-channel-styles"))
from hfbuild.common import Page                    # proven contract (silent film: bed added in post)

# ---------- image index: num -> assets/images-relative path ----------
IMGIDX = {}
for p in sorted(glob.glob(os.path.join(ROOT, "images", "batch-*", "*.jpg"))):
    m = re.match(r"img(\d+)_", os.path.basename(p))
    if m:
        IMGIDX[int(m.group(1))] = os.path.relpath(p, os.path.join(ROOT, "images"))
assert len(IMGIDX) >= 59, f"only {len(IMGIDX)} plates indexed"

# ---------- script parsing ----------
def parse_rows(fname):
    rows = []
    for line in open(os.path.join(ROOT, fname), encoding="utf-8"):
        if not line.startswith("| "):
            continue
        c = [x.strip() for x in line.split("|")]
        if len(c) < 8 or not re.match(r"^\d+:\d\d–\d+:\d\d$", c[1]):
            continue
        a, b = c[1].split("–")
        to_s = lambda x: int(x.split(":")[0]) * 60 + int(x.split(":")[1])
        rows.append(dict(start=to_s(a), end=to_s(b), vo=c[2], on=c[3], cue=c[4]))
    return rows

def clean(t):
    t = re.sub(r"<[^>]+>", " ", t)
    t = t.replace("`", "")
    return re.sub(r"\s+", " ", H.unescape(t)).strip().strip('"')

KB_CYCLE = ["push", "pull", "pushL", "drift", "punch", "pushR", "still"]

CSS = """
.vig{position:absolute;inset:0;background:radial-gradient(ellipse at center,transparent 55%,rgba(2,6,10,.55) 100%);z-index:3}
.grad{position:absolute;left:0;right:0;bottom:0;height:340px;background:linear-gradient(180deg,transparent,rgba(3,5,9,.82) 78%);z-index:3}
.cap{position:absolute;left:120px;right:120px;bottom:64px;z-index:6;color:#E8DCC8;font-size:41px;font-weight:500;line-height:1.28;text-shadow:0 2px 18px #000,0 0 6px #000}
.cap b{color:#C4A574;font-weight:700}
.aitag{position:absolute;right:36px;top:30px;z-index:7;font-size:19px;letter-spacing:3px;color:#E8DCC8;opacity:.55}
.stamp{display:inline-block;border:3px solid #B42318;color:#e0584a;padding:10px 26px;font-weight:900;letter-spacing:6px;font-size:34px;background:rgba(10,4,4,.55)}
.bigcard{position:absolute;left:0;width:1920px;top:38%;text-align:center;z-index:6;color:#E8DCC8;font-size:104px;font-weight:900;letter-spacing:4px;text-shadow:0 6px 40px #000}
.subcard{position:absolute;left:0;width:1920px;top:56%;text-align:center;z-index:6;color:#C4A574;font-size:40px;font-weight:700;letter-spacing:10px;text-shadow:0 3px 20px #000}
.slam{position:absolute;left:80px;width:1760px;top:40%;text-align:center;z-index:6;color:#E8DCC8;font-size:118px;font-weight:900;line-height:1.18;letter-spacing:2px;text-shadow:0 6px 44px #000}
.numgiant{position:absolute;left:0;width:1920px;top:30%;text-align:center;z-index:6;color:#E8DCC8;font-size:190px;font-weight:900;text-shadow:0 8px 50px #000}
.numlab{position:absolute;left:0;width:1920px;top:56%;text-align:center;z-index:6;color:#C4A574;font-size:44px;font-weight:700;letter-spacing:6px;text-shadow:0 3px 22px #000}
.docpanel{position:absolute;right:110px;top:190px;width:640px;z-index:6;background:#E8DCC8;color:#141210;border-radius:6px;padding:44px 48px;box-shadow:0 30px 80px rgba(0,0,0,.7)}
.docpanel .dt{font-size:30px;font-weight:900;letter-spacing:4px;color:#B42318}
.docpanel .db{font-size:36px;font-weight:500;line-height:1.45;margin-top:18px}
.dtframe{position:absolute;right:96px;bottom:190px;width:620px;height:350px;z-index:6;border:4px solid #C4A574;overflow:hidden;box-shadow:0 24px 70px rgba(0,0,0,.75)}
.dtframe img{position:absolute;left:-5%;top:-5%;width:110%;height:110%;object-fit:cover}
.dttag{position:absolute;right:96px;bottom:556px;z-index:7;background:#B42318;color:#fff;font-size:24px;font-weight:900;letter-spacing:3px;padding:8px 18px}
.tcard{position:absolute;left:0;width:1920px;text-align:center;z-index:6;color:#E8DCC8;font-size:64px;font-weight:900;letter-spacing:5px;text-shadow:0 5px 34px #000}
.tcard .n{color:#C4A574}
.lb{position:absolute;left:0;width:1920px;background:#000;z-index:30}
"""

def svg_overlay(kind):
    W = 'style="position:absolute;inset:0;z-index:5" viewBox="0 0 1920 1080"'
    if kind == "strata":
        bars = "".join(f'<rect x="240" y="{300+i*95}" width="700" height="80" fill="hsl({38-i*6},42%,{52-i*8}%)" opacity=".88"/>' for i in range(5))
        return f'<svg {W}>{bars}<line id="svgl" x1="590" y1="180" x2="590" y2="820" stroke="#B42318" stroke-width="8"/><circle cx="590" cy="180" r="16" fill="#B42318"/></svg>'
    if kind == "grid":
        lines = "".join(f'<line x1="{240+i*150}" y1="170" x2="{240+i*150}" y2="780" stroke="#C4A574" stroke-width="3" opacity=".75"/>' for i in range(10))
        lines += "".join(f'<line x1="240" y1="{170+i*122}" x2="1590" y2="{170+i*122}" stroke="#C4A574" stroke-width="3" opacity=".75"/>' for i in range(6))
        return f'<svg {W}>{lines}</svg>'
    if kind == "monsoon":
        return (f'<svg {W}>'
                '<path d="M300,820 C700,640 1180,430 1640,300" fill="none" stroke="#7fd4ff" stroke-width="14" opacity=".8"/>'
                '<path d="M1640,300 l-70,8 34,58 z" fill="#7fd4ff"/>'
                '<path d="M1640,820 C1200,660 760,470 320,340" fill="none" stroke="#ffd98a" stroke-width="14" opacity=".8"/>'
                '<path d="M320,340 l72,-6 -36,-58 z" fill="#ffd98a"/></svg>')
    if kind == "route":
        return (f'<svg {W}><polyline points="330,800 700,640 1080,500 1520,330" fill="none" stroke="#C4A574" stroke-width="10" stroke-dasharray="26 18"/>'
                '<circle cx="330" cy="800" r="20" fill="#B42318"/><circle cx="1520" cy="330" r="20" fill="#B42318"/><circle cx="1080" cy="500" r="15" fill="#E8DCC8"/></svg>')
    if kind == "straits":
        return (f'<svg {W}><path d="M500,1080 L860,420 L980,420 L780,1080 Z" fill="#C4A574" opacity=".35"/>'
                '<path d="M1420,1080 L1060,420 L1180,420 L1640,1080 Z" fill="#C4A574" opacity=".35"/></svg>')
    return ""

def map_kind(row):
    s = (row["cue"] + row["on"]).lower()
    if "strata" in s or "bore" in s: return "strata"
    if "grid" in s or "survey" in s: return "grid"
    if "monsoon" in s or "wind" in s: return "monsoon"
    if "choke" in s or "strait" in s: return "straits"
    return "route"

def imgs_of(cue):
    return [int(x) for x in re.findall(r"img(\d+)", cue)]

def build_segment(name, rows, scale=1.0, letterbox=False):
    g0 = rows[0]["start"]
    dur = (rows[-1]["end"] - g0) * scale
    p = Page(name, f"The Chola Machine — {name}", 1920, 1080, dur, "#05080d", "silent.wav", 0.0)
    sid_i = 0
    def local(t): return (t - g0) * scale
    for ri, row in enumerate(rows):
        st, en = local(row["start"]), local(row["end"])
        d = max(0.6, en - st)
        cue, on = row["cue"], clean(row["on"])
        nums = imgs_of(cue)
        typ = cue.upper()
        is_music = "(music only)" in row["vo"]
        # montage split: >=3 plates -> equal sub-scenes
        if len(nums) >= 3 and not is_music:
            sub = d / len(nums)
            for k, n in enumerate(nums):
                sid = f"s{sid_i}"; sid_i += 1
                inner = '<div class="vig"></div><div class="grad"></div><div class="aitag">AI-ILLUSTRATIVE</div>'
                if k == 0 and on:
                    inner += f'<div class="cap" id="{sid}-cap">{H.escape(on)}</div>'
                p.scene(sid, st + k * sub, sub, img=IMGIDX[n], kb=KB_CYCLE[(ri + k) % len(KB_CYCLE)], fade=0.25, inner=inner)
            continue
        img = IMGIDX[nums[0]] if nums else IMGIDX[1]
        kb = KB_CYCLE[ri % len(KB_CYCLE)]
        sid = f"s{sid_i}"; sid_i += 1
        inner = '<div class="vig"></div>'
        anims = []
        if is_music:
            # Title Sequence: four staggered cards over dusk plate
            parts = [x.strip() for x in on.replace("TITLE SEQUENCE:", "").split("·")]
            inner += '<div class="grad"></div>'
            for k, part in enumerate(parts[:5]):
                m = re.match(r"(\d+)\s+(.*)", part)
                txt = f'<span class="n">{m.group(1)}</span> {H.escape(m.group(2))}' if m else H.escape(part)
                inner += f'<div class="tcard" id="{sid}-t{k}" style="top:{30 + k * 13}%">{txt}</div>'
                anims.append((f"#{sid}-t{k}", 0.35 + k * 0.55))
            p.scene(sid, st, d, img=img, kb="pull", fade=0.4, inner=inner)
            for sel, at in anims:
                p.anim(sel, {"opacity": 0, "y": 40, "scale": 0.94}, {"opacity": 1, "y": 0, "scale": 1, "duration": 0.6, "ease": "power3.out"}, st + at)
        elif "[CHAPTER CARD]" in typ:
            m = re.search(r"CHAPTER\s*(\d+)", on, re.I)
            chap = f"CHAPTER {m.group(1)}" if m else "CHAPTER"
            title = re.sub(r"^CHAPTER\s*\d+\s*·\s*", "", on, flags=re.I)
            inner += (f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(3,5,9,.35),rgba(3,5,9,.72));z-index:4"></div>'
                      f'<div id="{sid}-stamp" class="stamp" style="position:absolute;left:120px;top:96px;z-index:6">{chap}</div>'
                      f'<div class="bigcard" id="{sid}-t">{H.escape(title)}</div>'
                      f'<div class="aitag">AI-ILLUSTRATIVE</div>')
            p.scene(sid, st, d, img=img, kb="push", fade=0.3, inner=inner)
            p.anim(f"#{sid}-t", {"opacity": 0, "y": 46, "scale": 0.96}, {"opacity": 1, "y": 0, "scale": 1, "duration": 0.7, "ease": "power3.out"}, st + 0.15)
            p.anim(f"#{sid}-stamp", {"opacity": 0, "scale": 1.25}, {"opacity": 1, "scale": 1, "duration": 0.45, "ease": "power4.out"}, st + 0.05)
        elif "[TEXT]" in typ:
            inner += f'<div class="slam" id="{sid}-t">{H.escape(on)}</div><div class="aitag">AI-ILLUSTRATIVE</div>'
            p.scene(sid, st, d, img=img, kb=kb, fade=0.3, inner=inner)
            p.anim(f"#{sid}-t", {"opacity": 0, "scale": 1.18}, {"opacity": 1, "scale": 1, "duration": 0.5, "ease": "power4.out"}, st + 0.1)
        elif "[DATA VIZ]" in typ or "[DOUBLE TAP VISUAL]" in typ:
            parts = [x.strip() for x in on.replace("TITLE SEQUENCE:", "").split("·")]
            giant = parts[0] if parts and re.search(r"\d", parts[0]) and len(parts[0]) <= 26 else on
            lab = parts[1] if len(parts) > 1 else ""
            fs = 190 if len(giant) <= 14 else (140 if len(giant) <= 22 else 96)
            inner += (f'<div style="position:absolute;inset:0;background:rgba(3,5,9,.45);z-index:4"></div>'
                      f'<div class="numgiant" id="{sid}-n" style="font-size:{fs}px">{H.escape(giant)}</div>'
                      + (f'<div class="numlab" id="{sid}-l">{H.escape(lab)}</div>' if lab else "")
                      + '<div class="aitag">AI-ILLUSTRATIVE</div>')
            if "[DOUBLE TAP" in typ and len(nums) > 1:
                inner += f'<div class="dttag">IN PLAIN WORDS</div><div class="dtframe"><img src="assets/images/{IMGIDX[nums[1]]}" alt=""/></div>'
            p.scene(sid, st, d, img=img, kb=kb, fade=0.3, inner=inner)
            p.anim(f"#{sid}-n", {"opacity": 0, "scale": 1.3}, {"opacity": 1, "scale": 1, "duration": 0.55, "ease": "power3.out"}, st + 0.12)
            if lab: p.anim(f"#{sid}-l", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0, "duration": 0.5}, st + 0.4)
        elif "[MAP]" in typ:
            inner += (f'<div style="position:absolute;inset:0;background:rgba(3,5,9,.38);z-index:4"></div>'
                      + svg_overlay(map_kind(row))
                      + f'<div class="cap" id="{sid}-cap"><b>{H.escape(on)}</b></div><div class="aitag">AI-ILLUSTRATIVE</div>')
            p.scene(sid, st, d, img=img, kb="still", fade=0.35, inner=inner)
        elif "[DOC/ARTICLE]" in typ:
            inner += (f'<div class="docpanel" id="{sid}-doc"><div class="dt">FROM THE RECORD</div><div class="db">{H.escape(on)}</div></div>'
                      '<div class="aitag">AI-ILLUSTRATIVE</div>')
            p.scene(sid, st, d, img=img, kb=kb, fade=0.3, inner=inner)
            p.anim(f"#{sid}-doc", {"opacity": 0, "x": 60, "rotate": 1.5}, {"opacity": 1, "x": 0, "rotate": 0, "duration": 0.6, "ease": "power3.out"}, st + 0.2)
        else:  # plate + caption (default)
            inner += '<div class="grad"></div>'
            if on:
                inner += f'<div class="cap" id="{sid}-cap">{H.escape(on)}</div>'
            inner += '<div class="aitag">AI-ILLUSTRATIVE</div>'
            if "[DOUBLE TAP" in typ:
                second = IMGIDX[nums[1]] if len(nums) > 1 else img
                inner += f'<div class="dttag">IN PLAIN WORDS</div><div class="dtframe"><img src="assets/images/{second}" alt=""/></div>'
            p.scene(sid, st, d, img=img, kb=kb, fade=0.35, inner=inner)
            if on:
                p.anim(f"#{sid}-cap", {"opacity": 0, "y": 24}, {"opacity": 1, "y": 0, "duration": 0.55, "ease": "power2.out"}, st + 0.25)
    if letterbox:
        p.overlay("lb", 0, dur, '<div class="lb" style="top:0;height:96px"></div><div class="lb" style="bottom:0;height:96px"></div>', track=40)
    return p

def main():
    timings = {}
    tj = os.path.join(HERE, "timings.json")
    if os.path.exists(tj):
        timings = json.load(open(tj))
    ch1 = parse_rows("SCRIPT_CH01.md")
    segs = {
        "seg0_coldopen": (ch1[:6], True),
        "seg1_ch1": (ch1[6:], False),
        "seg2_ch2": (parse_rows("SCRIPT_CH02.md"), False),
        "seg3_ch3": (parse_rows("SCRIPT_CH03.md"), False),
        "seg4_ch4": (parse_rows("SCRIPT_CH04.md"), True),
    }
    only = sys.argv[1:]
    for name, (rows, lb) in segs.items():
        if only and name not in only:
            continue
        scale = float(timings.get(name, 1.0))
        page = build_segment(name, rows, scale, lb)
        out = os.path.join(HERE, name + ".html")
        extra = CSS + ("\n.aitag{top:118px}.cap{bottom:128px}.dtframe{bottom:256px}.dttag{bottom:622px}\n" if lb else "")
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(page.render(extra))
        print(f"wrote {name}.html  {page.w}x{page.h} {page.dur:.1f}s  scenes~{len(page.html)} scale={scale}")

if __name__ == "__main__":
    main()
