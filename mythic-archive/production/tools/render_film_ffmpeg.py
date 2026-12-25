#!/usr/bin/env python3
"""Render the locked HyperFrames composition with ffmpeg alone (no Chrome).

Why this exists (25 Dec 2026): HyperFrames' renderer needs a headless Chrome,
which this sandbox does not have and cannot download (proxy-blocked). This
script replicates the composition in index.html exactly from the same data
(make_film.py output): per-shot clips with cumulative-start frame counts,
alternating Ken Burns 1.03 <-> 1.10 (even shots push in, odd pull back),
title-card overlay (fade in 47.28s/1.4s, out 68.88s/1.4s for film 001),
1.6s fade-from-black head, 2.5s fade-to-black tail, and the 160 audio clips
placed at their CLIPS.csv starts (index.html data-start/data-duration).

Run from the film folder:  python3 ../../tools/render_film_ffmpeg.py [--limit N]
Groups are encoded separately (resumable: existing group files are skipped),
concatenated stream-copy, then audio is muxed. Output: ./final.mp4
Requires: pip imageio-ffmpeg (PyPI wheel bundles a static ffmpeg with libx264).
"""
import os, re, sys, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.join(HERE, '..', 'projects', '001-nymeria')
FPS = 30
W, H = 1920, 1080
CRF = '16'
PRESET = 'fast'
GROUP_SECONDS = 150.0


def ffmpeg_exe():
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def parse_index():
    html = open(os.path.join(PROJ, 'index.html'), encoding='utf-8').read()
    shots = []
    for m in re.finditer(r'id="clip-([^"]+)"[^>]*data-start="([\d.]+)" data-duration="([\d.]+)"[^>]*>\s*<div[^>]*><img src="([^"]+)"', html):
        shots.append(dict(sid=m.group(1), start=float(m.group(2)), dur=float(m.group(3)), src=m.group(4)))
    shots.sort(key=lambda s: s['start'])
    tm = re.search(r'id="title-card"[^>]*data-start="([\d.]+)" data-duration="([\d.]+)"', html)
    title = (float(tm.group(1)), float(tm.group(1)) + float(tm.group(2))) if tm else None
    rm = re.search(r'data-composition-id="main" data-start="[\d.]+" data-duration="([\d.]+)"', html)
    total = float(rm.group(1))
    audios = []
    for m in re.finditer(r'<audio id="au-\d+" src="([^"]+)" data-start="([\d.]+)" data-duration="([\d.]+)"', html):
        audios.append(dict(src=m.group(1), start=float(m.group(2)), dur=float(m.group(3))))
    return shots, title, total, audios


def make_title_png(path):
    from PIL import Image, ImageDraw, ImageFont
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    serif_b = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
    serif = '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'
    title_f = ImageFont.truetype(serif_b, 92)
    sub_f = ImageFont.truetype(serif, 30)
    title = 'She Burned 10,000 Ships'
    sub = 'THE NIGHT THE RIVER BURNED'
    tw = sum(d.textlength(c, font=title_f) for c in title) + 0.02 * 92 * len(title)
    # soft dark shadow under all text (mirrors the CSS text-shadow) for legibility
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    sd.text(((W - tw) / 2 + 3, 455), title, font=title_f, fill=(0, 0, 0, 190))
    from PIL import ImageFilter
    sh = sh.filter(ImageFilter.GaussianBlur(3))
    img.alpha_composite(sh)
    d = ImageDraw.Draw(img)
    d.text(((W - tw) / 2, 452), title, font=title_f, fill=(243, 233, 210, 255))
    # letterspaced subtitle (0.55em tracking in the CSS)
    track = 0.55 * 30
    sw = sum(d.textlength(c, font=sub_f) for c in sub) + track * (len(sub) - 1)
    x = (W - sw) / 2
    for c in sub:
        d.text((x, 452 + 92 + 26), c, font=sub_f, fill=(205, 187, 150, 255))
        x += d.textlength(c, font=sub_f) + track
    y = 452 + 92 + 26 + 30 + 34
    d.line([(W / 2 - 170, y), (W / 2 + 170, y)], fill=(205, 187, 150, 217), width=2)
    img.save(path)
    print('title png:', path)


def groups_of(shots, title):
    """Chunk clips into ~GROUP_SECONDS groups; keep the title window in one group."""
    groups, cur, cur_dur = [], [], 0.0
    for i, s in enumerate(shots):
        if cur and cur_dur + s['dur'] > GROUP_SECONDS:
            groups.append(cur); cur, cur_dur = [], 0.0
        cur.append((i, s)); cur_dur += s['dur']
        if title and s['start'] + s['dur'] >= title[1] and cur[0][1]['start'] < title[0]:
            groups.append(cur); cur, cur_dur = [], 0.0  # close group right after title window
    if cur:
        groups.append(cur)
    return groups


def encode_group(ff, gidx, group, title, total, title_png, workdir, gapmap):
    out = os.path.join(workdir, f'group{gidx:02d}.mp4')
    if os.path.exists(out):
        print(f'group{gidx:02d} exists, skipping'); return out
    gstart = group[0][1]['start']
    gend = group[-1][1]['start'] + group[-1][1]['dur']
    g0 = gstart - gapmap.get(group[0][0], 0) / FPS  # group-local t=0 incl. leading gap
    has_title = title and group[0][1]['start'] < title[1] and gend > title[0]
    inputs, chains, seg_labels = [], [], []
    for k, (i, s) in enumerate(group):
        gf = gapmap.get(i, 0)
        if gf > 0:  # timeline gap before this clip: black frames (composition shows black)
            chains.append(
                f"color=c=black:s={W}x{H}:r={FPS}:d={gf/FPS:.3f},trim=end_frame={gf},"
                f"setsar=1,settb=1/{FPS}[g{k}]")
            seg_labels.append(f'[g{k}]')
        f0 = round(s['start'] * FPS)
        frames = max(1, round((s['start'] + s['dur']) * FPS) - f0)
        inputs += ['-i', os.path.join(PROJ, s['src'])]
        if i % 2 == 0:
            z = f"1.03+0.07*on/max(1,{frames-1})"
        else:
            z = f"1.10-0.07*on/max(1,{frames-1})"
        chains.append(
            f"[{k}:v]scale=2880:1620:force_original_aspect_ratio=increase,crop=2880:1620,"
            f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={FPS},"
            f"setsar=1[v{k}]")
        seg_labels.append(f'[v{k}]')
    labels = ''.join(seg_labels)
    chains.append(f"{labels}concat=n={len(seg_labels)}:v=1:a=0[vcat]")
    if has_title:
        ti = len(group)
        t_in, t_out = title[0] + 1.2 - g0, title[1] - 2.2 - g0
        inputs += ['-loop', '1', '-framerate', str(FPS), '-t', f'{gend-g0:.2f}', '-i', title_png]
        chains.append(
            f"[{ti}:v]format=yuva420p,fade=t=in:st={t_in:.2f}:d=1.4:alpha=1,"
            f"fade=t=out:st={t_out:.2f}:d=1.4:alpha=1,setpts=PTS-STARTPTS[vtit]")
        chains.append("[vcat][vtit]overlay=0:0:eof_action=endall[vov]")
        cur = 'vov'
    else:
        cur = 'vcat'
    # head / tail black fades (group-local times)
    fchain = []
    if gstart == 0:
        fchain.append("fade=t=in:st=0:d=1.6")
    if abs(gend - total) < 0.6:
        fchain.append(f"fade=t=out:st={gend-g0-2.5:.2f}:d=2.5")
    if fchain:
        chains.append(f"[{cur}]{','.join(fchain)}[vout]")
    else:
        chains.append(f"[{cur}]null[vout]")
    fc = os.path.join(workdir, f'group{gidx:02d}.txt')
    open(fc, 'w').write(';\n'.join(chains))
    cmd = [ff, '-y', '-hide_banner', '-loglevel', 'error'] + inputs + [
        '-filter_complex', open(fc).read(), '-map', '[vout]',
        '-c:v', 'libx264', '-crf', CRF, '-preset', PRESET, '-pix_fmt', 'yuv420p',
        '-r', str(FPS), '-video_track_timescale', str(FPS), out]
    print(f'encoding group{gidx:02d}: {len(group)} clips {gstart:.1f}s-{gend:.1f}s title={has_title} ...', flush=True)
    subprocess.run(cmd, check=True)
    print(f'group{gidx:02d} done: {os.path.getsize(out)/1e6:.1f} MB', flush=True)
    return out


def main():
    limit = int(sys.argv[sys.argv.index('--limit') + 1]) if '--limit' in sys.argv else None
    final_path = os.path.join(PROJ, 'final.mp4')
    if os.path.exists(final_path) and os.path.getsize(final_path) > 10_000_000 and '--force' not in sys.argv:
        print('final.mp4 already exists:', final_path, f"{os.path.getsize(final_path)/1e6:.1f} MB",
              '(use --force to re-render)')
        return
    ff = ffmpeg_exe()
    shots, title, total, audios = parse_index()
    print(f'{len(shots)} shot clips, {len(audios)} audio clips, total {total}s, title {title}')
    workdir = os.path.join(PROJ, 'render-work')
    os.makedirs(workdir, exist_ok=True)
    title_png = os.path.join(workdir, 'title.png')
    make_title_png(title_png)
    groups = groups_of(shots, title)
    print(f'{len(groups)} groups')
    if limit:
        groups = groups[:limit]
    video = os.path.join(workdir, 'video.mp4')
    if os.path.exists(video) and os.path.getsize(video) > 1_000_000 and '--force' not in sys.argv:
        print(f'video.mp4 exists ({os.path.getsize(video)/1e6:.1f} MB) - resuming at audio mux')
    else:
        gapmap = {}
        for i in range(1, len(shots)):
            prev_end = shots[i-1]['start'] + shots[i-1]['dur']
            gf = round(shots[i]['start'] * FPS) - round(prev_end * FPS)
            if gf > 0:
                gapmap[i] = gf
        if gapmap:
            print('timeline gaps (frames):', {shots[i]['sid']: f for i, f in gapmap.items()})
        files = [encode_group(ff, gi, g, title, total, title_png, workdir, gapmap) for gi, g in enumerate(groups)]
        if limit:
            print('limit reached - stopping after', limit, 'group(s)'); return
        concat_list = os.path.join(workdir, 'concat.txt')
        with open(concat_list, 'w') as f:
            for p in files:
                f.write(f"file '{os.path.abspath(p)}'\n")
        subprocess.run([ff, '-y', '-hide_banner', '-loglevel', 'error', '-f', 'concat', '-safe', '0',
                        '-i', concat_list, '-c', 'copy', '-video_track_timescale', str(FPS), video], check=True)
        print('video concatenated:', os.path.getsize(video) / 1e6, 'MB')
        for p in files:  # free disk: groups no longer needed once concatenated
            os.remove(p)
    # audio: delay every clip to its start, amix (normalize off = original levels)
    inputs, chains = [], []
    for k, a in enumerate(audios):
        inputs += ['-i', os.path.join(PROJ, a['src'])]
        # input 0 is video.mp4, so the k-th mp3 is stream index k+1
        chains.append(f"[{k+1}:a]atrim=0:{a['dur']:.2f},asetpts=PTS-STARTPTS,adelay={int(round(a['start']*1000))}:all=1[a{k}]")
    chains.append(f"anullsrc=r=44100:cl=stereo:d={total:.2f}[sil]")
    labels = '[sil]' + ''.join(f'[a{k}]' for k in range(len(audios)))
    chains.append(f"{labels}amix=inputs={len(audios)+1}:normalize=0:duration=first,atrim=0:{total:.2f}[aout]")
    fc = os.path.join(workdir, 'audio.txt')
    open(fc, 'w').write(';\n'.join(chains))
    final = os.path.join(PROJ, 'final.mp4')
    subprocess.run([ff, '-y', '-hide_banner', '-loglevel', 'error', '-i', video] + inputs + [
        '-filter_complex', open(fc).read(), '-map', '0:v', '-map', '[aout]',
        '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', f'{total:.2f}',
        '-movflags', '+faststart', final], check=True)
    print('FINAL:', final, f"{os.path.getsize(final)/1e6:.1f} MB")
    r = subprocess.run([ff, '-i', final], capture_output=True, text=True)
    for line in r.stderr.splitlines():
        if 'Duration' in line or 'Stream' in line:
            print(line.strip())


if __name__ == '__main__':
    main()
