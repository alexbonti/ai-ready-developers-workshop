"""Edit a Foundations recording: crop to the terminal, caption every step, replace Claude's working
time with a 'Claude works... (N min)' card, hard-cut judging pauses, mask the cross-session part of
/usage, and hold the final /usage frame.  Usage: make-fnd.py NAME [maskY]"""
import subprocess, os, sys, textwrap
ROOT = r'C:\Users\Welcome\Documents\taskflow-foundations'
VD = os.path.join(ROOT, 'videos'); WORK = os.path.join(VD, 'work'); OUT = r'C:\Users\Welcome\Videos\ai-ready-managers-foundations'
os.makedirs(WORK, exist_ok=True); os.makedirs(OUT, exist_ok=True)
FONT = "C\\:/Windows/Fonts/segoeui.ttf"; BG = '0x262a3d'; BAR = '0x11121a'
name = sys.argv[1]; maskY = int(sys.argv[2]) if len(sys.argv) > 2 else 495
mkv = os.path.join(VD, name + '.mkv')
def run(a): subprocess.check_call(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y'] + a)
def dur(p): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).decode())
def esc(p): return p.replace('\\', '/').replace(':', '\\:')
steps = []
for l in open(os.path.join(VD, name + '.steps'), encoding='utf-8-sig'):
    if l.strip():
        t, c = l.rstrip('\n').split('\t', 1); steps.append((float(t), c))
cuts = []
cp = os.path.join(VD, name + '.cuts')
if os.path.exists(cp):
    for l in open(cp):
        p = l.split()
        if p: cuts.append((float(p[0]), float(p[1]), p[2] if len(p) > 2 else 'work', float(p[3]) if len(p) > 3 else 0.0))
cuts.sort()
total = dur(mkv)
end_t = next((t for t, c in steps if c == 'END'), None)
caps = [(t, c) for t, c in steps if c != 'END']
H = 950; BH = 1080 - H
vf = [f'crop=1920:972:0:36', f'scale=-2:{H}:flags=lanczos', f'pad=1920:1080:(ow-iw)/2:0:{BG}', f'drawbox=x=0:y={H}:w=1920:h={BH}:color={BAR}:t=fill']
if end_t is not None:
    my = int((maskY - 36) * H / 972)
    vf.append(f"drawbox=x=0:y={my}:w=1920:h={H - my}:color={BG}:t=fill:enable='gte(t,{end_t + 0.3:.2f})'")
for i, (t, c) in enumerate(caps):
    b = caps[i + 1][0] if i + 1 < len(caps) else total + 10
    lines = textwrap.wrap(c, 78) or ['']
    tf = os.path.join(WORK, f'{name}-cap{i}.txt'); open(tf, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))
    vf.append(f"drawtext=fontfile='{FONT}':textfile='{esc(tf)}':fontcolor=white:fontsize=40:line_spacing=10:x=(w-tw)/2:y={H}+({BH}-th)/2:enable='between(t,{t:.2f},{b:.2f})'")
full = os.path.join(WORK, name + '-captioned.mp4')
run(['-i', mkv, '-vf', ','.join(vf), '-r', '15', '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', '-an', full])
parts = []; pos = 0.0
def seg(a, b, extra=None):
    p = os.path.join(WORK, f'{name}-p{len(parts)}.mp4')
    args = ['-ss', f'{a:.3f}', '-to', f'{b:.3f}', '-i', full]
    if extra: args += ['-vf', extra]
    run(args + ['-r', '15', '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', '-an', p]); parts.append(p)
for a, b, kind, work in cuts:
    if a > pos: seg(pos, a)
    if kind == 'work':
        w = work if work else (b - a + 7)
        label = 'Claude works… (under 1 min)' if w < 60 else f'Claude works… ({round(w / 60)} min)'
        tf = os.path.join(WORK, f'{name}-card{len(parts)}.txt'); open(tf, 'w', encoding='utf-8', newline='\n').write(label)
        p = os.path.join(WORK, f'{name}-p{len(parts)}.mp4')
        run(['-ss', f'{b:.3f}', '-i', full, '-frames:v', '1', os.path.join(WORK, 'card.png')])
        run(['-loop', '1', '-t', '1.8', '-i', os.path.join(WORK, 'card.png'), '-vf',
             f"drawbox=x=0:y=0:w=1920:h=950:color=black@0.72:t=fill,drawtext=fontfile='{FONT}':textfile='{esc(tf)}':fontcolor=white:fontsize=64:x=(w-tw)/2:y=(h-th)/2",
             '-r', '15', '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', '-an', p]); parts.append(p)
    pos = b
seg(pos, total, 'tpad=stop_mode=clone:stop_duration=4')
lst = os.path.join(WORK, name + '.txt')
open(lst, 'w').write(''.join(f"file '{p.replace(chr(92), '/')}'\n" for p in parts))
dst = os.path.join(OUT, name + '.mp4')
run(['-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', dst])
print(name, f'raw {total:.1f}s -> {dur(dst):.1f}s', dst)
