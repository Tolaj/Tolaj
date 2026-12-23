"""Draws the notice board and to-do list from board.md. Run: python scripts/board.py"""
import re
from sketch import *
ROOT = pathlib.Path(__file__).parent.parent
src = re.sub(r"<!--.*?-->", "", (ROOT / "board.md").read_text(), flags=re.S)
part = {m[0].strip().lower(): m[1] for m in re.findall(r"^## (.+?)\n(.*?)(?=^## |\Z)", src, re.S | re.M)}
notices = [[p.strip() for p in (l + "|").split("|")[:2]] for l in re.findall(r"^- (.+)$", part.get("notices", ""), re.M)][:6]
# a to-do is (done, text); a "### heading" is (None, text)
todos = [(None if h else x.lower() == "x", s.strip()) for h, x, s in re.findall(r"^(?:(###)|- \[([ xX])\]) (.+)$", part.get("to do", ""), re.M)][:14]


def wrap(s, size, room, most):
    lines = [""]
    for word in s.split():
        trial = (lines[-1] + " " + word).strip()
        if width(trial, size) <= room or not lines[-1]: lines[-1] = trial
        else: lines.append(word)
    if len(lines) > most: lines = lines[:most]; lines[-1] = lines[-1].rstrip(".,") + "..."
    return lines


D = Drawing()
D.write("Notice board", 295, 40, 44); D.write("To do", 742, 40, 44)
rows_n = max(1, -(-len(notices) // 3))  # 3 notes per row, so the board grows with your notices
rows = [(d, wrap(s, 28, 196, 2)) for d, s in todos]
heads = sum(d is None for d, _ in rows[1:])
need = 28*sum(len(l) for _, l in rows) + 12*heads
BOTTOM = max(92 + rows_n*222, 92 + need + 9*len(rows))  # ...and with your to-do list
STEP = (BOTTOM - 92)/rows_n
D.line(rrect(18, 58, 572, BOTTOM, 14), 0, .9, w=6, twice=True)
COLORS = ("#FFD766", "#FFB09C", "#A9DFC0", "#A5CDF5", "#CDBBF2", "#FFD766")
for i, (title, msg) in enumerate(notices):
    row = i // 3; n = min(3, len(notices) - row*3)
    cx, y0, t = 295 + (i % 3 - (n-1)/2)*176, 82 + row*STEP, .4 + i*.2
    D.raw(f'<g transform="rotate({(-2.5, 1.5, -1.5, 2, -2, 1.5)[i]} {cx:.0f} {y0})"><g class="note" style="animation-delay:{1.5+i*.6:.1f}s;transform-origin:{cx:.0f}px {y0}px">')
    x0, x1, y1 = cx-79, cx+79, y0+STEP-22
    D.shape([(x0,y0),(x1,y0+1),(x1-1,y1-24),(x1-24,y1),(x0+1,y1-1)], COLORS[i], t); D.shape([(x1-1,y1-24),(x1-24,y1),(x1-22,y1-22)], "#00000030", t)
    lines, body = wrap(title, 30, 142, 2), wrap(msg, 25, 140, 4)
    y = y0 + 42 + max(0, (STEP - 82 - 30*len(lines) - 27*len(body))/2)
    for l in lines: D.write(l, cx, y, 30, t+.1, "fk"); y += 30
    y += 6
    for l in body: D.write(l, cx, y, 25, t+.2, "fk"); y += 27
    D.raw(f'<circle class="fc f" style="animation-delay:{t+.2}s" cx="{cx:.0f}" cy="{y0+4}" r="8"/></g></g>')
page = rrect(606, 58, 878, BOTTOM, 10); D.line(page, .5, .8, twice=True)
for x in range(636, 870, 30): D.line([(x,50),(x+1,58),(x,68)], .8, .2, w=3, amp=.2)
gap = min(34, (BOTTOM - 92 - need) / max(1, len(rows)))
y = 108
for i, (done, lines) in enumerate(rows):
    t = 1 + i*.15
    if done is None:  # a small heading inside the list
        y += 12 if i else 0
        s = lines[0]; D.write(s, 624+width(s, 30)/2, y+2, 30, t, "fc"); y += 28 + gap; continue
    D.line(rrect(624, y-20, 646, y+2, 3), t, .3, w=3, amp=.5)
    if done: D.line([(628,y-10),(634,y-2),(642,y-12),(653,y-27)], t+.5, .3, "c", 5, .2)
    for l in lines:
        w = width(l, 28); D.write(l, 660+w/2, y, 28, t+.1)
        if done: D.line(dense([(657,y-8),(664+w,y-9)]), t+.6, .3, "c", 2.4, .8)
        y += 28
    y += gap
alt = "Notice board: " + " / ".join(f"{a}: {b}" if b else a for a, b in notices).rstrip(".") + ". To do: " + "; ".join(s + (":" if d is None else " (done)" if d else "") for d, s in todos).replace(":;", ":") + "."
D.save("board", 900, BOTTOM + 14, alt, ".note{animation:sw 4s ease-in-out infinite alternate}@keyframes sw{from{transform:rotate(-.8deg)}to{transform:rotate(1deg)}}")
readme = ROOT / "README.md"
if readme.exists():  # keep the text version for screen readers in step
    safe = alt.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")
    readme.write_text(re.sub(r'(board-light\.svg" alt=")[^"]*', lambda m: m[1] + safe, readme.read_text()))
