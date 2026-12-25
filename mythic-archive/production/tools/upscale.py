#!/usr/bin/env python3
"""Upscale one image to 2720px wide with a mild sharpen. Usage: upscale.py in.png out.png"""
import sys
from PIL import Image, ImageFilter

TARGET = 2720

def main():
    src, dst = sys.argv[1], sys.argv[2]
    im = Image.open(src).convert('RGB')
    w, h = im.size
    if w >= TARGET:
        im.save(dst)
        return
    nh = round(h * TARGET / w)
    im = im.resize((TARGET, nh), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
    if dst.lower().endswith(('.tmp', '.png')):
        im.save(dst, format='PNG')
    else:
        im.save(dst)
    print(f'{src}: {w}x{h} -> {TARGET}x{nh}')

if __name__ == '__main__':
    main()
