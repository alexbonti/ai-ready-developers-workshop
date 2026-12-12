"""Managers' cut of the SDLC hands-on videos (S1 facilitator run, S2 setup loop, S3 full run).
S1 and S2 carry the step names only; S3 carries the brief's captions word for word.
Same building blocks as make-agentic.py: S = held still, P = still from a PNG, L = live clip sped up to a target length.
S1 is built from the recording's .cuts file: idle gaps cut to a short hold, long Claude turns sped up.
Usage: make-sdlc.py [S1 S2 S3]  (default: all)"""
import subprocess, os, sys, textwrap
VD = r'C:\Users\Welcome\Documents\taskflow-agentic\videos'; WORK = os.path.join(VD, 'cut-sdlc')
OUT = r'C:\Users\Welcome\Videos\ai-ready-managers-sdlc'
os.makedirs(WORK, exist_ok=True); os.makedirs(OUT, exist_ok=True)
FONT = "C\\:/Windows/Fonts/segoeui.ttf"; BG = '0x262a3d'; BAR = '0x11121a'; H = 950; BH = 130
def run(a): subprocess.check_call(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y'] + a)
def dur(p): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).decode())
def esc(p): return p.replace('\\', '/').replace(':', '\\:')

def warn_masks(mkv, ts):
    """Rows where Claude Code's orange weekly-limit warning shows (x 870-1900); never show usage on screen."""
    rows = set()
    for t in ts:
        b = subprocess.check_output(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-ss', f'{t:.2f}', '-i', mkv, '-frames:v', '1',
                                     '-vf', 'crop=1030:1000:870:36,format=rgb24', '-f', 'rawvideo', '-'])
        for y in range(1000):
            r = b[y * 3090:(y + 1) * 3090]; n = 0
            for x in range(0, 3090, 3):
                if r[x] > 200 and 140 < r[x + 1] < 210 and r[x + 2] < 90: n += 1
            if n > 40: rows.add(y + 36)
    return [f'drawbox=x=860:y={y - 6}:w=1050:h=13:color={BG}:t=fill' for y in sorted(rows)]

def frame(view, masks=()):
    if view == 'img':  # a clean screenshot, fitted into the picture area
        return [f'scale=1920:{H}:force_original_aspect_ratio=decrease:flags=lanczos', f'pad=1920:1080:(ow-iw)/2:(({H}-ih)/2):0xf5f6f8']
    if view == 'web':  # Chrome page area; hide the extension's "Claude is working here" and "Opening a page" badges
        return ['drawbox=x=815:y=180:w=280:h=60:color=white:t=fill', 'crop=1890:846:6:182', 'scale=1920:-2:flags=lanczos', f'pad=1920:1080:0:(({H}-ih)/2):{BG}']
    return list(masks) + ['crop=1920:972:0:36', f'scale=-2:{H}:flags=lanczos', f'pad=1920:1080:(ow-iw)/2:0:{BG}']

def caption(name, i, cap):
    tf = os.path.join(WORK, f'{name}-{i}.txt')
    open(tf, 'w', encoding='utf-8', newline='\n').write('\n'.join(textwrap.wrap(cap, 78)))
    return f"drawtext=fontfile='{FONT}':textfile='{esc(tf)}':expansion=none:fontcolor=white:fontsize=40:line_spacing=10:x=(w-tw)/2:y={H}+({BH}-th)/2"

def seg(name, i, kind, src, t, d=2.5, cap='', view='term', t1=None, extra=()):
    enc = ['-r', '15', '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', '-an']
    p = os.path.join(WORK, f'{name}-{i:03d}.mp4')
    if kind == 'P':
        vf = list(extra) + frame(view) + [f'drawbox=x=0:y={H}:w=1920:h={BH}:color={BAR}:t=fill', caption(name, i, cap)]
        run(['-loop', '1', '-t', f'{d:.2f}', '-i', src, '-vf', ','.join(vf)] + enc + [p]); return p
    mkv = os.path.join(VD, src + '.mkv')
    masks = warn_masks(mkv, [t] if t1 is None else [t, (t + t1) / 2, t1 - 0.2]) if view == 'term' else []
    vf = list(extra) + frame(view, masks) + [f'drawbox=x=0:y={H}:w=1920:h={BH}:color={BAR}:t=fill', caption(name, i, cap)]
    if kind == 'L':
        span = t1 - t; sp = max(1.0, span / d) if d else 1.0
        run(['-ss', f'{t:.2f}', '-t', f'{span:.2f}', '-i', mkv, '-vf', ','.join([f'setpts=PTS/{sp:.3f}'] + vf)] + enc + [p])
    else:
        png = os.path.join(WORK, f'{name}-{i:03d}.png')
        run(['-ss', f'{t:.2f}', '-i', mkv, '-frames:v', '1', png])
        run(['-loop', '1', '-t', f'{d:.2f}', '-i', png, '-vf', ','.join(vf)] + enc + [p])
    return p

def S(src, t, cap, d=2.5, view='term', extra=()): return dict(kind='S', src=src, t=t, d=d, cap=cap, view=view, extra=extra)
def P(png, cap, d=4, view='web', extra=()): return dict(kind='P', src=png, t=0, d=d, cap=cap, view=view, extra=extra)
def L(src, t0, t1, cap, view='term', d=9.0): return dict(kind='L', src=src, t=t0, t1=t1, cap=cap, view=view, d=d)

# ---- S1: the facilitator run, near real time ----
def s1_plan(src='S1-facilitator', end=1222.6, hold=4.0, slow_over=60.0, speed=3.0):
    steps = [(0, 'Setup'), (31.8, 'Plan 1'), (171.7, 'Plan 2'), (315.8, 'Plan 3'), (430.0, 'Build'), (1113.5, 'Review & ship')]
    web = [(14.4, 18.5), (286.3, 310.6), (418.6, 424.8), (1080.0, 1108.2), (1187.5, 1217.9)]
    cuts = [l.split() for l in open(os.path.join(VD, src + '.cuts')) if l.strip()]
    pieces = []  # (t0, t1, speed)
    t = 0.0
    for a, b, kind, _ in cuts:
        a, b = float(a), float(b)
        if a >= end: break
        if a > t: pieces.append((t, a, 1.0))
        inweb = any(w0 - 1 <= a and b <= w1 + 1 for w0, w1 in web)
        if kind == 'judge' and not inweb: pieces.append((a, min(b, a + hold), 1.0))
        elif kind == 'work': pieces.append((a, b, speed if b - a > slow_over else 1.0))
        else: pieces.append((a, b, 1.0))
        t = b
    if t < end: pieces.append((t, end, 1.0))
    bounds = sorted({x for s, _ in steps for x in [s]} | {x for w in web for x in w})
    out = []
    for t0, t1, sp in pieces:
        cuts_at = [x for x in bounds if t0 < x < t1]
        for a, b in zip([t0] + cuts_at, cuts_at + [t1]):
            if b - a < 0.3: continue
            mid = (a + b) / 2
            cap = [c for s, c in steps if s <= mid][-1]
            view = 'web' if any(w0 <= mid <= w1 for w0, w1 in web) else 'term'
            out.append(dict(kind='L', src=src, t=a, t1=b, cap=cap, view=view, d=(b - a) / sp))
    return out + [S(src, 1229, 'Review & ship', 5)]  # /usage, scrolled to the session block only

V = {
 'S1-facilitator': s1_plan,
 'S2-setup': lambda: [
  L('S2-setup', 4, 16, 'Connect', d=5), L('S2-setup', 16, 33, 'Connect', d=6),
  L('S2-setup', 34, 36.6, 'Connect', 'web', d=3), L('S2-setup', 39, 40.8, 'Connect', 'web', d=3), L('S2-setup', 46, 58, 'Connect', d=4), L('S2-setup', 72, 81, 'Connect', d=5),
  L('S2-setup', 82, 104, 'Clone', d=7), L('S2-setup', 104, 118, 'Clone', d=6), L('S2-setup', 162, 172, 'Clone', d=5),
  L('S2-setup', 198, 206, 'Clone', 'web', d=5), L('S2-setup', 207, 252, 'Clone', d=14)],
 'S3-full': lambda: [
  S('S3-full', 15, 'Step: /grill-me with the problem.', 3), S('S3-full', 56, 'Step: /grill-me with the problem.', 5),
  S('S3-full', 118, 'Result: every decision made by a person.', 6),
  S('S3-full', 153, 'Step: /to-spec, then /to-tickets.', 2.5), S('S3-full', 268, 'Step: /to-spec, then /to-tickets.', 2.5),
  P(os.path.join(VD, 'shots', 'S3-issues.png'), 'Result: the spec and the tickets, as GitHub issues.', 5,
    extra=['drawbox=x=20:y=985:w=170:h=40:color=white:t=fill']),
  S('S3-full', 386, 'Step: /implement, one ticket at a time. We skip to the end.', 4),
  S('S3-full', 2388, 'Result: every ticket built, each one tested.', 5),
  P(os.path.join(OUT, 'S3-dashboard.png'), "Result: the finished dashboard: every project's progress, in one place.", 4.5, 'img'),
  S('S3-full', 2427, 'Step: /pr.', 3),
  L('S3-full', 2539, 2561, 'Result: the pull request on GitHub, ready for a person to review.', 'web', d=14),
  S('S3-full', 2570, 'Step: /usage.', 2.5),
  S('S3-full', 2578, 'Result: what the whole feature cost.', 5, extra=[f'drawbox=x=0:y=560:w=1920:h=452:color={BG}:t=fill'])],
}
names = [n for n in V if not sys.argv[1:] or n.split('-')[0] in sys.argv[1:]]
for name in names:
    parts = [seg(name, i, **s) for i, s in enumerate(V[name]())]
    lst = os.path.join(WORK, name + '.txt')
    open(lst, 'w').write(''.join(f"file '{p.replace(chr(92), '/')}'\n" for p in parts))
    dst = os.path.join(OUT, name + '.mp4')
    run(['-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', dst])
    print(name, f'{dur(dst):.1f}s', dst)
