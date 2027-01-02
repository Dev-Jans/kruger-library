import math,random
src=open('figs.py').read(); exec(src[:src.index('# ---------- 1 call')])
L1='#7d9a86'; L2='#5f7f6c'; L3='#9db5a0'; SP='#8a3b22'; OR='#e8772e'; OR2='#f2a33c'; DRY='#a58a62'; DRY2='#8a7150'
ld=lambda a,b,c,d: f'<path d="M{a} {b}L{c} {d}" stroke="{NAVY}" stroke-width="3"/>'
def bz(p,t): 
    u=1-t; return tuple(u**3*p[0][i]+3*u*u*t*p[1][i]+3*u*t*t*p[2][i]+t**3*p[3][i] for i in (0,1))
def aleaf(x,y,a,L,w,c,seed,dry=False):
    r=random.Random(seed); cv=.13*L*(1 if math.cos(math.radians(a))>=0 else -1)
    if abs(math.cos(math.radians(a)))<.25: cv*=.2
    up=[(0,-w*.7),(L*.35,-w*1.15+cv*.1),(L*.72,-w*.5+cv*.45),(L,cv)]; dn=[(0,w*.7),(L*.35,w*1.15+cv*.1),(L*.72,w*.5+cv*.45),(L,cv)]
    P=lambda q:f'{q[0]:.0f} {q[1]:.0f}'
    o=f'<g transform="translate({x:.0f} {y:.0f}) rotate({a})"><path d="M{P(up[0])}C{P(up[1])} {P(up[2])} {P(up[3])}C{P(dn[2])} {P(dn[1])} {P(dn[0])}Q{-w*.6:.0f} 0 {P(up[0])}Z" fill="{c}" stroke="{"#6c5638" if dry else "#47614f"}" stroke-width="2"/>'
    if not dry:
        for k in range(2,12):
            t=k/12.5; (ux,uy),(dx,dy)=bz(up,t),bz(dn,t)
            o+=f'<path d="M{ux-4:.0f} {uy+1:.0f}l5 -9l3 9ZM{dx-4:.0f} {dy-1:.0f}l5 9l3 -9Z" fill="{SP}"/>'
            f=r.uniform(.28,.72); o+=f'<circle cx="{(ux+dx)/2+r.uniform(-6,6):.0f}" cy="{uy+(dy-uy)*f:.0f}" r="2.4" fill="{SP}"/>'
    return o+'</g>'
def raceme(x,y,L,d,tilt,s=1):
    o=f'<g transform="translate({x} {y}) scale({d*s} {s}) rotate({tilt})"><path d="M0 0H{L}" stroke="#7a5a34" stroke-width="7" stroke-linecap="round"/>'
    n=int(L/11)
    for k in range(n):
        t=k/(n-1); px=14+t*(L-14); h=33*(1-.6*t); a=-90+ (18*t)
        o+=f'<g transform="translate({px:.0f} -2) rotate({a+90:.0f})"><path d="M-4.2 0V{-h:.0f}Q0 {-h-7:.0f} 4.2 {-h:.0f}V0Z" fill="{OR if k%2 else OR2}" stroke="#b9531b" stroke-width="1"/>'
        if t<.5: o+=f'<path d="M0 {-h-4:.0f}v-9" stroke="#5a2a55" stroke-width="3" stroke-linecap="round"/>'
        o+='</g>'
    return o+'</g>'
def plant():
    W,H=1000,720; b=f'<rect width="{W}" height="{H}" fill="url(#sky)"/><path d="M0 560C200 520 420 566 620 540C780 520 900 540 1000 526V720H0Z" fill="#cdbf8c"/><path d="M0 640C240 612 520 650 1000 622V720H0Z" fill="#b9a56c"/>'
    for x,y,rx in [(120,662,60),(232,690,40),(800,668,74),(900,696,46),(660,690,34)]: b+=f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx*.42:.0f}" fill="#9a8d78"/><ellipse cx="{x-rx*.15:.0f}" cy="{y-rx*.12:.0f}" rx="{rx*.7:.0f}" ry="{rx*.22:.0f}" fill="#b5a994"/>'
    cx=470; b+=f'<path d="M{cx-26} 676L{cx-22} 380H{cx+22}L{cx+26} 676Z" fill="#6f5b42"/>'
    r=random.Random(5)
    for row in range(8):
        y=420+row*27
        for k in range(9):
            x=cx-44+k*11; a=90+(4-k)*5+r.uniform(-5,5)
            b+=aleaf(x,y-26,a,r.uniform(88,112),11,r.choice([DRY,DRY2,'#b79d74']),k,True)
    # stalks + flowers behind front leaves
    b+=f'<path d="M{cx} 390V150" stroke="#7a5a34" stroke-width="13" stroke-linecap="round"/>'
    for y,lx in [(246,64),(200,52),(154,40)]:
        b+=f'<path d="M{cx} {y+34}Q{cx} {y+4} {cx+lx} {y}M{cx} {y+34}Q{cx} {y+4} {cx-lx} {y}" fill="none" stroke="#7a5a34" stroke-width="8"/>'
        b+=raceme(cx+lx,y,200-(246-y)*.45,1,-7)+raceme(cx-lx,y,200-(246-y)*.45,-1,-7)
    for a,L,c in [(-112,230,L2),(-68,230,L2),(-140,262,L2),(-40,262,L2),(-90,190,L2)]: b+=aleaf(cx,400,a,L,25,c,int(a+300))
    for a,L,c in [(-163,280,L1),(-17,280,L1),(-127,220,L1),(-53,220,L1),(176,262,L3),(4,262,L3),(160,220,L3),(20,220,L3),(-106,150,L3),(-74,150,L3),(-90,120,L1)]: b+=aleaf(cx,408,a,L,27,c,int(a+900))
    b+=ld(716,206,838,160)+num(1,858,152)+ld(312,196,160,130)+num(2,140,122)+ld(716,372,858,350)+num(3,880,346)+ld(528,520,700,540)+num(4,722,542)+ld(448,668,330,600)+num(5,308,590)
    svg('aloe-plant.svg',W,H,'The mountain aloe','A single-stemmed aloe with a skirt of dead leaves, thick prickly leaves and a branched head of orange flower spikes lying almost flat, with the flowers on the upper side.',b,sky(W,H))
def fruit():
    W,H=1000,430; X=lambda p:360+p*25; b=f'<rect width="{W}" height="{H}" fill="#fbf8ef"/>'
    for p in range(0,21,5): b+=f'<path d="M{X(p)} 40V326" stroke="#ddd5bb" stroke-width="2"/>'+tx(X(p),360,f'{p}%',22,'#5b665e',500,'middle')
    for i,(n,s2,a,z,c) in enumerate([('Open to all','birds and insects',14,19,OR),('Insects only','birds kept out',3,4,'#c9a24a'),('No visitors','everything kept out',0,2,'#8b8778')]):
        y=84+i*96; b+=tx(338,y,n,27,INK,700,'end')+tx(338,y+28,s2,21,'#5b665e',500,'end')+f'<rect x="{X(a)}" y="{y-16}" width="{(z-a)*25}" height="40" rx="6" fill="{c}"/>'+tx(X(z)+14,y+13,f'{a}–{z}%',26,INK,700)
    b+=tx(X(10),404,'share of flowers that became fruit',22,'#5b665e',500,'middle')
    svg('aloe-fruit.svg',W,H,'Fruit set with and without birds','Flowers open to all visitors set 14 to 19 percent fruit, with insects only 3 to 4 percent, and with no visitors 0 to 2 percent.',b)
def birds():
    W,H=1000,520; X=lambda p:400+p*13; b=f'<rect width="{W}" height="{H}" fill="#fbf8ef"/>'
    for i,(n,p) in enumerate([('African Red-eyed Bulbul',36.6),('Cape Weaver',18.6),('Cape White-eye',9.0),('Red-faced Mousebird',7.9),('Southern Masked Weaver',5.7),('Fiscal Flycatcher',4.3),('Streaky-headed Seedeater',4.3)]):
        y=54+i*58; b+=tx(384,y+9,n,25,INK,600,'end')+f'<path d="M400 {y-18}H{X(p)-6:.0f}q6 0 6 6V{y+12}q0 6 -6 6H400Z" fill="{OR}"/>'+tx(X(p)+12,y+9,f'{p:.1f}%',25,INK,600)
    b+=f'<path d="M400 24V442" stroke="{INK}" stroke-width="2"/>'+tx(640,486,'share of all birds seen feeding',22,'#5b665e',500,'middle')
    svg('aloe-birds.svg',W,H,'Birds that fed on mountain aloe nectar','African red-eyed bulbul 36.6 percent, Cape weaver 18.6, Cape white-eye 9.0, red-faced mousebird 7.9, southern masked weaver 5.7, fiscal flycatcher 4.3, streaky-headed seedeater 4.3.',b)
plant();fruit();birds()
