import random
from collections import deque
import sys
random.seed(23)
C,R,S=6,8,14
vis={(0,0)};open_=set();stack=[(0,0)]
while stack:
    x,y=stack[-1]
    nb=[(x+dx,y+dy) for dx,dy in((1,0),(-1,0),(0,1),(0,-1)) if 0<=x+dx<C and 0<=y+dy<R and (x+dx,y+dy) not in vis]
    if not nb: stack.pop();continue
    n=random.choice(nb);vis.add(n);open_.add(frozenset(((x,y),n)));stack.append(n)
prev={(0,0):None};d=deque([(0,0)])
while d:
    c=d.popleft()
    for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
        n=(c[0]+dx,c[1]+dy)
        if frozenset((c,n)) in open_ and n not in prev:prev[n]=c;d.append(n)
L=0;c=(C-1,R-1)
while c:L+=1;c=prev[c]
print("pathlen",L)
ox,oy=8,6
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
x,y=cx(0),cy(0)
sm=('<g stroke-width="1"><circle cx="{x}" cy="{by}" r="4.2"/><circle cx="{x}" cy="{hy}" r="3"/>'
 '<path d="M{hl} {ht}L{hr} {ht}M{hl2} {ht}L{hl2} {hh}L{hr2} {hh}L{hr2} {ht}"/>'
 '<circle cx="{e1}" cy="{ey}" r=".5" style="fill:#111;stroke:none"/><circle cx="{e2}" cy="{ey}" r=".5" style="fill:#111;stroke:none"/>'
 '<path class="nf" d="M{x} {ny}L{nx} {ny2}L{x} {ny2}" stroke-width=".6"/>'
 '<circle cx="{x}" cy="{b1}" r=".5" style="fill:#111;stroke:none"/><circle cx="{x}" cy="{b2}" r=".5" style="fill:#111;stroke:none"/></g>').format(
 x=x,by=y+3.2,hy=y-2.2,hl=x-3.8,hr=x+3.8,hl2=x-2.2,hr2=x+2.2,ht=y-4.2,hh=y-8.0,
 e1=x-1.0,e2=x+1.0,ey=y-2.8,ny=y-2.0,ny2=y-1.4,nx=x+2.8,b1=y+1.8,b2=y+3.6)
sm='<g transform="translate(%.1f %.1f) scale(.85) translate(%.1f %.1f)">'%(x,y,-x,-y)+sm+'</g>'
gx,gy=cx(C-1),cy(R-1)
ho=('<g stroke-width="1"><path d="M{l} {m}L{r} {m}L{r} {b}L{l} {b}Z"/><path d="M{l2} {m}L{gx} {t}L{r2} {m}Z"/>'
 '<path d="M{d1} {b}L{d1} {d0}L{d2} {d0}L{d2} {b}"/>'
 '<path class="nf" d="M{w1} {w0}L{w2} {w0}L{w2} {w3}L{w1} {w3}Z" stroke-width=".6"/></g>').format(
 gx=gx,l=gx-4.6,r=gx+4.6,l2=gx-5.6,r2=gx+5.6,m=gy-1.2,t=gy-6.6,b=gy+4.6,d1=gx-1.4,d2=gx+1.4,d0=gy+1.2,
 w1=gx+2.2,w2=gx+3.8,w0=gy+0.2,w3=gy+1.8)
ho='<g transform="translate(%.1f %.1f) scale(.8) translate(%.1f %.1f)">'%(gx,gy,-gx,-gy)+ho+'</g>'
T="めいろ ゆきだるまの おうち"
svg=('<svg class="art-svg" viewBox="0 0 100 120" role="img" aria-label="%s"><path class="nf" stroke-width="1.8" d="%s"/>%s%s'
 '<text x="%.1f" y="%.1f" style="font-size:3px;font-weight:700;fill:#111;stroke:none;text-anchor:middle">スタート</text>'
 '<text x="%.1f" y="%.1f" style="font-size:3px;font-weight:700;fill:#111;stroke:none;text-anchor:middle">ゴール</text></svg>')%(
 T,"".join(walls),sm,ho,x,oy-1.8,gx,oy+R*S+4.6)
html='<div class="sh"><h2>%s<small>おうちまで いこう</small></h2><div class="art">%s</div><div class="foot"><span>なまえ</span><i></i></div></div>'%(T,svg)
open("content/sheets/t-maze-snowman.html","w",encoding="utf8").write(html+"\n")
