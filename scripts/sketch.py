"""Hand-drawn SVG helpers shared by hero.py and board.py."""
import math, pathlib, random
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

F = TTFont(pathlib.Path(__file__).with_name("caveat-brush.woff"))
gs,cm,upm=F.getGlyphSet(),F.getBestCmap(),F['head'].unitsPerEm
def width(t,s): return sum(gs[cm.get(ord(c), cm[63])].width for c in t)*s/upm
def text(t,cx,y,s):
    k=s/upm; x=cx-width(t,s)/2; d=''
    for c in t:
        g=gs[cm.get(ord(c), cm[63])]; p=SVGPathPen(gs,ntos=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')); g.draw(TransformPen(p,(k,0,0,-k,x,y))); d+=p.getCommands(); x+=g.width*k
    return d
R=random.Random(11)
def dense(pts,step=9):
    o=[]
    for (a,b),(c,d) in zip(pts,pts[1:]):
        n=max(1,int(math.hypot(c-a,d-b)/step)); o+=[(a+(c-a)*i/n,b+(d-b)*i/n) for i in range(n)]
    return o+[pts[-1]]
def rough(pts,amp=1.6):
    p1,p2,f=R.uniform(0,6),R.uniform(0,6),R.uniform(.022,.034); L=0;o=[];prev=pts[0]
    for x,y in pts:
        L+=math.hypot(x-prev[0],y-prev[1]);prev=(x,y)
        o.append((x+amp*math.sin(L*f+p1)+R.uniform(-.3,.3),y+amp*math.sin(L*f*1.2+p2)+R.uniform(-.3,.3)))
    d=f'M{o[0][0]:.1f} {o[0][1]:.1f}'
    for a,b in zip(o[1:],o[2:]): d+=f'Q{a[0]:.1f} {a[1]:.1f} {(a[0]+b[0])/2:.1f} {(a[1]+b[1])/2:.1f}'
    return d+f'L{o[-1][0]:.1f} {o[-1][1]:.1f}'
def rrect(x0,y0,x1,y1,r=12):
    o=[]
    for cx,cy,a in((x1-r,y0+r,-90),(x1-r,y1-r,0),(x0+r,y1-r,90),(x0+r,y0+r,180)):
        o+=[(cx+r*math.cos(math.radians(a+t)),cy+r*math.sin(math.radians(a+t))) for t in range(0,91,15)]
    return dense(o+[o[0],o[1],o[2],o[3]],8)
def circ(cx,cy,r,a0=0,turn=385): return [(cx+r*math.cos(math.radians(a0+t)),cy+r*math.sin(math.radians(a0+t))) for t in range(0,turn,14)]
def bez(p0,p1,p2,p3,n=26): return [tuple((1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d for a,b,c,d in zip(p0,p1,p2,p3)) for t in [i/n for i in range(n+1)]]

CORAL = "#FF6340"
INK = {"dark": "#F0F3F6", "light": "#1F2328"}
CSS = """path,circle,ellipse{stroke-linecap:round;stroke-linejoin:round}.s{fill:none;stroke-dasharray:1.02;animation:d .6s ease-in-out both}.i{stroke:INK}.k{stroke:#2A2320}.o{stroke:#C9722F}.h{stroke:#FFD2C8}.c{stroke:#FF6340}.fi{fill:INK}.fk{fill:#2A2320}.fc{fill:#FF6340}.f{animation:o .4s ease-out both}
@keyframes d{from{stroke-dashoffset:1.02;opacity:0}5%{opacity:1}to{stroke-dashoffset:0}}@keyframes o{from{opacity:0}}"""
STILL = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


class Drawing:
    def __init__(self):
        self.out = []

    def raw(self, s):
        self.out.append(s)

    def line(self, pts, t=0, dur=.6, cls="i", w=4, amp=1.6, twice=False):
        """A wobbly stroke that draws itself, starting at t seconds."""
        for k in range(2 if twice else 1):
            self.raw(f'<path pathLength="1" class="s {cls}" stroke-width="{w if k == 0 else w*.6:.1f}" style="animation-delay:{t+k*.12:.2f}s;animation-duration:{dur}s" d="{rough(pts, amp if k == 0 else amp*2)}"/>')

    def fill(self, d, t=0, cls="fi", color=None, extra=""):
        c = f'fill="{color}" class="f"' if color else f'class="f {cls}"'
        self.raw(f'<path {c} style="animation-delay:{t:.2f}s" {extra} d="{d}"/>')

    def shape(self, pts, color, t=0, extra=""):
        self.fill("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z", t, color=color, extra=extra)

    def write(self, s, cx, y, size, t=0, cls="fi"):
        self.fill(text(s, cx, y, size), t, cls)

    def save(self, name, w, h, label, css=""):
        folder = pathlib.Path(__file__).parent.parent / "assets"
        from xml.sax.saxutils import quoteattr
        for mode, ink in INK.items():
            style = (CSS + css + STILL).replace("INK", ink)
            (folder / f"{name}-{mode}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label={quoteattr(label)}><style>{style}</style>{"".join(self.out)}</svg>')
