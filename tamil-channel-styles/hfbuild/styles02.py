"""Styles 05-08: comic book, silent film, investigation board, breaking news."""
from .common import Page, IMG, TA, SERIF_TA, MONO

HALFTONE = ("background-color:#f3e8cf;background-image:"
            "radial-gradient(rgba(20,60,70,.20) 2.2px, transparent 2.6px),"
            "radial-gradient(rgba(200,84,24,.16) 2.2px, transparent 2.6px);"
            "background-size:26px 26px,26px 26px;background-position:0 0,13px 13px")

def s05():
    p = Page("05_comic_book", "05 · Comic Book — என்ன அது?",
             1920, 1080, 14, "#f3e8cf", "playful.wav", 0.7)
    css = """
    .panel{position:absolute;background:#123c46;border:8px solid #16130e;overflow:hidden;box-shadow:10px 12px 0 rgba(22,19,14,.85)}
    .panel img{position:absolute;left:-6%;top:-6%;width:112%;height:112%;object-fit:cover}
    .capbox{position:absolute;background:#ffd23e;border:5px solid #16130e;color:#16130e;font-weight:700;
      padding:14px 24px;font-size:34px;box-shadow:7px 8px 0 rgba(22,19,14,.85);z-index:9}
    .bubble{position:absolute;background:#fff;border:6px solid #16130e;border-radius:50%;
      display:flex;align-items:center;justify-content:center;font-weight:900;color:#16130e;z-index:9;
      box-shadow:8px 10px 0 rgba(22,19,14,.8)}
    .burst{position:absolute;background:#e4572e;color:#fff;font-weight:900;display:flex;align-items:center;justify-content:center;
      clip-path:polygon(50% 0%,61% 16%,79% 6%,82% 25%,100% 24%,94% 42%,100% 58%,85% 66%,90% 84%,71% 82%,68% 100%,52% 88%,35% 100%,32% 82%,12% 90%,16% 70%,0% 58%,13% 44%,2% 26%,21% 27%,24% 8%,38% 17%)}
    .inkgrid{position:absolute;inset:0;background:linear-gradient(180deg,rgba(18,60,70,.14),rgba(18,60,70,0) 40%)}
    """
    # Scene 1: one big panel, comet, caption + burst
    inner1 = (f'<div class="panel" id="p1-panel" style="left:150px;top:90px;width:1620px;height:760px"><img id="p1-img" src="assets/images/{IMG["comet"]}"/></div>'
      '<div class="inkgrid"></div>'
      '<div id="p1-cap" class="capbox ta" style="left:210px;top:140px;transform:rotate(-2deg)">ஒரு நாள் இரவு...</div>'
      '<div id="p1-burst" class="burst ta" style="left:1380px;top:560px;width:330px;height:330px;font-size:74px;transform:rotate(10deg)">பார்!</div>'
      '<div id="p1-bot" class="ta" style="position:absolute;left:0;width:1920px;top:912px;text-align:center;font-size:44px;font-weight:900;color:#123c46">வானத்தில் ஒரு நட்சத்திரம்!</div>')
    p.scene("p1", 0, 4.6, bgcss=HALFTONE, fade=0.3, inner=inner1)
    p.anim("#p1-panel", {"opacity": 0, "x": -80, "rotation": -1.5}, {"opacity": 1, "x": 0, "rotation": 0, "duration": 0.5, "ease": "back.out(1.3)"}, 0.2)
    p.anim("#p1-img", {"scale": 1.12}, {"scale": 1.02, "duration": 4.2, "ease": "none"}, 0.2)
    p.anim("#p1-cap", {"opacity": 0, "scale": 0.6, "rotation": -8}, {"opacity": 1, "scale": 1, "rotation": -2, "duration": 0.4, "ease": "back.out(2.2)"}, 0.9)
    p.anim("#p1-burst", {"opacity": 0, "scale": 0.2, "rotation": -30}, {"opacity": 1, "scale": 1, "rotation": 10, "duration": 0.45, "ease": "back.out(2.4)"}, 1.7)
    p.anim("#p1-bot", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0, "duration": 0.4, "ease": "power3.out"}, 2.4)
    # Scene 2: sage panel + speech bubble
    inner2 = (f'<div class="panel" id="p2-panel" style="left:560px;top:110px;width:800px;height:800px"><img id="p2-img" src="assets/images/{IMG["sage"]}"/></div>'
      '<div class="inkgrid"></div>'
      '<div id="p2-bubble" class="bubble ta" style="left:190px;top:180px;width:430px;height:300px;font-size:58px;transform:rotate(-6deg)">என்ன அது?</div>'
      '<div id="p2-tail" style="position:absolute;left:560px;top:420px;width:44px;height:44px;background:#fff;border-right:6px solid #16130e;border-bottom:6px solid #16130e;transform:rotate(38deg);z-index:8"></div>'
      '<div id="p2-cap" class="capbox ta" style="left:1420px;top:150px;transform:rotate(2deg)">புலவர் கண்டாரு!</div>'
      '<div id="p2-bot" class="ta" style="position:absolute;left:0;width:1920px;top:950px;text-align:center;font-size:42px;font-weight:900;color:#123c46">அவரு வானத்தையே பாத்தாரு...</div>')
    p.scene("p2", 4.6, 4.4, bgcss=HALFTONE, fade=0.3, inner=inner2)
    p.anim("#p2-panel", {"opacity": 0, "y": 80}, {"opacity": 1, "y": 0, "duration": 0.5, "ease": "back.out(1.3)"}, 4.85)
    p.anim("#p2-img", {"scale": 1.15}, {"scale": 1.04, "duration": 4.0, "ease": "none"}, 4.85)
    p.anim("#p2-bubble", {"opacity": 0, "scale": 0.3}, {"opacity": 1, "scale": 1, "duration": 0.45, "ease": "back.out(2.4)"}, 5.7)
    p.anim("#p2-tail", {"opacity": 0}, {"opacity": 1, "duration": 0.01}, 5.7)
    p.anim("#p2-cap", {"opacity": 0, "scale": 0.6}, {"opacity": 1, "scale": 1, "duration": 0.4, "ease": "back.out(2)"}, 6.5)
    p.anim("#p2-bot", {"opacity": 0}, {"opacity": 1, "duration": 0.4}, 7.3)
    # Scene 3: four-panel grid finale
    cells = [("p3-c1", 140, 170, IMG["village"]), ("p3-c2", 1010, 170, IMG["throne"]),
             ("p3-c3", 140, 600, IMG["elephant"]), ("p3-c4", 1010, 600, IMG["horse"])]
    inner3 = '<div class="inkgrid"></div>'
    for cid, x, y, im in cells:
        inner3 += (f'<div id="{cid}" class="panel" style="left:{x}px;top:{y}px;width:770px;height:380px">'
                   f'<img src="assets/images/{im}"/></div>')
    inner3 += ('<div id="p3-title" class="ta" style="position:absolute;left:0;width:1920px;top:30px;text-align:center;font-size:64px;font-weight:900;color:#a83a0e;text-shadow:4px 4px 0 #16130e">காலப் பயணம்</div>')
    p.scene("p3", 9.0, 5.0, bgcss=HALFTONE, fade=0.35, inner=inner3)
    for i, (cid, x, y, im) in enumerate(cells):
        p.anim(f"#{cid}", {"opacity": 0, "scale": 0.7, "rotation": -3 if i % 2 == 0 else 3},
               {"opacity": 1, "scale": 1, "rotation": 0, "duration": 0.45, "ease": "back.out(1.8)"}, 9.3 + i * 0.35)
    p.anim("#p3-title", {"opacity": 0, "y": -40}, {"opacity": 1, "y": 0, "duration": 0.5, "ease": "power3.out"}, 9.25)
    return p, css

def s06():
    p = Page("06_silent_film", "06 · Silent Film — வானத்து நட்சத்திரமும்... முற்றும்",
             1920, 1080, 14, "#171310", "silent.wav", 0.8)
    css = """
    .sf-border{position:absolute;left:56px;right:56px;top:44px;bottom:44px;border:3px solid rgba(232,216,178,.85);z-index:20;pointer-events:none}
    .sf-border2{position:absolute;inset:14px;border:1.5px solid rgba(232,216,178,.6)}
    .sf-dia{position:absolute;left:50%;top:50%;width:1500px;height:620px;margin-left:-750px;margin-top:-310px;
      border:3px solid rgba(232,216,178,.9);transform:rotate(45deg) scale(.72,.72);z-index:5}
    .sf-dia2{position:absolute;left:50%;top:50%;width:1420px;height:545px;margin-left:-710px;margin-top:-272px;
      border:1.5px solid rgba(232,216,178,.65);transform:rotate(45deg) scale(.72,.72);z-index:5}
    .sf-title{position:absolute;left:0;width:1920px;text-align:center;color:#e8d8b2;z-index:22;
      text-shadow:0 0 22px rgba(0,0,0,.9)}
    .sf-vig{position:absolute;inset:0;background:radial-gradient(ellipse at center,transparent 46%,rgba(8,5,2,.82) 100%);z-index:15}
    .sf-sprocket{position:absolute;top:0;width:34px;height:1080px;z-index:16;opacity:.55;
      background:repeating-linear-gradient(180deg,transparent 0 26px,rgba(232,216,178,.5) 26px 52px,transparent 52px 78px)}
    .sf-grain{position:absolute;inset:-120px;background-image:url('assets/images/grain.png');background-size:512px 512px;opacity:.16;z-index:17;mix-blend-mode:screen}
    """
    dia = '<div class="sf-dia"></div><div class="sf-dia2"></div>'
    border = '<div class="sf-vig"></div><div class="sf-border"><div class="sf-border2"></div></div><div class="sf-sprocket" style="left:14px"></div><div class="sf-sprocket" style="right:14px"></div><div id="sf-grain1" class="sf-grain"></div>'
    # intertitle 1
    inner1 = (dia + '<div id="sf-t1" class="sf-title serifta" style="top:44%;font-size:76px;font-weight:400;letter-spacing:4px">வானத்து நட்சத்திரமும்</div>'
              '<div id="sf-t1s" class="sf-title ta" style="top:56%;font-size:30px;color:#c9b48a">— ஒரு பழைய கதை —</div>')
    p.scene("sf1", 0, 4.4, bgcss="#171310", fade=0.5, inner=inner1 + border)
    p.anim("#sf-t1", {"opacity": 0}, {"opacity": 1, "duration": 0.9, "ease": "power1.out"}, 0.5)
    p.anim("#sf-t1s", {"opacity": 0}, {"opacity": 1, "duration": 0.8}, 1.2)
    p.anim("#sf-grain1", {"x": 0, "y": 0}, {"x": -60, "y": 40, "duration": 4.0, "ease": "steps(8)"}, 0)
    # comet in sepia
    inner2 = ('<div id="sf-cap2" class="sf-title serifta" style="top:84px;font-size:56px">ஐயோ! அது என்ன?</div>'
              '<div class="sf-vig"></div><div class="sf-border"><div class="sf-border2"></div></div><div class="sf-sprocket" style="left:14px"></div><div class="sf-sprocket" style="right:14px"></div>')
    p.scene("sf2", 4.4, 4.4, img=IMG["comet_s"], kb="push", fade=0.45, inner=inner2)
    p.anim("#sf-cap2", {"opacity": 0, "scale": 1.15}, {"opacity": 1, "scale": 1, "duration": 0.7, "ease": "power2.out"}, 5.2)
    # sage sepia + flickering caption
    inner3 = ('<div id="sf-cap3" class="sf-title serifta" style="bottom:88px;font-size:60px">புலவர் வானத்தைப் பாத்தாரு</div>'
              '<div id="sf-flick" style="position:absolute;inset:0;background:#e8d8b2;opacity:0;z-index:14"></div>'
              '<div class="sf-vig"></div><div class="sf-border"><div class="sf-border2"></div></div>')
    p.scene("sf3", 8.8, 3.2, img=IMG["sage_s"], kb="drift", fade=0.45, inner=inner3)
    p.anim("#sf-cap3", {"opacity": 0}, {"opacity": 1, "duration": 0.8}, 9.4)
    p.anim("#sf-flick", {"opacity": 0}, {"opacity": 0.10, "duration": 0.12, "ease": "power1.inOut",
                                      "keyframes": [{"opacity": 0, "duration": 0.3}, {"opacity": 0.12, "duration": 0.08},
                                                    {"opacity": 0, "duration": 0.25}, {"opacity": 0.08, "duration": 0.08},
                                                    {"opacity": 0, "duration": 1.4}]}, 9.0)
    # iris-out end card
    inner4 = (dia.replace("sf-dia", "sf-dia") +
              '<div id="sf-end" class="sf-title serifta" style="top:44%;font-size:110px;font-weight:700;letter-spacing:10px">முற்றும்</div>')
    p.scene("sf4", 12.0, 2.0, bgcss="#171310", fade=0.6, inner=inner4 + border)
    p.anim("#sf-end", {"opacity": 0, "scale": 0.8}, {"opacity": 1, "scale": 1, "duration": 0.8, "ease": "power2.out"}, 12.3)
    return p, css

def s07():
    p = Page("07_investigation_board", "07 · Investigation Board — நாலு தடயம்",
             1920, 1080, 14.5, "#6f4525", "news.wav", 0.65)
    css = """
    .cork{position:absolute;inset:0;background:
      radial-gradient(circle at 18% 22%,rgba(255,220,170,.20) 0,rgba(255,220,170,0) 230px),
      radial-gradient(circle at 84% 78%,rgba(40,18,2,.30) 0,rgba(40,18,2,0) 310px),
      linear-gradient(150deg,#96683d 0%,#7a522c 55%,#654321 100%)}
    .sticky{position:absolute;background:#ffd23e;color:#2a1c05;font-weight:900;z-index:10;
      box-shadow:0 14px 28px rgba(30,15,0,.5)}
    .photo{position:absolute;background:#fdfcf6;padding:14px 14px 58px 14px;box-shadow:0 20px 40px rgba(30,15,0,.55)}
    .photo img{display:block;width:100%;height:100%;object-fit:cover}
    .photo .cap{position:absolute;left:0;bottom:12px;width:100%;text-align:center;font-size:27px;font-weight:700;color:#33302a}
    .redpin{position:absolute;left:50%;top:-16px;margin-left:-16px;width:32px;height:32px;border-radius:50%;
      background:radial-gradient(circle at 35% 30%,#ff8a7a,#c01408 65%);box-shadow:0 5px 10px rgba(0,0,0,.5);z-index:12}
    """
    def strings(suf, d1="M430,470 L700,560 L600,780", d2="M1420,430 L1180,600 L1280,810"):
        return ('<svg width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;inset:0;z-index:6">'
                f'<path id="bd-s1{suf}" d="{d1}" fill="none" stroke="#d41f14" stroke-width="6"/>'
                f'<path id="bd-s2{suf}" d="{d2}" fill="none" stroke="#d41f14" stroke-width="6"/></svg>')
    def polaroid(pid, x, y, w, h, rot, img, cap):
        return (f'<div id="{pid}" class="photo" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg);z-index:8">'
                f'<div class="redpin"></div><img src="assets/images/{img}"/><div class="cap ta">{cap}</div></div>')
    inner1 = ('<div class="cork"></div>' + strings('a')
      + '<div id="bd-sticky" class="sticky ta" style="left:90px;top:70px;width:430px;height:300px;padding:36px 30px;font-size:64px;line-height:1.25;transform:rotate(-4deg)">நாலு<br/>தடயம்<div class="redpin" style="left:180px;top:-16px"></div></div>'
      + polaroid("bd-p1", 200, 440, 520, 480, -3, IMG["elephant"], "யானை — தூங்குது?")
      + polaroid("bd-p2", 1180, 400, 520, 480, 2.5, IMG["drum"], "முரசு — உடைஞ்சிருக்கு!")
      + '<div id="bd-q" class="ta" style="position:absolute;left:830px;top:520px;width:260px;height:260px;background:#171310;color:#ffd23e;font-size:170px;font-weight:900;display:flex;align-items:center;justify-content:center;transform:rotate(3deg);box-shadow:0 20px 44px rgba(30,15,0,.6);z-index:9">?</div>')
    p.scene("bd1", 0, 5.2, bgcss="#6f4525", fade=0.35, inner=inner1)
    p.anim("#bd-sticky", {"opacity": 0, "y": -80, "rotation": -14}, {"opacity": 1, "y": 0, "rotation": -4, "duration": 0.55, "ease": "back.out(1.6)"}, 0.3)
    p.anim("#bd-p1", {"opacity": 0, "y": 140, "rotation": -10}, {"opacity": 1, "y": 0, "rotation": -3, "duration": 0.6, "ease": "bounce.out"}, 0.9)
    p.anim("#bd-p2", {"opacity": 0, "y": 140, "rotation": 9}, {"opacity": 1, "y": 0, "rotation": 2.5, "duration": 0.6, "ease": "bounce.out"}, 1.7)
    p.anim("#bd-q", {"opacity": 0, "scale": 0.5, "rotation": -10}, {"opacity": 1, "scale": 1, "rotation": 3, "duration": 0.45, "ease": "back.out(2)"}, 2.6)
    p.anim("#bd-s1", {"opacity": 0}, {"opacity": 1, "duration": 0.5}, 3.1)
    p.anim("#bd-s2", {"opacity": 0}, {"opacity": 1, "duration": 0.5}, 3.5)
    # scene 2: horse + kudai polaroids join; throne polaroid w/ red circle
    ring = ('<svg id="bd-ring" width="560" height="400" viewBox="0 0 560 400" style="position:absolute;left:1180px;top:330px;z-index:11">'
            '<ellipse cx="280" cy="200" rx="255" ry="172" fill="none" stroke="#d41f14" stroke-width="10" stroke-linecap="round" '
            'stroke-dasharray="1320 80" transform="rotate(-6 280 200)"/></svg>')
    inner2 = ('<div class="cork"></div>' + strings('b', 'M460,240 C600,430 740,440 970,510', 'M970,510 C1160,520 1360,420 1530,230')
      + polaroid("bd-p3", 210, 250, 500, 460, 2, IMG["horse"], "குதிரை — நிக்குது!")
      + polaroid("bd-p4", 720, 520, 500, 460, -2.5, IMG["warrior"], "குடை — காம்பு ஒடிஞ்சது!")
      + polaroid("bd-p5", 1250, 230, 560, 520, 1.5, IMG["throne"], "மன்னன் இல்ல!")
      + ring
      + '<div id="bd-banner" class="ta" style="position:absolute;left:0;width:1920px;bottom:34px;text-align:center;font-size:52px;font-weight:900;color:#fdf3d8;text-shadow:0 4px 18px rgba(0,0,0,.7);z-index:12">நாலு தடயம் — ஒரே மன்னன்</div>')
    p.scene("bd2", 5.2, 9.3, bgcss="#6f4525", fade=0.35, inner=inner2)
    p.anim("#bd-p3", {"opacity": 0, "y": 150, "rotation": -8}, {"opacity": 1, "y": 0, "rotation": 2, "duration": 0.6, "ease": "bounce.out"}, 5.5)
    p.anim("#bd-p4", {"opacity": 0, "y": 150, "rotation": 8}, {"opacity": 1, "y": 0, "rotation": -2.5, "duration": 0.6, "ease": "bounce.out"}, 6.3)
    p.anim("#bd-p5", {"opacity": 0, "scale": 0.85, "rotation": 6}, {"opacity": 1, "scale": 1, "rotation": 1.5, "duration": 0.65, "ease": "back.out(1.5)"}, 7.4)
    p.anim("#bd-ring", {"opacity": 0, "scale": 0.7, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "duration": 0.55, "ease": "back.out(1.8)"}, 8.6)
    p.anim("#bd-banner", {"opacity": 0, "y": 40}, {"opacity": 1, "y": 0, "duration": 0.6, "ease": "power3.out"}, 9.8)
    p.anim("#bd-s1b", {"opacity": 0}, {"opacity": 1, "duration": 0.5}, 7.0)
    p.anim("#bd-s2b", {"opacity": 0}, {"opacity": 1, "duration": 0.5}, 7.4)
    return p, css

def s08():
    p = Page("08_breaking_news", "08 · Breaking News — முக்கியச் செய்தி",
             1920, 1080, 11, "#8f0f14", "news.wav", 0.8)
    css = """
    .bn-diag{position:absolute;inset:0;background:
      repeating-linear-gradient(115deg,#b3121b 0 170px,#e8e2d4 170px 210px,#8f0f14 210px 380px)}
    .bn-studio{position:absolute;inset:0;background:
      radial-gradient(ellipse at 70% 20%,rgba(52,96,170,.5) 0 300px,transparent 301px),
      linear-gradient(160deg,#0d1b33 0%,#13293f 55%,#081120 100%)}
    .bn-lightbar{position:absolute;left:0;width:100%;height:26px;background:linear-gradient(90deg,#d41f14,#ff5a3c,#f5c542,#2b6cb0)}
    .bn-frame{position:absolute;left:120px;top:120px;width:1090px;height:660px;border:5px solid #e8e2d4;overflow:hidden;box-shadow:0 24px 60px rgba(0,0,0,.6);z-index:5}
    .bn-frame img{position:absolute;left:-6%;top:-6%;width:112%;height:112%;object-fit:cover}
    .bn-label{position:absolute;left:120px;top:120px;background:#c01616;color:#fff;font-size:38px;font-weight:900;padding:14px 26px;z-index:9;box-shadow:0 8px 24px rgba(0,0,0,.5)}
    .bn-third{position:absolute;left:120px;top:640px;width:1090px;background:#1d4e89;color:#fff;padding:22px 30px;z-index:9;box-shadow:0 14px 34px rgba(0,0,0,.55)}
    .bn-third .h{font-size:46px;font-weight:900;line-height:1.3}
    .bn-third .s{font-size:27px;color:#bcd4f2;margin-top:6px}
    .bn-ticker{position:absolute;left:0;bottom:0;width:1920px;height:64px;background:#0a0a0a;overflow:hidden;z-index:12;border-top:4px solid #c01616}
    .bn-ticker .run{position:absolute;top:16px;left:0;white-space:nowrap;color:#fff;font-size:30px;font-weight:700}
    .bn-anchor{position:absolute;right:110px;top:120px;width:470px;height:660px;border:5px solid #e8e2d4;overflow:hidden;z-index:6;box-shadow:0 24px 60px rgba(0,0,0,.6)}
    .bn-anchor img{position:absolute;left:-12%;top:0;width:124%;height:100%;object-fit:cover}
    .bn-anchor .tag{position:absolute;left:0;bottom:0;width:100%;background:#c01616;color:#fff;text-align:center;font-size:30px;font-weight:900;padding:14px 0}
    """
    # sting intro
    inner1 = ('<div class="bn-diag"></div>'
      '<div id="bn-big" class="ta" style="position:absolute;left:0;width:1920px;top:400px;text-align:center;font-size:150px;font-weight:900;color:#fff;text-shadow:0 10px 0 rgba(0,0,0,.35),0 24px 60px rgba(0,0,0,.6);z-index:5">முக்கியச் செய்தி</div>'
      '<div id="bn-sub" class="mono" style="position:absolute;left:0;width:1920px;top:600px;text-align:center;font-size:34px;color:#fff;letter-spacing:6px;z-index:5">BREAKING · வானத்தில் இருந்து</div>')
    p.scene("bn1", 0, 1.4, bgcss="#8f0f14", fade=0.18, inner=inner1)
    p.anim("#bn-big", {"opacity": 0, "x": -400, "rotation": -3}, {"opacity": 1, "x": 0, "rotation": 0, "duration": 0.45, "ease": "power4.out"}, 0.08)
    p.anim("#bn-sub", {"opacity": 0}, {"opacity": 1, "duration": 0.3}, 0.5)
    # studio
    crawl = "வானத்தில் எரி நட்சத்திரம் தென்பட்டது +++ சேர மன்னன் அரியணை காலியாக இருந்தது +++ யானை, முரசு, குடை, குதிரை — நாலு தடயங்கள் விசாரணையில் +++ "
    inner2 = ('<div class="bn-studio"></div>'
      '<div class="bn-lightbar" style="top:0"></div><div class="bn-lightbar" style="bottom:64px"></div>'
      '<div id="bn-frame" class="bn-frame"><img id="bn-frame-img" src="assets/images/' + IMG["comet"] + '"/></div>'
      '<div id="bn-label" class="bn-label ta">முக்கியச் செய்தி</div>'
      '<div id="bn-third" class="bn-third"><div class="h ta">வானத்தில் எரி நட்சத்திரம்!</div><div class="s ta">ஏழு நாள் முன் — புலவர் கண்டாரு</div></div>'
      f'<div id="bn-anchor" class="bn-anchor"><img src="assets/images/{IMG["sage"]}" style="object-position:18% 50%"/><div class="tag ta">நேரடி அறிக்கை</div></div>')
    p.scene("bn2", 1.4, 9.6, bgcss="#0d1b33", fade=0.25, inner=inner2)
    p.anim("#bn-frame-img", {"scale": 1.14}, {"scale": 1.03, "duration": 9.0, "ease": "none"}, 1.4)
    p.anim("#bn-frame", {"opacity": 0, "x": -90}, {"opacity": 1, "x": 0, "duration": 0.55, "ease": "power3.out"}, 1.55)
    p.anim("#bn-anchor", {"opacity": 0, "x": 100}, {"opacity": 1, "x": 0, "duration": 0.55, "ease": "power3.out"}, 1.8)
    p.anim("#bn-label", {"opacity": 0, "scale": 0.6}, {"opacity": 1, "scale": 1, "duration": 0.4, "ease": "back.out(2)"}, 2.2)
    p.anim("#bn-third", {"opacity": 0, "y": 60}, {"opacity": 1, "y": 0, "duration": 0.55, "ease": "power3.out"}, 2.5)
    # ticker is its own full-length overlay clip so it runs under both scenes after the sting
    ticker = (f'<div class="bn-ticker"><div id="bn-run" class="run ta" data-layout-allow-overflow>{crawl}{crawl}</div></div>')
    p.overlay("bn-tick", 1.4, 9.6, ticker, track=17)
    p.anim("#bn-run", {"x": 60}, {"x": -2400, "duration": 9.2, "ease": "none"}, 1.5)
    return p, css
