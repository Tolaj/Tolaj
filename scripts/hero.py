"""Draws the header. Run: python scripts/hero.py"""
from sketch import *
BASE = """.wipe{animation:w 1.1s cubic-bezier(.5,.1,.4,1) both}.eyes{transform-origin:450px 231px;animation:b 4.5s 4s infinite}.ha{animation:y .42s 3.2s ease-in-out infinite alternate}.hb{animation:y .42s 3.41s ease-in-out infinite alternate}.float{animation:y2 2.6s ease-in-out infinite alternate}.star{animation:k 2.2s infinite alternate}.tag{animation:pop .45s cubic-bezier(.3,1.6,.5,1) both;transform-box:fill-box;transform-origin:center}
@keyframes pop{from{transform:scale(.6);opacity:0}}@keyframes w{from{transform:translateX(-900px)}}@keyframes b{0%,94%,100%{transform:scaleY(1)}97%{transform:scaleY(.1)}}@keyframes y{to{transform:translateY(-6px)}}@keyframes y2{to{transform:translateY(-6px)}}@keyframes p{0%,40%,100%{transform:none}10%,30%{transform:translate(5px,-3px)}20%{transform:translate(-2px,2px)}}@keyframes r{to{transform:translateY(-10px)}}@keyframes l{to{transform:scaleY(.72)}}@keyframes m{50%{transform:translateY(-4px);opacity:.4}}@keyframes k{to{opacity:.2}}"""
PAL = {"y": "#FFD766", "p": "#FFB09C", "g": "#A9DFC0", "b": "#A5CDF5", "v": "#CDBBF2", "w": "#F4EFE6"}


def head(D, a, b, sub, s1=96, s2=38):
    w = width(a+b, s1); x0 = 450-w/2
    D.raw(f'<clipPath id="w"><rect class="wipe" x="{x0-10:.0f}" y="0" width="{w+20:.0f}" height="125"/></clipPath><g clip-path="url(#w)"><path class="fi" d="{text(a, x0+width(a,s1)/2, 88, s1)}"/><path class="fc" d="{text(b, x0+width(a,s1)+width(b,s1)/2, 88, s1)}"/></g>')
    D.write(sub, 450, 148, s2, .9)


def tag(D, s, cx, cy, t, size=27, color=None, rot=0):
    w = width(s, size)/2+13; h = size*.66
    D.raw(f'<g transform="rotate({rot} {cx} {cy})"><g class="tag" style="animation-delay:{t:.2f}s">')
    box = rrect(cx-w, cy-h, cx+w, cy+h, 9)
    if color: D.shape(box, color)
    else: D.raw(f'<path class="i" fill="none" stroke-width="3" d="{rough(box,1)}"/>')
    D.write(s, cx, cy+size*.33, size, 0, "fk" if color else "fi"); D.raw('</g></g>')


LOOP, START = 6, 4.2
LOOP_CSS = f""".doze{{animation:doze {LOOP}s {START}s infinite both}}.happy{{opacity:0;animation:yum {LOOP}s {START}s infinite both}}.zzz{{animation:hush {LOOP}s {START}s infinite both}}.z{{animation:drift 3.3s linear infinite}}.flow{{fill:none;stroke:INK;stroke-width:7;stroke-linecap:round;stroke-dasharray:.1 23;animation:flow .8s linear infinite,o .5s 4s both}}.flick{{transform-origin:78px -68px;animation:flick {LOOP}s {START}s infinite both}}.headb{{animation:headb 1.7s ease-in-out infinite alternate}}.lamp{{animation:k 1.1s infinite alternate}}.breathe{{transform-origin:0 -62px;animation:breathe 1.7s ease-in-out infinite alternate}}.nod{{animation:nod {LOOP}s {START}s infinite both}}
@keyframes doze{{0%,86.9%{{opacity:1}}87%,97.9%{{opacity:0}}98%,100%{{opacity:1}}}}@keyframes yum{{0%,86.9%{{opacity:0}}87%,97.9%{{opacity:1}}98%,100%{{opacity:0}}}}@keyframes hush{{0%,85%{{opacity:1}}87%,97%{{opacity:0}}100%{{opacity:1}}}}@keyframes drift{{0%{{transform:translate(0,14px) scale(.35);opacity:0}}15%{{opacity:1}}75%{{opacity:1}}100%{{transform:translate(58px,-62px) scale(.9);opacity:0}}}}.z{{transform-origin:48px -148px}}
@keyframes flow{{to{{stroke-dashoffset:-23.1}}}}@keyframes flick{{0%,2%,14%,100%{{transform:none}}4%{{transform:rotate(-40deg)}}6%{{transform:rotate(26deg)}}9%{{transform:rotate(8deg)}}}}@keyframes headb{{to{{transform:translateY(3px)}}}}
@keyframes breathe{{to{{transform:scaleY(1.06)}}}}@keyframes nod{{0%,86%,98%,100%{{transform:none}}89%{{transform:translateY(-7px)}}92%{{transform:none}}95%{{transform:translateY(-4px)}}}}
@media (prefers-reduced-motion:reduce){{.mv{{display:none}}}}"""
GOLD = "#FFD766"


def smooth(pts,n=9):
    """closed smooth outline through a few points"""
    o=[];m=len(pts)
    for i in range(m):
        a,b,c,d=(pts[(i+j-1)%m] for j in range(4))
        for q in range(n):
            t=q/n; o.append(tuple(.5*(2*b[z]+(c[z]-a[z])*t+(2*a[z]-5*b[z]+4*c[z]-d[z])*t*t+(3*b[z]-a[z]-3*c[z]+d[z])*t**3) for z in(0,1)))
    return o+[o[0]]


FUR, POINT, PINK, EYE = "#F6DDB8", "#8A6550", "#FF9FA0", "#2B2530"


def napper(D, t):
    """Napper: sleeps on the warm server and sends requests with a flick of his tail."""
    def soft(p, c, w=4.5, d=0): D.shape(p, c, t+.4+d); D.line(p, t+d, .5, w=w, amp=.5)
    def st(d, c, w=4): D.raw(f'<path class="f" style="animation-delay:{t+.6}s" d="{d}" fill="none" stroke="{c}" stroke-width="{w}"/>')
    D.raw('<g transform="translate(114 425) scale(.98)">')
    soft(rrect(-104,-62,104,0,9), "#4C5866", 5); st("M-102 -31H102", "#F0F3F6", 3.5)
    for y in (-46, -15):
        for x, q in ((-86,"#A9DFC0"),(-70,"#A9DFC0"),(-54,GOLD)): D.raw(f'<circle class="{"f lamp" if q == GOLD else "f"}" cx="{x}" cy="{y}" r="5" fill="{q}"/>')
        for x in range(0, 90, 12): st(f"M{x} {y-7}v14", "#8FA3B8", 3.5)
    D.raw('<g class="breathe">'); soft(smooth([(-88,-64),(-92,-92),(-60,-122),(0,-130),(60,-120),(90,-90),(86,-64),(0,-61)]), FUR, 5, .1); D.raw('</g>')
    q = bez((82,-72),(112,-74),(104,-44),(74,-52))
    D.raw(f'<g class="flick"><path class="i f" style="animation-delay:{t+.6}s" fill="none" stroke-width="21" d="{rough(q,.4)}"/><path class="f" style="animation-delay:{t+.6}s" fill="none" stroke="{POINT}" stroke-width="13" d="{rough(q,.4)}"/></g>')
    D.raw('<g class="headb"><g transform="translate(-26 -106)"><g class="nod">')
    for k in (-1, 1):
        soft(smooth([(k*64,-8),(k*66,-48),(k*58,-72),(k*46,-68),(k*16,-42)]), FUR, 4.5, .2); D.shape(smooth([(k*56,-24),(k*57,-50),(k*52,-58),(k*32,-42)]), PINK, t+.7)
    f = smooth([(0,-52),(42,-46),(70,-18),(74,14),(54,42),(0,52),(-54,42),(-74,14),(-70,-18),(-42,-46)]); D.shape(f, FUR, t+.6)
    D.raw(f'<g class="f" style="animation-delay:{t+.7}s"><path fill="{POINT}" opacity=".28" d="M'+"L".join(f"{x:.1f} {y:.1f}" for x, y in smooth([(0,14),(22,20),(20,42),(0,48),(-20,42),(-22,20)]))+'Z"/>')
    for k in (-1, 1): D.raw(f'<ellipse cx="{k*53}" cy="26" rx="10" ry="6.5" fill="{PINK}" opacity=".85"/>')
    D.raw('<g class="doze">'+''.join(f'<path d="M{x-12} 8Q{x} 19 {x+12} 8" fill="none" stroke="{EYE}" stroke-width="4.5"/>' for x in (-34,34))+'</g><g class="happy">'+''.join(f'<path d="M{x-12} 14Q{x} -4 {x+12} 14" fill="none" stroke="{EYE}" stroke-width="5"/>' for x in (-34,34))+'</g>')
    D.raw(f'<path d="M-6 18Q0 15 6 18L0 25Z" fill="#FF6F6F" stroke="#FF6F6F" stroke-width="1.5"/><path d="M-11 27Q-9 35 -1 32Q0 31 0 26Q0 31 1 32Q9 35 11 27" fill="none" stroke="{EYE}" stroke-width="3"/></g>')
    D.line(f, t+.2, .6, w=5, amp=.6); D.raw('</g></g></g><g class="zzz">')
    for n in range(3): D.raw(f'<g class="z" style="animation-delay:{-n*1.1:.1f}s"><path class="fi" d="{text("z", 48, -148, 62)}"/></g>')
    D.raw('</g></g>')
    D.line(dense([(9,428),(226,428)]), t+.1, .5, w=5)


def hero():
    D = Drawing(); L = D.line
    head(D, "Hi, I'm ", "Swapnil.", "I design agentic systems end to end: MCP tools, RAG,", s2=36)
    D.write("LLM gateway, guardrails, evals and observability.", 450, 190, 36, 1.1)
    D.raw('<g transform="translate(0 48)">')
    # wires first, so boxes sit on top
    wires = [bez((216,380),(290,380),(258,262),(322,262)), dense([(488,262),(556,262)]), bez((700,250),(724,250),(716,232),(742,232)), bez((700,290),(728,290),(712,384),(742,384))]
    for i, p in enumerate(wires): L(p, 2.2+i*.3, .4, "c", 3.5, .8)
    napper(D, 1.2)
    t = 2.2; L(rrect(324,190,488,342,10), t, .6, twice=True); L(dense([(326,214),(486,214)]), t+.3, .3, w=3)
    for i in range(3): D.raw(f'<circle class="fi f" style="animation-delay:{t+.3}s" cx="{338+i*12}" cy="202" r="3"/>')
    for i, s in enumerate(("React","Next.js","TypeScript")): D.write(s, 406, 246+i*34, 30, t+.4+i*.1)
    # cloud boundary
    cloud = rrect(530,176,888,452,26); D.raw(f'<path class="i f" fill="none" stroke-width="3" stroke-dasharray="10 9" style="animation-delay:3.4s" d="{rough(cloud)}"/>')
    t = 2.8; L(rrect(558,214,700,320,10), t, .5, twice=True); D.write("FastAPI", 629, 258, 31, t+.3); D.write("Node.js", 629, 294, 31, t+.4)
    t = 3.1; L(rrect(744,192,872,284,10), t, .5, "c", twice=True); D.write("LangChain", 808, 231, 28, t+.3); D.write("RAG + MCP", 808, 263, 26, t+.4)
    t = 3.3; top = [(808+64*math.cos(math.radians(q)), 336+13*math.sin(math.radians(q))) for q in range(0,375,14)]
    L(top, t, .4, amp=.6); L(dense([(744,336),(744,428)])+[(808+64*math.cos(math.radians(q)), 428+13*math.sin(math.radians(q))) for q in range(180,-1,-14)]+dense([(872,428),(872,336)]), t+.2, .5)
    D.write("PostgreSQL", 808, 380, 28, t+.4); D.write("MongoDB", 808, 413, 28, t+.5)
    for i, s in enumerate(("AWS","Docker","Terraform")): tag(D, s, (580,674,0)[i] if i < 2 else 629, 368 if i < 2 else 414, 3.6+i*.15, 26, PAL["b"], (-2,2,-1)[i])
    for p in wires: D.raw(f'<path class="flow" d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in p)}"/>')  # data never stops
    # the loop: tail flicks, request goes out, fish comes back
    fish = '<g transform="scale(1.15)"><path d="M-17 0C-9 -12 6 -12 13 0C6 12 -9 12 -17 0Z" fill="#A5CDF5" stroke="#1F2328" stroke-width="2"/><path d="M12 0L24 -9L22 0L24 9Z" fill="#A5CDF5" stroke="#1F2328" stroke-width="2"/><circle cx="-9" cy="-2" r="2" fill="#1F2328"/></g>'
    dot = '<circle r="8" fill="#FFD766"/>'
    home = wires[0][::-1] + bez((216,380),(236,300),(170,262),(94,338))
    for art, pts, a, z in ((dot,wires[0],.08,.19),(dot,wires[1],.225,.30),(dot,wires[2],.32,.42),(dot,wires[3],.32,.42),(fish,wires[3][::-1],.48,.58),(fish,wires[1][::-1],.61,.69),(fish,home,.71,.88)):
        d = "M"+"L".join(f"{x:.0f} {y:.0f}" for x, y in pts)
        D.raw(f'<g class="mv" opacity="0">{art}<animateMotion path="{d}" dur="{LOOP}s" begin="{START}s" repeatCount="indefinite" calcMode="linear" keyPoints="0;0;1;1" keyTimes="0;{a};{z};1"/><animate attributeName="opacity" dur="{LOOP}s" begin="{START}s" repeatCount="indefinite" calcMode="discrete" values="0;1;0" keyTimes="0;{a};{z}"/></g>')
    for s, x, y in (("my QA team",114,468),("what you see",406,376)): D.write(s, x, y, 30, 2.6)
    D.write("what makes it work", 709, 488, 30, 3.8)
    D.raw("</g>")
    D.save("hero", 900, 552, "Hi, I'm Swapnil. I design agentic systems end to end: MCP tools, RAG, LLM gateway, guardrails, evals and observability.", BASE + LOOP_CSS)


hero()
