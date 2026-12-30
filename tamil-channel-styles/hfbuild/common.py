"""Shared helpers for generating the 16 HyperFrames style compositions.

Every generated file is a standalone composition (root id "main") with one
paused GSAP timeline. Scenes are .clip elements; all motion tweens target
children inside the scenes (never the .clip itself, never display/visibility).
"""
import json

FONT_FACE = """
@font-face{font-family:'Noto Sans Tamil';src:url('assets/fonts/NotoSansTamil-400.woff2') format('woff2');font-weight:400;font-style:normal;font-display:block}
@font-face{font-family:'Noto Sans Tamil';src:url('assets/fonts/NotoSansTamil-500.woff2') format('woff2');font-weight:500;font-style:normal;font-display:block}
@font-face{font-family:'Noto Sans Tamil';src:url('assets/fonts/NotoSansTamil-700.woff2') format('woff2');font-weight:700;font-style:normal;font-display:block}
@font-face{font-family:'Noto Sans Tamil';src:url('assets/fonts/NotoSansTamil-900.woff2') format('woff2');font-weight:900;font-style:normal;font-display:block}
"""

TA = "'Noto Sans Tamil',Inter,sans-serif"
SERIF_TA = "'EB Garamond','Noto Sans Tamil',serif"
MONO = "'JetBrains Mono',monospace"

def J(obj):
    return json.dumps(obj, ensure_ascii=False)

def A(sel, frm, to, at, dur, ease="power2.out"):
    return f"tl.fromTo({J(sel)},{J(frm)},{J(to)},duration:{dur},ease:{J(ease)},at:{at});" if False else \
        f'tl.fromTo("{sel}",{J(frm)},{J({**to, "duration": dur, "ease": ease})},{at});'

def SET(sel, vars_, at=0):
    return f'tl.set("{sel}",{J(vars_)},{at});'

KB = {
    # preset: (from_vars, to_vars) applied to the <img class=bgimg>
    "push":   ({"scale": 1.07, "xPercent": 0, "yPercent": 0}, {"scale": 1.20, "xPercent": 0, "yPercent": 0}),
    "pull":   ({"scale": 1.24, "xPercent": 0, "yPercent": 0}, {"scale": 1.08, "xPercent": 0, "yPercent": 0}),
    "pushL":  ({"scale": 1.18, "xPercent": 1.5, "yPercent": 0}, {"scale": 1.26, "xPercent": -1.5, "yPercent": 0}),
    "pushR":  ({"scale": 1.18, "xPercent": -1.5, "yPercent": 0}, {"scale": 1.26, "xPercent": 1.5, "yPercent": 0}),
    "drift":  ({"scale": 1.16, "xPercent": -2, "yPercent": 1}, {"scale": 1.16, "xPercent": 2, "yPercent": -1}),
    "still":  ({"scale": 1.06, "xPercent": 0, "yPercent": 0}, {"scale": 1.09, "xPercent": 0, "yPercent": 0}),
    "punch":  ({"scale": 1.02, "xPercent": 0, "yPercent": 0}, {"scale": 1.16, "xPercent": 0, "yPercent": 0}),
    "dolly":  ({"scale": 1.34, "xPercent": 0, "yPercent": 0}, {"scale": 1.10, "xPercent": 0, "yPercent": 0}),
}

class Page:
    def __init__(self, slug, title, w, h, dur, bg, audio, volume=0.8):
        self.slug, self.title = slug, title
        self.w, self.h, self.dur = w, h, dur
        self.bg, self.audio, self.volume = bg, audio, volume
        self.css = []
        self.html = []
        self.js = []
        self.track = 0

    def next_track(self):
        t = self.track
        self.track += 1
        return t

    def scene(self, sid, start, dur, inner="", kb=None, img=None, fade=0.35,
              fade_out=True, track=None, extra_cls="", bgcss=None, img_cls="", img_style=""):
        """A full-frame scene clip. If img given, a Ken-Burns <img> fills it.
        Motion targets the inner fade layer / img, never the clip itself."""
        tr = self.next_track() if track is None else track
        end = start + dur
        img_html = ""
        if img:
            img_html = (f'<img id="{sid}-img" class="bgimg {img_cls}" src="assets/images/{img}" '
                        f'alt="" style="{img_style}"/>')
        bg_style = (bgcss if ":" in bgcss else f"background:{bgcss};") if bgcss else ""
        self.html.append(
            f'<div id="{sid}" class="clip scene {extra_cls}" data-start="{start}" '
            f'data-duration="{round(dur,3)}" data-track-index="{tr}" '
            f'style="position:absolute;inset:0;overflow:hidden;{bg_style}z-index:{tr+1}">'
            f'<div id="{sid}-fade" style="position:absolute;inset:0">{img_html}{inner}</div></div>')
        if kb and img:
            f, t = KB[kb]
            t2 = dict(t); t2["duration"] = max(0.1, dur - 0.05); t2["ease"] = "none"
            self.js.append(f'tl.fromTo("#{sid}-img",{J(f)},{J(t2)},{start});')
        if fade is not None and fade > 0:
            self.js.append(SET(f"#{sid}-fade", {"opacity": 1}, start))
            self.js.append(A(f"#{sid}-fade", {"opacity": 0}, {"opacity": 1}, start, fade, "power1.out"))
            if fade_out:
                self.js.append(A(f"#{sid}-fade", {"opacity": 1}, {"opacity": 0},
                                 round(end - fade, 3), fade, "power1.in"))
        return sid

    def overlay(self, oid, start, dur, inner="", track=None):
        tr = self.next_track() if track is None else track
        self.html.append(
            f'<div id="{oid}" class="clip" data-start="{start}" '
            f'data-duration="{round(dur,3)}" data-track-index="{tr}" '
            f'style="position:absolute;inset:0;overflow:hidden;z-index:{tr+1};pointer-events:none">{inner}</div>')
        return oid

    def anim(self, sel, frm, to, at, dur=None, ease="power2.out"):
        to = dict(to)
        if dur is None:
            dur = to.pop("duration", 0.5)
            ease = to.pop("ease", ease)
        self.js.append(A(sel, frm, to, at, dur, ease))

    def set(self, sel, vars_, at=0):
        self.js.append(SET(sel, vars_, at))

    def render(self, css_extra=""):
        body_css = f"""
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{margin:0;width:{self.w}px;height:{self.h}px;overflow:hidden;background:{self.bg};font-family:{TA}}}
#root{{position:absolute;inset:0;overflow:hidden}}
.scene{{background:#000}}
.bgimg{{position:absolute;left:-5%;top:-5%;width:110%;height:110%;object-fit:cover}}
.ta{{font-family:{TA}}}
.serifta{{font-family:{SERIF_TA}}}
.mono{{font-family:{MONO}}}
"""
        js_block = "\n".join(self.js)
        return f"""<!doctype html>
<html lang="ta">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width={self.w}, height={self.h}"/>
<title>{self.title}</title>
<script src="assets/vendor/gsap.min.js"></script>
<style>{FONT_FACE}{body_css}{css_extra}</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{self.dur}" data-width="{self.w}" data-height="{self.h}">
<audio id="music" class="clip" src="assets/audio/{self.audio}" data-start="0" data-duration="{self.dur}" data-track-index="20" data-volume="{self.volume}"></audio>
{''.join(self.html)}
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{paused: true}});
{js_block}
window.__timelines["main"] = tl;
</script>
</body>
</html>
"""

IMG = dict(
    village="01_night_village.jpg", comet="02_comet_sea.jpg", throne="03_empty_throne.jpg",
    elephant="04_elephant_hall.jpg", horse="05_horse_street.jpg", men="06_three_men.jpg",
    manuscript="07_manuscript.jpg", drum="08_broken_drum.jpg", warrior="09_slain_warrior.jpg",
    sage="10_old_sage.jpg",
    comet_s="sepia_comet.jpg", sage_s="sepia_sage.jpg", village_s="sepia_village.jpg",
    throne_s="sepia_throne.jpg",
)
