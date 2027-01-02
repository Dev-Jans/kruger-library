import math,random
src=open('figs.py').read(); exec(src[:src.index('# ---------- 1 call')])
s2=open('succ_figs.py').read(); exec(s2[s2.index("CR='"):s2.index('# ---------- 1 impala')])
def reed(x,y,h,s=1,lean=0,n=8):
    X=lambda t:x+lean*t*t; b=ln(f'M{x} {y}Q{x} {y-h*.5:.0f} {x+lean} {y-h}','#8fa05a',7*s)
    for k in range(1,n): t=k/n; b+=ln(f'M{X(t)-4.5*s:.1f} {y-h*t:.1f}H{X(t)+4.5*s:.1f}','#5f6d35',2.6*s)
    for k in range(2,n):
        t=k/n; d=1 if k%2 else -1; b+=f'<path d="M{X(t):.1f} {y-h*t:.1f}Q{X(t)+d*34*s:.1f} {y-h*t-40*s:.1f} {X(t)+d*86*s:.1f} {y-h*t-26*s:.1f}Q{X(t)+d*36*s:.1f} {y-h*t-22*s:.1f} {X(t):.1f} {y-h*t+9*s:.1f}Z" fill="#7d9a4a" stroke="#56702f" stroke-width="1.2"/>'
    r=random.Random(int(x)); px,py=x+lean,y-h
    for _ in range(46):
        t=r.random(); a=r.uniform(-1,1); X0,Y0=px+t*10*s,py-t*62*s; b+=ln(f'M{X0:.1f} {Y0:.1f}q{a*18*s:.1f} {-16*s:.1f} {a*30*s*(1.1-t*.6):.1f} {4*s:.1f}','#a58a63' if r.random()<.6 else '#8a6d4c',2.6*s)
    return b
def bul(x,y,h,s=1,leaves=True):
    b=''
    if leaves:
        for dx,k in ((-34,.92),(-18,1.04),(16,1.08),(36,.95)): b+=f'<path d="M{x-5*s+dx*.15:.1f} {y}Q{x+dx*.4*s:.1f} {y-h*.5:.0f} {x+dx*1.3*s:.1f} {y-h*k:.0f}Q{x+dx*.4*s+10*s:.1f} {y-h*.45:.0f} {x+5*s+dx*.15:.1f} {y}Z" fill="#6f9a5b" stroke="#456b38" stroke-width="1.3"/>'
    b+=ln(f'M{x} {y}V{y-h}','#8aa15f',5.5*s)+f'<rect x="{x-9*s}" y="{y-h*.86:.1f}" width="{18*s}" height="{h*.24:.1f}" rx="{9*s}" fill="#6b4125" stroke="#4a2b17" stroke-width="1.5"/><rect x="{x-5*s}" y="{y-h:.1f}" width="{10*s}" height="{h*.13:.1f}" rx="{5*s}" fill="#d8b64a" stroke="#a6862a" stroke-width="1.2"/>'
    return b
def dives(x,y,h,s=1,seed=3):
    b=''
    for dx,k in ((-60,.5),(-34,.66),(36,.62),(64,.46)): b+=f'<path d="M{x-4*s} {y}Q{x+dx*.5*s:.1f} {y-h*k*1.15:.0f} {x+dx*1.5*s:.1f} {y-h*k*.7:.0f}Q{x+dx*.5*s+8*s:.1f} {y-h*k*.95:.0f} {x+6*s} {y}Z" fill="#5f8f4a" stroke="#3b6130" stroke-width="1.3"/>'
    b+=f'<path d="M{x-5*s} {y}L{x-3*s} {y-h}H{x+3*s}L{x+5*s} {y}Z" fill="#7fa861" stroke="#456b38" stroke-width="1.2"/>'
    for a in (-166,-140,-36,-12): q=math.radians(a); b+=ln(f'M{x} {y-h}Q{x+50*s*math.cos(q):.1f} {y-h-34*s:.1f} {x+118*s*math.cos(q):.1f} {y-h+ (22 if abs(math.sin(q))<.4 else -22)*s:.1f}','#5f8f4a',5*s)
    for a,L in ((-158,58),(-132,70),(-108,78),(-88,84),(-68,78),(-46,70),(-22,58)):
        q=math.radians(a); X,Y=x+L*s*math.cos(q),y-h+L*s*math.sin(q); b+=ln(f'M{x} {y-h}L{X:.1f} {Y:.1f}','#7fa861',2.4*s)
        for j in range(9): w=math.radians(a-80+j*20); b+=ln(f'M{X:.1f} {Y:.1f}l{15*s*math.cos(w):.1f} {15*s*math.sin(w):.1f}','#c3a03c' if j%2 else '#a9a04a',4*s)
    return b
def lily(x,y,s=1,op=1):
    if op: return petals(x,y,9,46*s,20*s,'#8fb3e6','#5478b5',-170)[:0]+''.join(f'<path transform="translate({x} {y}) rotate({a})" d="M0 0C{16*s} {-9*s} {34*s} {-9*s} {48*s} 0C{34*s} {9*s} {16*s} {9*s} 0 0Z" fill="#9fc0ee" stroke="#4f74b3" stroke-width="{1.6}"/>' for a in (-176,-4,-160,-20,-142,-38,-124,-56,-106,-74,-90))+''.join(ln(f'M{x} {y}l{22*s*math.cos(math.radians(a)):.1f} {22*s*math.sin(math.radians(a)):.1f}','#f2c230',3.4*s) for a in range(-150,-20,16))
    return f'<path d="M{x} {y}C{x-22*s} {y-10*s} {x-20*s} {y-38*s} {x} {y-62*s}C{x+20*s} {y-38*s} {x+22*s} {y-10*s} {x} {y}Z" fill="#6d8f58" stroke="#3f5f35" stroke-width="2"/>'+ln(f'M{x} {y-2}V{y-58*s}M{x-9*s} {y-6*s}Q{x-10*s} {y-34*s} {x-2*s} {y-54*s}','#3f5f35',1.5)
pad=lambda x,y,w,f='#4f8a57': f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w*.17:.1f}" fill="{f}" stroke="#2f5d3a" stroke-width="2"/><path d="M{x} {y}L{x+w*.96:.0f} {y-w*.05:.0f}L{x+w*.93:.0f} {y+w*.07:.0f}Z" fill="#9cc3d0"/>'
def ball(x,y,r,c,e): 
    R=random.Random(7); o=f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{e}" stroke-width="1.6"/>'
    for _ in range(int(r*3.2)): a,u=R.uniform(0,6.28),R.random()**.5*r*.92; X,Y=x+u*math.cos(a),y+u*math.sin(a); o+=f'<path d="M{X-3:.1f} {Y+2:.1f}L{X:.1f} {Y-4:.1f}L{X+3:.1f} {Y+2:.1f}" fill="none" stroke="{e}" stroke-width="1.1" opacity=".75"/>'
    return o
def spk(x,y,n,L,w,c,e,a0=-200,a1=20,ser=True):
    o=''
    for k in list(range(n))[::2]+list(range(n))[1::2]:
        a=a0+(a1-a0)*k/(n-1); l=L*(1 if k%2==0 else .86)
        o+=f'<g transform="translate({x} {y}) rotate({a:.0f})"><path d="M0 {-w*.25:.1f}L{l*.15:.1f} {-w/2:.1f}H{l*.82:.1f}L{l:.1f} 0L{l*.82:.1f} {w/2:.1f}H{l*.15:.1f}L0 {w*.25:.1f}Z" fill="{c}" stroke="{e}" stroke-width="1.5" stroke-linejoin="round"/>'
        o+=''.join(ln(f'M{l*t:.1f} {-w/2+1:.1f}L{l*t+w*.45:.1f} 0L{l*t:.1f} {w/2-1:.1f}',e,1) for t in (.22,.37,.52,.67))+'</g>'
    return o
def edge():
    W,H=1000,600; b=f'<rect width="{W}" height="{H}" fill="url(#sky)"/>'
    b+='<path d="M0 372H430V600H0Z" fill="#9cc3d0"/><path d="M0 372H430" stroke="#6f9fb0" stroke-width="3"/>'
    b+='<path d="M0 520C120 512 210 470 300 428C360 400 400 378 440 366C500 352 560 350 610 342C660 318 690 262 750 236C820 224 850 232 880 226C900 206 930 186 1000 182V600H0Z" fill="#cbab76"/><path d="M0 520C120 512 210 470 300 428C360 400 400 378 440 366" fill="none" stroke="#8d7447" stroke-width="5"/>'
    b+='<path d="M866 232C884 196 920 176 1000 172V600H940C900 520 860 380 866 232Z" fill="#a9a39a" stroke="#7c776f" stroke-width="2.5"/>'
    # lily
    for x,d in ((88,372),(150,374)): b+=ln(f'M108 512Q{x-10} 440 {x} {d}','#6a8a55',4)
    b+=ln('M108 512Q96 430 112 346','#7c8f55',4.5)+pad(60,376,46)+pad(168,378,44)+lily(112,346,.95)
    b+='<path d="M90 516C96 502 122 502 128 516C124 530 94 530 90 516Z" fill="#7a5a3c" stroke="#553c26" stroke-width="2"/>'
    for x,y,h in ((238,462,236),(272,446,262),(306,430,246)): b+=bul(x,y,h,.8)
    b+=dives(408,378,176,.72)
    for x,y,h,l in ((500,358,262,-8),(536,352,286,6),(574,348,250,12)): b+=reed(x,y,h,.78,l)
    # crest
    r=random.Random(2)
    for _ in range(40): x=r.uniform(725,862); b+=ln(f'M{x:.0f} 234q{r.uniform(-6,6):.0f} -14 {r.uniform(-10,10):.0f} -{r.uniform(16,30):.0f}','#a9a257',2.4)
    b+=ln('M744 236V166','#6f8f4a',3)+''.join(ln(f'M744 166q{d*14} -4 {d*34} {k}','#6f8f4a',2.6) for d,k in ((-1,8),(1,10)))+ball(744,160,11,'#fbfbf6','#a8a68e')
    b+=ln('M824 230V150','#6f8f4a',3)+spk(824,150,9,20,7,'#f0c92e','#a8820f')
    b+=''.join(ln(f'M938 184q{d*6} -18 {d*16} -{k}','#7b8a4b',2) for d,k in ((-1.6,34),(-.8,44),(.8,46),(1.6,32)))+ln('M938 184V134','#7b8a4b',2.6)+spk(938,134,7,19,5,'#9a5427','#5f3014')
    for n,x,y in ((1,112,272),(2,272,148),(3,408,104),(4,640,110),(5,744,112),(6,824,100),(7,938,84)): b+=num(n,x,y)
    b+=tx(100,572,'mud under water',21,'#17343f',700,'middle')+tx(330,500,'shallows',21,'#2b2013',700,'middle')+tx(530,430,'sandbank',21,'#2b2013',700,'middle')+tx(775,330,'dry sandy ground',21,'#2b2013',700,'middle')+tx(945,330,'rock',21,'#2b2013',700,'middle')
    svg('reed-edge.svg',W,H,'Where the seven plants grow, from open water to dry rock','A section through a river edge. From left to right: a blue waterlily rooted in mud under open water, bulrushes in the shallows, giant sedge at the water’s edge, tall reeds on a sandbank, then on dry sandy ground a white button sedge and a yellow sedge, and on a rock outcrop a small brown-headed sedge.',b,sky(W,H))
def tall():
    W,H=1000,640; gy=560; b=f'<rect width="{W}" height="{H}" fill="url(#sky)"/><path d="M0 {gy}H{W}V{H}H0Z" fill="#cbab76"/>'
    b+=reed(170,gy,420,1.25,10,9)+bul(500,gy,400,1.45)+dives(820,gy,330,1.25)
    b+=f'<path d="M930 500l34 58h-68Z" fill="#a9c98a" stroke="#456b38" stroke-width="4" stroke-linejoin="round"/>'
    b+=num(1,258,130)+num(2,92,470)+ln('M116 468H158',NAVY,3)+num(3,576,176)+ln('M552 180H512',NAVY,3)+num(4,576,256)+ln('M552 256H516',NAVY,3)+num(5,948,120)+num(6,930,466)
    for x,t in ((170,'Common reed'),(500,'Bulrush'),(820,'Giant sedge')): b+=tx(x,612,t,26,'#2b2013',700,'middle')
    svg('reed-tall.svg',W,H,'Common reed, bulrush and giant sedge','Left, a tall reed with a jointed, leafy stem and a loose feathery plume. Middle, a bulrush with strap leaves and a smooth stem ending in a thick brown cylinder below a thin yellow spike. Right, a giant sedge with a leafless triangular stem topped by an umbrella of greenish-gold clusters and long leafy bracts.',b,sky(W,H))
def day():
    W,H=1000,500; b=''
    for i,(x,c,t1,t2,op,sx,sy) in enumerate(((0,'#dfe9ee','Early morning','still shut',0,60,120),(334,'#e6f1f6','Mid-morning to afternoon','open, scented, bees visit',1,500,62),(667,'#f1dfc9','Late afternoon and night','shut again',0,950,136))):
        b+=f'<rect x="{x}" width="334" height="330" fill="{c}"/><rect x="{x}" y="330" width="334" height="170" fill="{"#9cc3d0" if i<2 else "#86a7b8"}"/>'
        b+=f'<circle cx="{sx}" cy="{sy}" r="26" fill="{"#f3c64b" if i<2 else "#e08a3c"}"/>'; cx=x+167
        b+=ln(f'M{cx} 400Q{cx-8} 340 {cx} 262','#7c8f55',9)+pad(cx-88,346,62)+pad(cx+96,352,58)
        b+=lily(cx,262,2.1 if op else 1.75,op)
        if op: 
            for a in (-178,-2,-196,16): b+=f'<path transform="translate({cx} 264) rotate({a})" d="M0 0C30 -14 62 -14 88 0C62 14 30 14 0 0Z" fill="#6d8f58" stroke="#3f5f35" stroke-width="2"/>'
            b+=f'<g transform="translate({cx+104} 176)"><ellipse rx="13" ry="8.5" fill="#e0a52c" stroke="#5b3d12" stroke-width="1.6"/><path d="M-4 -8V8M3 -8V8" stroke="#5b3d12" stroke-width="3"/><ellipse cx="-2" cy="-12" rx="9" ry="5.5" fill="#fff" opacity=".85" stroke="#8a8a8a"/></g>'
        b+=tx(cx,436,t1,23,'#17343f',700,'middle')+tx(cx,468,t2,21,'#17343f',600,'middle')
    b+=ln('M334 0V500M667 0V500','#fff',4)+num(1,230,232)+num(2,420,166)+num(3,404,290)
    svg('reed-lily-day.svg',W,H,'A day in the life of a blue waterlily flower','Three panels. Early morning: the flower is a closed green bud above the water. Mid-morning to afternoon: blue petals are spread around yellow stamens, four green sepals are folded back, and a bee visits. Late afternoon and night: the flower is closed again.',b)
def hist():
    W,H=1000,420; b=f'<rect width="{W}" height="{H}" fill="{CR}"/>'; X=lambda y:90+(y-1940)*14.4
    for a,z,c,t,d in ((1942,1965,'#6f8f4a','Reeds spread',1),(1965,1977,'#a4492c','Reeds lost',-1),(1977,1996,'#8fa05a','Slow return',1)):
        x0,x1=X(a)+4,X(z)-4; m=(x0+x1)/2; b+=f'<rect x="{x0:.0f}" y="270" width="{x1-x0:.0f}" height="50" rx="6" fill="{c}"/>'
        n=int((x1-x0)//34)
        for k in range(n):
            f=(k+.5)/n; g=(.35+.65*f) if d>0 and a<1960 else (1-.65*f if d<0 else .35+.3*f); xx=x0+(x1-x0)*f; h=130*g; b+=ln(f'M{xx:.0f} 262V{262-h:.0f}',c,6)+f'<path d="M{xx-9:.0f} {262-h+6:.0f}Q{xx:.0f} {262-h-44*g:.0f} {xx+9:.0f} {262-h+6:.0f}Z" fill="#a58a63"/>'
        b+=tx(m,303,t,23,'#fff' if a!=1977 else INK,700,'middle')
    for y in (1942,1965,1977,1996): b+=ln(f'M{X(y):.0f} 262V334','#6a6a5c',2)+tx(X(y),364,str(y),23,INK,700,'middle')
    b+=tx(500,402,'Direction of change only. The plants are not to scale.',20,INK,500,'middle')
    svg('reed-history.svg',W,H,'Reed cover in a seasonal river wetland, Kruger National Park, 1942 to 1996','A timeline. Reeds spread from 1942 to 1965, were lost from 1965 to 1977, and slowly returned from 1977 to 1996.',b)
def spike():
    W,H=1000,600; b=f'<rect width="{W}" height="{H}" fill="url(#sky)"/>'
    x=270; b+=ln(f'M{x} 600V60','#8aa15f',16)+f'<rect x="{x-24}" y="50" width="48" height="160" rx="22" fill="#d8b64a" stroke="#a6862a" stroke-width="2.5"/><rect x="{x-42}" y="246" width="84" height="250" rx="40" fill="#6b4125" stroke="#4a2b17" stroke-width="3"/>'
    r=random.Random(3)
    for _ in range(260): X,Y=x+r.uniform(-36,36),r.uniform(262,480); b+=f'<circle cx="{X:.0f}" cy="{Y:.0f}" r="1.9" fill="#a9754b"/>'
    for _ in range(110): X,Y=x+r.uniform(-20,20),r.uniform(62,198); b+=f'<circle cx="{X:.0f}" cy="{Y:.0f}" r="2" fill="#f3dc8c"/>'
    def seed(X,Y,a,s): return f'<g transform="translate({X} {Y}) rotate({a}) scale({s})"><ellipse cx="0" cy="34" rx="5.5" ry="11" fill="#5d3a20"/>'+ln('M0 24V2','#8d6c48',2.4)+''.join(ln(f'M0 {8-abs(k)*.2:.1f}Q{k*3} {-10} {k*7.4:.1f} {-28+abs(k)*3.4:.1f}','#fffdf4',2.6)+ln(f'M0 {8-abs(k)*.2:.1f}Q{k*3} {-10} {k*7.4:.1f} {-28+abs(k)*3.4:.1f}','#b9ab90',1) for k in range(-5,6))+'</g>'
    for X,Y,a,s in ((470,430,24,.7),(540,350,-14,.7),(610,440,40,.6),(560,500,10,.6),(780,300,8,3.3)): b+=seed(X,Y,a,s)
    b+=num(1,170,130)+ln('M194 130H244',NAVY,3)+num(2,152,370)+ln('M176 370H226',NAVY,3)+num(3,650,180)+num(4,660,420)+ln('M682 420H758',NAVY,3)
    b+=tx(190,40,'',20)+tx(800,500,'one fruit, much enlarged',22,INK,700,'middle')
    svg('reed-spike.svg',W,H,'A bulrush spike and its seed','Left, a stem with a thin yellow male spike above and a thick brown female cylinder below. Middle, tiny fruits with tufts of hair drifting away. Right, one fruit enlarged: a minute seed hanging from a tuft of fine hairs.',b,sky(W,H))
def pollen():
    W,H=1000,520; b=f'<rect width="{W}" height="{H}" fill="{CR}"/>'
    for i,x in enumerate((60,540)):
        b+=f'<rect x="{x}" y="30" width="400" height="460" rx="14" fill="#eef1de"/>'; c=x+110
        b+=ln(f'M{c} 400V190','#6f8f4a',7)+''.join(ln(f'M{c} 196q{d*40} -6 {d*84} {k}','#6f8f4a',6) for d,k in ((-1,36),(1,30)))+spk(c,186,13,58,17,'#f0c92e','#a8820f',-205,25)
        b+=ln(f'M{x+240} 400H{x+380}','#8b8672',2.5)
    for X,Y in ((92,96),(238,106)): b+=f'<g transform="translate({X} {Y})"><ellipse rx="14" ry="9" fill="#e0a52c" stroke="#5b3d12" stroke-width="1.6"/><path d="M-4 -8V8M4 -8V8" stroke="#5b3d12" stroke-width="3"/><ellipse cx="-2" cy="-13" rx="10" ry="6" fill="#fff" stroke="#8a8a8a"/></g>'
    b+=''.join(ln(f'M{x} 92V272','#7f8794',1.6) for x in range(560,741,18))+''.join(ln(f'M560 {y}H740','#7f8794',1.6) for y in range(92,273,18))+'<rect x="556" y="88" width="188" height="188" rx="10" fill="none" stroke="#4b5566" stroke-width="4"/>'
    b+='<rect x="330" y="160" width="80" height="240" rx="5" fill="#5f8f4a"/>'+tx(370,148,'100%',26,INK,700,'middle')
    b+=f'<rect x="810" y="{400-.44*240:.0f}" width="80" height="{.44*240:.0f}" fill="#a4492c" opacity=".4"/><rect x="810" y="{400-.11*240:.0f}" width="80" height="{.11*240:.0f}" fill="#a4492c"/>'+tx(850,400-.44*240-14,'11 to 44%',26,INK,700,'middle')
    b+=tx(260,440,'Insects can reach the head',22,INK,700,'middle')+tx(740,440,'Insects kept off',22,INK,700,'middle')+tx(260,470,'bar: seed set',20,INK,500,'middle')+tx(740,470,'bar: seed set that was left',20,INK,500,'middle')+num(1,430,70)+num(2,910,70)
    svg('reed-pollen.svg',W,H,'Seed set with and without insects','Left, a showy sedge head visited by bees, with seed set shown as 100 per cent. Right, the same head inside a net, with seed set of 11 to 44 per cent.',b)
def heads():
    W,H=1000,560; b=f'<rect width="{W}" height="{H}" fill="url(#sky)"/><path d="M0 470C300 462 700 476 1000 466V560H0Z" fill="#cbab76"/>'
    def base(x,c): return ''.join(f'<path d="M{x-4} 474Q{x+d*26:.0f} {474-h*.9:.0f} {x+d*66:.0f} {474-h:.0f}Q{x+d*22:.0f} {474-h*.7:.0f} {x+5} 474Z" fill="{c}" stroke="#4d6a34" stroke-width="1.2"/>' for d,h in ((-1.3,90),(-.7,140),(.7,130),(1.3,84)))
    x=170; b+=base(x,'#7fa054')+ln(f'M{x} 474V190','#6f8f4a',6)+''.join(ln(f'M{x} 196Q{x+d*40} {190-k} {x+d*104} {y}','#6f8f4a',7) for d,k,y in ((-1,16,250),(1,20,222),(1,4,300)))+ball(x,166,44,'#fbfbf6','#a8a68e')
    b+=f'<path d="M{x-16} 474q-6 -30 6 -42h20q12 12 6 42Z" fill="#5b4636"/>'
    x=500; b+=base(x,'#8fae8a')+ln(f'M{x} 474V190','#6f8f4a',6)+''.join(ln(f'M{x} 196Q{x+d*40} {190-k} {x+d*96} {y}','#6f8f4a',6) for d,k,y in ((-1,6,236),(1,10,228)))+spk(x,184,17,64,18,'#f0c92e','#a8820f',-212,32)
    x=830; b+=''.join(ln(f'M{x} 474Q{x+d*16:.0f} {474-h*.7:.0f} {x+d*44:.0f} {474-h}','#7b8a4b',3.2) for d,h in ((-1.5,90),(-.8,140),(-.3,160),(.5,150),(1,120),(1.6,80)))+ln(f'M{x} 474V220','#7b8a4b',4)+ln(f'M{x+2} 222Q{x+30} 240 {x+18} 330','#7b8a4b',4)+ln(f'M{x} 220Q{x-30} 206 {x-62} 222','#7b8a4b',3.4)+spk(x,214,13,66,10,'#9a5427','#5f3014',-205,25)
    b+=num(1,262,110)+num(2,606,110)+num(3,930,130)+num(4,910,330)+ln('M888 328H854',NAVY,3)+num(5,60,420)+ln('M84 428L150 450',NAVY,3)
    for X,t in ((170,'White button sedge'),(500,'Yellow sedge'),(830,'Thorncroft’s sedge')): b+=tx(X,528,t,25,'#2b2013',700,'middle')
    svg('reed-heads.svg',W,H,'The three small sedges of dry ground','Left, one round white head above three long spreading bracts. Middle, one bright yellow head of flattened spikelets. Right, a small tufted plant with thread-thin leaves and a head of narrow chestnut spikelets with one bract bent down along the stem.',b,sky(W,H))
for f in (edge,tall,day,hist,spike,pollen,heads): f()
