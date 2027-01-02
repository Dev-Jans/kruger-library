import math,random
src=open('figs.py').read(); exec(src[:src.index('# ---------- 1 call')])
ld=lambda a,b,c,d: f'<path d="M{a} {b}L{c} {d}" stroke="{NAVY}" stroke-width="3"/>'
GL='#8aa25a'; GD='#4f6a33'; BR='#7a6248'; BRD='#4f3e2c'
# ---- ink plant
def inkflower(x,y,a,s=1,c='#fdfdf8',e='#b9b8a8',L=150):
    o=f'<g transform="translate({x} {y}) rotate({a}) scale({s})"><path d="M-8 4L-5 {-L}H5L8 4Z" fill="{c}" stroke="{e}" stroke-width="2"/><path d="M-11 6L-9 -58L-3 -70L0 -56L4 -72L9 -58L11 6Z" fill="{GL}" stroke="{GD}" stroke-width="2"/>'
    for k in range(5):
        o+=f'<ellipse transform="translate(0 {-L-6}) rotate({k*72-90}) translate(27 0)" rx="28" ry="22" fill="{c}" stroke="{e}" stroke-width="2"/>'
    return o+f'<circle cx="0" cy="{-L-6}" r="8" fill="#e8c64a"/></g>'
def inkleaf(x,y,a,s=1):
    pts='M0 0'; n=7; top=[];bot=[]
    for k in range(n*2+1):
        t=k/(n*2); w=17*math.sin(math.pi*min(1,t*.92+.06))+(4 if k%2 else 0); top.append((t*100,-w)); bot.append((t*100,w))
    return f'<path transform="translate({x} {y}) rotate({a}) scale({s})" d="M0 0L'+'L'.join(f'{p:.0f} {q:.0f}' for p,q in top[1:-1])+'L104 0L'+'L'.join(f'{p:.0f} {q:.0f}' for p,q in reversed(bot[1:-1]))+f'Z" fill="{GL}" stroke="{GD}" stroke-width="2" stroke-linejoin="round"/><path transform="translate({x} {y}) rotate({a}) scale({s})" d="M4 0H96" stroke="{GD}" stroke-width="2"/>'
def ink():
    W,H=1000,720; r=random.Random(3); gy=390
    b=f'<rect width="{W}" height="{gy}" fill="url(#sky)"/><rect y="{gy}" width="{W}" height="{H-gy}" fill="#8a6a48"/><path d="M0 {gy}H{W}V{gy+26}C760 {gy+40} 300 {gy+14} 0 {gy+34}Z" fill="#6f5338"/>'
    for k in range(60): b+=f'<circle cx="{r.uniform(0,W):.0f}" cy="{r.uniform(gy+50,H):.0f}" r="{r.uniform(2,6):.1f}" fill="#a5865f" opacity=".55"/>'
    # grass host
    for k in range(46):
        x=800+r.uniform(-46,46); h=r.uniform(150,310); bx=(x-800)*2.2+r.uniform(-30,30); c=r.choice(['#a9a04c','#8d9a44','#bdb05e'])
        b+=f'<path d="M{x-3:.0f} {gy+4}Q{x+bx*.25:.0f} {gy-h*.6:.0f} {x+bx:.0f} {gy-h:.0f}Q{x+bx*.25+5:.0f} {gy-h*.55:.0f} {x+3:.0f} {gy+4}Z" fill="{c}"/>'
    groots=['M800 395C760 460 700 500 610 540','M805 395C800 480 820 560 790 680','M795 395C730 470 690 560 660 660','M812 395C860 460 900 540 950 590','M808 395C850 500 880 600 870 690']
    for p in groots: b+=f'<path d="{p}" fill="none" stroke="#e6d6a8" stroke-width="7" stroke-linecap="round"/>'
    # ink plant roots + tuber
    b+=f'<path d="M282 392C262 430 262 500 292 540C316 512 322 440 306 392Z" fill="{BR}" stroke="{BRD}" stroke-width="3"/><path d="M276 430h30M274 460h38M280 490h32" stroke="{BRD}" stroke-width="2" opacity=".6"/>'
    roots=['M292 538C360 600 480 590 606 544','M300 500C400 520 540 620 652 644','M288 530C240 600 190 640 120 660','M284 500C220 530 150 540 70 560']
    for p in roots: b+=f'<path d="{p}" fill="none" stroke="#f6efe0" stroke-width="6" stroke-linecap="round"/>'
    for x,y in [(608,543),(656,646)]: b+=f'<circle cx="{x}" cy="{y}" r="15" fill="#c0562f" stroke="#7c2f16" stroke-width="3"/>'
    # stems prostrate
    b+=f'<path d="M292 394C230 372 160 372 90 384M296 394C360 372 430 374 500 384" fill="none" stroke="{GD}" stroke-width="11" stroke-linecap="round"/>'
    for x,y,a,s in [(150,378,200,.8),(212,376,222,.9),(360,376,-40,.9),(440,378,-24,.85),(292,392,250,.95),(300,392,290,.95),(496,384,-10,.7),(92,384,188,.7)]: b+=inkleaf(x,y,a,s)
    b+=inkflower(190,372,-14,1.0)+inkflower(300,386,3,1.15)+inkflower(416,372,15,1.0)
    b+=inkflower(118,378,-38,.62,'#3a4152','#1f2430')
    b+=ld(322,190,470,110)+num(1,490,100)+ld(306,300,560,250)+num(2,582,244)+ld(66,300,60,250)+num(3,60,228)+ld(300,470,420,455)+num(4,442,452)+ld(620,534,690,470)+num(5,708,456)+num(6,912,330)
    svg('ink-plant.svg',W,H,'The ink plant above and below ground','A low plant with toothed leaves and long-tubed white flowers near the ground, one bruised flower blue-black, a woody tuber, and roots that join the roots of a neighbouring grass.',b,sky(W,H))
# ---- matches flower sequence
def match():
    W,H=1000,560; b=f'<rect width="{W}" height="{H}" fill="#fbf8ef"/>'
    R1='#d23a24'; R2='#a82816'; TIP='#d8d27a'
    for x in (250,500,750): b+=f'<path d="M{x} 40V470" stroke="#ddd5bb" stroke-width="2"/>'
    def base(cx): return f'<path d="M{cx} 470V446" stroke="{GD}" stroke-width="9"/><path d="M{cx-19} 446C{cx-30} 410 {cx-20} 388 {cx-11} 376H{cx+11}C{cx+20} 388 {cx+30} 410 {cx+19} 446Z" fill="{R1}" stroke="{R2}" stroke-width="3"/>'
    def tube(cx,sl):
        o=base(cx)+f'<path d="M{cx-11} 378L{cx-13} 150H{cx+13}L{cx+11} 378Z" fill="{R1}" stroke="{R2}" stroke-width="3"/><path d="M{cx-13} 152C{cx-17} 112 {cx-8} 92 {cx} 84C{cx+8} 92 {cx+17} 112 {cx+13} 152Z" fill="{TIP}" stroke="#a79f3e" stroke-width="3"/>'
        if sl: o+=f'<path d="M{cx-6} 232C{cx-15} 262 {cx-15} 290 {cx-6} 314C{cx-2} 290 {cx-2} 260 {cx-6} 232ZM{cx+7} 232C{cx+1} 262 {cx+1} 290 {cx+7} 314C{cx+14} 290 {cx+14} 260 {cx+7} 232Z" fill="#4c0f08"/>'
        return o
    b+=tube(125,0)+tube(375,1)+tube(600,1)
    # sunbird probing
    b+='<path d="M606 272C640 262 660 244 676 224" fill="none" stroke="#22201c" stroke-width="5" stroke-linecap="round"/><path d="M668 226C672 200 700 194 716 212C738 226 744 262 736 300C730 326 716 338 700 332C688 304 690 270 682 244C676 240 668 236 668 226Z" fill="#7d8450" stroke="#555b33" stroke-width="2"/><path d="M712 322C716 352 714 372 708 392L696 334Z" fill="#555b33"/><path d="M704 236C726 250 734 280 726 312C712 296 704 268 704 236Z" fill="#646b3c"/><circle cx="690" cy="214" r="4" fill="#111"/>'
    # exploded
    cx=865; b+=base(cx)
    for dx,cy in [(-86,250),(-52,206),(52,206),(86,250),(6,186)]:
        b+=f'<path d="M{cx} 384C{cx+dx*.15:.0f} 300 {cx+dx*.6:.0f} {cy-26} {cx+dx} {cy}" fill="none" stroke="{R2}" stroke-width="15" stroke-linecap="round"/><path d="M{cx} 384C{cx+dx*.15:.0f} 300 {cx+dx*.6:.0f} {cy-26} {cx+dx} {cy}" fill="none" stroke="{R1}" stroke-width="10" stroke-linecap="round"/>'
    b+=f'<path d="M{cx} 380C{cx+6} 300 {cx+20} 200 {cx+66} 118" fill="none" stroke="#6b1b10" stroke-width="5"/><circle cx="{cx+67}" cy="114" r="9" fill="#6b1b10"/>'
    r=random.Random(2)
    for k in range(34): b+=f'<circle cx="{cx+max(-96,min(96,r.gauss(-8,46))):.0f}" cy="{r.uniform(70,230):.0f}" r="3.4" fill="#e3b52f"/>'
    for i,(x,t) in enumerate([(125,'Closed'),(375,'Ready'),(625,'Triggered'),(872,'Open')],1): b+=num(i,x-62 if i<4 else x-82,64)+tx(x,520,t,27,INK,700,'middle')
    svg('matches-flower.svg',W,H,'How a match flower explodes','Four stages: a closed red tube with a pale tip; the tube with slits; a sunbird pushing its bill into a slit; and the flower sprung open, throwing pollen, with the stigma held to one side.',b)
# ---- two kinds of mistletoe
def two():
    W,H=1000,620; b=f'<rect width="{W}" height="{H}" fill="#fbf8ef"/><path d="M500 40V580" stroke="#ddd5bb" stroke-width="2"/>'
    def branch(x0,x1,y): return f'<path d="M{x0} {y+10}C{x0+120} {y-8} {x1-140} {y+16} {x1} {y-6}" fill="none" stroke="{BRD}" stroke-width="42"/><path d="M{x0} {y+10}C{x0+120} {y-8} {x1-140} {y+16} {x1} {y-6}" fill="none" stroke="{BR}" stroke-width="35"/>'
    b+=branch(20,480,500)+branch(520,980,500)
    b+='<ellipse cx="248" cy="486" rx="42" ry="28" fill="#94795a" stroke="#4f3e2c" stroke-width="3"/><ellipse cx="750" cy="486" rx="34" ry="24" fill="#94795a" stroke="#4f3e2c" stroke-width="3"/>'
    def lf(x,y,a,L,w,c): return f'<path transform="translate({x:.0f} {y:.0f}) rotate({a:.0f})" d="M0 0C{L*.25:.0f} {-w} {L*.7:.0f} {-w} {L} 0C{L*.7:.0f} {w} {L*.25:.0f} {w} 0 0Z" fill="{c}" stroke="#55663a" stroke-width="2"/><path transform="translate({x:.0f} {y:.0f}) rotate({a:.0f})" d="M4 0H{L*.9:.0f}" stroke="#55663a" stroke-width="1.5"/>'
    # showy
    for a,L in [(-150,190),(-118,250),(-90,290),(-62,250),(-30,190)]:
        ex,ey=248+L*math.cos(math.radians(a)),478+L*math.sin(math.radians(a)); b+=f'<path d="M248 476Q{(248+ex)/2+8:.0f} {(476+ey)/2+14:.0f} {ex:.0f} {ey:.0f}" fill="none" stroke="{BR}" stroke-width="8" stroke-linecap="round"/>'
        for t,d in [(.45,-1),(.62,1),(.8,-1),(1,1),(1,-.3)]: b+=lf(248+(ex-248)*t,476+(ey-476)*t,a+d*52,78,17,'#9fae6a' if d>0 else '#8b9b58')
        for k in range(6):
            fa=math.radians(a+(-60+24*k)); q=.7; fx,fy=248+(ex-248)*q,476+(ey-476)*q; tx_,ty_=fx+52*math.cos(fa),fy+52*math.sin(fa)
            b+=f'<path d="M{fx:.0f} {fy:.0f}L{tx_:.0f} {ty_:.0f}" stroke="#d23a24" stroke-width="7" stroke-linecap="round"/><circle cx="{tx_:.0f}" cy="{ty_:.0f}" r="5.5" fill="#d8d27a"/>'
    # viscum
    r=random.Random(8)
    def grow(x,y,a,L,d):
        o=''; ex,ey=x+L*math.cos(math.radians(a)),y+L*math.sin(math.radians(a))
        o+=f'<path d="M{x:.0f} {y:.0f}L{ex:.0f} {ey:.0f}" stroke="#8aa06a" stroke-width="{3+d*1.6:.1f}" stroke-linecap="round"/>'
        for s in (-1,1): o+=f'<ellipse transform="translate({ex:.0f} {ey:.0f}) rotate({a+s*62:.0f}) translate(13 0)" rx="13" ry="8.5" fill="{r.choice(["#b9cc96","#a9bf84","#c4d4a6"])}" stroke="#7d9460" stroke-width="1.5"/>'
        if d<=1 and r.random()<.55: o+=f'<circle cx="{ex+r.uniform(-7,7):.0f}" cy="{ey+r.uniform(-7,7):.0f}" r="7.5" fill="#ee6a22" stroke="#b5430f" stroke-width="1.5"/>'
        if d:
            for da in (-30,26): o+=grow(ex,ey,a+da+r.uniform(-7,7),L*.86,d-1)
        return o
    for a in (-146,-122,-98,-74,-52,-32): b+=grow(750,478,a,62,3)
    b+=num(1,52,70)+num(2,552,70)+tx(250,584,'Matches',29,INK,700,'middle')+tx(750,584,'Red-berry mistletoe',29,INK,700,'middle')
    svg('mistletoe-two-kinds.svg',W,H,'Two kinds of mistletoe','Left: matches, with long leaves and clusters of red tubular flowers with pale tips. Right: red-berry mistletoe, a dense pale-green ball with tiny round leaves and small orange-red berries.',b)
def change():
    W,H=1000,470; X=lambda p:640+p*4.0; b=f'<rect width="{W}" height="{H}" fill="#fbf8ef"/>'
    for i,(n,p) in enumerate([('All woody plants',61),('Trees with mistletoes',-33),('Mistletoe plants',-43),('The mistletoe P. galpinii',-79),('Large mistletoe plants',-86)]):
        y=62+i*68; c='#4f7f3c' if p>0 else '#b2452b'
        b+=f'<rect x="{min(X(0),X(p)):.0f}" y="{y-22}" width="{abs(p)*4}" height="40" rx="5" fill="{c}"/>'
        b+=tx(24,y+7,n,23,INK,600)+(tx(X(p)+12,y+8,f'+{p}%',25,INK,700) if p>0 else tx(X(0)+12,y+8,f'\u2212{-p}%',25,INK,700))
    b+=f'<path d="M{X(0)} 28V370" stroke="{INK}" stroke-width="2.5"/>'+tx(560,428,'change in number per area, 1994 to 2024',22,'#5b665e',500,'middle')
    svg('mistletoe-decline.svg',W,H,'Mistletoes in the Lowveld, 1994 to 2024','Woody plants rose 61 percent. Trees with mistletoes fell 33 percent, mistletoe plants 43 percent, the species Pedistylis galpinii 79 percent and large mistletoe plants 86 percent.',b)
def hosts():
    W,H=1000,330; X=lambda p:330+p*14.5; b=f'<rect width="{W}" height="{H}" fill="#fbf8ef"/>'
    for i,(n,s2,p) in enumerate([('Buffalo-thorn','42 of 125 trees',34),('Puzzle bush','6 of 28 trees',21),('Other trees','at least seven species: none',0)]):
        y=62+i*78; b+=tx(312,y,n,26,INK,700,'end')+tx(312,y+26,s2,20,'#5b665e',500,'end')
        if p: b+=f'<path d="M330 {y-18}H{X(p)-6:.0f}q6 0 6 6V{y+18}q0 6 -6 6H330Z" fill="#6f8f3f"/>'
        b+=tx(X(p)+14,y+13,f'{p}%',27,INK,700)
    b+=f'<path d="M330 30V266" stroke="{INK}" stroke-width="2"/>'+tx(600,306,'share of trees carrying the mistletoe',22,'#5b665e',500,'middle')
    svg('viscum-hosts.svg',W,H,'Which trees carry red-berry mistletoe','At Pniel in the Northern Cape 34 percent of buffalo-thorn and 21 percent of puzzle bush carried it; the other tree species none.',b)
ink();match();two();change();hosts()
