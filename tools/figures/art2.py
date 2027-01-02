"""Painted figures: a detailed art layer is drawn as SVG, rendered once in Chromium at double size and embedded; labels stay sharp vector text."""
import math,random,base64,io,os,tempfile,re
import numpy as np
from scipy.spatial import Voronoi
from PIL import Image
OUT=os.environ.get('FIGOUT',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../assets/img/'))
F='font-family="Inter,Segoe UI,Roboto,Helvetica,Arial,sans-serif"'
INK='#1d2620'; NAVY='#1c2b45'; CR='#fbf8ef'
def num(n,x,y,c=NAVY): return f'<circle cx="{x}" cy="{y}" r="21" fill="{c}" stroke="#fff" stroke-width="3.5"/><text x="{x}" y="{y+9}" {F} font-size="25" font-weight="700" fill="#fff" text-anchor="middle">{n}</text>'
def tx(x,y,s,sz=24,c=INK,w=600,a='start',halo=None):
    h=f' stroke="{halo}" stroke-width="6" stroke-linejoin="round" paint-order="stroke"' if halo else ''
    return f'<text x="{x}" y="{y}" {F} font-size="{sz}" font-weight="{w}" fill="{c}" text-anchor="{a}"{h}>{s}</text>'
def lab(x,y,t,sz=21,c=INK): return ''.join(tx(x,y+i*25,p,sz,c,700,'middle') for i,p in enumerate(t.split('|')))
def ln(d,c,w,x=''): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'
def lead(x1,y1,x2,y2): return ln(f'M{x1} {y1}L{x2} {y2}','#fff',6)+ln(f'M{x1} {y1}L{x2} {y2}',NAVY,2.6)
# ---------------------------------------------------------------- filters
def vol(i,r,s=1.15,gl=0,tex=0,f=.05,oct=3,el=52,ty='fractalNoise'):
    a=f'<filter id="{i}" x="-15%" y="-15%" width="130%" height="130%" color-interpolation-filters="sRGB"><feGaussianBlur in="SourceAlpha" stdDeviation="{r}" result="b"/><feDiffuseLighting in="b" surfaceScale="{r*s*1.9:.2f}" diffuseConstant="{1/math.sin(math.radians(el)):.3f}" lighting-color="#fff8ea" result="d"><feDistantLight azimuth="232" elevation="{el}"/></feDiffuseLighting><feComposite in="SourceGraphic" in2="d" operator="arithmetic" k1=".92" k2=".10" k3="0" k4="0" result="c"/>'
    if tex:
        fr=f if isinstance(f,str) else f'{f}'
        a+=f'<feTurbulence type="{ty}" baseFrequency="{fr}" numOctaves="{oct}" seed="4" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  {tex*2.2:.2f} 0 0 0 {-tex*.85:.2f}" result="nn"/><feComposite in="nn" in2="SourceAlpha" operator="in" result="nc"/><feMerge result="c2"><feMergeNode in="c"/><feMergeNode in="nc"/></feMerge>'
    else: a+='<feOffset in="c" dx="0" dy="0" result="c2"/>'
    if gl: a+=f'<feSpecularLighting in="b" surfaceScale="{r*1.6:.2f}" specularConstant="{gl}" specularExponent="18" lighting-color="#fff" result="sp"><feDistantLight azimuth="232" elevation="48"/></feSpecularLighting><feComposite in="sp" in2="SourceAlpha" operator="in" result="sc"/><feComposite in="c2" in2="sc" operator="arithmetic" k2="1" k3="1" result="c3"/>'
    else: a+='<feOffset in="c2" dx="0" dy="0" result="c3"/>'
    return a+'<feComposite in="c3" in2="SourceAlpha" operator="in"/></filter>'
FILT=(vol('v2',2)+vol('v4',4)+vol('v8',8)+vol('v14',14)+vol('v22',22)
 +vol('pod',5,1.1,.28,.20,'.05 .12')+vol('podS',2.6,1.1,.22,.15,'.08 .2')+vol('thorn',2.2,1.3,.5)+vol('hook',2.2,1.2,.45)+vol('leafl',6,.7,.18,.10,.08)+vol('leafS',1.6,.8,.16)
 +vol('bark',4,1.25,0,.55,'.035 .012',4)+vol('barkV',5,1.2,0,.62,'.09 .018',5)+vol('hide',10,1.0,0,.16,.09,4)+vol('hideE',9,1.1,0,.2,'.11 .09',5)+vol('hideS',4,1.0,0,.2,.12,3)+vol('rock',7,1.5,0,.5,.03,5)
 +''.join(f'<filter id="b{n}" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="{n}"/></filter>' for n in (1,2,3,5,8,14,26,44))
 +'<filter id="ds" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="5" dy="7" stdDeviation="5" flood-color="#4a3a1c" flood-opacity=".28"/></filter><filter id="dsS" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="3" dy="4" stdDeviation="2.5" flood-color="#4a3a1c" flood-opacity=".3"/></filter>'
 +'<filter id="paper" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".7" numOctaves="3" seed="9"/><feColorMatrix type="matrix" values="0 0 0 0 .45  0 0 0 0 .36  0 0 0 0 .2  0 0 0 .16 -.045"/></filter><filter id="paper2" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".006 .009" numOctaves="4" seed="3"/><feColorMatrix type="matrix" values="0 0 0 0 .62  0 0 0 0 .48  0 0 0 0 .24  0 0 0 .5 -.2"/></filter>'
 +'<filter id="soilT" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".03 .05" numOctaves="5" seed="5"/><feColorMatrix type="matrix" values="0 0 0 0 .2  0 0 0 0 .12  0 0 0 0 .04  0 0 0 1.5 -.62"/><feComposite in2="SourceAlpha" operator="in"/></filter><filter id="soilG" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".35" numOctaves="2" seed="8"/><feColorMatrix type="matrix" values="0 0 0 0 1  0 0 0 0 .93  0 0 0 0 .75  0 0 0 1.4 -.72"/><feComposite in2="SourceAlpha" operator="in"/></filter>')
def g(body,f=None,extra=''): return f'<g {f"filter=\"url(#{f})\"" if f else ""} {extra}>{body}</g>'
def paper(W,H): return f'<rect width="{W}" height="{H}" fill="#f8f2e1"/><rect width="{W}" height="{H}" filter="url(#paper2)"/><rect width="{W}" height="{H}" filter="url(#paper)"/>'
# ---------------------------------------------------------------- colour
def rgb(h): h=h.lstrip('#'); return [int(h[i:i+2],16) for i in (0,2,4)]
def mix(a,b,t):
    a,b=rgb(a),rgb(b); t=max(0,min(1,t)); return '#'+''.join(f'{round(x+(y-x)*t):02x}' for x,y in zip(a,b))
def jit(c,r,d=.08): return mix(c,'#ffffff' if r.random()<.5 else '#000000',r.random()*d)
# ---------------------------------------------------------------- tapered strokes
def taper(P,w0,w1):
    """smooth tapered polygon through points P"""
    n=len(P); l=[];r=[]
    for i in range(n):
        a=P[max(0,i-1)]; b=P[min(n-1,i+1)]; dx,dy=b[0]-a[0],b[1]-a[1]; q=math.hypot(dx,dy) or 1; w=(w0+(w1-w0)*i/(n-1))/2
        l.append((P[i][0]-dy/q*w,P[i][1]+dx/q*w)); r.append((P[i][0]+dy/q*w,P[i][1]-dx/q*w))
    return 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in l+r[::-1])+'Z'
def bez(p0,p1,p2,n=10): return [((1-t)**2*p0[0]+2*t*(1-t)*p1[0]+t*t*p2[0],(1-t)**2*p0[1]+2*t*(1-t)*p1[1]+t*t*p2[1]) for t in (i/n for i in range(n+1))]
# ---------------------------------------------------------------- trees
LIGHT=(-.55,-.83)
def tree(x,y,h,w,leaf='#6f9440',bark='#6a5a47',shape='round',seed=1,dens=1.7,fine=.72,bare=False,trunk=.055,lean=0,low=.42,leafdark=None,flowers=None,barkf='bark',shadow=True,stems=1):
    """shape: round, flat, up, spread, shrub"""
    r=random.Random(seed); seg=[]; tips=[]
    cy={'flat':y-h*.9,'round':y-h*.66,'up':y-h*.62,'spread':y-h*.72,'shrub':y-h*.55}[shape]
    ry={'flat':h*.085,'round':h*.33,'up':h*.37,'spread':h*.22,'shrub':h*.42}[shape]; rx=w/2
    def inside(px,py,k=1): return ((px-x-lean)/(rx*k))**2+((py-cy)/(ry*k))**2<1
    # targets in crown
    n=int({'flat':30,'round':34,'up':34,'spread':32,'shrub':30}[shape])
    T=[]
    while len(T)<n:
        a=r.uniform(0,2*math.pi); R=math.sqrt(r.uniform(.08,1)); px=x+lean+math.cos(a)*R*rx*.9; py=cy+math.sin(a)*R*ry*.9
        if all(math.hypot(px-q[0],(py-q[1])*(3 if shape=='flat' else 1))>w*.085 for q in T) or r.random()<.06: T.append((px,py))
    B=''
    W0=max(3,h*trunk)
    forks=[]
    for s in range(stems):
        bx=x+(s-(stems-1)/2)*W0*1.5; fx=x+lean*.5+(s-(stems-1)/2)*w*.13+r.uniform(-.02,.02)*w; fy=y-h*low*(.86+.2*r.random())
        P=bez((bx,y),(bx+r.uniform(-.03,.03)*h,y-h*low*.5),(fx,fy)); B+=f'<path d="{taper(P,W0*1.25/stems**.4,W0*.82/stems**.4)}"/>'; forks.append((fx,fy))
    if stems==1: B+=f'<path d="M{x-W0*1.05:.1f} {y+2}Q{x-W0*.5:.1f} {y-W0*.3:.1f} {x-W0*.5:.1f} {y-W0*1.6:.1f}H{x+W0*.5:.1f}Q{x+W0*.5:.1f} {y-W0*.3:.1f} {x+W0*1.05:.1f} {y+2}Z"/>'
    # main limbs
    groups={}
    nl=5 if shape in('flat','spread') else 5
    for t in T:
        k=min(nl-1,int((t[0]-(x+lean-rx))/(2*rx)*nl)); groups.setdefault(k,[]).append(t)
    for k,ts in groups.items():
        mx=sum(t[0] for t in ts)/len(ts); my=sum(t[1] for t in ts)/len(ts)
        fx,fy=min(forks,key=lambda f:abs(f[0]-mx))
        hub=(fx+(mx-fx)*.62,fy+(my-fy)*(.66 if shape!='flat' else .72)); wm=W0*.5
        P=bez((fx,fy+W0*.4),(fx+(mx-fx)*.18,fy+(my-fy)*.42),hub); B+=f'<path d="{taper(P,wm*1.25,wm*.62)}"/>'
        for t in ts:
            c=(hub[0]+(t[0]-hub[0])*.4+r.uniform(-.03,.03)*w,hub[1]+(t[1]-hub[1])*.72); P=bez(hub,c,t,7); B+=f'<path d="{taper(P,wm*.5,max(.8,wm*.1))}"/>'
            for _ in range(2 if not bare else 5):
                i=r.randint(2,6); q=P[i]; e=(q[0]+r.uniform(-.09,.09)*w,q[1]-r.uniform(-.01,.1)*h*(.4 if shape=='flat' else 1)); B+=f'<path d="{taper(bez(q,((q[0]+e[0])/2+r.uniform(-4,4),(q[1]+e[1])/2),e,5),max(.8,wm*.18),.5)}"/>'
    o=''
    if shadow: o+=f'<ellipse cx="{x+w*.16:.0f}" cy="{y+3}" rx="{w*.56:.0f}" ry="{max(4,h*.03):.0f}" fill="#2b2110" opacity=".34" filter="url(#b5)"/>'
    br=g(B,barkf,f'fill="{bark}"')
    if bare: return o+br
    dk=leafdark or mix(leaf,'#16210c',.62); hi=mix(leaf,'#f4f0a8',.42)
    # foliage
    back='';mid='';top=''
    cr=w*(.115 if shape!='flat' else .1)
    L=[]
    m=int(46*dens)
    for (px,py) in T:
        cr2=cr*r.uniform(.8,1.25); fl=.42 if shape=='flat' else .78
        for _ in range(m):
            a=r.uniform(0,2*math.pi); R=math.sqrt(r.random()); lx=px+math.cos(a)*R*cr2*1.15; ly=py+math.sin(a)*R*cr2*fl
            loc=(math.cos(a)*LIGHT[0]+math.sin(a)*LIGHT[1])*R; glob=((lx-x-lean)/rx*LIGHT[0]+(ly-cy)/ry*LIGHT[1])
            L.append((loc*.55+glob*.42+r.uniform(-.28,.28),lx,ly))
    L.sort()
    s=max(1.5,w*.0135)*fine
    for v,lx,ly in L:
        t=(v+1)/2; c=mix(dk,leaf,t*1.9) if t<.52 else mix(leaf,hi,(t-.52)*2.0)
        a=r.uniform(0,180); k=s*r.uniform(.7,1.35)
        mid+=f'<ellipse cx="{lx:.1f}" cy="{ly:.1f}" rx="{k*1.5:.1f}" ry="{k*.72:.1f}" transform="rotate({a:.0f} {lx:.1f} {ly:.1f})" fill="{jit(c,r,.06)}"/>'
    if flowers:
        for _ in range(int(150*dens)):
            px,py=r.choice(T); a=r.uniform(0,6.28); R=math.sqrt(r.random())*cr*1.1; fx,fy=px+math.cos(a)*R,py+math.sin(a)*R*(.4 if shape=='flat' else .75); top+=f'<circle cx="{fx:.1f}" cy="{fy:.1f}" r="{s*.95:.1f}" fill="{jit(flowers,r,.18)}"/>'
    under=''.join(f'<ellipse cx="{px:.0f}" cy="{py+cr*.14:.0f}" rx="{cr*.62:.0f}" ry="{cr*(.2 if shape=="flat" else .42):.0f}"/>' for px,py in T)
    return o+br+f'<g fill="{dk}" opacity=".55" filter="url(#b2)">{under}</g>'+mid+top
def grass(x0,x1,yf,n,h,cols,seed=1,bend=.35):
    r=random.Random(seed); o=''
    P=sorted((r.uniform(0,1),r.uniform(x0,x1)) for _ in range(n))
    for d,x in P:
        y=(yf(x) if callable(yf) else yf)+d*14; H=h*r.uniform(.5,1.15)*(.7+.5*d); b=r.uniform(-bend,bend)*H; c=jit(r.choice(cols),r,.14)
        o+=f'<path d="M{x-.9:.1f} {y:.1f}Q{x+b*.25:.1f} {y-H*.6:.1f} {x+b:.1f} {y-H:.1f}Q{x+b*.25+1:.1f} {y-H*.55:.1f} {x+.9:.1f} {y:.1f}Z" fill="{c}"/>'
    return o
DRY=['#cdb267','#b99a4f','#dcc683','#a98b45','#9a9a4a']
GRN=['#8fa04a','#a9ac55','#c3b565','#748c3d']
def skyb(W,H,hz,a='#8fbcd6',b='#f6ead0',clouds=5,seed=2,hills=True,treeline=True,full=0):
    r=random.Random(seed); o=f'<linearGradient id="skyg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset=".62" stop-color="{mix(a,b,.72)}"/><stop offset="1" stop-color="{b}"/></linearGradient><rect width="{W}" height="{full or hz+60}" fill="url(#skyg)"/>'
    for _ in range(clouds):
        cx,cy=r.uniform(0,W),r.uniform(.08,.5)*hz; w=r.uniform(70,170)
        o+='<g filter="url(#b14)" opacity=".62">'+''.join(f'<ellipse cx="{cx+r.uniform(-1,1)*w:.0f}" cy="{cy+r.uniform(-9,9):.0f}" rx="{r.uniform(.25,.6)*w:.0f}" ry="{r.uniform(7,17):.0f}" fill="#fff"/>' for _ in range(7))+'</g>'
    if hills: o+=f'<path d="M0 {hz-10}C{W*.2:.0f} {hz-46} {W*.34:.0f} {hz-22} {W*.5:.0f} {hz-34}C{W*.7:.0f} {hz-58} {W*.85:.0f} {hz-20} {W} {hz-36}V{hz+40}H0Z" fill="#9db4b4" opacity=".55" filter="url(#b2)"/>'
    if treeline:
        t=''.join(f'<ellipse cx="{x+r.uniform(-8,8):.0f}" cy="{hz-r.uniform(2,9):.0f}" rx="{r.uniform(9,24):.0f}" ry="{r.uniform(5,12):.0f}" fill="{mix("#7f9268","#a5ad86",r.random())}"/>' for x in range(-10,W+20,13)); o+=f'<g filter="url(#b2)" opacity=".85">{t}</g>'
    return o
def soil(d,top='#b98b55',bot='#7d5a37',i='s1'):
    return f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient><path d="{d}" fill="url(#{i})"/><path d="{d}" fill="#000" filter="url(#soilT)" opacity=".75"/><path d="{d}" fill="#000" filter="url(#soilG)" opacity=".4"/>'
def stones(x0,x1,y0,y1,n,seed=1,s=(3,11),cols=('#a08f74','#8a7a62','#b7a78a')):
    r=random.Random(seed); o=''
    for _ in range(n):
        x,y,k=r.uniform(x0,x1),r.uniform(y0,y1),r.uniform(*s); P=[(x+math.cos(a)*k*r.uniform(.75,1.15),y+math.sin(a)*k*.68*r.uniform(.8,1.15)) for a in np.linspace(0,2*math.pi,9)[:-1]]
        o+='<path d="M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in P)+f'Z" fill="{r.choice(cols)}"/>'
    return g(o,'v2')
# ---------------------------------------------------------------- animals
GB='M-90 -232C-72 -252 -34 -262 6 -272C32 -280 50 -300 64 -324C86 -364 112 -412 134 -452C140 -466 148 -476 160 -479C166 -481 174 -480 180 -476C198 -467 216 -452 234 -442C243 -436 243 -426 233 -423C218 -419 202 -423 187 -421C176 -419 170 -410 164 -396C146 -350 128 -306 114 -264C106 -236 100 -212 88 -194C66 -172 6 -162 -38 -170C-62 -176 -88 -186 -96 -206C-98 -216 -96 -226 -90 -232Z'
def limb(P): # P: (x,y,width)
    l=[(x-w/2,y) for x,y,w in P]; r=[(x+w/2,y) for x,y,w in P][::-1]
    def sm(Q): return ''.join(f'S{(a[0]+b[0])/2:.1f} {(a[1]+b[1])/2:.1f} {b[0]:.1f} {b[1]:.1f}' if 0 else f'L{b[0]:.1f} {b[1]:.1f}' for a,b in zip(Q,Q[1:]))
    return f'M{l[0][0]:.1f} {l[0][1]:.1f}'+sm(l)+f'L{r[0][0]:.1f} {r[0][1]:.1f}'+sm(r)+'Z'
def smooth(P,w):
    """limb through points with smooth interpolated widths"""
    from scipy.interpolate import PchipInterpolator as I
    ys=[p[1] for p in P]; fx=I(ys,[p[0] for p in P]); fw=I(ys,[p[2] for p in P]); Y=np.linspace(ys[0],ys[-1],30); return limb([(float(fx(y)),y,float(fw(y))*w) for y in Y])
def giraffe(x,y,s=1,flip=False,seed=3,graze=False):
    c='#e2b778'; r=random.Random(seed); i=f'g{seed}{int(x)}'
    F1=smooth([(74,-206,46),(70,-150,27),(66,-98,19),(65,-50,12.5),(65,-16,12),(66,-9,15)],1); H1=smooth([(-66,-214,62),(-74,-160,36),(-84,-104,18),(-80,-50,12.5),(-77,-16,12),(-75,-9,15)],1)
    F2=smooth([(54,-206,40),(46,-150,25),(40,-98,18),(36,-50,12),(34,-16,11.5),(35,-9,14)],1); H2=smooth([(-46,-206,54),(-50,-160,32),(-58,-104,17),(-50,-50,12),(-44,-16,11.5),(-42,-9,14)],1)
    hoof=lambda a,b='#3c2c1e':f'<path d="M{a-8} -12H{a+8}L{a+11} 0H{a-9}Z" fill="{b}"/>'
    # patches
    pts=[]
    for _ in range(4000):
        q=(r.uniform(-130,260),r.uniform(-500,-60)); 
        d=25-9*max(0,(-q[1]-290)/190)-7*max(0,(q[1]+170)/110)
        if all(math.hypot(q[0]-p[0],q[1]-p[1])>d for p in pts): pts.append(q)
    V=Voronoi(np.array(pts)); pa=''
    for k,reg in enumerate(V.point_region):
        R=V.regions[reg]
        if -1 in R or not R: continue
        P=V.vertices[R]; cx,cy=P.mean(0)
        if cy>-85 or np.abs(P-[cx,cy]).max()>60: continue
        if cx>168 and cy<-400: continue
        q=[]; m=len(P)
        P=[(cx+(a-cx)*.84,cy+(b-cy)*.84) for a,b in P]
        d=f'M{(P[0][0]+P[-1][0])/2:.1f} {(P[0][1]+P[-1][1])/2:.1f}'+''.join(f'Q{P[j][0]:.1f} {P[j][1]:.1f} {(P[j][0]+P[(j+1)%m][0])/2:.1f} {(P[j][1]+P[(j+1)%m][1])/2:.1f}' for j in range(m))+'Z'
        op=1 if cy<-130 else max(.1,1-(cy+130)/55)
        pa+=f'<path d="{d}" fill="{mix("#a4622b","#6f3d18",r.random())}" opacity="{op:.2f}"/>'
    farb=(f'<path d="{F2}" fill="#b98f58"/><path d="{H2}" fill="#b98f58"/>'+hoof(35,'#2c2118')+hoof(-42,'#2c2118'))
    body=f'<clipPath id="{i}"><path d="{GB}"/><path d="{F1}"/><path d="{H1}"/></clipPath>'
    near=f'<path d="{GB}"/><path d="{F1}"/><path d="{H1}"/>'
    mane=''.join(f'<path d="M{64+ (134-64)*t:.1f} {-324-(452-324)*t-2:.1f}l-7 {-4-3*t:.1f}l8 {13:.0f}Z" fill="#8a4d22"/>' for t in np.linspace(0,1,44))
    head=f'<path d="M150 -470C138 -484 128 -486 122 -480C128 -470 140 -462 152 -458Z" fill="#d6a868"/><path d="M164 -476C162 -492 163 -500 167 -503C172 -502 173 -492 173 -478Z" fill="#c79657"/><path d="M175 -476C175 -490 178 -498 182 -500C186 -498 185 -488 183 -474Z" fill="#d9ab6a"/><ellipse cx="168" cy="-503" rx="5" ry="4" fill="#3a2414"/><ellipse cx="183" cy="-500" rx="5" ry="4" fill="#3a2414"/>'
    eye='<ellipse cx="187" cy="-457" rx="5.4" ry="4.4" fill="#1c120a"/><circle cx="185.6" cy="-458.6" r="1.4" fill="#fff"/><path d="M180 -462Q188 -467 195 -459" fill="none" stroke="#6b431f" stroke-width="2"/><path d="M229 -438q5 1 6 4" stroke="#4a2d14" stroke-width="2.4" fill="none"/><path d="M236 -427C226 -427 214 -430 206 -428" stroke="#6b431f" stroke-width="2" fill="none"/><path d="M214 -450C226 -444 240 -438 241 -430C236 -422 222 -422 212 -424Z" fill="#b98a55" opacity=".55"/>'
    tail='<path d="M-92 -230C-106 -206 -108 -176 -103 -150" fill="none" stroke="#c99a5c" stroke-width="5" stroke-linecap="round"/><path d="M-104 -154C-112 -132 -110 -112 -102 -98C-96 -114 -96 -134 -100 -154Z" fill="#2c1b0f"/>'
    sh=f'<ellipse cx="10" cy="2" rx="130" ry="10" fill="#2b2110" opacity=".35" filter="url(#b5)"/>'
    t=f'translate({x} {y}) scale({s})'; fl='<g transform="scale(-1 1)">' if flip else '<g>'; X=lambda q:fl+q+'</g>'
    return f'<g transform="{t}">{sh}{X(tail)}{g(X(farb),"hideS")}{g(X(head),"hideS")}{body}<g filter="url(#hide)">{fl}<g fill="{c}">{near}</g><g clip-path="url(#{i})">{pa}<path d="M-96 -186C-60 -160 40 -150 96 -182L90 -150H-96Z" fill="#fff3d8" opacity=".35"/></g>{hoof(66)}{hoof(-75)}</g></g>{X(mane+eye)}</g>'
EB='M-152 -250C-138 -286 -86 -304 -22 -298C18 -296 44 -310 74 -322C108 -334 142 -322 158 -294C170 -272 175 -240 179 -208C186 -160 200 -112 193 -64C191 -46 200 -34 211 -40C217 -42 221 -34 215 -27C202 -12 175 -13 169 -42C164 -82 160 -122 148 -154C140 -168 126 -170 117 -166C106 -152 102 -132 103 -108L106 -8C106 0 54 0 54 -8L50 -92C22 -80 -32 -80 -58 -92L-60 -8C-60 0 -116 0 -116 -8L-122 -92C-152 -130 -168 -204 -152 -250Z'
def elephant(x,y,s=1,flip=False,c='#8d8479'):
    t=f'translate({x} {y}) scale({s})'
    far='<path d="M18 -130L22 -8C22 0 62 0 62 -8L66 -130Z"/><path d="M-94 -130L-100 -8C-100 0 -54 0 -52 -8L-46 -130Z" transform="translate(28 0)"/>'
    ear='<path d="M72 -306C42 -298 22 -262 26 -214C28 -178 46 -142 70 -132C78 -146 98 -166 108 -198C118 -234 112 -292 72 -306Z"/>'
    w=''.join(f'<path d="M{164+3.2*k:.0f} {-196+k*20}q8 4 {13-k*.4:.0f} 0" />' for k in range(6))+'<path d="M96 -150q-8 16 -4 40M-100 -120q16 10 34 8M58 -60q22 6 44 0M58 -44q22 6 44 0M-114 -60q26 7 50 0M-114 -44q26 7 50 0M-20 -290q-10 60 4 120M-70 -292q-16 70 -4 130M34 -280q-4 30 -2 60"/>'
    toe=''.join(f'<path d="M{a} -4q5 -9 10 0Z" fill="#cfc5b4"/>' for a in (62,76,90,-110,-96,-82))
    X=lambda q:('<g transform="scale(-1 1)">' if flip else '<g>')+q+'</g>'
    dk=mix(c,"#000000",.34); ec=mix(c,"#c9a08a",.18)
    return (f'<g transform="{t}"><ellipse cx="0" cy="0" rx="170" ry="13" fill="#2b2110" opacity=".35" filter="url(#b8)"/>'+X('<path d="M-154 -246C-168 -210 -172 -170 -168 -130" fill="none" stroke="#6b6258" stroke-width="6" stroke-linecap="round"/><path d="M-170 -134l-7 30l14 0Z" fill="#3a332b"/>')
     +g(X(f'<g fill="{dk}">{far}</g>'),'hideE')+g(X(f'<path d="{EB}" fill="{c}"/>'),'hideE')+g(X('<path d="M150 -176C164 -158 184 -148 206 -152C190 -138 160 -140 143 -160Z" fill="#f3ead2"/>'),'v4')+g(X(f'<g fill="{ec}">{ear}</g>'),'hideE')
     +X(f'<g fill="none" stroke="#4b443c" stroke-width="2.2" stroke-linecap="round" opacity=".6">{w}</g><ellipse cx="141" cy="-254" rx="5" ry="4" fill="#1b140d"/><path d="M132 -262q10 -6 18 4" fill="none" stroke="#4b443c" stroke-width="2.4"/>{toe}')+'</g>')
def bug(x,y,s=1,a=0,kind='bee'):
    b='#c98a1e' if kind=='bee' else '#2a2018'
    return f'<g transform="translate({x} {y}) rotate({a}) scale({s})"><g stroke="#20170f" stroke-width="1.6" fill="none"><path d="M-4 5l-6 10M2 6l0 11M8 4l7 9"/></g><g filter="url(#v2)"><ellipse cx="-11" cy="0" rx="12" ry="7" fill="{b}"/><ellipse cx="5" cy="-1" rx="7" ry="6.4" fill="#3b2a18"/><circle cx="14" cy="0" r="5" fill="#20170f"/></g><path d="M-16 -6v12M-10 -7v14M-4 -6v12" stroke="#20170f" stroke-width="2.4"/><path d="M3 -5C-4 -24 -18 -26 -22 -18C-20 -10 -8 -5 3 -5ZM5 -5C6 -22 -2 -28 -8 -25C-10 -16 -4 -8 5 -5Z" fill="#eaf1f4" opacity=".8" stroke="#8a979c" stroke-width=".8"/><path d="M17 -3q6 -6 10 -5M17 -1q6 -3 11 0" stroke="#20170f" stroke-width="1.2" fill="none"/></g>'
# ---------------------------------------------------------------- render
JOBS=[]
def fig(name,W,H,title,desc,art,labels,defs='',q=84): JOBS.append((name,W,H,title,desc,art,labels,defs,q))
def run():
    from playwright.sync_api import sync_playwright as PW
    with PW() as p:
        b=p.chromium.launch(args=['--disable-gpu'])
        for name,W,H,title,desc,art,labels,defs,q in JOBS:
            pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=2)
            f=tempfile.NamedTemporaryFile('w',suffix='.html',delete=False); f.write(f'<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{FILT}{defs}</defs>{art}</svg>'); f.close()
            pg.goto('file://'+f.name); png=pg.screenshot(timeout=180000); pg.close(); os.unlink(f.name)
            im=Image.open(io.BytesIO(png)).convert('RGB'); im=im.resize((1800,round(1800*H/W)),Image.LANCZOS) if W==1000 else im
            o=io.BytesIO(); im.save(o,'WEBP',quality=q,method=6); d=base64.b64encode(o.getvalue()).decode()
            s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d"><title id="t">{title}</title><desc id="d">{desc}</desc><defs><clipPath id="frame"><rect width="{W}" height="{H}" rx="14"/></clipPath></defs><g clip-path="url(#frame)"><image width="{W}" height="{H}" href="data:image/webp;base64,{d}"/>{labels}</g></svg>'
            open(OUT+name,'w').write(s); print(name,len(s)//1024,'KB')
        b.close()
