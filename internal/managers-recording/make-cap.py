"""Managers' cut of the Foundations videos: step, skip, result. Every segment is a held frame from a
raw recording, with one caption, optional yellow boxes on the line that proves the caption, and the
cross-session part of /usage masked. Usage: make-cap.py [F1 F2 ...]  (default: all)
Box coordinates are in 'k' space: the terminal area (crop 1920x972 at y36) scaled to 1280 wide."""
import subprocess, os, sys, textwrap
ROOT = r'C:\Users\Welcome\Documents\taskflow-foundations'
VD = os.path.join(ROOT, 'videos'); WORK = os.path.join(VD, 'cap'); OUT = r'C:\Users\Welcome\Videos\ai-ready-managers-foundations'
os.makedirs(WORK, exist_ok=True)
FONT = "C\\:/Windows/Fonts/segoeui.ttf"; BG = '0x262a3d'; BAR = '0x11121a'; H = 950; BH = 130
S = 1.5 * H / 972; PADX = 22
def run(a): subprocess.check_call(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y'] + a)
def dur(p): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).decode())
def esc(p): return p.replace('\\', '/').replace(':', '\\:')

def seg(name, i, src, t, d, cap='', boxes=(), mask=None, work=False):
    png = os.path.join(WORK, f'{name}-{i}.png')
    run(['-ss', f'{t:.2f}', '-i', os.path.join(VD, src + '.mkv'), '-frames:v', '1', png])
    vf = ['crop=1920:972:0:36', f'scale=-2:{H}:flags=lanczos', f'pad=1920:1080:(ow-iw)/2:0:{BG}',
          f'drawbox=x=0:y={H}:w=1920:h={BH}:color={BAR}:t=fill']
    if mask:
        my = int((mask - 36) * H / 972); vf.append(f'drawbox=x=0:y={my}:w=1920:h={H - my}:color={BG}:t=fill')
    for x, y, w, h in boxes:
        vf.append(f'drawbox=x={int(PADX + x * S) - 8}:y={int(y * S) - 6}:w={int(w * S) + 16}:h={int(h * S) + 12}:color=0xffd24a:t=4')
    if work: vf.append(f'drawbox=x=0:y=0:w=1920:h={H}:color=black@0.72:t=fill')
    if cap:
        tf = os.path.join(WORK, f'{name}-{i}.txt')
        open(tf, 'w', encoding='utf-8', newline='\n').write('\n'.join(textwrap.wrap(cap, 78)))
        size = 64 if work else 40; y = f'(h-th)/2-{BH // 2}' if work else f'{H}+({BH}-th)/2'
        vf.append(f"drawtext=fontfile='{FONT}':textfile='{esc(tf)}':expansion=none:fontcolor=white:fontsize={size}:line_spacing=10:x=(w-tw)/2:y={y}")
    p = os.path.join(WORK, f'{name}-{i}.mp4')
    run(['-loop', '1', '-t', f'{d:.2f}', '-i', png, '-vf', ','.join(vf), '-r', '15', '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', '-an', p])
    return p

def W(src, t, secs): return dict(src=src, t=t, d=1.5, cap=f'Claude works… ({secs} s)' if isinstance(secs, int) else f'Claude works… ({secs})', work=True)
def C(src, t, d, cap, *boxes, mask=None): return dict(src=src, t=t, d=d, cap=cap, boxes=boxes, mask=mask)

V = {
 'F1-lazy-sorting': [
  C('F1-lazy-sorting', 11, 2.5, 'Fresh session. Cost: $0.'),
  C('F1-lazy-sorting', 19.1, 3, 'Step 1: one line. "Add sorting to the tasks endpoint."', (16, 128, 215, 16)),
  W('F1-lazy-sorting', 67.5, 45),
  C('F1-lazy-sorting', 67.5, 5, 'Result: it works. It also added 4 sort fields and a descending order. We asked for none of them.', (16, 266, 925, 16)),
  C('F1-lazy-sorting', 92.8, 3, 'Step 2: one correction.', (16, 488, 640, 16)),
  W('F1-lazy-sorting', 123, 21),
  C('F1-lazy-sorting', 123, 3, 'Result: done. 2 min 27 s, $0.36.', (16, 389, 595, 16)),
  C('F1-lazy-sorting', 158, 4, 'Result: done. 2 min 27 s, $0.36.', mask=495)],
 'F2-spec-sorting': [
  C('F2-spec-sorting', 11, 2.5, 'Fresh session. Cost: $0.'),
  C('F2-spec-sorting', 29.8, 4, 'Step 1: a five-part prompt: goal, where, rules, example, done when.', (16, 128, 1250, 136)),
  W('F2-spec-sorting', 74, 33),
  C('F2-spec-sorting', 74, 4, 'Result: exactly what we asked. No corrections.', (12, 220, 915, 16)),
  C('F2-spec-sorting', 113.5, 4, 'Done. 1 min 42 s, $0.24.', mask=495)],
 'F3-rushed-pagination': [
  C('F3-rushed-pagination', 11, 2.5, 'Fresh session. No skill.'),
  C('F3-rushed-pagination', 19, 3, 'Step 1: a rushed one-liner. "Add pagination to GET /tasks."', (16, 128, 175, 16)),
  W('F3-rushed-pagination', 97.2, 42),
  C('F3-rushed-pagination', 97.2, 7, 'Result: built. Claude made 14 decisions without asking.', (16, 281, 560, 214)),
  C('F3-rushed-pagination', 118.5, 3, 'Step 2: correction 1, keep the change to this one endpoint.', (16, 452, 540, 16)),
  W('F3-rushed-pagination', 146.9, 19),
  C('F3-rushed-pagination', 146.9, 4, 'Result: the total count disappeared.', (16, 389, 1200, 16)),
  C('F3-rushed-pagination', 163.1, 3, 'Step 3: correction 2, newest first.', (16, 480, 260, 16)),
  W('F3-rushed-pagination', 200, 27),
  C('F3-rushed-pagination', 200, 4, 'Result: now there are two sort orders.', (16, 374, 1235, 26)),
  C('F3-rushed-pagination', 242, 4, 'Done. 3 min 51 s, $0.44.', mask=495)],
 'F4-spec-first-skill': [
  C('F4-spec-first-skill', 32.1, 3.5, 'Step 1: ask Claude to write the skill, using our skill anatomy.', (16, 128, 700, 118)),
  W('F4-spec-first-skill', 58, 6),
  C('F4-spec-first-skill', 58, 3, 'Result: the skill file.', (10, 50, 700, 168)),
  C('F4b-skill-build', 16, 3, 'Step 2: a fresh session. The same rushed one-liner.', (16, 128, 175, 16)),
  W('F4b-skill-build', 50, 28),
  C('F4b-skill-build', 50, 5, 'Result: the skill loaded by itself. A spec with 8 open choices, each with a recommendation.', (16, 34, 1250, 142)),
  C('F4b-skill-build', 50, 3.5, '"Build it?" Nothing is built until a person decides. So far: $0.20.', (16, 496, 70, 16), (186, 603, 82, 16)),
  C('F4b-skill-build', 62.7, 3, 'Step 3: we say "Build it, with your recommendations."', (16, 480, 230, 16)),
  W('F4b-skill-build', 100.5, 34),
  C('F4b-skill-build', 100.5, 4, 'Result: built to the spec. All 39 tests pass.', (12, 159, 1210, 16)),
  C('F4b-skill-build', 113, 4, 'Done. 1 min 45 s, $0.35.', mask=495)],
 'F7a-bloated-agents': [
  C('F7a-bloated-agents', 10.5, 2.5, 'Step 1: a new session. Nothing typed.'),
  C('F7a-bloated-agents', 20, 4.5, 'Result: the instruction file, 114 lines, 1.5k tokens, loaded every session.', (40, 175, 150, 16)),
  C('F7a-lines', 6, 5, 'It tells Claude to run two commands that don\'t exist.', (10, 134, 360, 16), (10, 180, 450, 32)),
  C('F7a-bloated-agents', 52.7, 4, '', mask=495)],
 'F7b-clean-agents': [
  C('F7b-clean-agents.orig', 28.6, 4, 'Step 1: ask Claude to clean up the file.', (16, 128, 500, 106)),
  W('F7b-clean-agents.orig', 158, 77),
  C('F7b-clean-agents.orig', 158, 4, 'Result: 60 lines. The wrong commands are gone, the real traps are in.', (40, 164, 400, 16), (40, 210, 475, 30), (40, 329, 280, 16)),
  C('F7b-clean-agents.orig', 170, 2.5, 'Step 2: a new session. Nothing typed.'),
  C('F7b-clean-agents.orig', 190, 4.5, 'Result: 1.3k tokens. Barely smaller, but now every line is true.', (40, 175, 150, 16)),
  C('F7b-clean-agents.orig', 158, 3.5, 'The clean-up cost $0.57, once.', (186, 603, 82, 16)),
  C('F7b-clean-agents', 216, 4, '', mask=455)],
 'F5-long-session': [
  C('F56-long-session', 9.5, 2.5, 'Fresh session. Cost: $0.'),
  C('F56-long-session', 24.8, 3.5, 'Step 1: pagination, with one early decision: the response stays a plain list.', (12, 128, 1185, 16)),
  W('F56-long-session', 67, 37),
  C('F56-long-session', 67, 3, 'Result: built. The list stays plain.', (12, 190, 890, 16)),
  C('F56-long-session', 707, 3.5, 'Steps 2–10: nine more tasks in the same session: search, sorting, a total count, docs, a review and more.'),
  W('F56-long-session', 707, '7 min'),
  C('F56-long-session', 728.9, 5, 'Result: 28% full. Every message re-reads 111.5k tokens; 78.6k of them are the conversation.', (170, 175, 150, 16), (170, 282, 145, 16)),
  C('F56-long-session', 763.4, 3, 'Step 11: a quick question, late in the session.', (12, 450, 700, 16)),
  W('F56-long-session', 771, 2),
  C('F56-long-session', 771, 4, 'Result: 2 s. It still knows the early decision, and why.', (12, 481, 940, 30)),
  C('F56-long-session', 744.7, 4, 'So far: 12 min 16 s, $2.03.', (20, 52, 260, 46), mask=310)],
 'F6-compact-handoff': [
  C('F56-long-session', 794, 3, 'Same session, 28% full. Step 1: compact it.', (12, 282, 65, 16)),
  W('F56-long-session', 868.8, 'under 1 min'),
  C('F56-long-session', 868.8, 4.5, 'Result: 10% full. Each message re-reads 42k tokens, down from 111.5k.', (170, 236, 135, 16), (170, 328, 140, 16)),
  C('F56-long-session', 887.6, 3, 'Step 2: the same quick question.', (12, 450, 700, 16)),
  W('F56-long-session', 895, 2),
  C('F56-long-session', 895, 3.5, 'Result: 2 s. Decision and reason kept.', (12, 481, 1075, 30)),
  C('F56-long-session', 910.3, 3, 'Step 3: write a handoff note for a fresh session.', (12, 282, 255, 16)),
  W('F56-long-session', 940, 24),
  C('F56-long-session', 940, 3, 'Result: a 52-line note.', (12, 358, 850, 16)),
  C('F56-long-session', 956, 3.5, 'The long session in total: $2.46, compact and handoff included.', (20, 52, 260, 46), mask=310),
  C('F56-long-session', 990.7, 3, 'Step 4: a fresh session reads the note.', (12, 128, 815, 16)),
  W('F56-long-session', 1020.6, 4),
  C('F56-long-session', 1020.6, 4.5, 'Result: 9% full. Each message re-reads 35.9k tokens.', (170, 175, 150, 16), (170, 282, 145, 16)),
  C('F56-long-session', 1039.4, 3, 'Step 5: the same quick question.', (12, 450, 700, 16)),
  W('F56-long-session', 1047, 2),
  C('F56-long-session', 1047, 5, 'Result: 2 s. The decision is kept, but not the reason: it guessed why.', (12, 481, 1100, 30)),
  C('F56-long-session', 1105.3, 4, 'Fresh session so far: $0.18.', (20, 52, 260, 46), mask=310)],
}
names = [n for n in V if not sys.argv[1:] or n.split('-')[0] in sys.argv[1:]]
for name in names:
    parts = [seg(name, i, **s) for i, s in enumerate(V[name])]
    lst = os.path.join(WORK, name + '.txt')
    open(lst, 'w').write(''.join(f"file '{p.replace(chr(92), '/')}'\n" for p in parts))
    dst = os.path.join(OUT, name + '.mp4')
    run(['-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', dst])
    print(name, f'{dur(dst):.1f}s', dst)
