#!/usr/bin/env python3
"""Read SHOTS.txt, write STORYBOARD.csv, report made/to-make counts.

Run from the film folder: python3 ../../tools/shots.py
"""
import os, csv, glob

PROJ = os.path.dirname(os.path.abspath(__file__)) + '/../projects/001-nymeria'
SHOTS = os.path.join(PROJ, 'SHOTS.txt')
IMAGES = os.path.join(PROJ, 'images')
CSV_OUT = os.path.join(PROJ, 'STORYBOARD.csv')


def main():
    shots = []
    for line in open(SHOTS, encoding='utf-8'):
        line = line.rstrip('\n')
        if not line.strip():
            continue
        sid, dur, cue = line.split('\t', 2)
        shots.append((sid, float(dur), cue))

    files = {os.path.basename(p)[4:-5] for p in glob.glob(IMAGES + '/001-*.webp')}
    files |= {os.path.basename(p)[4:-4] for p in glob.glob(IMAGES + '/001-*.png')}
    made_ids = [s for s, _, _ in shots if s in files]
    extras = sorted(f for f in files if f not in {s for s, _, _ in shots})
    made = len(made_ids) + len(extras)

    total = sum(d for _, d, _ in shots)
    durs = [d for _, d, _ in shots]
    maps = sum(1 for _, _, c in shots if c.startswith('Title') or 'map' in c.lower())

    with open(CSV_OUT, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['shot', 'seconds', 'cue', 'made'])
        for sid, d, cue in shots:
            w.writerow([sid, d, cue, 'yes' if sid in files else ''])

    size_mb = sum(os.path.getsize(p) for p in glob.glob(IMAGES + '/001-*.webp')) / 1e6
    print(f'{made} images, {size_mb:.1f} MB, about {size_mb / max(made,1) * len(shots):.0f} MB for the whole film')
    print(f'{len(shots)} images, {maps} maps, {int(total//60)}:{int(total%60):02d}; '
          f'shots {min(durs)}-{max(durs)} s, average {total/len(shots):.1f}; made {made}')
    print(f'still to make: {len(shots) - len(made_ids)}')
    if extras:
        print(f'extra pictures not in the storyboard: {len(extras)}')


if __name__ == '__main__':
    main()
