"""Generate original 3CS dimensional route artwork. Pure stdlib; no stock assets."""
import math
from pathlib import Path
from html import escape
def make_art(path):
 def relief(u,v):
  return .79*math.exp(-((u+.36)**2/0.16+(v-.30)**2/0.26)) + .66*math.exp(-((u-.43)**2/.24+(v+.46)**2/.22))+.18*math.sin(u*4.2+v*2.8)+.12
 def front(u,v,z):
  return (450 + (u-v)*209, 350+(u+v)*114-z*135)
 def p2(p): return f'{p[0]:.2f},{p[1]:.2f}'
 def poly(points,fill,extra=''):
  return f'<polygon points="{" ".join(p2(p) for p in points)}" fill="{fill}" {extra}/>'
 def line(pts,extra=''):
  return f'<polyline points="{" ".join(p2(p) for p in pts)}" fill="none" {extra}/>'
 def slab(z,edge,fill,side):
  us=[(-1,-1),(1,-1),(1,1),(-1,1)]
  pts=[front(u,v,z) for u,v in us]; low=[front(u,v,z-.09) for u,v in us]
  return ''.join([poly([pts[1],pts[2],low[2],low[1]],side,'stroke="#88958b" stroke-opacity=".21" stroke-width="1"'),poly([pts[2],pts[3],low[3],low[2]],'#111b18','stroke="#89968b" stroke-opacity=".24" stroke-width="1"'),poly(pts,fill,f'stroke="{edge}" stroke-width="1.2" stroke-linejoin="round"')])
 out=['''<svg xmlns="http://www.w3.org/2000/svg" role="img" viewBox="0 0 900 720">
<title>Three layers of an abstract terrain, crossed by a luminous route</title>
<desc>A dimensional sculpture of overlapping graphite surfaces with an electric green route, an illustration of finding a path to a customer.</desc>
<defs>
<radialGradient id="ambient"><stop stop-color="#4e8e61" stop-opacity=".21"/><stop offset="1" stop-color="#17251c" stop-opacity="0"/></radialGradient>
<linearGradient id="slab" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#405047"/><stop offset="1" stop-color="#202927"/></linearGradient>
<linearGradient id="midplate" x1="0" y1="0" x2="0.7" y2="1"><stop stop-color="#5a6c61"/><stop offset=".43" stop-color="#303f36"/><stop offset="1" stop-color="#222e28"/></linearGradient>
<linearGradient id="base" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#4c5950"/><stop offset="1" stop-color="#1e2b24"/></linearGradient>
<filter id="shadow" x="-60%" y="-100%" width="220%" height="330%"><feGaussianBlur stdDeviation="26"/></filter>
<filter id="glow" x="-20%" y="-70%" width="140%" height="240%"><feGaussianBlur stdDeviation="7"/></filter>
<linearGradient id="route" x1="0" y1="0" x2="1" y2="0"><stop stop-color="#00c52a"/><stop offset=".6" stop-color="#c3fecb"/><stop offset="1" stop-color="#67ef82"/></linearGradient>
<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M0 .5h40M.5 0v40" stroke="#afc2b3" stroke-opacity=".08"/></pattern>
</defs>
<path d="M0 0h900v720H0z" fill="url(#ambient)"/>
<ellipse cx="464" cy="533" rx="329" ry="91" fill="#050b09" opacity=".78" filter="url(#shadow)"/>
<g fill="none" stroke="#65906c" stroke-opacity=".36"><path d="M28 50h35m-35 0v35m844-35h-35m35 0v35M28 670h35m-35 0v-35m844 35h-35m35 0v-35"/></g>
''']
 out.append(slab(-.57,'#647f6c','url(#base)','#34453a'))
 out.append(slab(-.20,'#5f8a65','url(#midplate)','#2d4234'))
 # On the underlayers, fine milled line-work is visible outside terrain.
 for z in [-.56,-.19]:
  for k in range(1,18):
   u=-1+2*k/18
   out.append(line([front(u,-1,z+.002),front(u,1,z+.002)],'stroke="#89a08d" stroke-opacity=".13" stroke-width=".7"'))
 # Terrain top with physical front edges.
 z0=.12
 N=33
 zz=lambda u,v:z0+relief(u,v)
 for a,b in [('u',1),('v',1)]:
  for j in range(N):
   t1=-1+2*j/N;t2=-1+2*(j+1)/N
   u1,v1=(b,t1) if a=='u' else (t1,b)
   u2,v2=(b,t2) if a=='u' else (t2,b)
   out.append(poly([front(u1,v1,zz(u1,v1)),front(u2,v2,zz(u2,v2)),front(u2,v2,.025),front(u1,v1,.025)],'#283930' if a=='u' else '#1e2b25','stroke="#5d7864" stroke-opacity=".24" stroke-width=".7"'))
 # Subtle faceted shading; topographic surface rather than UI graphics.
 for i,j in sorted([(i,j) for i in range(N) for j in range(N)],key=lambda q:sum(q)):
  u=-1+2*i/N;v=-1+2*j/N;w=2/N
  pts=[(u,v),(u+w,v),(u+w,v+w),(u,v+w)]
  m=relief(u+w/2,v+w/2);dx=(relief(u+w,v)-relief(u,v))/w;dy=(relief(u,v+w)-relief(u,v))/w
  shade=.42+.14*math.tanh(dx+dy*.25)+.22*m
  rgb=[int(C+(D-C)*max(0,min(1,shade))) for C,D in [(21,94),(29,125),(27,100)]]
  c='#'+''.join(f'{a:02x}' for a in rgb)
  out.append(poly([front(x,y,zz(x,y)) for x,y in pts],c,f'stroke="{c}" stroke-width=".63"'))
 # Contour-like milled lines and microgrid, restrained.
 for k in range(45):
  u=-1+2*k/44
  vs=[-1+2*j/85 for j in range(86)]
  out.append(line([front(u,v,zz(u,v)+.002) for v in vs],f'stroke="#b4cbb8" stroke-opacity="{.39 if k%5==0 else .20}" stroke-width="{.95 if k%5==0 else .48}"'))
 for k in range(21):
  v=-1+2*k/20
  out.append(line([front(u,v,zz(u,v)+.002) for u in [-1+2*j/80 for j in range(81)]],'stroke="#88a78e" stroke-opacity=".11" stroke-width=".55"'))
 # Route climbs through the changing surface, wraps over its ridges.
 route=[]
 for i in range(141):
  t=i/140;u=-.83+1.66*t+.095*math.sin(t*math.pi*3);v=.83-1.64*t+.22*math.sin(t*math.pi*2)
  route.append(front(u,v,zz(u,v)+.033))
 out.append(line(route,'stroke="#00c52a" stroke-opacity=".8" stroke-width="19" stroke-linejoin="round" stroke-linecap="round" filter="url(#glow)"'))
 out.append(line(route,'stroke="#081c0b" stroke-opacity=".82" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'))
 out.append(line(route,'stroke="url(#route)" stroke-width="4.2" stroke-linejoin="round" stroke-linecap="round"'))
 for idx in [0,70,140]:
  x,y=route[idx];out.append(f'<g><circle cx="{x:.2f}" cy="{y:.2f}" r="13" fill="#0c2413" stroke="#9df7ab" stroke-width="1.6"/><circle cx="{x:.2f}" cy="{y:.2f}" r="5.4" fill="#e6ffea"/></g>')
 # End beacon lifted from the terrain; dimensional, no generic chart label.
 x,y=route[-1]
 out.append(f'<g stroke="#6cf183" fill="none"><ellipse cx="{x}" cy="{y-2}" rx="28" ry="16" opacity=".5"/><ellipse cx="{x}" cy="{y-2}" rx="46" ry="26" opacity=".25"/><path d="M{x} {y-8}v-62" stroke-width="1.2" opacity=".65"/><circle cx="{x}" cy="{y-70}" r="7" fill="#98fca7" stroke="none"/></g>')
 out.append('</svg>')
 path.write_text(''.join(out))
if __name__=='__main__':
 make_art(Path(__file__).resolve().parent/'assets'/'terrain.svg')

