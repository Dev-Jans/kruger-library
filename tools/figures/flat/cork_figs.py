import math,random
src=open('figs.py').read(); exec(src[:src.index('# ---------- 1 call')])
CR='#fbf8ef'; GY='#5b665e'; RED='#d23a26'; RD='#8f1f12'; ST='#26211f'
NAMES=['Common','Tall firethorn','Poison-grub','Glossy-leaved','Velvet']
ln=lambda d,c,w,x='':f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'
# ---------- leaflets. base at x,y; a = direction of the tip in degrees (-90 = up)
def leaflet(x,y,a,L,W,col,edge,peak=.5,teeth=0,tfrom=0,depth=0,hair=0,nv=5,r=None):
    def hw(t): # half width
        p=math.log(.5)/math.log(peak); return W/2*math.sin(math.pi*t**p)**.85 if 0<t<1 else 0
    def side(s):
        P=[]; n=teeth*2 if teeth else 24
        for k in range(1,n):
            t=k/n; w=hw(t)
            if teeth and t>=tfrom: w+= depth if k%2 else -depth*.35
            P.append((t*L,s*max(w,0)))
        return P
    P=[(0,0)]+side(1)+[(L,0)]+side(-1)[::-1]
    c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); T=lambda u,v:(x+u*c-v*s,y+u*s+v*c)
    pts=' '.join('%.1f,%.1f'%T(u,v) for u,v in P)
    o=f'<polygon points="{pts}" fill="{col}" stroke="{edge}" stroke-width="2.4" stroke-linejoin="round"/>'
    m=T(L*.95,0); o+=ln(f'M{x:.1f} {y:.1f}L{m[0]:.1f} {m[1]:.1f}','#eaf0d2',2.4)
    for k in range(1,nv+1):
        t=k/(nv+1.4)
        for q in (1,-1):
            p0=T(t*L*.9,0); p1=T(min(t*L*.9+L*.13,L*.95),q*hw(min(t+.1,.93))*.82); o+=ln(f'M{p0[0]:.1f} {p0[1]:.1f}L{p1[0]:.1f} {p1[1]:.1f}','#eaf0d2',1.3)
    if hair and r:
        for _ in range(hair):
            t=r.uniform(.06,.94); v=r.uniform(-1,1)*hw(t)*.95; p=T(t*L,v); o+=ln(f'M{p[0]:.1f} {p[1]:.1f}l2 -6','#f7f8ea',1.3)
        for _ in range(int(hair*.6) if teeth else 0):
            t=r.uniform(.05,.97); q=r.choice((1,-1)); p=T(t*L,q*hw(t)); p2=T(t*L+3,q*(hw(t)+6)); o+=ln(f'M{p[0]:.1f} {p[1]:.1f}L{p2[0]:.1f} {p2[1]:.1f}',edge,1.1)
    return o
def leaves():
    W,H=1000,600; K=32; r=random.Random(3); b=f'<rect width="{W}" height="{H}" fill="{CR}"/>'; B=430; X=[110,300,500,700,896]
    def twig(x,spine,hairy=False):
        o=ln(f'M{x-74} {B+26}C{x-30} {B+16} {x+20} {B+20} {x+60} {B+10}','#8b7355',11)
        if spine: o+=f'<path d="M{x+56} {B+4}L{x+92} {B+4}L{x+58} {B+16}Z" fill="#8b7355"/>'
        if hairy:
            for k in range(26): q=x-72+k*5; o+=ln(f'M{q} {B+16}l1 -9M{q} {B+28}l1 9','#a7906f',1.2)
        return o
    # 1 common: 4.5 cm, end 4 x 2
    x=X[0]; b+=twig(x,True)+ln(f'M{x} {B+18}V{B-.5*K:.0f}','#5f7a3c',4)
    for s in (-1,1): b+=leaflet(x,B-.45*K,-90+s*58,1.0*K,.6*K,'#8fae69','#54703a',.55,5,.3,1.5,nv=2)
    b+=leaflet(x,B-.5*K,-90,4*K,2*K,'#86a75f','#54703a',.58,11,.25,2.4)
    # 2 tall firethorn: 6.3, end 6 x 3, side 1.5 x .8
    x=X[1]; b+=twig(x,True)+ln(f'M{x} {B+18}V{B-.3*K:.0f}','#477a2c',4)
    for s in (-1,1): b+=leaflet(x,B-.2*K,-90+s*58,1.5*K,.8*K,'#6fa544','#3c6a24',.55,6,.2,1.3,nv=2)
    b+=leaflet(x,B-.3*K,-90,6*K,3*K,'#66a03a','#3c6a24',.56,18,.12,2.2,nv=7)
    # glands at base
    for s in (-1,1):
        for k in range(4): b+=ln(f'M{x+s*3} {B+12-k*7}l{s*15} {-5}','#9a5a3a',1.5)+f'<circle cx="{x+s*19}" cy="{B+6-k*7}" r="2.6" fill="#b5532c"/>'
    # 3 poison-grub: 5 cm, end 3.3 x 3
    x=X[2]; b+=twig(x,True,True)+ln(f'M{x} {B+18}V{B-1.7*K:.0f}','#6d7d4b',5)
    for s in (-1,1): b+=leaflet(x,B-1.6*K,-90+s*74,2.0*K,1.7*K,'#8ba067','#55683a',.62,7,.35,3.6,12,3,r)
    b+=leaflet(x,B-1.7*K,-90,3.3*K,3*K,'#8ba067','#55683a',.62,9,.35,4.6,34,4,r)
    # 4 glossy: 7.5 cm, end 5 x 3.5
    x=X[3]; b+=twig(x,True)+ln(f'M{x} {B+18}V{B-2.5*K:.0f}','#4b7a35',5)
    for s in (-1,1): b+=leaflet(x,B-2.4*K,-90+s*74,2.7*K,2.1*K,'#4f8a3c','#2c5a22',.62,7,.5,4.4,nv=3)
    b+=leaflet(x,B-2.5*K,-90,5*K,3.5*K,'#4f8a3c','#2c5a22',.64,9,.5,6.4)
    b+=ln(f'M{x-26} {B-4.2*K:.0f}C{x-34} {B-5*K:.0f} {x-32} {B-5.8*K:.0f} {x-20} {B-6.5*K:.0f}','#d9ecc4',7,'opacity=".7"')
    # 5 velvet: 10 cm pinnate
    x=X[4]; b+=twig(x,False)+ln(f'M{x} {B+18}V{B-7*K:.0f}','#8a9a78',5)
    for i,h in enumerate((2.0,4.0,6.0)):
        for s in (-1,1): b+=leaflet(x,B-h*K,-90+s*(70-i*4),2.5*K,1.7*K,'#a3b18b','#6c7a58',.5,0,hair=26,nv=3,r=r)
    b+=leaflet(x,B-7*K,-90,3*K,2.1*K,'#a3b18b','#6c7a58',.5,0,hair=34,nv=4,r=r)
    for i,x in enumerate(X,1): b+=num(i,x,506)+tx(x,554,NAMES[i-1],22,INK,700,'middle')
    b+=ln(f'M28 52H{28+5*K}M28 44V60M{28+5*K} 44V60',INK,3)+tx(28+2.5*K,34,'5 cm',20,INK,600,'middle')
    svg('cork-leaves.svg',W,H,'Leaves of the five corkwoods on the list','Five leaves to one scale. One: small, one main leaflet and two tiny ones. Two: larger, the same plan, bright green with glandular hairs at the base. Three: three broad, hairy leaflets with coarse teeth. Four: three smooth, shiny leaflets toothed in the upper half. Five: a long grey-green velvety leaf with pairs of smooth-edged leaflets. Only the fifth twig has no spine.',b)
# ---------- fruit
def fruits():
    W,H=1000,470; K=118; b=f'<rect width="{W}" height="{H}" fill="{CR}"/>'; X=[110,300,500,700,896]; cy=196
    D=[(1.2,.8,'thin4'),(1.1,1.0,'eq4'),(1.5,1.2,'un4'),(1.7,1.0,'all'),(1.3,1.2,'wing4')]
    for i,((h,w,k),x) in enumerate(zip(D,X),1):
        hh,ww=h*K/2,w*K/2
        # two halves of the fruit wall, pulled apart
        for s in (-1,1):
            gx=x+s*ww*.34
            b+=f'<path d="M{gx:.0f} {cy-hh:.0f}C{gx+s*ww*1.25:.0f} {cy-hh*.8:.0f} {gx+s*ww*1.25:.0f} {cy+hh*.8:.0f} {gx:.0f} {cy+hh:.0f}Z" fill="#b98a5e" stroke="#70502f" stroke-width="2.5"/>'
            if k=='wing4':
                for q in range(9):
                    t=-.8+q*.2; b+=ln(f'M{gx+s*ww*.93*math.sqrt(1-t*t*.92):.0f} {cy+hh*t:.0f}l{s*9} -3','#8a7350',1.4)
        sh,sw=hh*.82,ww*.86
        top=f'M{x} {cy-sh:.0f}C{x+sw*.9:.0f} {cy-sh*.9:.0f} {x+sw*1.15:.0f} {cy+sh*.25:.0f} {x+sw*.62:.0f} {cy+sh*.8:.0f}C{x+sw*.3:.0f} {cy+sh*1.05:.0f} {x-sw*.3:.0f} {cy+sh*1.05:.0f} {x-sw*.62:.0f} {cy+sh*.8:.0f}C{x-sw*1.15:.0f} {cy+sh*.25:.0f} {x-sw*.9:.0f} {cy-sh*.9:.0f} {x} {cy-sh:.0f}Z'
        if k=='all': # beak
            top=f'M{x+12} {cy-hh*1.02:.0f}C{x+8} {cy-sh*.72:.0f} {x+sw*.95:.0f} {cy-sh*.6:.0f} {x+sw:.0f} {cy:.0f}C{x+sw:.0f} {cy+sh*.6:.0f} {x+sw*.5:.0f} {cy+sh:.0f} {x} {cy+sh:.0f}C{x-sw*.5:.0f} {cy+sh:.0f} {x-sw:.0f} {cy+sh*.6:.0f} {x-sw:.0f} {cy:.0f}C{x-sw*.95:.0f} {cy-sh*.6:.0f} {x-8} {cy-sh*.7:.0f} {x+12} {cy-hh*1.02:.0f}Z'
        b+=f'<clipPath id="st{i}"><path d="{top}"/></clipPath><path d="{top}" fill="{ST}"/><g clip-path="url(#st{i})">'
        y0=cy+sh*.55
        if k=='all': b+=f'<path d="M{x-sw*1.3:.0f} {cy-sh*.72:.0f}C{x-sw*.4:.0f} {cy-sh*.56:.0f} {x+sw*.4:.0f} {cy-sh*.8:.0f} {x+sw*1.3:.0f} {cy-sh*.6:.0f}V{cy+sh*1.3:.0f}H{x-sw*1.3:.0f}Z" fill="#dd5a41"/>'
        else:
            b+=f'<ellipse cx="{x}" cy="{cy+sh*.86:.0f}" rx="{sw*1.1:.0f}" ry="{sh*.36:.0f}" fill="{RED}"/>'
            tops={'thin4':(.5,.5,.5),'eq4':(.62,.62,.62),'un4':(.72,.25,.42),'wing4':(.6,.6,.6)}[k]; wd={'thin4':5,'eq4':14,'un4':15,'wing4':12}[k]
            for q,t in zip((-.74,0,.74),tops):
                px=x+q*sw; yt=cy-sh*t; lean=q*8
                if k=='wing4': b+=f'<path d="M{px-wd*1.5:.0f} {y0:.0f}C{px-wd*2:.0f} {cy:.0f} {px-wd*.9-lean:.0f} {yt+24:.0f} {px-lean:.0f} {yt:.0f}C{px+wd*.9-lean:.0f} {yt+24:.0f} {px+wd*2:.0f} {cy:.0f} {px+wd*1.5:.0f} {y0:.0f}Z" fill="{RED}" stroke="{RD}" stroke-width="1.5"/>'
                else: b+=ln(f'M{px:.0f} {y0+10:.0f}C{px:.0f} {cy:.0f} {px-lean:.0f} {cy-sh*t*.4:.0f} {px-lean:.0f} {yt:.0f}',RED,wd)
            if k=='thin4':
                for fx,fy in ((-.38,-.1),(.36,.1),(-.32,.34),(.4,-.3)): b+=f'<ellipse cx="{x+fx*sw:.0f}" cy="{cy+fy*sh:.0f}" rx="4.5" ry="3" fill="{RED}"/>'
        b+='</g>'+f'<path d="{top}" fill="none" stroke="#120e0d" stroke-width="2.5"/>'
        b+=num(i,x,372)+tx(x,420,NAMES[i-1],22,INK,700,'middle')
    b+=ln(f'M28 52H{28+K}M28 44V60M{28+K} 44V60',INK,3)+tx(28+K/2,34,'1 cm',20,INK,600,'middle')
    svg('cork-fruit.svg',W,H,'The red part inside the fruit of five corkwoods','Five opened fruits to one scale, each with a dark stone. One: four thin red arms with loose specks. Two: four thick equal red arms. Three: thick red arms of different lengths. Four: a longer, beaked stone almost wholly covered in red. Five: four broad winged red arms in a hairy fruit.',b)
# ---------- grub
def blob(cx,cy,w,h,r,n=60,cols=('#8ba067','#7b9158','#9bb077')):
    o=''
    for _ in range(n):
        a=r.uniform(0,6.283);q=math.sqrt(r.random()); o+=f'<ellipse cx="{cx+w*q*math.cos(a):.0f}" cy="{cy+h*q*math.sin(a):.0f}" rx="{r.uniform(10,20):.0f}" ry="{r.uniform(7,13):.0f}" fill="{r.choice(cols)}"/>'
    return o
def beetle(x,y,s=1,a=0): return f'<g transform="translate({x} {y}) rotate({a}) scale({s})">'+ln('M-10 -8L-26 -20M-10 8L-26 20M4 -12L2 -28M4 12L2 28M16 -10L26 -24M16 10L26 24','#2b211a',3)+f'<ellipse cx="0" cy="0" rx="25" ry="17" fill="#d99a35" stroke="#5a3a14" stroke-width="2"/>'+ln('M-24 0H20M-16 -7H14M-16 7H14','#5a3a14',2)+'<ellipse cx="24" cy="0" rx="9" ry="12" fill="#a4561f" stroke="#5a3a14" stroke-width="2"/><circle cx="35" cy="0" r="7" fill="#3a2617"/>'+ln('M40 -3L54 -12M40 3L54 12','#3a2617',2)+'</g>'
def grubs(x,y,s=1,coat=True):
    o=f'<g transform="translate({x} {y}) scale({s})"><path d="M-26 6C-30 -10 -12 -18 4 -14C20 -12 30 -4 28 6C20 14 -18 14 -26 6Z" fill="#e8b25a" stroke="#8a5a1c" stroke-width="2"/>'+ln('M-14 -12V10M-4 -14V12M6 -13V12M16 -10V11','#b9812f',2)+'<circle cx="30" cy="2" r="6" fill="#3a2617"/>'
    if coat: o+='<path d="M-28 0C-28 -24 0 -30 16 -18C12 -8 -10 -4 -28 0Z" fill="#55602a" stroke="#353d17" stroke-width="1.5"/>'
    return o+'</g>'
def grub():
    W,H=1000,720; r=random.Random(8); gy=400
    b=f'<rect width="{W}" height="{H}" fill="url(#sky)"/><path d="M0 {gy}C240 {gy-10} 600 {gy+8} {W} {gy-4}V{H}H0Z" fill="#c9a268"/><path d="M0 {gy+150}C300 {gy+130} 700 {gy+168} {W} {gy+140}V{H}H0Z" fill="#b58c52"/>'
    # roots, stem, branches
    for d,w in (('M500 400C500 480 496 560 500 640',20),('M500 430C440 470 380 470 300 500',11),('M500 430C560 470 640 470 710 496',11)): b+=ln(d,'#8a6a45',w)
    b+=f'<path d="M478 {gy+6}C488 350 486 320 484 290H516C514 320 512 350 524 {gy+6}Z" fill="#7d7a5a" stroke="#4e4b33" stroke-width="3"/>'
    br=['M500 300C440 270 360 262 270 250','M500 300C560 262 650 262 736 246','M500 300C480 230 430 190 370 150','M500 300C516 220 570 180 640 146','M500 300V120']
    for d in br: b+=ln(d,'#4e4b33',13)+ln(d,'#8c8964',8)
    for x,y,s in ((268,250,-1),(738,246,1),(368,149,-1),(642,145,1)): b+=f'<path d="M{x-s*6} {y-5}L{x+s*26} {y-6}L{x-s*6} {y+6}Z" fill="#4e4b33"/>'
    for x,y in ((300,226),(390,216),(330,126),(440,130),(520,100),(600,126),(690,120),(620,222),(708,214)): b+=blob(x,y,46,22,r,16)
    # drip line
    for x in (262,742): b+=ln(f'M{x} 272V{gy-4}',NAVY,2.5,'stroke-dasharray="7 8"')
    # eggs on stem
    b+=''.join(f'<ellipse cx="{468+k*9}" cy="{243+(k%2)*9}" rx="6" ry="9" fill="#4b3a1c" stroke="#2c210d"/>' for k in range(4))
    b+=grubs(392,188,1.0)+grubs(646,196,.95)+ln('M262 290V372',CLAY,4)+'<path d="M262 392l-11 -22h22Z" fill="#a4492c"/>'+grubs(300,384,.8,False)
    # cocoons
    for x,y in ((222,478),(262,520),(304,470),(724,486),(764,530),(790,468)): b+=f'<ellipse cx="{x}" cy="{y}" rx="24" ry="16" fill="#e6c88e" stroke="#7a5626" stroke-width="3"/>'
    # enlarged cocoon
    b+=f'<circle cx="140" cy="600" r="84" fill="#f4e6c6" stroke="{INK}" stroke-width="3"/><ellipse cx="140" cy="600" rx="62" ry="42" fill="#d9b672" stroke="#7a5626" stroke-width="7"/>'+grubs(138,606,1.25,False)+ln('M196 538L212 496',INK,2.5)
    b+=beetle(812,330,1.15,-28)+ln('M780 452C800 420 810 390 812 372',CLAY,4,'stroke-dasharray="2 10"')
    for n,x,y in ((1,548,264),(2,330,196),(3,216,330),(4,250,608),(5,906,330)): b+=num(n,x,y)
    b+=ln('M526 262L500 252',NAVY,3)
    b+=tx(500,696,'Insects drawn far too large, so that they can be seen.',21,'#3b2c12',600,'middle')
    svg('cork-grub.svg',W,H,'The arrow-poison beetle and the poison-grub corkwood','A shrub with its roots shown in the soil. Eggs on a stem, grubs under a dark coat of droppings on the leaves, a grub going down to the soil at the edge of the crown, cocoons in the soil there with one enlarged, and an adult beetle.',b,sky(W,H))
# ---------- toppled
def tree(x,y,s,fall=False):
    r=random.Random(int(x)); g=f'<g transform="translate({x} {y}) rotate({-90 if fall else 0}) scale({s})">'
    g+=ln('M0 0C-3 -40 2 -70 0 -100M0 -70C-22 -92 -34 -106 -48 -120M0 -80C20 -96 34 -110 46 -126','#7f7a5c',13)
    if fall: g+=ln('M0 0L-22 10M0 0L-4 24M0 0L18 14','#7f7a5c',6)
    return g+blob(0,-142,34 if fall else 64,50 if fall else 32,r,34,('#a9a27a','#98916a','#b7b08a') if fall else ('#6f9447','#82a557','#5e8340'))+'</g>'
def toppled():
    W,H=1000,420; gy=330; b=f'<rect width="{W}" height="{H}" fill="url(#sky)"/><path d="M0 {gy-8}C300 {gy-20} 640 {gy} {W} {gy-10}V{H}H0Z" fill="#c49b62"/>'
    b+=tree(150,gy,1.2)+tree(400,gy,1.2)+tree(880,gy-12,1.2,True)
    b+=num(1,275,72)+num(2,770,172)
    b+=tx(275,400,'Two of every three still standing',24,'#2b2013',700,'middle')+tx(770,400,'One of every three pushed over',24,'#2b2013',700,'middle')
    svg('cork-toppled.svg',W,H,'One corkwood in three pushed over','Three corkwood trees: two standing and one lying on its side with its roots out.',b,sky(W,H))
# ---------- roots
def roots():
    W,H=1000,550; r=random.Random(6); gy=270; M=90 # 90 px = 1 m
    b=f'<rect width="{W}" height="{H}" fill="url(#sky)"/><path d="M0 {gy}H{W}V{H}H0Z" fill="#c49b62"/><path d="M0 {gy+120}C300 {gy+108} 700 {gy+132} {W} {gy+116}V{H}H0Z" fill="#a97f49"/>'
    cx=500
    for dx,h in ((-92,100),(-52,138),(-14,160),(30,156),(66,128),(100,92)): b+=ln(f'M{cx+dx*.15:.0f} {gy+4}C{cx+dx*.4:.0f} {gy-50} {cx+dx*.8:.0f} {gy-h*.6:.0f} {cx+dx:.0f} {gy-h}','#8d8a45',10)
    b+=blob(cx,gy-134,112,50,r,76,('#86a75f','#789a52','#98b673'))
    b+=f'<path d="M{cx-17} {gy}C{cx-16} {gy+70} {cx-8} {gy+140} {cx} {gy+212}C{cx+8} {gy+140} {cx+16} {gy+70} {cx+17} {gy}Z" fill="#8a6a45"/>'
    for s in (-1,1):
        for k,(reach,d) in enumerate(((1.25,16),(1.1,20))): R=reach*216; b+=ln(f'M{cx} {gy+14}C{cx+s*40} {gy+d+4} {cx+s*90} {gy+d+(k*5)} {cx+s*R:.0f} {gy+d+(k*4)}','#8a6a45',12-3*k)
    w=108
    b+=ln(f'M{cx-w-12} 54H{cx+w+12}M{cx-w-12} 44V64M{cx+w+12} 44V64',INK,3)+tx(cx,38,'crown',22,INK,700,'middle')
    b+=ln(f'M{cx} {gy+240}H{cx+270}M{cx} {gy+230}V{gy+250}M{cx+270} {gy+230}V{gy+250}',INK,3)+tx(cx+284,gy+247,'1 to 1.5 crown widths',20,INK,700)
    b+=num(1,cx-60,gy+150)+num(2,cx-310,gy+30)+ln(f'M{cx-38} {gy+150}H{cx-10}',NAVY,3)
    b+=tx(cx+300,gy+34,'15 to 20 cm deep',21,INK,700)
    svg('cork-roots.svg',W,H,'The roots of the common corkwood','A many-stemmed shrub above ground. Below, one thick taproot and long side roots that run level just under the surface, further out than the crown.',b,sky(W,H))
# ---------- bark
def bark():
    W,H=1000,520; r=random.Random(21); b=f'<rect width="{W}" height="{H}" fill="{CR}"/>'
    for i,(x,base,hi) in enumerate(((250,'#8f9a68','#a7b27f'),(750,'#6f8f45','#86a65b')),1):
        t=f'M{x-120} 410C{x-112} 280 {x-116} 160 {x-106} 20H{x+106}C{x+114} 160 {x+110} 280 {x+122} 410Z'
        b+=f'<clipPath id="bk{i}"><path d="{t}"/></clipPath><path d="{t}" fill="{base}"/><g clip-path="url(#bk{i})"><path d="M{x-60} 20C{x-70} 160 {x-58} 280 {x-66} 410H{x-20}C{x-16} 280 {x-26} 160 {x-18} 20Z" fill="{hi}" opacity=".7"/>'
        if i==1: # discs about 2.5 cm
            for cx,cy,R in ((-72,70,30),(-8,58,27),(60,92,31),(-44,142,29),(22,152,30),(84,182,27),(-84,222,28),(-20,232,31),(48,252,29),(-58,306,30),(8,324,28),(78,330,31),(-30,384,27),(50,396,28)):
                X=x+cx; lift=(cx+cy)%3==0
                b+=f'<path d="M{X-R} {cy}a{R} {R-3} 0 1 0 {2*R} 0a{R} {R-3} 0 1 0 {-2*R} 0Z" fill="#7e6a52" stroke="#4d3f2e" stroke-width="2.5"/>'+(f'<path d="M{X-R+2} {cy-6}C{X-R*.3:.0f} {cy-R*.1:.0f} {X+R*.4:.0f} {cy-R*.2:.0f} {X+R-2} {cy-8}C{X+R*.5:.0f} {cy-R:.0f} {X-R*.5:.0f} {cy-R:.0f} {X-R+2} {cy-6}Z" fill="#c9b791" stroke="#4d3f2e" stroke-width="1.5"/>' if lift else '')
        else: # papery flakes
            for _ in range(20):
                X,Y=x+r.uniform(-104,76),r.uniform(30,396); w,h=r.uniform(26,58),r.uniform(12,24); u=r.uniform(6,16)
                b+=f'<path d="M{X:.0f} {Y:.0f}C{X+w*.4:.0f} {Y-4:.0f} {X+w*.7:.0f} {Y+3:.0f} {X+w:.0f} {Y:.0f}C{X+w+5:.0f} {Y+h*.5:.0f} {X+w-3:.0f} {Y+h:.0f} {X+w*.8:.0f} {Y+h+u*.3:.0f}C{X+w*.5:.0f} {Y+h-3:.0f} {X+w*.2:.0f} {Y+h+4:.0f} {X+3:.0f} {Y+h:.0f}Z" fill="#ecd9a0" stroke="#b0914b" stroke-width="2"/>'+ln(f'M{X+w*.8:.0f} {Y+h+u*.3:.0f}q6 -2 7 -9','#8a6d34',2.5)
        b+=f'</g><path d="{t}" fill="none" stroke="#4c5232" stroke-width="3.5"/>'
        b+=num(i,x,452)+tx(x,502,('In round discs','In thin papery flakes')[i-1],24,INK,700,'middle')
    svg('cork-bark.svg',W,H,'Two ways corkwood bark peels','Left, a greyish green trunk with round brown scales, some lifting. Right, a green trunk with thin yellowish papery flakes curling off.',b)
leaves();fruits();grub();toppled();roots();bark()
