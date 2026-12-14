# めいろ ひこうきの くうこう(とおる みちの くもを かぞえる)
import random
from collections import deque
random.seed(11)
C,R,S=6,8,14
ox,oy=8,6
D=((1,0),(-1,0),(0,1),(0,-1))
vis={(0,0)};open_=set();stack=[(0,0)]
while stack:
    x,y=stack[-1]
    nb=[(x+dx,y+dy) for dx,dy in D if 0<=x+dx<C and 0<=y+dy<R and (x+dx,y+dy) not in vis]
    if not nb: stack.pop();continue
    n=random.choice(nb);vis.add(n);open_.add(frozenset(((x,y),n)));stack.append(n)
prev={(0,0):None};d=deque([(0,0)])
while d:
    c=d.popleft()
    for dx,dy in D:
        n=(c[0]+dx,c[1]+dy)
        if frozenset((c,n)) in open_ and n not in prev:prev[n]=c;d.append(n)
path=[];c=(C-1,R-1)
while c:path.append(c);c=prev[c]
path.reverse()
deg=lambda c:sum(frozenset((c,(c[0]+dx,c[1]+dy))) in open_ for dx,dy in D)
# くも:正しい道に3つ(正解)、行き止まりに2つ
on=[path[len(path)*i//4] for i in (1,2,3)]
dead=sorted((c for c in vis if c not in path and deg(c)==1),key=lambda c:(c[1],c[0]))
off=[dead[0],dead[-1]]
print("pathlen",len(path),"on",on,"off",off,"dead",len(dead))
walls=[]
def seg(x1,y1,x2,y2):walls.append("M%d %dL%d %d"%(ox+x1*S,oy+y1*S,ox+x2*S,oy+y2*S))
for y in range(R+1):
    for x in range(C):
        if y==0:
            if x!=0: seg(x,0,x+1,0)
        elif y==R:
            if x!=C-1: seg(x,R,x+1,R)
        elif frozenset(((x,y-1),(x,y))) not in open_: seg(x,y,x+1,y)
for x in range(C+1):
    for y in range(R):
        if x in(0,C) or frozenset(((x-1,y),(x,y))) not in open_: seg(x,y,x,y+1)
cx=lambda i:ox+i*S+S/2
cy=lambda j:oy+j*S+S/2
# ひこうき(上から見た形。右下を向く)
plane=('<g transform="translate(%g %g) rotate(135) scale(.95)"><path style="stroke-width:.8" d="M0 -6.4C1.3 -6.4 1.6 -4.8 1.6 -3.4L1.6 -1.6L6.4 1.6L6.4 3.4L1.6 1.9L1.4 3.8L3.2 5.3L3.2 6.6L0 5.8L-3.2 6.6L-3.2 5.3L-1.4 3.8L-1.6 1.9L-6.4 3.4L-6.4 1.6L-1.6 -1.6L-1.6 -3.4C-1.6 -4.8 -1.3 -6.4 0 -6.4Z"/>'
       '<circle class="fb" cx="0" cy="-3.6" r=".8" style="stroke:none"/></g>')%(cx(0),cy(0))
# くうこう(かんせいとう と ターミナル)
gx,gy=cx(C-1),cy(R-1)
airport=('<g transform="translate(%g %g)">'
 '<path style="stroke-width:.7" d="M-6 5.6L-6 1.6Q-3 -.4 0 1.6L0 5.6Z"/>'
 '<rect x="-4.2" y="2.8" width="2.4" height="2.8" style="stroke-width:.5"/>'
 '<path style="stroke-width:.7" d="M1.8 5.6L2.6 -1.4L4.6 -1.4L5.4 5.6Z"/>'
 '<path style="stroke-width:.7" d="M.8 -5L6.4 -5L5.4 -1.4L1.8 -1.4Z"/>'
 '<path class="nf" style="stroke-width:.5" d="M2.7 -5L3 -1.4M4.5 -5L4.2 -1.4M3.6 -5L3.6 -6.4"/></g>')%(gx,gy)
def cloud(c):
    return ('<path transform="translate(%g %g)" style="stroke-width:.8" d="M-3.6 2.4C-5.8 2.4 -5.6 -1 -3 -.8C-3 -4 1.4 -4.4 2.2 -1.6C5.4 -2.4 6 2.4 3.4 2.4Z"/>')%(cx(c[0]),cy(c[1])+.4)
T='style="font-size:%spx;font-weight:700;fill:#111;stroke:none;text-anchor:%s"'
qy=oy+R*S+14
svg=('<svg class="art-svg" viewBox="0 0 100 138" role="img" aria-label="めいろ ひこうきの くうこう"><path class="nf" stroke-width="1.8" d="%s"/>'%"".join(walls)
 +"".join(cloud(c) for c in on+off)+plane+airport
 +'<text x="%g" y="%g" %s>スタート</text>'%(cx(0),oy-1.8,T%(3,"middle"))
 +'<text x="%g" y="%g" %s>ゴール</text>'%(gx,oy+R*S+4.4,T%(3,"middle"))
 +'<text x="67" y="%g" %s>とおりみちの くもは いくつ?</text>'%(qy,T%(4.2,"end"))
 +'<rect x="70" y="%g" width="12" height="11" rx="1.5" style="stroke-width:.8"/>'%(qy-7)
 +'<text x="84" y="%g" %s>こ</text>'%(qy,T%(4.2,"start"))
 +'</svg>')
html='<div class="sh"><h2>めいろ ひこうきの くうこう<small>くもも かぞえよう</small></h2><div class="art">%s</div><div class="foot"><span>なまえ</span><i></i></div></div>'%svg
open("content/sheets/t-maze-airplane.html","w",encoding="utf8").write(html+"\n")
