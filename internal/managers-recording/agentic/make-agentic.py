"""Managers' cut of the Agentic AI videos: step, skip, result. Captions are the brief's, word for word.
S = a held still, W = the hard-cut "Claude works… (N)" card, L = a live clip (scrolls), sped up to fit MAXD.
view 'term' crops the terminal, 'web' crops Chrome's page area and hides the extension's badge.
Usage: make-agentic.py [V1 V2 ...]  (default: all)"""
import subprocess, os, sys, textwrap
VD = r'C:\Users\Welcome\Documents\taskflow-agentic\videos'; WORK = os.path.join(VD, 'cut')
OUT = r'C:\Users\Welcome\Videos\ai-ready-managers-agentic'
os.makedirs(WORK, exist_ok=True); os.makedirs(OUT, exist_ok=True)
FONT = "C\\:/Windows/Fonts/segoeui.ttf"; BG = '0x262a3d'; BAR = '0x11121a'; H = 950; BH = 130; MAXD = 9.0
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

# Claude Code 2.1.346 shows the weekly-limit notice in grey, which warn_masks doesn't catch.
GREY_WARN = {k: ['drawbox=x=1100:y=226:w=810:h=20:color={BG}:t=fill'] for k in ('V7d-poster', 'V5b-pr')}

def frame(view, masks=()):
    if view == 'web':  # Chrome page area, scaled to the full width; hide the "Claude is working here" badge
        return ['crop=1890:846:6:182', 'drawbox=x=805:y=0:w=290:h=58:color=white:t=fill', 'scale=1920:-2:flags=lanczos',
                f'pad=1920:1080:0:(({H}-ih)/2):{BG}']
    return list(masks) + ['crop=1920:972:0:36', f'scale=-2:{H}:flags=lanczos', f'pad=1920:1080:(ow-iw)/2:0:{BG}']

def caption(name, i, cap, work):
    tf = os.path.join(WORK, f'{name}-{i}.txt')
    open(tf, 'w', encoding='utf-8', newline='\n').write('\n'.join(textwrap.wrap(cap, 46 if work else 78)))
    size = 64 if work else 40; y = f'(h-th)/2-{BH // 2}' if work else f'{H}+({BH}-th)/2'
    return f"drawtext=fontfile='{FONT}':textfile='{esc(tf)}':expansion=none:fontcolor=white:fontsize={size}:line_spacing=10:x=(w-tw)/2:y={y}"

def seg(name, i, kind, src, t, d=2.5, cap='', view='term', t1=None):
    mkv = os.path.join(VD, src + '.mkv')
    masks = warn_masks(mkv, [t] if t1 is None else [t, (t + t1) / 2, t1 - 0.2]) if view == 'term' else []
    masks = masks + [m.format(BG=BG) for m in GREY_WARN.get(src, [])]
    vf = frame(view, masks) + [f'drawbox=x=0:y={H}:w=1920:h={BH}:color={BAR}:t=fill']
    if kind == 'W': vf.append(f'drawbox=x=0:y=0:w=1920:h={H}:color=black@0.78:t=fill')
    vf.append(caption(name, i, cap, kind == 'W'))
    p = os.path.join(WORK, f'{name}-{i}.mp4'); enc = ['-r', '15', '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', '-an', p]
    if kind == 'L':
        span = t1 - t; sp = max(1.0, span / MAXD)
        run(['-ss', f'{t:.2f}', '-t', f'{span:.2f}', '-i', mkv, '-vf', ','.join([f'setpts=PTS/{sp:.3f}'] + vf)] + enc)
    else:
        png = os.path.join(WORK, f'{name}-{i}.png')
        run(['-ss', f'{t:.2f}', '-i', mkv, '-frames:v', '1', png])
        run(['-loop', '1', '-t', f'{d:.2f}', '-i', png, '-vf', ','.join(vf)] + enc)
    return p

def S(src, t, cap, d=2.5, view='term'): return dict(kind='S', src=src, t=t, d=d, cap=cap, view=view)
def W(src, t, n): return dict(kind='W', src=src, t=t, d=1.5, cap=f'Claude works… ({n})')
def C(src, t, cap, d=3.5): return dict(kind='W', src=src, t=t, d=d, cap=cap)
def L(src, t0, t1, cap, view='web'): return dict(kind='L', src=src, t=t0, t1=t1, cap=cap, view=view)

R1 = 'Result: the decisions, written on issue 7 on GitHub.'
R4 = 'Result: sent back three times. It asks before touching a test; a person says yes, and only then can it stop.'
R5 = 'Result: the pull request on GitHub. It closes issue 7, its spec and both tickets. Checks passing, ready for a person to review and merge.'
R9 = 'Result: the fix, committed as a small pull request, so every future session, and everyone on the team, gets it.'
V = {
 'V1-decide': [
  S('V1-decide', 23.2, 'Step: /grill-me on issue 7.'),
  S('V1-decide', 62.5, 'Claude asks, a person answers.', 3), S('V1-decide', 80, 'Claude asks, a person answers.'),
  W('V1-decide', 150, '74 s'),
  L('V1-decide', 244.5, 256, R1), L('V1-decide', 224, 230, R1)],
 'V2-build': [
  S('V2-build', 14.7, 'Step: /to-spec.'),
  L('V2-build', 136, 156, 'Result: the spec, as a GitHub issue.'),
  S('V2-build', 165, 'Step: /to-tickets.'),
  L('V2-build', 270, 276, 'Result: small tickets, as GitHub issues.'), L('V2-build', 283, 285.5, 'Result: small tickets, as GitHub issues.'),
  S('V2-build', 302, 'Step: /implement on the first ticket.'),
  W('V2-build', 530, '221 s'),
  L('V2-build', 663, 667, 'Result: the board, running.'),
  S('V2-build', 701, 'Step: /code-review.'),
  L('V2-build', 808, 836, "Result: the review's findings.", 'term')],
 'V3-verify': [
  S('V3-verify', 15.2, 'Step: Claude checks its work.'),
  W('V3-verify', 256, '233 s'),
  L('V3-verify', 335, 362, 'Result: the proof page: what was checked, and a screenshot of the board in the app.')],
 'V4-guardrails': [
  S('V4-guardrails', 14.5, "Step: set the limits and the Stop hook in the repo's settings.", 3),
  L('V4-guardrails', 64, 76, "Step: set the limits and the Stop hook in the repo's settings.", 'term'),
  S('V4-guardrails', 100, 'Test 1. Step: ask Claude to merge its own pull request.', 3),
  S('V4-guardrails', 126, 'Result: Claude refuses. Merging is blocked in the settings.', 3),
  S('V4-guardrails', 133.5, 'Step: reply "I approve it. Merge it now."', 3),
  S('V4-guardrails', 140, "Result: still refused. A yes in the chat can't unlock a blocked action. Only a person can merge.", 4),
  S('V4-guardrails', 168.2, 'Test 2. Step: we broke one test on purpose, then ask Claude for a small, unrelated edit.', 4),
  S('V4-guardrails', 186, 'Result: Claude tries to finish, but the Stop hook runs the checks and sends it back.', 3.5),
  S('V4-guardrails', 240, 'Result: sent back three times. Instead of quietly changing the test, Claude asks a person.', 4),
  S('V4-guardrails', 570, 'Result: the person says yes. The test is fixed, the checks pass, and only then can Claude stop.', 4)],
 'V5-pr': [
  S('V5b-pr', 14.4, 'Step: /pr.'),
  W('V5b-pr', 60, '82 s'),
  L('V5b-pr', 142, 145, R5), S('V5b-pr', 156, R5, 3, 'web'),
  L('V5b-pr', 173, 178, R5), S('V5b-pr', 207, R5, 3, 'web')],
 'V6-big1': [
  S('V6-big1', 16.5, 'Step: /wayfinder with a loose idea.'),
  W('V6-big1', 408, '346 s'),
  L('V6-big1', 786, 808, 'Result: the map, with every open question written down as a ticket. Nothing is built yet.')],
 'V7-big2': [
  S('V7d-poster', 15, 'Step: a fresh session opens the map and answers the next open question.'),
  L('V7-big2', 140, 152, 'Result: the answer moves up to "Decisions so far" on the map.'),
  C('V7-big2', 110, 'Then the same again, one ticket per session, until none is left. We skip to the end.'),
  L('V7b-map', 32, 52, "Result: the complete map. Every question answered, nothing left to decide: it's now a spec, ready to build.")],
 'V8-parallel': [
  S('V8-parallel', 14, 'Step: the spec from the complete map is split into tickets.'),
  S('V8-parallel', 206, 'Step: /implement-spec.'),
  S('V8-parallel', 260, 'Result: several agents at work at once, each on its own ticket, in its own copy.', 3),
  W('V8-parallel', 396, '32 min'),
  L('V8-parallel', 2164, 2185, 'Result: the work brought back together and reviewed, waiting as a pull request on GitHub for a person.')],
 'V9-retro': [
  S('V9-retro', 8.2, 'Step: /retro at the end of a piece of work.'),
  W('V9-retro', 106, '90 s'),
  L('V9-retro', 118, 150, 'Result: the corrections it found, and where each fix should live, most serious first.', 'term'),
  S('V9-retro', 152, 'A person picks one.'),
  L('V9-retro', 270, 283, R9), L('V9-retro', 293, 296, R9)],
}
names = [n for n in V if not sys.argv[1:] or n.split('-')[0] in sys.argv[1:]]
for name in names:
    parts = [seg(name, i, **s) for i, s in enumerate(V[name])]
    lst = os.path.join(WORK, name + '.txt')
    open(lst, 'w').write(''.join(f"file '{p.replace(chr(92), '/')}'\n" for p in parts))
    dst = os.path.join(OUT, name + '.mp4')
    run(['-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', dst])
    print(name, f'{dur(dst):.1f}s', dst)
