"""Styles 13-16: watercolour storybook, quiz short, edit breakdown, sci-fi HUD scan."""
from .common import Page, IMG, TA, SERIF_TA, MONO

def s13():
    p = Page("13_watercolour_storybook", "13 · Watercolour Storybook — வானத்தைப் படைத்தவர்கள்",
             1920, 1080, 13, "#f7f2e7", "water.wav", 0.75)
    css = """
    .wc-paper{position:absolute;inset:0;background:
      radial-gradient(circle at 15% 20%,rgba(190,160,110,.16) 0,rgba(190,160,110,0) 250px),
      radial-gradient(circle at 85% 82%,rgba(120,150,160,.14) 0,rgba(120,150,160,0) 300px),
      linear-gradient(160deg,#faf5ea 0%,#f3ecdc 60%,#eee3cd 100%)}
    .wc-blob{position:absolute;overflow:hidden;box-shadow:0 24px 54px rgba(90,70,40,.18)}
    .wc-blob img{position:absolute;left:-8%;top:-8%;width:116%;height:116%;object-fit:cover}
    .wc-wash{position:absolute;border-radius:58% 42% 55% 45%/52% 58% 42% 48%;z-index:1}
    .wc-b1{border-radius:58% 42% 56% 44%/54% 46% 58% 42%}
    .wc-b2{border-radius:42% 58% 44% 56%/58% 42% 56% 44%}
    .wc-b3{border-radius:52% 48% 60% 40%/44% 56% 44% 56%}
    .wc-cap{position:absolute;left:120px;bottom:70px;font-size:36px;color:#4a3d28;z-index:10;letter-spacing:1px}
    .wc-caret{display:inline-block;width:12px;height:38px;background:#4a3d28;vertical-align:-6px;margin-left:8px}
    """
    # Scene 1: village blot blooms open
    inner1 = ('<div class="wc-paper"></div>'
      '<div id="w1-wash" class="wc-wash" style="left:140px;top:90px;width:1230px;height:760px;background:radial-gradient(circle at 45% 45%,rgba(64,118,128,.34),rgba(64,118,128,0) 70%)"></div>'
      f'<div id="w1-img" class="wc-blob wc-b1" style="left:210px;top:150px;width:1080px;height:640px;z-index:3"><img id="w1-img2" src="assets/images/{IMG["village"]}"/></div>'
      '<div id="w1-cap" class="wc-cap ta">ஒரு கிராமத்தில், வானம் பேசியது...</div>')
    p.scene("w1", 0, 4.4, bgcss="#f7f2e7", fade=0.45, inner=inner1)
    p.anim("#w1-wash", {"opacity": 0, "scale": 0.5, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "duration": 1.6, "ease": "sine.out"}, 0.2)
    p.anim("#w1-img", {"opacity": 0, "scale": 0.55, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "duration": 1.8, "ease": "sine.out"}, 0.5)
    p.anim("#w1-img2", {"scale": 1.10}, {"scale": 1.02, "duration": 3.8, "ease": "none"}, 0.5)
    p.anim("#w1-cap", {"opacity": 0}, {"opacity": 1, "duration": 0.8}, 1.6)
    # Scene 2: sage + comet blots
    inner2 = ('<div class="wc-paper"></div>'
      '<div id="w2-wash" class="wc-wash" style="left:1020px;top:120px;width:760px;height:760px;background:radial-gradient(circle at 50% 45%,rgba(196,124,58,.30),rgba(196,124,58,0) 70%)"></div>'
      f'<div id="w2-img" class="wc-blob wc-b2" style="left:1090px;top:190px;width:620px;height:620px;z-index:3"><img id="w2-img2" src="assets/images/{IMG["sage"]}" style="object-position:8% 50%"/></div>'
      f'<div id="w2-cimg" class="wc-blob wc-b3" style="left:170px;top:210px;width:720px;height:500px;z-index:4"><img id="w2-cimg2" src="assets/images/{IMG["comet"]}"/></div>'
      '<div id="w2-cap" class="wc-cap ta">புலவர் அந்த வெளிச்சத்தைப் பாத்தாரு</div>')
    p.scene("w2", 4.4, 4.4, bgcss="#f7f2e7", fade=0.45, inner=inner2)
    p.anim("#w2-wash", {"opacity": 0, "scale": 0.5, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "duration": 1.6, "ease": "sine.out"}, 4.6)
    p.anim("#w2-img", {"opacity": 0, "scale": 0.55, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "duration": 1.8, "ease": "sine.out"}, 4.9)
    p.anim("#w2-cimg", {"opacity": 0, "scale": 0.5, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "duration": 1.6, "ease": "sine.out"}, 5.6)
    p.anim("#w2-cap", {"opacity": 0}, {"opacity": 1, "duration": 0.8}, 6.4)
    # Scene 3: three small blots + title
    inner3 = ('<div class="wc-paper"></div>'
      f'<div id="w3-a" class="wc-blob wc-b1" style="left:150px;top:140px;width:520px;height:420px;z-index:3"><img src="assets/images/{IMG["elephant"]}"/></div>'
      f'<div id="w3-b" class="wc-blob wc-b2" style="left:720px;top:210px;width:500px;height:400px;z-index:4"><img src="assets/images/{IMG["throne"]}"/></div>'
      f'<div id="w3-c" class="wc-blob wc-b3" style="left:1270px;top:140px;width:520px;height:420px;z-index:3"><img src="assets/images/{IMG["horse"]}"/></div>'
      '<div id="w3-t" class="ta" style="position:absolute;left:0;width:1920px;top:660px;text-align:center;font-size:88px;font-weight:700;color:#3d3220;z-index:5">வானத்தைப் படைத்தவர்கள்</div>'
      '<div id="w3-s" class="ta" style="position:absolute;left:0;width:1920px;top:790px;text-align:center;font-size:34px;color:#7a6a4d;z-index:5">ஒரு வண்ணக் கதை</div>')
    p.scene("w3", 8.8, 4.2, bgcss="#f7f2e7", fade=0.45, inner=inner3)
    for i, wid in enumerate(["#w3-a", "#w3-b", "#w3-c"]):
        p.anim(wid, {"opacity": 0, "scale": 0.55, "transformOrigin": "50% 50%"},
               {"opacity": 1, "scale": 1, "duration": 1.2, "ease": "sine.out"}, 9.1 + i * 0.5)
    p.anim("#w3-t", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0, "duration": 0.9, "ease": "sine.out"}, 10.6)
    p.anim("#w3-s", {"opacity": 0}, {"opacity": 1, "duration": 0.8}, 11.3)
    return p, css

def s14():
    p = Page("14_quiz_short", "14 · Quiz Short — புராணங்கள் எத்தனை பாடு இருக்கு?",
             1080, 1920, 9, "#3b1470", "playful.wav", 0.8)
    css = """
    .q-rays{position:absolute;left:-960px;top:-960px;width:3000px;height:3000px;z-index:1;
      background:repeating-conic-gradient(from 0deg at 50% 50%,#4c1d95 0deg 9deg,#5b21b6 9deg 18deg)}
    .q-vig{position:absolute;inset:0;background:radial-gradient(ellipse at center,transparent 55%,rgba(10,2,30,.55) 100%);z-index:2}
    .q-tag{display:inline-block;background:#ffd23e;color:#3b1470;font-weight:900;font-size:38px;
      padding:14px 36px;border-radius:60px;box-shadow:0 12px 30px rgba(0,0,0,.45)}
    .q-opt{display:block;width:640px;margin:0 auto;background:#fff;color:#241043;font-size:64px;font-weight:900;
      padding:26px 0;border-radius:90px;text-align:center;box-shadow:0 16px 40px rgba(0,0,0,.5)}
    .q-timerwrap{width:760px;height:26px;background:rgba(255,255,255,.25);border-radius:20px;overflow:hidden;margin:0 auto}
    .q-timerbar{height:100%;width:100%;background:#ffd23e;transform-origin:left center}
    .q-confetti{position:absolute;width:22px;height:34px;z-index:14}
    """
    confetti = ""
    cols = ["#ffd23e", "#ff5a3c", "#57b25e", "#4da3ff", "#ff7ac8"]
    pos = [(120, 300), (300, 180), (520, 340), (740, 220), (900, 380), (200, 560),
           (860, 620), (420, 140), (640, 480), (90, 760), (950, 860), (740, 700)]
    for i, (x, y) in enumerate(pos):
        confetti += (f'<div id="qc{i}" class="q-confetti" style="left:{x}px;top:{y}px;background:{cols[i % 5]};'
                     f'transform:rotate({(i * 37) % 70 - 35}deg)"></div>')
    inner = ('<div id="q-rays" class="q-rays"></div><div class="q-vig"></div>'
      '<div id="q-tagwrap" style="position:absolute;left:0;width:1080px;top:120px;text-align:center;z-index:6"><span class="q-tag ta">இந்திய வரலாறு</span></div>'
      '<div id="q-q" class="ta" style="position:absolute;left:60px;width:960px;top:240px;text-align:center;font-size:76px;font-weight:900;color:#fff;line-height:1.3;text-shadow:0 8px 34px rgba(0,0,0,.6);z-index:6">புராணங்கள் எத்தனை<br/>பாடு இருக்கு?</div>'
      f'<div id="q-scroll" style="position:absolute;left:290px;top:560px;width:500px;height:380px;border:8px solid #fff;border-radius:18px;overflow:hidden;transform:rotate(-3deg);box-shadow:0 24px 60px rgba(0,0,0,.55);z-index:5"><img src="assets/images/{IMG["manuscript"]}" style="width:100%;height:100%;object-fit:cover"/></div>'
      '<div style="position:absolute;left:0;width:1080px;top:1010px;z-index:7;display:flex;flex-direction:column;gap:30px">'
      '<span id="q-o1" class="q-opt">100</span><span id="q-o2" class="q-opt">250</span>'
      '<span id="q-o3" class="q-opt" style="position:relative">400<span id="q-check" style="position:absolute;right:-30px;top:-24px;width:84px;height:84px;border-radius:50%;background:#57b25e;color:#fff;font-size:52px;display:flex;align-items:center;justify-content:center;box-shadow:0 10px 26px rgba(0,0,0,.5);opacity:0">✓</span></span></div>'
      '<div style="position:absolute;left:160px;width:760px;top:1520px;z-index:7"><div class="q-timerwrap"><div id="q-timer" class="q-timerbar"></div></div></div>'
      '<div id="q-win" class="ta" style="position:absolute;left:0;width:1080px;top:1620px;text-align:center;font-size:72px;font-weight:900;color:#7dff8a;text-shadow:0 8px 34px rgba(0,0,0,.65);z-index:13;opacity:0">சரி! சூப்பர்!</div>'
      + confetti)
    p.scene("q1", 0, 9, bgcss="#3b1470", fade=None, inner=inner)
    p.anim("#q-rays", {"rotation": 0, "transformOrigin": "50% 50%"}, {"rotation": 24, "duration": 8.6, "ease": "none"}, 0.1)
    p.anim("#q-tagwrap", {"opacity": 0, "y": -40}, {"opacity": 1, "y": 0, "duration": 0.5, "ease": "back.out(1.8)"}, 0.25)
    p.anim("#q-q", {"opacity": 0, "scale": 0.8}, {"opacity": 1, "scale": 1, "duration": 0.55, "ease": "back.out(1.5)"}, 0.5)
    p.anim("#q-scroll", {"opacity": 0, "y": 80, "rotation": -10}, {"opacity": 1, "y": 0, "rotation": -3, "duration": 0.6, "ease": "back.out(1.4)"}, 1.0)
    p.anim("#q-o1", {"opacity": 0, "y": 60}, {"opacity": 1, "y": 0, "duration": 0.45, "ease": "back.out(1.8)"}, 1.7)
    p.anim("#q-o2", {"opacity": 0, "y": 60}, {"opacity": 1, "y": 0, "duration": 0.45, "ease": "back.out(1.8)"}, 2.05)
    p.anim("#q-o3", {"opacity": 0, "y": 60}, {"opacity": 1, "y": 0, "duration": 0.45, "ease": "back.out(1.8)"}, 2.4)
    p.anim("#q-timer", {"scaleX": 1}, {"scaleX": 0, "duration": 4.4, "ease": "none"}, 2.6)
    for i in range(12):
        p.anim(f"#qc{i}", {"opacity": 0, "y": -60},
               {"opacity": 1, "y": 320 + (i % 4) * 60, "rotation": (i * 53) % 120 - 60, "duration": 1.4, "ease": "power1.out"}, 7.05 + (i % 6) * 0.07)
    p.anim("#q-o3", {"backgroundColor": "#ffffff", "color": "#241043"}, {"backgroundColor": "#57b25e", "color": "#ffffff"}, 7.0, 0.4)
    p.anim("#q-check", {"opacity": 0, "scale": 0.3}, {"opacity": 1, "scale": 1, "duration": 0.45, "ease": "back.out(2.2)"}, 7.1)
    p.anim("#q-win", {"opacity": 0, "scale": 0.7}, {"opacity": 1, "scale": 1, "duration": 0.5, "ease": "back.out(1.8)"}, 7.3)
    return p, css

def s15():
    p = Page("15_edit_breakdown", "15 · Edit Breakdown — மூல படம் → பிரித்த பகுதிகள்",
             1920, 1080, 16, "#0c0a08", "news.wav", 0.7)
    css = """
    .e-chip{position:absolute;background:#14100b;border:2px solid #c9a35f;color:#f3e3bc;font-weight:700;
      padding:14px 26px;font-size:34px;z-index:10;box-shadow:0 14px 34px rgba(0,0,0,.6)}
    .e-chip small{display:block;font-size:24px;color:#b9a67e;font-family:'JetBrains Mono',monospace;margin-top:4px}
    .checker{background:repeating-conic-gradient(#8a8a8a 0% 25%,#c8c8c8 0% 50%) 0 0/36px 36px}
    .e-line{position:absolute;background:#c9a35f;z-index:9}
    """
    # main scene: sage full bleed, chips arrive one by one
    inner1 = (
      f'<div id="e-alpha" class="checker" style="position:absolute;right:90px;top:120px;width:560px;height:560px;border:3px solid #c9a35f;z-index:4;overflow:hidden">'
      f'<img id="e-alpha-img" src="assets/images/{IMG["sage"]}" style="position:absolute;left:-8%;top:-10%;width:190%;height:120%;object-fit:cover;object-position:60% 30%"/></div>'
      '<div id="e-chip1" class="e-chip ta" style="left:90px;top:110px">மூல படம்<small>SOURCE_FRAME_001</small></div>'
      '<div id="e-chip2" class="e-chip ta" style="right:90px;top:720px;width:560px;text-align:center">இந்த தனியா பிரித்தாங்க<small>SUBJECT · ALPHA</small></div>'
      '<div id="e-line2" class="e-line" style="right:370px;top:680px;width:3px;height:44px"></div>'
      f'<div id="e-chip3" class="e-chip ta" style="left:90px;top:640px">எரி நட்சத்திரம் தேர்ந்தாங்க<small>COMET · SELECTED</small></div>'
      f'<div id="e-comet" style="position:absolute;left:430px;top:520px;width:300px;height:170px;border:3px solid #c9a35f;overflow:hidden;z-index:5;box-shadow:0 18px 44px rgba(0,0,0,.6)"><img src="assets/images/{IMG["comet"]}" style="width:100%;height:100%;object-fit:cover"/></div>'
      '<div id="e-chip4" class="e-chip ta" style="left:90px;top:880px">வெளிச்சம், பணி, திரை<small>GRADE · GRAIN · VIGNETTE</small></div>')
    p.scene("e1", 0, 12.2, img=IMG["sage"], kb="still", fade=0.4, inner=inner1)
    p.anim("#e-chip1", {"opacity": 0, "x": -60}, {"opacity": 1, "x": 0, "duration": 0.5, "ease": "power3.out"}, 0.8)
    p.anim("#e-alpha", {"opacity": 0, "scale": 0.9}, {"opacity": 1, "scale": 1, "duration": 0.6, "ease": "power3.out"}, 2.6)
    p.anim("#e-alpha-img", {"x": 40}, {"x": -30, "duration": 9.0, "ease": "none"}, 2.6)
    p.anim("#e-chip2", {"opacity": 0, "y": 40}, {"opacity": 1, "y": 0, "duration": 0.5, "ease": "power3.out"}, 3.4)
    p.anim("#e-line2", {"opacity": 0}, {"opacity": 1, "duration": 0.35}, 3.4)
    p.anim("#e-chip3", {"opacity": 0, "x": -60}, {"opacity": 1, "x": 0, "duration": 0.5, "ease": "power3.out"}, 5.6)
    p.anim("#e-comet", {"opacity": 0, "scale": 0.85}, {"opacity": 1, "scale": 1, "duration": 0.55, "ease": "power3.out"}, 6.4)
    p.anim("#e-chip4", {"opacity": 0, "y": 40}, {"opacity": 1, "y": 0, "duration": 0.5, "ease": "power3.out"}, 8.2)
    # before/after split wipe finale
    inner2 = (
      f'<img id="e-before" src="assets/images/{IMG["sage"]}" style="position:absolute;left:0;top:0;width:1920px;height:1080px;object-fit:cover"/>'
      f'<img id="e-after" src="assets/images/{IMG["sage"]}" style="position:absolute;left:0;top:0;width:1920px;height:1080px;object-fit:cover;clip-path:inset(0px 0px 0px 960px)"/>'
      '<div id="e-divider" style="position:absolute;left:957px;top:0;width:6px;height:1080px;background:#c9a35f;z-index:8;box-shadow:0 0 24px rgba(0,0,0,.7)"></div>'
      '<div id="e-lbl1" class="e-chip ta" style="left:90px;top:90px">முன்பு<small>BEFORE</small></div>'
      '<div id="e-lbl2" class="e-chip ta" style="right:90px;top:90px">பின்பு<small>AFTER</small></div>')
    p.scene("e2", 12.2, 3.8, bgcss="#0c0a08", fade=0.35, inner=inner2)
    p.anim("#e-after", {"clipPath": "inset(0px 0px 0px 960px)"}, {"clipPath": "inset(0px 0px 0px 400px)", "duration": 2.2, "ease": "power2.inOut"}, 12.8)
    p.anim("#e-divider", {"x": 0}, {"x": -560, "duration": 2.2, "ease": "power2.inOut"}, 12.8)
    p.anim("#e-lbl1", {"opacity": 0}, {"opacity": 1, "duration": 0.4}, 12.7)
    p.anim("#e-lbl2", {"opacity": 0}, {"opacity": 1, "duration": 0.4}, 13.6)
    return p, css

def s16():
    p = Page("16_scifi_scan_hud", "16 · Sci-Fi Scan HUD — தடயம் 02 · முரசு",
             1920, 1080, 12, "#04181c", "news.wav", 0.75)
    css = """
    .hud-bg{position:absolute;inset:0;background:radial-gradient(ellipse at center,#07282e 0%,#04181c 70%)}
    .hud-corner{position:absolute;width:90px;height:90px;z-index:12;border-color:#39d5c0;border-style:solid}
    .hud-call{position:absolute;background:rgba(4,24,28,.82);border:2px solid #39d5c0;color:#aef2e4;
      font-family:'Noto Sans Tamil','JetBrains Mono',monospace;padding:16px 22px;font-size:31px;line-height:1.45;z-index:11;
      box-shadow:0 0 26px rgba(57,213,192,.25)}
    .hud-call b{color:#ffffff}
    .hud-tag{position:absolute;color:#7df0dd;background:rgba(4,24,28,.82);padding:8px 14px;font-family:'JetBrains Mono',monospace;font-size:28px;letter-spacing:3px;z-index:11}
    .hud-scan{position:absolute;left:0;width:1920px;height:7px;background:linear-gradient(90deg,transparent,#39d5c0 18%,#aef2e4 50%,#39d5c0 82%,transparent);
      box-shadow:0 0 30px rgba(57,213,192,.8);z-index:10}
    .hud-frame{position:absolute;border:3px solid rgba(57,213,192,.9);z-index:6;box-shadow:inset 0 0 60px rgba(57,213,192,.12)}
    .hud-grid{position:absolute;inset:0;z-index:2;opacity:.5;
      background:linear-gradient(rgba(57,213,192,.10) 1px,transparent 1px),linear-gradient(90deg,rgba(57,213,192,.10) 1px,transparent 1px);
      background-size:96px 96px}
    """
    # --- persistent HUD furniture overlay ---
    hud = (
      '<div class="hud-grid"></div>'
      '<div class="hud-corner" style="left:54px;top:48px;border-width:5px 0 0 5px"></div>'
      '<div class="hud-corner" style="right:54px;top:48px;border-width:5px 5px 0 0"></div>'
      '<div class="hud-corner" style="left:54px;bottom:48px;border-width:0 0 5px 5px"></div>'
      '<div class="hud-corner" style="right:54px;bottom:48px;border-width:0 5px 5px 0"></div>'
      '<div class="hud-tag" style="left:180px;top:64px">SCAN.SYS // TAMIL-ARCHIVE</div>'
      '<div id="hud-clock" class="hud-tag" style="right:180px;top:64px;text-align:right">T+00:00</div>'
      '<svg id="hud-reticle" width="340" height="340" viewBox="0 0 340 340" style="position:absolute;left:790px;top:370px;z-index:9">'
      '<circle cx="170" cy="170" r="150" fill="none" stroke="#39d5c0" stroke-width="5" stroke-dasharray="70 26"/>'
      '<circle cx="170" cy="170" r="112" fill="none" stroke="#aef2e4" stroke-width="3" stroke-dasharray="10 16"/>'
      '<path d="M170,0 L170,52 M170,288 L170,340 M0,170 L52,170 M288,170 L340,170" stroke="#39d5c0" stroke-width="6"/></svg>'
      '<svg width="620" height="90" viewBox="0 0 620 90" style="position:absolute;left:650px;bottom:74px;z-index:9">'
      '<polyline id="hud-wave" points="0,45 60,45 85,10 110,80 135,45 220,45 245,18 270,72 295,45 380,45 405,8 430,82 455,45 620,45" fill="none" stroke="#39d5c0" stroke-width="4"/></svg>')
    p.overlay("hud-top", 0, 12, hud, track=16)
    p.anim("#hud-reticle", {"rotation": 0, "transformOrigin": "50% 50%"}, {"rotation": 220, "duration": 11.6, "ease": "none"}, 0.1)
    p.anim("#hud-clock", {"opacity": 1}, {"opacity": 0.55, "duration": 0.5, "ease": "steps(2)"}, 0.2)
    # --- scan scenes with callouts ---
    def scan_scene(sid, st, du, img, frame_xywh, call_html, call_xy, tag_txt, tag_xy):
        x, y, w, h = frame_xywh
        cx, cy = call_xy
        inner = (f'<div class="hud-frame" id="{sid}-fr" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"></div>'
                 f'<div id="{sid}-call" class="hud-call ta" style="left:{cx}px;top:{cy}px">{call_html}</div>'
                 f'<div id="{sid}-tag" class="hud-tag" style="left:{tag_xy[0]}px;top:{tag_xy[1]}px">{tag_txt}</div>'
                 f'<div id="{sid}-scan" class="hud-scan" style="top:0"></div>')
        p.scene(sid, st, du, img=img, kb="still", fade=0.4, inner=inner)
        p.anim(f"#{sid}-scan", {"y": 60}, {"y": 1000, "duration": du - 0.5, "ease": "none"}, st + 0.25)
        p.anim(f"#{sid}-call", {"opacity": 0, "x": 40}, {"opacity": 1, "x": 0, "duration": 0.5, "ease": "power3.out"}, st + 0.7)
        p.anim(f"#{sid}-tag", {"opacity": 0}, {"opacity": 1, "duration": 0.5}, st + 0.5)
        p.anim(f"#{sid}-fr", {"opacity": 0.2}, {"opacity": 1, "duration": 0.8, "ease": "power2.out"}, st + 0.4)
    scan_scene("h1", 0, 4, IMG["drum"], (360, 150, 1200, 760),
               '<b>தடயம் 02 · முரசு</b><br/>நிலை: உடைந்தது<br/>பொருள்: வெண்கலம்', (1290, 560), "OBJ_02 ▸ 72%", (1180, 120))
    scan_scene("h2", 4, 4, IMG["throne"], (460, 130, 1000, 800),
               '<b>தடயம் 03 · அரியணை</b><br/>நிலை: காலி<br/>ஆண்டு: 1990', (1230, 620), "OBJ_03 ▸ EMPTY", (1240, 100))
    scan_scene("h3", 8, 4, IMG["comet"], (270, 150, 1380, 760),
               '<b>சமிக்ஞை · எரி நட்சத்திரம்</b><br/>திசை: கிழக்கு<br/>நாள்: 1982', (180, 700), "SIG_01 ▸ INCOMING", (180, 120))
    return p, css
