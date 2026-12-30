"""Styles 09-12: beat-cut montage, kinetic type, motion graphic, 3D gallery."""
from .common import Page, IMG, TA, SERIF_TA, MONO

def s09():
    p = Page("09_beat_cut_montage", "09 · Beat-Cut Montage — காலப் பயணம்",
             1920, 1080, 14, "#e4572e", "pulse.wav", 0.85)
    css = """
    .b9-word{position:absolute;left:0;width:1920px;text-align:center;font-weight:900;z-index:10;
      text-shadow:0 10px 40px rgba(0,0,0,.65)}
    .b9-maskword{font-weight:900;line-height:1;color:transparent;
      -webkit-background-clip:text;background-clip:text;background-size:cover;background-position:center;
      filter:drop-shadow(0 14px 34px rgba(0,0,0,.55))}
    .b9-tile{position:absolute;overflow:hidden;border:4px solid #0a0a0a}
    .b9-tile img{width:100%;height:100%;object-fit:cover;display:block}
    """
    # hard-cut flashes (no fades) on the beat: 8 images x ~0.85s
    seq = [IMG["manuscript"], IMG["comet"], IMG["men"], IMG["elephant"],
           IMG["drum"], IMG["warrior"], IMG["horse"], IMG["sage"]]
    t = 0.0
    for i, im in enumerate(seq):
        p.scene(f"b9f{i}", round(t, 2), 0.85, img=im, kb="punch", fade=None)
        t += 0.85
    # big word slams over held images
    # வானம் over the night village
    p.scene("b9w1", 6.8, 1.9, img=IMG["village"], kb="punch", fade=None,
            inner='<div id="b9w1-t" class="b9-word ta" style="top:360px;font-size:230px;color:#f3ead8">வானம்</div>')
    p.anim("#b9w1-t", {"opacity": 0, "scale": 2.6}, {"opacity": 1, "scale": 1, "duration": 0.35, "ease": "power4.out"}, 6.9)
    # கடல் with the sea photo filled inside the letters
    inner = (f'<div id="b9w2-t" class="b9-maskword ta" style="position:absolute;left:0;width:1920px;top:330px;text-align:center;font-size:250px;'
             f'background-image:url(\'assets/images/{IMG["manuscript"]}\');background-size:cover;background-position:center 40%">கடல்</div>')
    p.scene("b9w2", 8.7, 1.9, img=IMG["village"], kb="pull", fade=None, inner=inner)
    p.anim("#b9w2-t", {"opacity": 0, "scale": 2.6}, {"opacity": 1, "scale": 1, "duration": 0.35, "ease": "power4.out"}, 8.8)
    # three men gazing up, no word (breath)
    p.scene("b9m", 10.6, 1.4, img=IMG["men"], kb="push", fade=None)
    # mosaic flash grid
    tiles = [IMG["village"], IMG["sage"], IMG["throne"], IMG["horse"], IMG["elephant"], IMG["drum"]]
    inner_m = ""
    for i, im in enumerate(tiles):
        x = 60 + (i % 3) * 620; y = 60 + (i // 3) * 480
        inner_m += (f'<div id="b9t{i}" class="b9-tile" style="left:{x}px;top:{y}px;width:560px;height:420px">'
                    f'<img src="assets/images/{im}"/></div>')
    p.scene("b9grid", 12.0, 0.8, bgcss="#0a0a0a", fade=None, inner=inner_m)
    for i in range(6):
        p.anim(f"#b9t{i}", {"opacity": 0, "scale": 0.8}, {"opacity": 1, "scale": 1, "duration": 0.25, "ease": "power3.out"}, 12.05 + i * 0.07)
    # orange end cards
    inner_e = ('<div id="b9e-t" class="ta" style="position:absolute;left:0;width:1920px;top:41%;text-align:center;font-size:120px;font-weight:900;color:#16130e">காலப் பயணம்</div>'
               '<div id="b9e-s" class="ta" style="position:absolute;left:0;width:1920px;top:56%;text-align:center;font-size:40px;font-weight:700;color:#16130e">வரலாறு. அதிரடியா.</div>')
    p.scene("b9end", 12.8, 1.2, bgcss="#e4572e", fade=0.2, inner=inner_e)
    p.anim("#b9e-t", {"opacity": 0, "scale": 1.6}, {"opacity": 1, "scale": 1, "duration": 0.4, "ease": "power4.out"}, 12.95)
    p.anim("#b9e-s", {"opacity": 0}, {"opacity": 1, "duration": 0.4}, 13.3)
    return p, css

def s10():
    p = Page("10_kinetic_type", "10 · Kinetic Type — நாலு தடயம்",
             1080, 1350, 10, "#1a1512", "pulse.wav", 0.8)
    css = """
    .k10-ghost{position:absolute;left:0;width:1080px;text-align:center;font-weight:900;white-space:nowrap;z-index:1}
    .k10-word{position:absolute;left:0;width:1080px;text-align:center;font-weight:900;z-index:6;line-height:1.1}
    .k10-img{position:absolute;left:140px;width:800px;height:560px;overflow:hidden;z-index:5;
      box-shadow:0 30px 70px rgba(0,0,0,.45)}
    .k10-img img{width:100%;height:100%;object-fit:cover;display:block}
    .k10-num{position:absolute;left:44px;bottom:36px;font-size:34px;font-weight:700;z-index:7}
    """
    posters = [
        ("k1", 0.0, "#d93a2b", "#fdfaf2", "யானை", IMG["elephant"], "ஒன்று", "#2b0d08"),
        ("k2", 1.7, "#f2b705", "#16130e", "முரசு", IMG["drum"], "இரண்டு", "#3a2a02"),
        ("k3", 3.4, "#14665a", "#fdfaf2", "குடை", IMG["warrior"], "மூன்று", "#0b2f2a"),
        ("k4", 5.1, "#f3ead8", "#c01616", "குதிரை", IMG["horse"], "நான்கு", "#c01616"),
    ]
    for sid, st, bg, fg, word, img, num, numcol in posters:
        ghosts = "".join(
            f'<div class="k10-ghost" data-layout-allow-overflow data-layout-allow-overlap style="top:{gy}px;font-size:190px;color:{fg};opacity:.13">{word}</div>'
            for gy in (-100, 165, 355, 1180))
        inner = (ghosts
          + f'<div id="{sid}-w" class="k10-word ta" style="top:170px;font-size:190px;color:{fg}">{word}</div>'
          + f'<div id="{sid}-im" class="k10-img" data-layout-allow-overlap style="top:560px"><img id="{sid}-img2" src="assets/images/{img}"/></div>'
          + f'<div id="{sid}-n" class="k10-num ta" style="color:{numcol}">{num}</div>')
        p.scene(sid, st, 1.7, bgcss=bg, fade=None, inner=inner)
        p.anim(f"#{sid}-w", {"opacity": 0, "scale": 3.2}, {"opacity": 1, "scale": 1, "duration": 0.38, "ease": "power4.out"}, st + 0.08)
        p.anim(f"#{sid}-im", {"opacity": 0, "y": 140}, {"opacity": 1, "y": 0, "duration": 0.45, "ease": "power3.out"}, st + 0.3)
        p.anim(f"#{sid}-img2", {"scale": 1.14}, {"scale": 1.04, "duration": 1.3, "ease": "none"}, st + 0.3)
        p.anim(f"#{sid}-n", {"opacity": 0}, {"opacity": 1, "duration": 0.3}, st + 0.55)
    # stacked list finale on black
    words = [("யானை", "#fdfaf2"), ("முரசு", "#f2b705"), ("குடை", "#d93a2b"), ("குதிரை", "#2fae9c")]
    inner = ""
    for i, (w, c) in enumerate(words):
        inner += (f'<div id="k5-w{i}" class="ta" style="position:absolute;left:0;width:1080px;top:{180 + i*185}px;'
                  f'text-align:center;font-size:150px;font-weight:900;color:{c};z-index:6">{w}</div>')
    inner += ('<div id="k5-sub" class="ta" style="position:absolute;left:0;width:1080px;top:960px;text-align:center;font-size:44px;font-weight:700;color:#f3ead8;z-index:6">நாலும் ஒரே ராஜாவோடது</div>')
    p.scene("k5", 6.8, 3.2, bgcss="#141110", fade=0.25, inner=inner)
    for i in range(4):
        p.anim(f"#k5-w{i}", {"opacity": 0, "x": -260}, {"opacity": 1, "x": 0, "duration": 0.4, "ease": "power4.out"}, 6.95 + i * 0.28)
    p.anim("#k5-sub", {"opacity": 0, "y": 34}, {"opacity": 1, "y": 0, "duration": 0.5, "ease": "power3.out"}, 8.25)
    return p, css

def s11():
    p = Page("11_motion_graphic", "11 · Motion Graphic — புலவர் பாத்தது எது?",
             1920, 1080, 11, "#14213d", "news.wav", 0.75)
    css = """
    .split{position:absolute;inset:0;background:linear-gradient(102deg,#14213d 0 52%,#4a1420 52% 100%)}
    .mg-stage{position:absolute;inset:0}
    .mg-day{position:absolute;font-weight:900;color:#f3ead8;z-index:8}
    .mg-pill{display:inline-block;background:#f3ead8;color:#14213d;font-weight:900;border-radius:60px;
      padding:16px 38px;font-size:36px;box-shadow:0 12px 30px rgba(0,0,0,.4)}
    .mg-card{position:absolute;background:#e9a13b;border-radius:28px;box-shadow:0 34px 80px rgba(0,0,0,.6);z-index:9}
    """
    # orbit stage: concentric rings, comet dot travelling, day counters swap
    rings = ""
    for r, col, op in [(210, "#7fb2d9", .8), (330, "#c9541c", .8), (450, "#f3ead8", .6)]:
        rings += (f'<circle cx="560" cy="540" r="{r}" fill="none" stroke="{col}" stroke-width="4" '
                  f'stroke-dasharray="26 18" opacity="{op}"/>')
    inner1 = ('<div class="split"></div>'
      f'<svg id="mg-rings" width="1120" height="1080" viewBox="0 0 1120 1080" style="position:absolute;left:0;top:0;z-index:3">{rings}'
      '<circle cx="560" cy="540" r="14" fill="#ffd23e"/></svg>'
      '<div id="mg-comet" style="position:absolute;left:540px;top:520px;width:26px;height:26px;border-radius:50%;background:#ffd23e;box-shadow:0 0 34px 10px rgba(255,210,62,.85);z-index:6"></div>'
      '<div id="mg-count" class="mg-day ta" style="left:1180px;top:330px;font-size:190px;color:#ff8a5c">5 <span style="font-size:80px">நாள்</span></div>'
      '<div id="mg-count2" class="mg-day ta" style="left:1180px;top:330px;font-size:190px;color:#ff5340;opacity:0">2 <span style="font-size:80px">நாள்</span></div>'
      '<div id="mg-lab" class="ta" style="position:absolute;left:1180px;top:560px;font-size:44px;font-weight:700;color:#f3ead8;z-index:8">தாக்குதலுக்கு மீதம்</div>')
    p.scene("mg1", 0, 7.6, bgcss="#14213d", fade=0.3, inner=inner1)
    p.anim("#mg-rings", {"rotation": 0, "transformOrigin": "560px 540px"},
           {"rotation": 150, "duration": 7.2, "ease": "none"}, 0.1)
    p.anim("#mg-comet", {"x": 0, "y": 0}, {"x": 430, "y": -300, "duration": 7.0, "ease": "power1.in"}, 0.2)
    for pid, st, en, txt in [("mg-pill1", 0, 2.45, "24 நாள்"), ("mg-pill2", 2.45, 4.65, "56 நாள்"), ("mg-pill3", 4.65, 7.6, "60 நாள்")]:
        p.overlay(pid + "-host", st, en - st,
                  f'<span id="{pid}" class="mg-pill ta" style="position:absolute;left:300px;top:150px">{txt}</span>',
                  track=17)
        p.anim(f"#{pid}", {"opacity": 0, "scale": 0.7}, {"opacity": 1, "scale": 1, "duration": 0.3, "ease": "back.out(1.8)"}, st + 0.05)
        if en < 7.6:
            p.anim(f"#{pid}", {"opacity": 1}, {"opacity": 0, "duration": 0.2}, en - 0.25)
    p.anim("#mg-count2", {"opacity": 0}, {"opacity": 1, "duration": 0.25, "ease": "power3.out"}, 5.4)
    p.anim("#mg-count", {"opacity": 1}, {"opacity": 0, "duration": 0.2}, 5.4)
    p.anim("#mg-lab", {"opacity": 0, "y": 24}, {"opacity": 1, "y": 0, "duration": 0.5}, 1.2)
    # quiz card finale
    inner2 = ('<div class="split"></div>'
      f'<div id="mg-card" class="mg-card" style="left:540px;top:190px;width:840px;height:700px;padding:44px 54px">'
      '<div class="ta" style="font-size:58px;font-weight:900;color:#2a1602;line-height:1.3">புலவர் பாத்தது எது?</div>'
      f'<img src="assets/images/{IMG["sage"]}" style="width:180px;height:180px;object-fit:cover;object-position:72% 28%;border-radius:20px;margin-top:26px;border:4px solid #2a1602"/>'
      '<div style="margin-top:30px;display:flex;flex-direction:column;gap:18px;align-items:flex-start">'
      '<span id="mg-opt1" class="mg-pill ta">முழு நிலா</span>'
      '<span id="mg-opt2" class="mg-pill ta">எரி நட்சத்திரம்</span>'
      '<span id="mg-opt3" class="mg-pill ta">மழை மேகம்</span></div></div>')
    p.scene("mg2", 7.6, 3.4, bgcss="#14213d", fade=0.3, inner=inner2)
    p.anim("#mg-card", {"opacity": 0, "y": 120, "scale": 0.9}, {"opacity": 1, "y": 0, "scale": 1, "duration": 0.6, "ease": "back.out(1.4)"}, 7.85)
    p.anim("#mg-opt1", {"opacity": 0, "x": -50}, {"opacity": 1, "x": 0, "duration": 0.4, "ease": "power3.out"}, 8.4)
    p.anim("#mg-opt2", {"opacity": 0, "x": -50}, {"opacity": 1, "x": 0, "duration": 0.4, "ease": "power3.out"}, 8.7)
    p.anim("#mg-opt3", {"opacity": 0, "x": -50}, {"opacity": 1, "x": 0, "duration": 0.4, "ease": "power3.out"}, 9.0)
    p.anim("#mg-opt2", {"backgroundColor": "#f3ead8", "color": "#14213d"}, {"backgroundColor": "#57b25e", "color": "#ffffff"}, 9.8, 0.4)
    return p, css

def s12():
    p = Page("12_3d_gallery", "12 · 3D Gallery — காலப் பயணம் · 2000 வருட கதைகள்",
             1920, 1080, 13, "#07181b", "dark_pad.wav", 0.8)
    css = """
    .g-bg{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 46%,#17383a 0%,#0c2427 55%,#050f12 100%)}
    .g-frame{position:absolute;background:#f5f1e6;padding:10px;box-shadow:0 30px 70px rgba(0,0,0,.65)}
    .g-frame img{display:block;width:100%;height:100%;object-fit:cover}
    """
    # drifting framed photos at varied depths inside one camera-move container
    cards = [
        ("g1", 120, 130, 430, 300, -5, IMG["sage"]),
        ("g2", 700, 70, 380, 260, 3, IMG["comet"]),
        ("g3", 1290, 150, 500, 340, -3, IMG["elephant"]),
        ("g4", 260, 560, 360, 260, 4, IMG["village"]),
        ("g5", 760, 520, 440, 310, -4, IMG["horse"]),
        ("g6", 1380, 600, 400, 290, 5, IMG["drum"]),
        ("g7", 520, 300, 300, 220, 7, IMG["throne"]),
        ("g8", 1060, 340, 320, 240, -7, IMG["men"]),
    ]
    inner = '<div class="g-bg"></div><div id="g-cam" style="position:absolute;inset:0">'
    for cid, x, y, w, h, r, im in cards:
        inner += (f'<div id="{cid}" class="g-frame" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({r}deg)">'
                  f'<img src="assets/images/{im}"/></div>')
    inner += '</div>'
    p.scene("g1s", 0, 10.6, bgcss="#07181b", fade=0.5, inner=inner)
    p.anim("#g-cam", {"x": -160, "y": 30, "scale": 1.10}, {"x": 160, "y": -30, "scale": 1.22, "duration": 10.2, "ease": "sine.inOut"}, 0.1)
    drifts = {"g1": (-36, 22, -2), "g2": (48, -18, 2), "g3": (-30, -26, 1.5), "g4": (40, 20, -2),
              "g5": (-44, 16, 2.5), "g6": (34, -22, -1.5), "g7": (26, 30, 3), "g8": (-28, -14, -3)}
    rots = {"g1": -5, "g2": 3, "g3": -3, "g4": 4, "g5": -4, "g6": 5, "g7": 7, "g8": -7}
    for cid, (dx, dy, dr) in drifts.items():
        p.anim(f"#{cid}", {"x": 0, "y": 0, "rotation": rots[cid]},
               {"x": dx, "y": dy, "rotation": rots[cid] + dr, "duration": 9.8, "ease": "sine.inOut"}, 0.2)
    # resolve: centered frame + title
    inner2 = ('<div class="g-bg"></div>'
      f'<div id="g-end" class="g-frame" style="left:660px;top:180px;width:600px;height:420px"><img src="assets/images/{IMG["village"]}"/></div>'
      '<div id="g-t1" class="serifta" style="position:absolute;left:0;width:1920px;top:660px;text-align:center;font-size:84px;font-weight:700;color:#e9dfc4;text-shadow:0 8px 34px rgba(0,0,0,.8)">காலப் பயணம்</div>'
      '<div id="g-t2" class="ta" style="position:absolute;left:0;width:1920px;top:770px;text-align:center;font-size:32px;color:#b9ac8d;letter-spacing:3px">2000 வருட கதைகள்</div>')
    p.scene("g2s", 10.6, 2.4, bgcss="#07181b", fade=0.45, inner=inner2)
    p.anim("#g-end", {"opacity": 0, "scale": 0.8}, {"opacity": 1, "scale": 1, "duration": 0.8, "ease": "power3.out"}, 10.75)
    p.anim("#g-t1", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0, "duration": 0.7, "ease": "power3.out"}, 11.1)
    p.anim("#g-t2", {"opacity": 0}, {"opacity": 1, "duration": 0.6}, 11.5)
    return p, css
