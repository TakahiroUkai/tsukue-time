import random
from collections import deque
random.seed(61)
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
# おだいりさま
def fig(x,y,kind):
    o='<g>'
    if kind=='d':
        o+='<path d="M%.1f %.1fL%.1f %.1fL%.1f %.1fL%.1f %.1fz" style="stroke-width:.7"/>'%(x-4.6,y+5.8,x+4.6,y+5.8,x+2.6,y+1.2,x-2.6,y+1.2)
        o+='<path class="fb" d="M%.1f %.1fh3.6v-4q-1.8 -1.4 -3.6 0z" style="stroke:none"/>'%(x-1.8,y-1.6)
    else:
        o+='<path d="M%.1f %.1fL%.1f %.1fL%.1f %.1fL%.1f %.1fz" style="stroke-width:.7"/>'%(x-5,y+5.8,x+5,y+5.8,x+2.8,y+1.2,x-2.8,y+1.2)
        o+='<path class="nf" d="M%.1f %.1fQ%.1f %.1f %.1f %.1f" style="stroke-width:.5"/>'%(x-3.9,y+3.8,x,y+5.6,x+3.9,y+3.8)
        o+='<path d="M%.1f %.1fl.6 -2.6l1.1 1.3l.9 -2.1l.9 2.1l1.1 -1.3l.6 2.6z" style="stroke-width:.5"/>'%(x-2.6,y-1.8)
    o+='<circle cx="%.1f" cy="%.1f" r="2.9" style="stroke-width:.7"/>'%(x,y-.2)
    o+='<circle class="fb" cx="%.1f" cy="%.1f" r=".45" style="stroke:none"/><circle class="fb" cx="%.1f" cy="%.1f" r=".45" style="stroke:none"/>'%(x-1.1,y-.4,x+1.1,y-.4)
    o+='<path class="nf" d="M%.1f %.1fq1 .8 2 0" style="stroke-width:.4"/></g>'%(x-1,y+.8)
    return o
gx,gy=cx(C-1),cy(R-1)
dairi=fig(x,y,'d'); hina=fig(gx,gy,'h')
svg=('<svg class="art-svg" viewBox="0 0 100 120" role="img" aria-label="めいろ ひなまつり"><path class="nf" stroke-width="2" d="%s"/>%s%s'
 '<text x="%.1f" y="%.1f" style="font-size:3px;font-weight:700;fill:#111;stroke:none;text-anchor:middle">スタート</text>'
 '<text x="%.1f" y="%.1f" style="font-size:3px;font-weight:700;fill:#111;stroke:none;text-anchor:middle">ゴール</text></svg>')%(
 "".join(walls),dairi,hina,x,oy-1.8,gx,oy+R*S+4.6)
html='<div class="sh"><h2>めいろ ひなまつり<small>おひなさまの ところへ いこう</small></h2><div class="art">%s</div><div class="foot"><span>なまえ</span><i></i></div></div>'%svg
open("content/sheets/t-maze-hina.html","w",encoding="utf8").write(html+"\n")
