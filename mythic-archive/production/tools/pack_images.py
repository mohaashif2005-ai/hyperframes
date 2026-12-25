#!/usr/bin/env python3
"""Pack a batch of PNGs: PNG -> webp in images/, JPGs to drive-upload/batch-NN/,
originals to ref/preNN/, review sheet to review/batch-NN.jpg, register rows.

Run from the film folder: python3 ../../tools/pack_images.py 22
ONLY after sharpening is done (packing moves the PNGs out of images/).
"""
import os, sys, glob, re
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.join(HERE, '..', 'projects', '001-nymeria')
ARCH = os.path.join(HERE, '..', '..')
IMAGES = os.path.join(PROJ, 'images')
REVIEW = os.path.join(PROJ, 'review')
UPLOAD = os.path.join(ARCH, 'drive-upload')
REF = os.path.join(ARCH, 'ref')
REGISTER = os.path.join(PROJ, 'REGISTER.csv')


def chapter_titles():
    t = open(os.path.join(PROJ, 'SCRIPT.md'), encoding='utf-8').read()
    titles = {}
    for m in re.finditer(r'(?m)^(\d+)\. ([^\n]+)$', t):
        titles['c' + m.group(1).zfill(2)] = m.group(2).strip()
    return titles


def main():
    n = sys.argv[1]
    pngs = sorted(glob.glob(IMAGES + '/001-*.png'))
    if not pngs:
        print('no PNGs in images/ - nothing to pack')
        return
    batch_dir = os.path.join(UPLOAD, f'batch-{n}')
    pre_dir = os.path.join(REF, f'pre{n}')
    os.makedirs(batch_dir, exist_ok=True)
    os.makedirs(pre_dir, exist_ok=True)
    os.makedirs(REVIEW, exist_ok=True)
    titles = chapter_titles()

    thumbs = []
    for p in pngs:
        base = os.path.basename(p)[:-4]  # 001-c08-08
        sid = base[4:]
        im = Image.open(p).convert('RGB')
        w, h = im.size
        if w < 2000:
            print(f'SMALL: {base} is only {w}px wide - sharpen first!')
        im.save(os.path.join(IMAGES, base + '.webp'), quality=88, method=6)
        im.save(os.path.join(batch_dir, base + '.jpg'), quality=92)
        os.rename(p, os.path.join(pre_dir, os.path.basename(p)))
        ch = sid.split('-')[0]
        label = f'{sid}  {titles.get(ch, "")}'
        thumbs.append((im.copy(), label))
        print(f'packed {base}')

    # register rows
    with open(REGISTER, 'a', encoding='utf-8') as f:
        for im, label in thumbs:
            f.write(f'{label}\n')

    # review sheet: 2 columns
    cols = 2
    tw = 640
    rows = (len(thumbs) + cols - 1) // cols
    th = int(tw * 9 / 16)
    bar = 34
    sheet = Image.new('RGB', (cols * tw, rows * (th + bar)), (20, 20, 20))
    d = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 20)
    except Exception:
        font = ImageFont.load_default()
    for i, (im, label) in enumerate(thumbs):
        x = (i % cols) * tw
        y = (i // cols) * (th + bar)
        t = im.resize((tw, th), Image.LANCZOS)
        sheet.paste(t, (x, y))
        d.text((x + 8, y + th + 6), label, fill=(230, 230, 230), font=font)
    out = os.path.join(REVIEW, f'batch-{n}.jpg')
    sheet.save(out, quality=88)
    print(f'review sheet: {out}')


if __name__ == '__main__':
    main()
