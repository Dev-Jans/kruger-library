from art2 import *
def podpath(x,y,L,W,turn=0,a0=0,beads=0,dip=.45,beak=0,N=90):
    th=math.radians(a0-turn/2); P=[(x,y)]; A=[th]; ds=L/N
    for i in range(N): th=math.radians(a0-turn/2+turn*i/N); P.append((P[-1][0]-math.sin(th)*ds,P[-1][1]+math.cos(th)*ds)); A.append(th)
    l=[];r=[]
    for i,(px,py) in enumerate(P):
        s=i/N; w=W/2*math.sin(math.pi/2*min(1,math.sin(math.pi*min(1,max(0,s)))*2.1+.04))*(1+.012*math.sin(i*.35)+.008*math.sin(i*.9))
        if beads: w*=1-dip*(.5+.5*math.cos(2*math.pi*s*beads))
        if beak and s>.8: w=W/2*max(.05,(1-(s-.8)/.2)**.8) if s<1 else .6
        l.append((px+math.cos(A[i])*w,py+math.sin(A[i])*w)); r.append((px-math.cos(A[i])*w,py-math.sin(A[i])*w))
    return 'M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in l+r[::-1])+'Z',P,A
def pod(x,y,L,W,c,turn=0,a0=0,beads=0,dip=.45,beak=0,seeds=None,gl=0,rim=True,f=None,down=False,cal=True,sd=1):
    d,P,A=podpath(x,y,L,W,turn,a0,beads,dip,beak); N=len(P)-1; r=random.Random(sd); big=W>18
    dark=mix(c,'#1a0e06',.5); lite=mix(c,'#fff0cc',.34)
    n=beads or seeds or max(4,int(L/(W*1.35)) if W>20 else int(L/26)); cid=f'pc{int(x*10)}{int(y*10)}{int(L)}'; o=f'<clipPath id="{cid}"><path d="{d}"/></clipPath><path d="{d}" fill="{c}"/><g clip-path="url(#{cid})">'
    if W>24: # netted veins
        for k in range(int(L/9)):
            i=int((k+.5)/(L/9)*N); i=min(N,i); a=A[i]; w=W*.43
            for s in (1,-1): o+=f'<path d="M{P[i][0]:.1f} {P[i][1]:.1f}q{s*math.cos(a)*w*.5:.1f} {r.uniform(-3,9):.1f} {s*math.cos(a)*w:.1f} {r.uniform(-4,6):.1f}" stroke="{dark}" stroke-width=".8" fill="none" opacity=".5"/>'
    o+='</g>'; out=g(o,f or ('pod' if big else 'podS'))
    b=''
    for k in range(n):
        i=min(N,int((k+.5)/n*N)); px,py=P[i]; rx,ry=W*.25,min(W*.36,L/n*.34); t=f'transform="rotate({math.degrees(A[i]):.0f} {px:.1f} {py:.1f})"'
        b+=f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" {t} fill="{mix(c,lite,.35)}"/>'
    out+=g(b,'v4' if big else 'v2','opacity=".5"')
    if gl:
        q=d[1:-1].split('L'); m=len(q); 
        gs=''.join(f'<circle cx="{float(q[i].split()[0])+r.uniform(-1,1):.1f}" cy="{float(q[i].split()[1])+r.uniform(-1,1):.1f}" r="{gl*r.uniform(.7,1.2):.1f}" fill="#e9b93f"/>' for i in range(4,m-3,5))
        for _ in range(26): i=r.randint(4,N-4); gs+=f'<circle cx="{P[i][0]+r.uniform(-.34,.34)*W:.1f}" cy="{P[i][1]+r.uniform(-.34,.34)*W:.1f}" r="{gl*r.uniform(.5,.9):.1f}" fill="#f0c95c"/>'
        out+=g(gs,'v2')
    st=ln(f'M{x} {y+2}q-2 -9 1 -18',mix(c,'#4a3a22',.5),3.4) if cal else ''
    return g(g(st,'v2')+out,'ds' if big else 'dsS')
def coil(x,y,w,R,n,h,c):
    """umbrella-thorn pod"""
    dark=mix(c,'#2a1a08',.45); P=[]; 
    for i in range(n*40+1): t=i/40*2*math.pi; P.append((x+R*math.cos(t)*(1-.12*i/(n*40)),y+h*i/40+math.sin(t)*R*.3,math.sin(t)))
    back=''.join('' if (p[2]+q[2])/2>0 else f'<path d="M{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}"/>' for p,q in zip(P,P[1:]))
    front=''.join('' if (p[2]+q[2])/2<=0 else f'<path d="M{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}"/>' for p,q in zip(P,P[1:]))
    s=''.join(f'<ellipse cx="{P[i][0]:.1f}" cy="{P[i][1]:.1f}" rx="{w*.34:.1f}" ry="{w*.26:.1f}" fill="{mix(c,"#fff2cc",.3)}"/>' for i in range(3,len(P),7) if P[i][2]>.05)
    return g(g(f'<g stroke="{dark}" stroke-width="{w}" stroke-linecap="round" fill="none">{back}</g>','podS')+g(f'<g stroke="{c}" stroke-width="{w}" stroke-linecap="round" fill="none">{front}</g>','podS')+g(s,'v2')+ln(f'M{x+R} {y}q-4 -10 -2 -20',dark,3.4),'dsS')
def ball(x,y,r,c,sd=1):
    q=random.Random(sd); o=''; dk=mix(c,'#6b4a00',.45); hi=mix(c,'#ffffff',.55)
    for k in range(int(70+r*6)):
        a=q.uniform(0,2*math.pi); R=r*math.sqrt(q.random()); ex,ey=x+math.cos(a)*R,y+math.sin(a)*R; t=.5-.5*(math.cos(a)*-LIGHT[0]+math.sin(a)*-LIGHT[1])*R/r
        cc=mix(dk,c,.35+t*.9) if t<.7 else mix(c,hi,(t-.7)*2)
        o+=(f'<path d="M{x+math.cos(a)*R*.72:.1f} {y+math.sin(a)*R*.72:.1f}L{ex:.1f} {ey:.1f}" stroke="{cc}" stroke-width="{max(.6,r*.05):.1f}"/>' if R>r*.55 else '')+f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="{max(.9,r*.07):.1f}" fill="{cc}"/>'
    return f'<circle cx="{x}" cy="{y}" r="{r*.8:.1f}" fill="{mix(c,dk,.12)}"/>'+o
def spike(x,y,a,L,R,c,sd=1):
    """bottle-brush spike starting at x,y in direction a"""
    q=random.Random(sd); o=''; dk=mix(c,'#6b5a20',.5); hi=mix(c,'#ffffff',.7); ca,sa=math.cos(math.radians(a)),math.sin(math.radians(a))
    S=[]
    for k in range(int(L*R*.42)):
        t=q.random(); w=R*math.sin(math.pi*min(1,t*.86+.1))**.45; v=q.uniform(-1,1)*w; u=t*L+abs(v)*.25; S.append((abs(v)*-1+q.uniform(-3,3),u,v,w))
    S.sort()
    for _,u,v,w in S:
        ex,ey=x+ca*u-sa*v,y+sa*u+ca*v; bx,by=x+ca*(u-abs(v)*.35)-sa*v*.25,y+sa*(u-abs(v)*.35)+ca*v*.25; up=(-sa*v*LIGHT[0]+ca*v*LIGHT[1])/w; t=(up+1)/2; cc=mix(dk,c,.45+t*.7) if t<.6 else mix(c,hi,(t-.6)*2)
        o+=f'<path d="M{bx:.1f} {by:.1f}L{ex:.1f} {ey:.1f}" stroke="{cc}" stroke-width=".8"/><circle cx="{ex:.1f}" cy="{ey:.1f}" r="1.25" fill="{cc}"/>'
    return g(f'<path d="M{x} {y}L{x+ca*L*.95:.1f} {y+sa*L*.95:.1f}" stroke="{mix(c,"#9a8a3a",.5)}" stroke-width="{R*.7:.1f}" stroke-linecap="round"/>','v4')+o
def twig(P,w0,w1,c,f='bark',sd=1):
    return g(f'<path d="{taper(P,w0,w1)}" fill="{c}"/>',f)
def spine(x,y,a,L,w=10,c='#f3ead2',tip='#5a3a22'):
    i=f'sp{abs(hash((x,y,a)))%99999}'
    return f'<linearGradient id="{i}" x1="0" x2="1"><stop offset="0" stop-color="{mix(c,"#9a7a50",.35)}"/><stop offset=".18" stop-color="{c}"/><stop offset=".82" stop-color="{c}"/><stop offset="1" stop-color="{tip}"/></linearGradient><g transform="translate({x:.1f} {y:.1f}) rotate({a})"><g filter="url(#thorn)"><path d="M-4 {-w*.62:.1f}C{L*.1:.1f} {-w*.5:.1f} {L*.5:.1f} {-w*.34:.1f} {L} 0C{L*.5:.1f} {w*.34:.1f} {L*.1:.1f} {w*.5:.1f} -4 {w*.62:.1f}Z" fill="url(#{i})"/></g></g>'
def hook(x,y,d,L=34,up=False,c='#4a2f20'):
    v=-1 if up else 1
    return g(f'<path d="M{x:.1f} {y-L*.42*v:.1f}C{x+d*L*.5:.1f} {y-L*.36*v:.1f} {x+d*L*1.02:.1f} {y-L*.1*v:.1f} {x+d*L:.1f} {y+L*.62*v:.1f}C{x+d*L*.82:.1f} {y+L*.28*v:.1f} {x+d*L*.45:.1f} {y+L*.26*v:.1f} {x:.1f} {y+L*.46*v:.1f}Z" fill="{c}"/>','hook')
def lw(t): return max(.02,1-abs(2*min(1,max(0,t))-1)**2.5)**.5
def leaflet(x,y,a,L,W,c='#6f9a45',veins=True,sc=0,sd=1,tip=0):
    """points along direction a (degrees, -90 = up)"""
    r=random.Random(sd); n=60; l=[];q=[]
    for i in range(n+1):
        t=i/n; w=W/2*lw(t)
        if sc: w*=1-.13*(.5+.5*math.cos(2*math.pi*t*sc))
        l.append((t*L,-w)); q.append((t*L,w*(.97)))
    d='M'+'L'.join(f'{u:.1f} {v:.1f}' for u,v in l+q[::-1])+'Z'; lt=mix(c,'#f2f6c8',.45); dk=mix(c,'#1a2a0c',.4); v=''
    if veins:
        m=max(4,int(L/ (W*.17+5)))
        for k in range(1,m):
            t=k/m*.92
            for s in (1,-1): w=W/2*lw(t)*.9; v+=f'<path d="M{t*L:.1f} 0Q{t*L+w*.35:.1f} {s*w*.45:.1f} {t*L+w*.62:.1f} {s*w:.1f}" fill="none" stroke="{lt}" stroke-width="{max(.7,W*.012):.1f}" opacity=".6"/>'
    o=f'<path d="{d}" fill="{c}"/><path d="M0 0H{L}V{W/2}H0Z" fill="{dk}" opacity=".16" clip-path="url(#none)"/>'
    return f'<g transform="translate({x} {y}) rotate({a})">{g(g(f"<path d=\"{d}\" fill=\"{c}\"/>","leafl" if W>16 else "leafS"),"ds" if W>30 else "dsS")}<clipPath id="lc{int(x*7+y*3+L)}"><path d="{d}"/></clipPath><g clip-path="url(#lc{int(x*7+y*3+L)})">{v}</g><path d="M-6 0H{L*.95:.1f}" stroke="{lt}" stroke-width="{max(1,W*.03):.1f}" stroke-linecap="round"/></g>'
