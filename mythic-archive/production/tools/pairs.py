#!/usr/bin/env python3
"""Two-up review sheets for a few shots. Run from the film folder:
python3 ../../tools/pairs.py c08-08 c08-09 ...  -> review/q0.jpg, q1.jpg, ...
"""
import os, sys, glob
from PIL import Image, ImageDraw, ImageFont

PROJ = os.path.dirname(os.path.abspath(__file__)) + '/../projects/001-nymeria'
IMAGES = os.path.join(PROJ, 'images')
REVIEW = os.path.join(PROJ, 'review')

def find(sid):
    for ext in ('webp', 'png', 'jpg'):
        p = os.path.join(IMAGES, f'001-{sid}.{ext}')
        if os.path.exists(p):
            return p
    return None

def main():
    ids = sys.argv[1:]
    os.makedirs(REVIEW, exist_ok=True)
    for old in glob.glob(REVIEW + '/q*.jpg'):
        os.remove(old)
    try:
        font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 22)
    except Exception:
        font = ImageFont.load_default()
    for k in range(0, len(ids), 2):
        pair = ids[k:k + 2]
        ims = []
        for sid in pair:
            p = find(sid)
            ims.append((sid, Image.open(p).convert('RGB') if p else None))
        tw, th, bar = 640, 360, 36
        sheet = Image.new('RGB', (tw * len(ims), th + bar), (20, 20, 20))
        d = ImageDraw.Draw(sheet)
        for i, (sid, im) in enumerate(ims):
            if im:
                sheet.paste(im.resize((tw, th), Image.LANCZOS), (i * tw, 0))
            d.text((i * tw + 8, th + 6), sid, fill=(230, 230, 230), font=font)
        out = os.path.join(REVIEW, f'q{k//2}.jpg')
        sheet.save(out, quality=88)
        print(out)

if __name__ == '__main__':
    main()
