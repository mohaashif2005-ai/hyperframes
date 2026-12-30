#!/usr/bin/env python3
"""Generate all 16 style composition HTML files into this folder."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hfbuild.styles01 import s01, s02, s03, s04
from hfbuild.styles02 import s05, s06, s07, s08
from hfbuild.styles03 import s09, s10, s11, s12
from hfbuild.styles04 import s13, s14, s15, s16

ROOT = os.path.dirname(os.path.abspath(__file__))
BUILDERS = [s01, s02, s03, s04, s05, s06, s07, s08,
            s09, s10, s11, s12, s13, s14, s15, s16]

if __name__ == "__main__":
    only = sys.argv[1:]  # optional slug substrings to rebuild just some
    for fn in BUILDERS:
        page, css = fn()
        if only and not any(o in page.slug for o in only):
            continue
        out = os.path.join(ROOT, page.slug + ".html")
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(page.render(css))
        print("wrote", page.slug + ".html", f"{page.w}x{page.h} {page.dur}s")
