import math,random
src=open('figs.py').read(); exec(src[:src.index('# ---------- 1 call')])
CR='#fbf8ef'
ln=lambda d,c,w,x='':f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'
def petals(x,y,n,L,W,fill,edge,a0=-90,rim=None,wave=0):
    o=''
    for k in range(n):
        a=a0+k*360/n
        d=f'M0 0C{L*.3:.1f} {-W*.35:.1f} {L*.45:.1f} {-W*.62:.1f} {L*.78:.1f} {-W*.42:.1f}Q{L*.98:.1f} {-W*.25:.1f} {L} 0Q{L*.98:.1f} {W*.25:.1f} {L*.78:.1f} {W*.42:.1f}C{L*.45:.1f} {W*.62:.1f} {L*.3:.1f} {W*.35:.1f} 0 0Z'
        o+=f'<path transform="translate({x} {y}) rotate({a:.0f})" d="{d}" fill="{fill}" stroke="{rim or edge}" stroke-width="{5 if rim else 1.8}" stroke-linejoin="round"/>'
    return o
def leaf(x,y,a,L,W,fill,edge,mid='#e6efcf',wave=False):
    if wave: # crinkled margin
        P=[]; n=40
        for s in (1,-1):
            r=range(0,n+1) if s==1 else range(n,-1,-1)
            for k in r:
                t=k/n; w=W/2*math.sin(math.pi*t)**.7*(1+.2*math.sin(t*26)) if 0<t<1 else 0; P.append(f'{t*L:.1f} {s*w:.1f}')
        d='M'+'L'.join(P)+'Z'
    else: d=f'M0 0C{L*.25:.1f} {-W*.15:.1f} {L*.6:.1f} {-W*.62:.1f} {L*.88:.1f} {-W*.36:.1f}Q{L} {-W*.1:.1f} {L} 0Q{L} {W*.1:.1f} {L*.88:.1f} {W*.36:.1f}C{L*.6:.1f} {W*.62:.1f} {L*.25:.1f} {W*.15:.1f} 0 0Z'
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({a})"><path d="{d}" fill="{fill}" stroke="{edge}" stroke-width="1.8" stroke-linejoin="round"/>{ln(f"M2 0H{L*.86:.1f}",mid,1.6)}</g>'
def star(x,y,n,L,W,fill,edge,a0,sw=2):
    return ''.join(f'<path transform="translate({x} {y}) rotate({a0+k*360/n:.0f})" d="M0 0C{L*.3:.1f} {-W*.3:.1f} {L*.4:.1f} {-W*.62:.1f} {L*.66:.1f} {-W*.42:.1f}Q{L*.85:.1f} {-W*.2:.1f} {L} 0Q{L*.85:.1f} {W*.2:.1f} {L*.66:.1f} {W*.42:.1f}C{L*.4:.1f} {W*.62:.1f} {L*.3:.1f} {W*.3:.1f} 0 0Z" fill="{fill}" stroke="{edge}" stroke-width="{sw}" stroke-linejoin="round"/>' for k in range(n))
# ---------- 1 impala lily and kudu lily
def lilies():
    W,H=1000,640; gy=440; b=f'<rect width="{W}" height="{H}" fill="url(#sky)"/><path d="M0 {gy}C300 {gy-10} 700 {gy+6} {W} {gy-4}V{H}H0Z" fill="#c49b62"/><path d="M500 24V{H-90}" stroke="#8b7a5c" stroke-width="2" stroke-dasharray="6 8"/>'
    # impala lily: smooth swollen stem, big underground root
    x=250
    b+=f'<path d="M{x-64} {gy+6}C{x-82} {gy+50} {x-50} {gy+104} {x-10} {gy+138}L{x} {gy+152}L{x+12} {gy+136}C{x+58} {gy+100} {x+84} {gy+50} {x+64} {gy+6}Z" fill="#9a8a72" stroke="#6b5d49" stroke-width="2.5"/>'
    b+=f'<path d="M{x-66} {gy+8}C{x-66} {gy-60} {x-44} {gy-108} {x-34} {gy-130}H{x+36}C{x+46} {gy-100} {x+66} {gy-60} {x+66} {gy+8}Z" fill="#a3a596" stroke="#70725f" stroke-width="2.5"/>'
    tips=[(-146,-216),(-84,-286),(0,-318),(84,-284),(146,-210)]
    for i,(dx,dy) in enumerate(tips):
        b+=ln(f'M{x+(i-2)*14} {gy-122}C{x+dx*.45:.0f} {gy-160} {x+dx*.9:.0f} {gy+dy*.72:.0f} {x+dx} {gy+dy}','#70725f',25)+ln(f'M{x+(i-2)*14} {gy-122}C{x+dx*.45:.0f} {gy-160} {x+dx*.9:.0f} {gy+dy*.72:.0f} {x+dx} {gy+dy}','#a3a596',20)
    for i,(dx,dy) in enumerate(tips):
        X,Y=x+dx,gy+dy-14; b+=star(X,Y,5,40,30,'#fdf1f2','#c4213c',-90+i*9,4.5)+''.join(ln(f'M{X+8*math.cos(q):.1f} {Y+8*math.sin(q):.1f}L{X+19*math.cos(q):.1f} {Y+19*math.sin(q):.1f}','#c4213c',2) for q in [math.radians(-90+i*9+72*k) for k in range(5)])+f'<circle cx="{X}" cy="{Y}" r="7" fill="#a5172f"/>'
    # kudu lily
    x=750
    b+=f'<path d="M{x-112} {gy+14}C{x-140} {gy-40} {x-104} {gy-92} {x-50} {gy-98}C{x-20} {gy-112} {x+34} {gy-112} {x+56} {gy-94}C{x+112} {gy-82} {x+134} {gy-30} {x+108} {gy+16}C{x+60} {gy+46} {x+20} {gy+40} {x+8} {gy+78}C{x-6} {gy+44} {x-70} {gy+46} {x-112} {gy+14}Z" fill="#d3cdbb" stroke="#8d8672" stroke-width="2.5"/>'+ln(f'M{x-84} {gy-30}C{x-60} {gy-64} {x-36} {gy-74} {x-10} {gy-78}M{x+40} {gy-66}C{x+70} {gy-50} {x+84} {gy-30} {x+86} {gy-10}','#b3ac97',3)
    br=[(-66,-84,-168,-196),(-22,-98,-64,-286),(24,-98,56,-292),(62,-84,166,-200)]
    for sx,sy,ex,ey in br:
        mx,my=(sx+ex)/2+(8 if ex>0 else -8),(sy+ey)/2
        d=f'M{x+sx} {gy+sy}Q{x+mx:.0f} {gy+my+22:.0f} {x+ex} {gy+ey}'; b+=ln(d,'#8d8672',17)+ln(d,'#d3cdbb',13)
        for k in range(1,7):
            t=k/7; cx=(1-t)**2*sx+2*t*(1-t)*mx+t*t*ex; cy=(1-t)**2*sy+2*t*(1-t)*(my+22)+t*t*ey
            dx=2*(1-t)*(mx-sx)+2*t*(ex-mx); dy=2*(1-t)*(my+22-sy)+2*t*(ey-my-22); q=math.hypot(dx,dy); nx,ny=-dy/q,dx/q
            for s in (1,-1): b+=f'<path d="M{x+cx+s*nx*5-dx/q*4:.1f} {gy+cy+s*ny*5-dy/q*4:.1f}L{x+cx+s*nx*27+dx/q*7:.1f} {gy+cy+s*ny*27+dy/q*7:.1f}L{x+cx+s*nx*5+dx/q*4:.1f} {gy+cy+s*ny*5+dy/q*4:.1f}Z" fill="#6b5340"/>'
    for sx,sy,ex,ey in br:
        X,Y=x+ex,gy+ey
        for a in (168,-158,-22,12): b+=leaf(X,Y+6,a,72,24,'#4f8a3c','#2f5a24',wave=True)
        b+=petals(X,Y-22,5,36,32,'#ffffff','#a7628c',-90)+f'<circle cx="{X}" cy="{Y-22}" r="5.5" fill="#a9bb86"/>'
    b+=num(1,352,392)+num(2,110,520)+ln('M134 520H200',NAVY,3)+num(3,930,330)+num(4,590,390)
    b+=tx(250,620,'Impala lily: no spines, flowers on bare stems',21,'#2b2013',700,'middle')+tx(750,620,'Kudu lily: spines, leaves and white flowers',21,'#2b2013',700,'middle')
    svg('succ-lilies.svg',W,H,'Impala lily and kudu lily side by side','Left, a smooth swollen grey stem with bare branches, white to pink flowers edged in crimson, and a thick root below ground. Right, a broad pale lumpy stem lying mostly above ground, with thin branches covered in paired spines, wavy green leaves and white flowers.',b,sky(W,H))
# ---------- 2 flowering calendar
def year():
    W,H=1000,500; x0,w=300,55; b=f'<rect width="{W}" height="{H}" fill="{CR}"/>'
    rows=[('Impala lily',[(5,9)],'#c4213c'),('Kudu lily',[(2,5)],'#a7628c'),('Pig’s ears',[(7,9)],'#d9622b'),('White crassula',[(12,12),(1,5)],'#b3201a'),('Common kalanchoe',[(2,6)],'#dd7a1f')]
    ext={'Kudu lily':[(1,1),(6,6)],'Pig’s ears':[(6,6),(10,10)],'Common kalanchoe':[(7,12)]}
    for m,l in enumerate('JFMAMJJASOND'):
        X=x0+m*w
        if 3<=m<=8: b+=f'<rect x="{X}" y="28" width="{w}" height="394" fill="#efe3c6"/>'
        b+=tx(X+w/2,62,l,24,INK,700,'middle')+ln(f'M{X} 80V422','#ddd5c0',1.2)
    b+=ln(f'M{x0+12*w} 80V422','#ddd5c0',1.2)
    for i,(n,s,c) in enumerate(rows):
        y=98+i*66; b+=tx(x0-20,y+31,n,24,INK,700,'end')
        for a,z in ext.get(n,[]): b+=f'<rect x="{x0+(a-1)*w+2}" y="{y}" width="{(z-a+1)*w-4}" height="42" rx="6" fill="{c}" opacity=".3"/>'
        for a,z in s: b+=f'<rect x="{x0+(a-1)*w+2}" y="{y}" width="{(z-a+1)*w-4}" height="42" rx="6" fill="{c}"/>'
    b+=f'<rect x="120" y="448" width="34" height="24" rx="5" fill="#6b5340"/>'+tx(164,468,'main months',21,INK,600)+f'<rect x="340" y="448" width="34" height="24" rx="5" fill="#6b5340" opacity=".3"/>'+tx(384,468,'also given by another source',21,INK,600)+f'<rect x="700" y="448" width="34" height="24" fill="#efe3c6" stroke="#cbb98c"/>'+tx(744,468,'April to September',21,INK,600)
    svg('succ-year.svg',W,H,'When the five succulents flower','A calendar from January to December. Impala lily: May to September. Kudu lily: February to May, with January and June from another source. Pig’s ears: July to September, with June and October from another source. White crassula: December to May. Common kalanchoe: February to June, with July to December from another source.',b)
# ---------- 3 wax
def wax():
    W,H=1000,520; b=f'<rect width="{W}" height="{H}" fill="url(#sky)"/>'
    for i,(x,f,e,wx) in enumerate(((250,'#c3d6d2','#7f9c97',True),(750,'#5f8f5a','#3a6138',False)),1):
        lp=f'M{x-22} 420C{x-50} 370 {x-150} 340 {x-150} 262C{x-150} 196 {x-80} 168 {x} 168C{x+80} 168 {x+150} 196 {x+150} 262C{x+150} 340 {x+50} 370 {x+22} 420Z'
        b+=f'<path d="{lp}" fill="{f}" stroke="#a8323a" stroke-width="6"/><path d="M{x-16} 418C{x-36} 372 {x-132} 336 {x-134} 266" fill="none" stroke="{e}" stroke-width="3" opacity=".6"/>'
        if wx:
            r=random.Random(4)
            for _ in range(230):
                t,u=r.uniform(0,6.283),r.random()**.5; X,Y=x+math.cos(t)*u*134,262+math.sin(t)*u*80; b+=f'<circle cx="{X:.0f}" cy="{Y:.0f}" r="{r.uniform(1.4,3.2):.1f}" fill="#fff" opacity=".85"/>'
        for k in range(4):
            X=x-88+k*58
            b+=ln(f'M{X-44} 30L{X-6} 222' if wx else f'M{X-44} 30L{X+10} 302','#e9a91c',7)
            if wx: b+=ln(f'M{X-6} 222L{X+40} {78}','#e9a91c',6)+f'<path d="M{X+45} 62L{X+49} 90L{X+27} 83Z" fill="#e9a91c"/>'
            else: b+=f'<path d="M{X+15} 328L{X-2} 303L{X+21} 298Z" fill="#e9a91c"/>'
        b+=num(i,x-190,300)
    b+=tx(250,470,'Wax on: much of the light bounces off',23,INK,700,'middle')+tx(750,470,'Wax brushed off: too much light gets in',23,INK,700,'middle')+tx(750,500,'The leaf is damaged, then recovers',20,INK,500,'middle')
    svg('succ-wax.svg',W,H,'What the white wax on a pig’s ears leaf does','Two leaves in sunlight. The left leaf is coated with white wax and the rays bounce off. The right leaf has been brushed clean, is greener, and the rays go in.',b,sky(W,H))
# ---------- 4 krimpsiekte
def goat(x,y,sick):
    c,e='#c9a77c','#5a4329'; g=f'<g transform="translate({x} {y})" stroke="{e}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round">'
    if not sick:
        legs=[(-84,-88),(-60,-60),(60,62),(88,92)]; L=''.join(f'<path d="M{a-9} -96L{b-6} 0H{b+8}L{a+10} -96Z" fill="{c if i in(0,3) else "#b08f66"}"/>' for i,(a,b) in enumerate(legs))
        g+=L+f'<path d="M-112 -142C-112 -180 -80 -186 -40 -182C10 -178 50 -186 88 -190C100 -214 112 -236 128 -250L150 -236C146 -206 132 -160 112 -118C80 -88 -60 -84 -98 -100C-110 -112 -113 -124 -112 -142Z" fill="{c}"/><path d="M-110 -150C-126 -162 -134 -176 -130 -190L-114 -176L-104 -164Z" fill="{c}"/>'
        g+=f'<g transform="translate(138 -250)"><path d="M-10 -14C-14 -46 -30 -60 -46 -62C-34 -50 -28 -34 -24 -10Z" fill="#8a7a66"/><path d="M-22 -4C-16 -24 10 -26 24 -12C40 2 56 14 60 24C58 36 44 38 30 32C12 28 -14 22 -22 -4Z" fill="{c}"/><path d="M-18 -2C-36 -4 -50 6 -56 16C-40 20 -24 14 -14 8Z" fill="#b08f66"/><circle cx="12" cy="0" r="4" fill="#1d1a16"/></g>'
    else:
        legs=[(-62,-22),(-44,-6),(44,8),(64,24)]; L=''.join(f'<path d="M{a-9} -96L{b-6} 0H{b+8}L{a+10} -96Z" fill="{c if i in(0,3) else "#b08f66"}"/>' for i,(a,b) in enumerate(legs))
        g+=L+f'<path d="M-92 -116C-98 -164 -52 -226 -2 -228C46 -228 78 -190 92 -156C112 -144 128 -126 140 -102L118 -84C104 -94 92 -98 80 -94C40 -80 -50 -80 -80 -92C-88 -98 -91 -106 -92 -116Z" fill="{c}"/><path d="M-92 -124C-106 -122 -114 -110 -114 -96L-98 -100L-86 -108Z" fill="{c}"/>'
        g+=f'<g transform="translate(136 -88) rotate(62)"><path d="M-10 -14C-14 -46 -30 -60 -46 -62C-34 -50 -28 -34 -24 -10Z" fill="#8a7a66"/><path d="M-22 -4C-16 -24 10 -26 24 -12C40 2 56 14 60 24C58 36 44 38 30 32C12 28 -14 22 -22 -4Z" fill="{c}"/><path d="M-18 -2C-36 -4 -50 6 -56 16C-40 20 -24 14 -14 8Z" fill="#b08f66"/><path d="M6 0H18" /></g>'
    return g+'</g>'
def krimp():
    W,H=1000,480; gy=380; b=f'<rect width="{W}" height="{H}" fill="url(#sky)"/><path d="M0 {gy-6}C300 {gy-16} 700 {gy} {W} {gy-8}V{H}H0Z" fill="#c9a871"/>'
    b+=goat(230,gy+4,False)+goat(720,gy+4,True)
    b+=num(1,610,118)+ln('M632 126L676 158',NAVY,3)+num(2,920,210)+ln('M906 228L884 262',NAVY,3)+num(3,600,346)+ln('M624 350L690 366',NAVY,3)
    b+=tx(230,446,'Healthy',25,'#2b2013',700,'middle')+tx(730,446,'Krimpsiekte',25,'#2b2013',700,'middle')
    svg('succ-krimpsiekte.svg',W,H,'How a goat with krimpsiekte stands','Left, a healthy goat with a level back and raised head. Right, a sick goat with an arched back, feet close together and the head hanging low.',b,sky(W,H))
# ---------- 5 crassula through the year
def crlife():
    W,H=1000,520; gy=380; r=random.Random(8); b=f'<rect width="{W}" height="{H}" fill="url(#sky)"/><path d="M0 {gy}C300 {gy-12} 700 {gy+6} {W} {gy-4}V{H}H0Z" fill="#b98f58"/>'
    rock=lambda x,w,h:f'<path d="M{x-w} {gy+14}C{x-w} {gy-h*.6} {x-w*.4} {gy-h} {x} {gy-h*.9}C{x+w*.5} {gy-h} {x+w} {gy-h*.4} {x+w} {gy+14}Z" fill="#9b958a" stroke="#6f6a60" stroke-width="2.5"/>'
    tuber=lambda x:f'<path d="M{x-26} {gy+2}C{x-34} {gy+26} {x-14} {gy+52} {x} {gy+62}C{x+14} {gy+52} {x+34} {gy+26} {x+26} {gy+2}Z" fill="#8a6a45" stroke="#5f4730" stroke-width="2"/>'
    for x in (80,425,760): b+=rock(x,52,44)
    X=(190,520,860)
    def ros(x,s,cols):
        o=''
        for a in (-172,-158,-22,-8,-140,-40,-118,-62,-90): o+=leaf(x,gy+2,a,100*s*(.75 if a in(-118,-62,-90) else 1),24*s,cols[0],cols[1])
        return o
    b+=tuber(X[0])+ros(X[0],1,('#6f9f4c','#3f6a2a'))
    x=X[1]; b+=tuber(x)+ln(f'M{x} {gy}V150','#a8483a',12)
    for k in range(5):
        y=gy-30-k*40; L=76-k*9
        b+=leaf(x,y,-28,L,17,'#7fa852','#8b3a2a')+leaf(x,y,-152,L,17,'#7fa852','#8b3a2a')
    for dx in (-112,-76,-38,0,38,76,112): b+=ln(f'M{x} {170 if abs(dx)>60 else 156}Q{x+dx*.7:.0f} 150 {x+dx} 120','#a8483a',4)
    for _ in range(190):
        t=r.uniform(-1,1); X0=x+t*126; Y0=112+t*t*10+r.uniform(-15,13); b+=f'<circle cx="{X0:.0f}" cy="{Y0:.0f}" r="{r.uniform(3.6,6):.1f}" fill="{r.choice(("#c8281e","#b31d17","#d8402f","#e8705c"))}"/>'
    x=X[2]; b+=tuber(x)+ln(f'M{x} {gy}C{x-4} 320 {x+6} 250 {x+4} 206','#8b7355',8)
    for dx in (-60,-30,4,36,66): b+=ln(f'M{x+4} 218Q{x+dx*.7:.0f} 206 {x+dx} 186','#8b7355',3.5)+''.join(f'<circle cx="{x+dx+q}" cy="{182-abs(q)*.3:.0f}" r="4" fill="#7a5a3a"/>' for q in (-10,0,10))
    for a in (-168,-14): b+=leaf(x+5,gy,a,64,14,'#b39a6c','#7c6641','#d8c69d')
    for a,L in ((-120,30),(-60,30),(-90,36)): b+=leaf(x-22,gy+2,a,L,13,'#7fae55','#3f6a2a')
    for i in range(3): b+=num(i+1,X[i],484)
    b+=num(4,X[0]+94,gy+44)+ln(f'M{X[0]+70} {gy+42}H{X[0]+30}',NAVY,3)
    for a in (330,690): b+=ln(f'M{a-26} 480H{a+22}',INK,4)+f'<path d="M{a+20} 470L{a+40} 480L{a+20} 490Z" fill="{INK}"/>'
    svg('succ-crassula-year.svg',W,H,'The life of a crassula stem','Three stages. One: a rosette of long fleshy leaves on the ground between rocks. Two: a tall leafy stem with a wide flat-topped red flower head, the rosette gone. Three: a dry stem with new leaves sprouting at its base. Each has a thick root underground.',b,sky(W,H))
# ---------- 6 flowers
def flowers():
    W,H=1000,520; K=14; b=f'<rect width="{W}" height="{H}" fill="{CR}"/>'
    # pig's ears, hanging, five; tube 22 mm lobes 10 mm
    x=180; b+=ln(f'M{x-120} 60C{x-60} 40 {x-10} 40 {x} 84','#8a5a4a',8)
    b+=f'<path d="M{x-34} 100C{x-46} 190 {x-58} 260 {x-52} 392H{x+52}C{x+58} 260 {x+46} 190 {x+34} 100Z" fill="#dd6a33" stroke="#9c3d17" stroke-width="3"/>'
    for s in (-1,1): b+=f'<path d="M{x+s*52} 392C{x+s*64} 412 {x+s*104} 408 {x+s*112} 360C{x+s*92} 372 {x+s*60} 350 {x+s*50} 336Z" fill="#ea8550" stroke="#9c3d17" stroke-width="3"/>'
    b+=f'<path d="M{x-26} 390C{x-34} 424 {x-14} 432 {x} 430C{x+14} 432 {x+34} 424 {x+26} 390Z" fill="#ea8550" stroke="#9c3d17" stroke-width="3"/>'+''.join(ln(f'M{x+d} 430V{452-abs(d)*.4:.0f}','#c9a24a',3)+f'<circle cx="{x+d}" cy="{456-abs(d)*.4:.0f}" r="5" fill="#6d4a1c"/>' for d in (-12,0,12))
    b+=f'<path d="M{x-36} 84H{x+36}L{x+30} 126L{x+16} 106L{x} 128L{x-16} 106L{x-30} 126Z" fill="#8ea57a" stroke="#56693f" stroke-width="2.5"/>'
    # kalanchoe star from above and side tube 11 mm
    x=505; b+=star(x,170,4,80,44,'#ea7a2a','#a8441a',-45,2.5)+f'<circle cx="{x}" cy="170" r="11" fill="#f6c65a" stroke="#a8441a" stroke-width="2"/>'
    b+=f'<path d="M{x-22} 428C{x-30} 400 {x-16} 350 {x-14} 306H{x+14}C{x+16} 350 {x+30} 400 {x+22} 428Z" fill="#e28b45" stroke="#a8441a" stroke-width="3"/>'+''.join(f'<path d="M{x+s*4} 306C{x+s*20} 300 {x+s*50} 292 {x+s*64} 268C{x+s*40} 264 {x+s*12} 280 {x} 300Z" fill="#ea7a2a" stroke="#a8441a" stroke-width="2.5"/>' for s in (-1,1))+f'<path d="M{x-24} 424h48l-6 -22l-18 14l-18 -14Z" fill="#9db37c" stroke="#56693f" stroke-width="2.5"/>'+ln(f'M{x} 430V462','#7d9160',7)
    # crassula head
    x=820; r=random.Random(5); b+=ln(f'M{x} 460V330','#a8483a',12)
    for d in (-130,-90,-46,0,46,90,130): b+=ln(f'M{x} {360 if abs(d)>60 else 340}Q{x+d*.7:.0f} 320 {x+d} 262','#a8483a',5)
    for _ in range(330):
        t=r.uniform(-1,1); X=x+t*146; Y=236+t*t*16+r.uniform(-24,24); b+=f'<circle cx="{X:.0f}" cy="{Y:.0f}" r="{r.uniform(4,7):.1f}" fill="{r.choice(("#c8281e","#b31d17","#d8402f","#ee8c78"))}"/>'
    b+=num(1,60,300)+num(2,402,120)+num(3,690,160)
    for X,s in ((180,'Pig’s ears'),(505,'Common kalanchoe'),(820,'White crassula')): b+=tx(X,502,s,24,INK,700,'middle')
    svg('succ-flowers.svg',W,H,'Flowers of the three plants of the crassula family','One: a hanging orange-red tube with lobes curled back. Two: a small star with four pointed orange lobes, and the same flower from the side with its narrow upright tube. Three: a wide flat-topped head made of very many tiny red flowers.',b)
lilies();year();wax();krimp();crlife();flowers()
