"""Styles 01-04: cinematic trailer, depth documentary, paper collage, vertical reel."""
from .common import Page, IMG, TA, SERIF_TA, MONO

def s01():
    p = Page("01_cinematic_trailer", "01 · Cinematic Trailer — வானத்தைப் படைத்தவர்கள்",
             1920, 1080, 15, "#05080d", "dark_pad.wav", 0.85)
    css = """
    .lb{position:absolute;left:0;width:1920px;background:#000;z-index:30}
    .cap{position:absolute;left:0;width:1920px;text-align:center;color:#d8c9a3;}
    .vig{position:absolute;inset:0;background:radial-gradient(ellipse at center,transparent 52%,rgba(2,6,10,.62) 100%)}
    .glint{position:absolute;width:520px;height:3px;background:linear-gradient(90deg,transparent,#e8d5a0,transparent);opacity:.85}
    .titleGold{color:#dcc48f;text-shadow:0 4px 30px rgba(0,0,0,.9),0 0 60px rgba(220,180,90,.35)}
    """
    # letterbox overlay for the whole film
    lb = ('<div id="lb-top" class="lb" style="top:0;height:118px"></div>'
          '<div id="lb-bot" class="lb" style="bottom:0;height:118px"></div>')
    # 0-3.4 night village, slow push
    p.scene("v1", 0, 3.4, img=IMG["village"], kb="push", fade=0.6)
    # 3.4-5.8 comet over the sea
    p.scene("v2", 3.4, 2.4, img=IMG["comet"], kb="pushR", fade=0.3)
    # 5.8-7.6 black beat
    p.scene("v3", 5.8, 1.8, bgcss="#020406", fade=0.25,
            inner='<div id="v3-dot" style="position:absolute;left:956px;top:536px;width:8px;height:8px;border-radius:50%;background:#cfe3d8"></div>')
    p.anim("#v3-dot", {"opacity": 0, "scale": 0.4}, {"opacity": 1, "scale": 1, "duration": 1.2, "ease": "power1.out"}, 6.1)
    # 7.6-9.8 empty throne with a shaft of light
    shaft = ('<div id="v4-shaft" style="position:absolute;left:820px;top:-40px;width:340px;height:760px;'
             'background:linear-gradient(90deg,transparent 0%,rgba(240,230,200,.34) 42%,rgba(240,230,200,.34) 58%,transparent 100%);'
             'transform:rotate(14deg);opacity:.5"></div><div class="vig"></div>')
    p.scene("v4", 7.6, 2.2, img=IMG["throne"], kb="drift", fade=0.3, inner=shaft)
    p.anim("#v4-shaft", {"opacity": 0.15}, {"opacity": 0.75, "duration": 1.6, "ease": "sine.inOut"}, 7.9)
    # 9.8-11.0 elephant hall
    p.scene("v5", 9.8, 1.2, img=IMG["elephant"], kb="push", fade=0.25)
    # 11.0-12.4 horse in the misty street
    p.scene("v6", 11.0, 1.4, img=IMG["horse"], kb="pull", fade=0.25)
    # 12.4-13.8 ஏழு நாள் on black
    p.scene("v7", 12.4, 1.4, bgcss="#030405", fade=0.3,
            inner='<div id="v7-t" class="serifta" style="position:absolute;left:0;width:1920px;top:44%;text-align:center;font-size:88px;font-weight:400;color:#eee6d2;letter-spacing:6px">ஏழு நாள்</div>')
    p.anim("#v7-t", {"opacity": 0, "y": 24, "scale": 0.94},
           {"opacity": 1, "y": 0, "scale": 1, "duration": 0.9, "ease": "power3.out"}, 12.55)
    # 13.8-15 gold title
    inner = ('<div id="v8-a" class="serifta titleGold" style="position:absolute;left:0;width:1920px;top:36%;text-align:center;font-size:96px;font-weight:700;line-height:1.35">வானத்தைப்<br/>படைத்தவர்கள்</div>'
             '<div id="v8-line" style="position:absolute;left:810px;top:66%;width:300px;height:2px;background:#c9a35f"></div>'
             '<div id="v8-b" class="ta" style="position:absolute;left:0;width:1920px;top:69.5%;text-align:center;font-size:30px;color:#b9ac8d;letter-spacing:8px">விரைவில்</div>')
    p.scene("v8", 13.8, 1.2, bgcss="#04070a", fade=0.35, inner=inner)
    p.anim("#v8-a", {"opacity": 0, "scale": 1.08, "filter": "blur(6px)"},
           {"opacity": 1, "scale": 1, "filter": "blur(0px)", "duration": 0.7, "ease": "power3.out"}, 13.85)
    p.anim("#v8-line", {"scaleX": 0}, {"scaleX": 1, "duration": 0.5, "ease": "power3.out"}, 14.15)
    p.anim("#v8-b", {"opacity": 0}, {"opacity": 1, "duration": 0.4}, 14.35)
    p.overlay("lb", 0, 15, lb, track=15)
    return p, css

def s02():
    p = Page("02_depth_documentary", "02 · Depth Documentary — ஏழாவது நாள்",
             1920, 1080, 21.5, "#0a0d0b", "dark_pad.wav", 0.8)
    css = """
    .dc-cap{position:absolute;left:160px;width:1600px;bottom:56px;text-align:center;color:#f2ede0;
      font-size:31px;font-weight:500;text-shadow:0 2px 14px #000,0 0 4px #000;z-index:5}
    .dc-vig{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.30) 0%,transparent 26%,transparent 68%,rgba(0,0,0,.68) 100%);z-index:4}
    .dc-inset{position:absolute;right:120px;bottom:150px;width:430px;height:242px;border:3px solid rgba(240,230,200,.75);
      box-shadow:0 18px 50px rgba(0,0,0,.65);overflow:hidden;z-index:6}
    """
    beats = [
        ("d1", 0.0, 5.2, IMG["elephant"], "ஏழாவது நாள்."),
        ("d2", 4.8, 4.4, IMG["drum"], "போர் முரசு, கிழிஞ்சு உருண்டு கிடக்கு."),
        ("d3", 8.8, 3.8, IMG["warrior"], "வெண்குடை, காம்பு ஒடிஞ்சு கிடக்கு."),
        ("d4", 12.2, 4.4, IMG["horse"], "காத்து மாதிரி ஒரு குதிரை, அசையாம நிக்குது."),
        ("d5", 16.2, 5.3, IMG["throne"], "சேர மன்னன், மாந்தரஞ்சேரல் இரும்பொறை, இறந்துட்டாரு."),
    ]
    for sid, st, du, img, cap in beats:
        inner = f'<div class="dc-vig"></div><div id="{sid}-cap" class="dc-cap ta">{cap}</div>'
        if sid == "d5":
            inner += (f'<div id="d5-inset" class="dc-inset"><img src="assets/images/{IMG["elephant"]}" '
                      f'style="width:100%;height:100%;object-fit:cover"/></div>')
        p.scene(sid, st, du, img=img, kb="dolly", fade=0.55, inner=inner)
        p.anim(f"#{sid}-cap", {"opacity": 0, "y": 16}, {"opacity": 1, "y": 0, "duration": 0.7, "ease": "power2.out"}, st + 0.65)
    p.anim("#d5-inset", {"opacity": 0, "x": 60, "scale": 0.92},
           {"opacity": 1, "x": 0, "scale": 1, "duration": 0.8, "ease": "power3.out"}, 20.0)
    return p, css

def s03():
    p = Page("03_paper_collage", "03 · Paper Collage — புராணங்கள்",
             1920, 1080, 12, "#a97e4f", "playful.wav", 0.55)
    W = 1920
    css = """
    .kraft{position:absolute;inset:0;background:
      radial-gradient(circle at 22% 30%,rgba(255,240,210,.20) 0,rgba(255,240,210,0) 190px),
      radial-gradient(circle at 80% 70%,rgba(60,35,10,.22) 0,rgba(60,35,10,0) 260px),
      linear-gradient(160deg,#b0824f 0%,#9a6c3c 55%,#86603a 100%)}
    .card{position:absolute;background:#fdfaf2;padding:16px 16px 44px 16px;box-shadow:0 22px 44px rgba(40,22,4,.45)}
    .card img{display:block;width:100%;height:100%;object-fit:cover}
    .tape{position:absolute;width:150px;height:38px;background:rgba(246,232,190,.82);box-shadow:0 2px 6px rgba(0,0,0,.25)}
    .lbl{position:absolute;background:#f4e7c8;border:2px solid #7a5a2e;color:#4a3517;font-weight:700;
      padding:10px 22px;font-size:30px;box-shadow:0 8px 18px rgba(40,22,4,.35)}
    .pinred{position:absolute;width:22px;height:22px;border-radius:50%;background:#c92a1d;box-shadow:0 3px 6px rgba(0,0,0,.4)}
    .torn{clip-path:polygon(2% 4%,97% 0%,100% 94%,94% 100%,3% 97%,0% 88%)}
    """
    # Scene 1: torn star-chart + sage cutout + red circle/arrow
    inner1 = ('<div class="kraft"></div>'
      f'<div id="c1-chart" class="card torn" style="left:110px;top:110px;width:980px;height:620px;transform:rotate(-1.6deg)">'
      f'<img src="assets/images/{IMG["village"]}"/></div>'
      '<svg id="c1-ring" width="360" height="220" viewBox="0 0 360 220" style="position:absolute;left:660px;top:170px;z-index:6">'
      '<ellipse cx="180" cy="110" rx="165" ry="92" fill="none" stroke="#c92a1d" stroke-width="9" stroke-linecap="round" stroke-dasharray="760 60" transform="rotate(-8 180 110)"/></svg>'
      '<svg id="c1-arrow" width="300" height="180" viewBox="0 0 300 180" style="position:absolute;left:940px;top:330px;z-index:6">'
      '<path d="M10,30 C110,10 210,60 258,130" fill="none" stroke="#c92a1d" stroke-width="9" stroke-linecap="round"/>'
      '<path d="M258,130 l-8,-34 M258,130 l-36,-4" stroke="#c92a1d" stroke-width="9" stroke-linecap="round"/></svg>'
      f'<div id="c1-sage" class="card torn" style="left:1240px;top:170px;width:520px;height:640px;transform:rotate(2deg)"><img src="assets/images/{IMG["sage"]}"/></div>'
      '<div id="c1-tape" class="tape" style="left:330px;top:86px;transform:rotate(-24deg);z-index:7"></div>'
      '<div id="c1-lbl" class="lbl ta" style="left:1380px;top:820px;transform:rotate(-2deg);z-index:7">புராணங்கள்</div>'
      '<div id="c1-cap" class="ta" style="position:absolute;left:130px;top:840px;font-size:36px;color:#3d2a10;font-weight:700">வானத்து வரைபடம்</div>')
    p.scene("c1", 0, 4.2, bgcss="#a97e4f", fade=0.4, inner=inner1)
    p.anim("#c1-chart", {"opacity": 0, "y": 90, "rotation": -6}, {"opacity": 1, "y": 0, "rotation": -1.6, "duration": 0.7, "ease": "back.out(1.4)"}, 0.25)
    p.anim("#c1-sage", {"opacity": 0, "x": 120, "rotation": 8}, {"opacity": 1, "x": 0, "rotation": 2, "duration": 0.7, "ease": "back.out(1.4)"}, 0.7)
    p.anim("#c1-ring", {"opacity": 0, "scale": 0.6, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "duration": 0.5, "ease": "back.out(2)"}, 1.5)
    p.anim("#c1-arrow", {"opacity": 0}, {"opacity": 1, "duration": 0.4}, 1.9)
    p.anim("#c1-lbl", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0, "duration": 0.45, "ease": "back.out(1.8)"}, 2.2)
    p.anim("#c1-cap", {"opacity": 0}, {"opacity": 1, "duration": 0.5}, 2.5)
    # Scene 2: two polaroids joined by red string
    inner2 = ('<div class="kraft"></div>'
      '<svg width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;inset:0;z-index:3">'
      '<path id="c2-string" d="M520,360 C900,300 1050,520 1420,430" fill="none" stroke="#c92a1d" stroke-width="6"/></svg>'
      f'<div id="c2-e" class="card" style="left:180px;top:190px;width:660px;height:560px;transform:rotate(-3deg);z-index:5"><div class="pinred" style="left:305px;top:-12px"></div><img src="assets/images/{IMG["elephant"]}"/></div>'
      f'<div id="c2-d" class="card" style="left:1080px;top:250px;width:660px;height:560px;transform:rotate(2.5deg);z-index:6"><div class="pinred" style="left:305px;top:-12px"></div><img src="assets/images/{IMG["drum"]}"/></div>'
      '<div id="c2-l1" class="lbl ta" style="left:250px;top:790px;transform:rotate(-2deg);z-index:7">யானை</div>'
      '<div id="c2-l2" class="lbl ta" style="left:1180px;top:850px;transform:rotate(1.5deg);z-index:7">முரசு</div>'
      '<div id="c2-tape" class="tape" style="left:880px;top:120px;transform:rotate(18deg);z-index:7"></div>')
    p.scene("c2", 4.2, 3.8, bgcss="#a97e4f", fade=0.35, inner=inner2)
    p.anim("#c2-e", {"opacity": 0, "y": 120, "rotation": -10}, {"opacity": 1, "y": 0, "rotation": -3, "duration": 0.65, "ease": "back.out(1.5)"}, 4.5)
    p.anim("#c2-d", {"opacity": 0, "y": 120, "rotation": 9}, {"opacity": 1, "y": 0, "rotation": 2.5, "duration": 0.65, "ease": "back.out(1.5)"}, 5.0)
    p.anim("#c2-string", {"opacity": 0}, {"opacity": 1, "duration": 0.5}, 5.7)
    p.anim("#c2-l1", {"opacity": 0, "scale": 0.7}, {"opacity": 1, "scale": 1, "duration": 0.4, "ease": "back.out(2)"}, 6.1)
    p.anim("#c2-l2", {"opacity": 0, "scale": 0.7}, {"opacity": 1, "scale": 1, "duration": 0.4, "ease": "back.out(2)"}, 6.4)
    # Scene 3: throne + horse + title tape
    inner3 = ('<div class="kraft"></div>'
      f'<div id="c3-t" class="card" style="left:150px;top:160px;width:800px;height:620px;transform:rotate(2deg);z-index:5"><img src="assets/images/{IMG["throne"]}"/></div>'
      f'<div id="c3-h" class="card torn" style="left:1010px;top:220px;width:720px;height:540px;transform:rotate(-2deg);z-index:6"><img src="assets/images/{IMG["horse"]}"/></div>'
      '<div id="c3-title" class="ta" style="position:absolute;left:560px;top:820px;background:#fdf3d8;border:3px solid #7a5a2e;padding:18px 44px;font-size:56px;font-weight:900;color:#4a3517;transform:rotate(-1.5deg);box-shadow:0 14px 30px rgba(40,22,4,.4);z-index:8">காலப் பயணம்</div>'
      '<div class="tape" style="left:240px;top:130px;transform:rotate(20deg);z-index:8"></div>'
      '<div class="tape" style="left:1560px;top:180px;transform:rotate(-16deg);z-index:8"></div>')
    p.scene("c3", 8.0, 4.0, bgcss="#a97e4f", fade=0.35, inner=inner3)
    p.anim("#c3-t", {"opacity": 0, "y": 110, "rotation": -5}, {"opacity": 1, "y": 0, "rotation": 2, "duration": 0.65, "ease": "back.out(1.5)"}, 8.3)
    p.anim("#c3-h", {"opacity": 0, "y": 110, "rotation": 6}, {"opacity": 1, "y": 0, "rotation": -2, "duration": 0.65, "ease": "back.out(1.5)"}, 8.7)
    p.anim("#c3-title", {"opacity": 0, "scale": 0.75, "rotation": -5}, {"opacity": 1, "scale": 1, "rotation": -1.5, "duration": 0.55, "ease": "back.out(1.7)"}, 9.6)
    return p, css

def s04():
    p = Page("04_vertical_reel", "04 · Vertical Reel — ஏழு நாள் முன் இது நடந்தது?",
             1080, 1920, 10, "#7a0e0e", "pulse.wav", 0.75)
    css = """
    .r4-banner{position:absolute;left:0;top:0;width:1080px;height:150px;background:#c01616;
      display:flex;align-items:center;justify-content:center;box-shadow:0 10px 30px rgba(0,0,0,.5);z-index:40}
    .r4-banner div{color:#fff;font-size:52px;font-weight:900;letter-spacing:1px;text-shadow:0 3px 0 rgba(0,0,0,.25)}
    .r4-hook{position:absolute;left:40px;width:1000px;text-align:center;z-index:20}
    .r4-cta{position:absolute;left:0;width:1080px;text-align:center;z-index:30}
    .r4-dia{width:44px;height:44px;background:#f5c542;transform:rotate(45deg);margin:0 auto;box-shadow:0 0 24px rgba(245,197,66,.8)}
    """
    # anchor the banner as a persistent overlay
    p.overlay("r4-top", 0, 10,
              '<div class="r4-banner ta"><div>ஏழு நாள் முன் இது நடந்தது?</div></div>', track=18)
    # beat 1: comet + huge hook (img is 16:9, cover-crops to vertical)
    inner1 = ('<div class="r4-hook ta" id="r4-h1" style="top:300px;font-size:118px;font-weight:900;line-height:1.25;color:#ffd23e;text-shadow:0 6px 0 #7a0e0e,0 14px 44px rgba(0,0,0,.8)">ஏழு நாள்!</div>'
              '<div class="r4-hook ta" id="r4-h1b" style="top:520px;font-size:56px;font-weight:700;color:#fff;text-shadow:0 4px 24px #000">வானத்தில் என்ன நடந்தது?</div>')
    p.scene("r4s1", 0, 3.3, img=IMG["comet"], kb="punch", fade=0.25, inner=inner1)
    p.anim("#r4-h1", {"opacity": 0, "scale": 2.2}, {"opacity": 1, "scale": 1, "duration": 0.45, "ease": "power4.out"}, 0.35)
    p.anim("#r4-h1b", {"opacity": 0, "y": 40}, {"opacity": 1, "y": 0, "duration": 0.4, "ease": "power3.out"}, 0.9)
    # beat 2: throne + slain warrior flash
    inner2 = ('<div class="r4-hook ta" id="r4-h2" style="top:1240px;font-size:92px;font-weight:900;line-height:1.3;color:#fff;text-shadow:0 6px 0 #7a0e0e,0 14px 44px rgba(0,0,0,.85)">மன்னன்<br/>இறந்தாரு!</div>')
    p.scene("r4s2", 3.3, 3.3, img=IMG["throne"], kb="punch", fade=None, inner=inner2, img_style="object-position:38% 50%")
    p.anim("#r4-h2", {"opacity": 0, "scale": 2.0}, {"opacity": 1, "scale": 1, "duration": 0.45, "ease": "power4.out"}, 3.6)
    # beat 3: elephant + horse quick cuts (two scenes)
    p.scene("r4s3", 6.6, 1.1, img=IMG["elephant"], kb="punch", fade=None, img_style="object-position:45% 50%",
            inner='<div class="r4-hook ta" id="r4-h3" style="top:1330px;font-size:84px;font-weight:900;color:#ffd23e;text-shadow:0 6px 0 #7a0e0e,0 12px 40px #000">யானை தூங்குது!</div>')
    p.anim("#r4-h3", {"opacity": 0, "scale": 2.0}, {"opacity": 1, "scale": 1, "duration": 0.35, "ease": "power4.out"}, 6.75)
    p.scene("r4s4", 7.7, 1.1, img=IMG["horse"], kb="punch", fade=None, img_style="object-position:28% 50%",
            inner='<div class="r4-hook ta" id="r4-h4" style="top:1330px;font-size:84px;font-weight:900;color:#fff;text-shadow:0 6px 0 #7a0e0e,0 12px 40px #000">குதிரை நிக்குது!</div>')
    p.anim("#r4-h4", {"opacity": 0, "scale": 2.0}, {"opacity": 1, "scale": 1, "duration": 0.35, "ease": "power4.out"}, 7.85)
    # end card + CTA
    inner5 = ('<div id="r4-end-t" class="ta" style="position:absolute;left:0;width:1080px;top:560px;text-align:center;font-size:96px;font-weight:900;color:#ffd23e;line-height:1.3;text-shadow:0 14px 50px rgba(0,0,0,.8);z-index:5">காலப்<br/>பயணம்</div>'
              '<div id="r4-dia" class="r4-dia" style="position:absolute;left:518px;top:960px;z-index:5"></div>'
              '<div id="r4-cta" class="r4-cta ta" style="top:1080px;z-index:5"><span style="display:inline-block;background:#ffd23e;color:#7a0e0e;font-size:52px;font-weight:900;padding:26px 64px;border-radius:80px;box-shadow:0 16px 44px rgba(0,0,0,.55)">கதை தொடரும் →</span></div>')
    p.scene("r4s5", 8.8, 1.2, img=IMG["village"], kb="pull", fade=0.25, inner=inner5)
    p.anim("#r4-end-t", {"opacity": 0, "y": 60}, {"opacity": 1, "y": 0, "duration": 0.5, "ease": "power3.out"}, 8.95)
    p.anim("#r4-dia", {"opacity": 0, "scale": 0, "rotation": 45}, {"opacity": 1, "scale": 1, "rotation": 45, "duration": 0.4, "ease": "back.out(2)"}, 9.25)
    p.anim("#r4-cta", {"opacity": 0, "scale": 0.7}, {"opacity": 1, "scale": 1, "duration": 0.4, "ease": "back.out(1.8)"}, 9.45)
    return p, css
