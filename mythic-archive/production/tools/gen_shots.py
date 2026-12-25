#!/usr/bin/env python3
"""Regenerate SHOTS.txt from SCRIPT.md (rebuilt 24 Dec 2026 after the original was lost).

One shot per script sentence, merged/split to hit the known per-chapter shot
counts so the 222 already-made pictures keep their shot IDs. Chapter 8 is
hand-aligned to the made batches (c08-16 = turning for home, c08-17 = tired
faces, c08-21 = slaver captain, c08-22 = "boat that had").
"""
import re, sys, os

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.join(HERE, '..', 'projects', '001-nymeria')
SCRIPT = os.path.join(PROJ, 'SCRIPT.md')
OUT = os.path.join(PROJ, 'SHOTS.txt')

TOTAL_SECONDS = 40 * 60 + 11  # 40:11

# known shot counts per chapter (from the made pictures in Drive)
TARGETS = {'T': 10, '1': 23, '2': 21, '3': 26, '4': 21, '5': 22, '6': 28,
           '7': 33, '8': 26}
REST_BUDGET = 490 - sum(TARGETS.values()) - 3  # minus 3 title shots

CTR_NAMES = ['Hundreds of dragons', 'Dragonfire', 'The city empties into boats',
             'Nymeria and the fire', 'The city with the lights on',
             'The man who cannot stop smiling', 'The storm',
             'Daenerys and her dragons', 'Three dragons over the city',
             'Arya and her wolf']

CH8 = [
    "They went out through Sarhoy,",
    "past the white ground where the salt was.",
    "Then the banks fell away on both sides.",
    "And for the first time in her life,",
    "Sira couldn't hear the river.",
    "Here is the truth about those ten thousand ships.",
    "Nine out of ten of them",
    "had no business being on the sea.",
    "It took the sea eleven days to notice.",
    "[no narration]",
    "More than a hundred boats",
    "went down that night.",
    "The raft made out of doors came apart, one door at a time.",
    "When it got light,",
    "some of the captains had had enough.",
    "They turned round and ran for home.",
    "The others watched them go, all those sails getting smaller, and there must have been people on every deck who wished they were on them.",
    "Then the sails stopped getting smaller. There were other ships out there.",
    "They had dark red sails, and they had been following since the river.",
    "They hadn't come to fight. They had come with empty holds.",
    "Slavers.",
    "They took every boat that had turned back.",
    "You could hear it across the water for a long time.",
    "Nymeria didn't say a word. She pointed at the horizon that had nothing on it.",
    "And that evening, on the roof of the barge, she came and sat down. SIRA: \"Two hundred and eleven.\"",
    "Behind them the red sails had already started to turn.",
]

OVERRIDES = {'c07-19': 1.8, 'c07-20': 1.8, 'c08-21': 1.7, 'c04-21': 15.2, 'c08-17': 11.0}


def sentences(text):
    text = ' '.join(text.split())
    return [p.strip() for p in re.split(r'(?<=[.!?])\s+(?=[A-Z0-9"“‘(])', text) if p.strip()]


def words(s):
    return len(s.split())


def adjust(items, target):
    """Merge smallest adjacent pairs or split longest, until len == target."""
    items = list(items)
    while len(items) > target:
        best, bestw = None, 1e9
        for i in range(len(items) - 1):
            w = words(items[i]) + words(items[i + 1])
            if w < bestw:
                bestw, best = w, i
        items[best:best + 2] = [items[best] + ' ' + items[best + 1]]
    while len(items) < target:
        # split the longest item at a comma or conjunction
        i = max(range(len(items)), key=lambda k: words(items[k]))
        s = items[i]
        m = re.search(r',\s+', s)
        if m:
            items[i:i + 1] = [s[:m.start() + 1], s[m.end():]]
        else:
            m = re.search(r'\s+(and|but|so|then)\s+', s, re.I)
            if m:
                items[i:i + 1] = [s[:m.start()], s[m.start():].strip()]
            else:
                break
    return items


def main():
    t = open(SCRIPT, encoding='utf-8').read()
    parts = re.split(r'(?m)^(T\. Trailer|Title\. Title sequence|\d+\. [^\n]+)$', t)
    sections = [(parts[i].strip(), parts[i + 1]) for i in range(1, len(parts), 2)]

    chapters = []  # (key, prefix, [shot texts])
    rest_sents = {}
    for name, body in sections:
        paras = [p.strip() for p in body.split('\n\n') if p.strip() and not p.strip().startswith('*')]
        sents = []
        for p in paras:
            sents += sentences(p)
        if name.startswith('T.'):
            chapters.append(('T', 'ctr', adjust(sents, TARGETS['T'])))
        elif name.startswith('Title'):
            chapters.append(('TI', 'cti', ['Title river of gold', 'Title black sea', 'Title burning ship']))
        else:
            num = name.split('.')[0]
            if num == '8':
                chapters.append(('8', 'c08', CH8))
            elif num in TARGETS:
                chapters.append((num, 'c' + num.zfill(2), adjust(sents, TARGETS[num])))
            else:
                rest_sents[num] = sents

    # chapters 9-17: proportional share of the remaining budget
    total_rest_sents = sum(len(v) for v in rest_sents.values())
    targets = {}
    for num, sents in rest_sents.items():
        targets[num] = max(8, round(REST_BUDGET * len(sents) / total_rest_sents))
    diff = REST_BUDGET - sum(targets.values())
    biggest = max(targets, key=lambda k: targets[k])
    targets[biggest] += diff
    for num in sorted(rest_sents, key=int):
        chapters.append((num, 'c' + num.zfill(2), adjust(rest_sents[num], targets[num])))

    # build shot list with durations
    shots = []  # (id, text)
    for key, prefix, texts in chapters:
        for i, text in enumerate(texts, 1):
            shots.append((f'{prefix}-{i:02d}', text))

    total_words = sum(words(x[1]) for x in shots)
    rate = total_words / TOTAL_SECONDS  # words per second
    rows = []
    for sid, text in shots:
        d = words(text) / rate
        d = min(max(d, 1.6), 12.0)
        rows.append([sid, d, text])
    # scale to total
    scale = TOTAL_SECONDS / sum(r[1] for r in rows)
    for r in rows:
        r[1] = round(r[1] * scale, 1)
    # pause after "The river boiled."
    for r in rows:
        if 'The river boiled.' in r[2]:
            r[1] = round(r[1] + 1.5, 1)
    # overrides
    for r in rows:
        if r[0] in OVERRIDES:
            r[1] = OVERRIDES[r[0]]

    with open(OUT, 'w', encoding='utf-8') as f:
        for sid, d, text in rows:
            f.write(f'{sid}\t{d}\t{text}\n')

    total = sum(r[1] for r in rows)
    print(f'{len(rows)} shots, {total:.0f}s = {int(total//60)}:{int(total%60):02d}')
    print(f'min {min(r[1] for r in rows)}s, max {max(r[1] for r in rows)}s')
    for key, prefix, texts in chapters:
        print(f'  {prefix}: {len(texts)}')


if __name__ == '__main__':
    main()
