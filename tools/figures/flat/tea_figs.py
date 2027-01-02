import math,random
src=open('figs.py').read(); exec(src[:src.index('# ---------- 1 call')])
LF='#7f9a4a'; LFD='#55702f'; LFL='#a9bf73'; ST='#8a6a45'; CR='#fbf5dc'
def leaf(x,y,a,s=1,c=LF,vein=True):
    pts=[]; n=12
    for k in range(n+1):
        t=k/n; w=24*math.sin(math.pi*t**.8)*(1 if t<1 else 0); pts.append((t*130,w+(2.6 if k%2 and 0<t<1 else 0)))
    up='L'.join(f'{px:.1f} {-py:.1f}' for px,py in pts); dn='L'.join(f'{px:.1f} {py:.1f}' for px,py in reversed(pts))
    o=f'<g transform="translate({x:.1f} {y:.1f}) rotate({a}) scale({s})"><path d="M{up}L{dn}Z" fill="{c}" stroke="{LFD}" stroke-width="2.4" stroke-linejoin="round"/>'
    if vein:
        o+=f'<path d="M0 0H126" stroke="{LFL}" stroke-width="3"/>'
        for k in range(1,6): o+=f'<path d="M{k*19} 0q8 -6 15 -15M{k*19} 0q8 6 15 15" fill="none" stroke="{LFL}" stroke-width="1.8"/>'
    return o+'</g>'
def flower(x,y,s=1,seed=1):
    r=random.Random(seed); o=f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><ellipse rx="25" ry="31" fill="#8fa35a" stroke="{LFD}" stroke-width="2"/>'
    for ring,(n,R) in enumerate([(15,27),(11,18),(6,9),(1,0)]):
        for k in range(n):
            a=2*math.pi*k/n+ring*.4; px,py=R*math.cos(a),R*1.2*math.sin(a)
            o+=f'<circle cx="{px:.1f}" cy="{py:.1f}" r="6.2" fill="{CR}" stroke="#c9bf94" stroke-width="1.2"/><circle cx="{px:.1f}" cy="{py:.1f}" r="1.9" fill="#e0a63c"/>'
    return o+'</g>'
ld=lambda a,b,c,d: f'<path d="M{a} {b}L{c} {d}" stroke="{NAVY}" stroke-width="3"/>'
def plant():
    W,H=1000,700; b=f'<rect width="{W}" height="{H}" fill="#fbf8ef"/><rect x="640" y="40" width="330" height="620" rx="18" fill="#f1ead6"/>'
    b+=f'<path d="M330 690C326 560 334 420 330 120" fill="none" stroke="{LFD}" stroke-width="19"/><path d="M330 690C326 560 334 420 330 120" fill="none" stroke="{ST}" stroke-width="14"/><path d="M326 690C322 560 330 420 326 120" fill="none" stroke="#b08f63" stroke-width="4"/>'
    for y,s,t in [(600,1.5,0),(440,1.35,1),(290,1.1,2),(165,.8,3)]:
        for d in (-1,1):
            a=-22 if d>0 else 202
            b+=f'<path d="M330 {y}q{d*46*s:.0f} {-34*s:.0f} {d*64*s:.0f} {-78*s:.0f}" fill="none" stroke="{ST}" stroke-width="4"/>'+flower(330+d*66*s,y-96*s,.62*s+.12,y+d)
            b+=leaf(330+d*8,y,a,s)
    b+=leaf(330,122,-62,.5)+leaf(330,122,-118,.5)+leaf(330,122,-90,.45)
    # insets
    b+=tx(805,84,'Stem, cut across',24,INK,700,'middle')+f'<path d="M752 118H858Q870 118 870 130V212Q870 224 858 224H752Q740 224 740 212V130Q740 118 752 118Z" fill="{ST}"/><rect x="756" y="134" width="98" height="74" rx="8" fill="#cdb78a"/><rect x="778" y="150" width="54" height="42" rx="6" fill="#ece2c4"/>'
    b+=tx(805,290,'Leaf surface',24,INK,700,'middle')+f'<path d="M680 410C730 392 770 420 805 404C850 388 890 414 930 400V450H680Z" fill="{LF}"/>'
    r=random.Random(3)
    for k in range(15):
        x=692+k*16; b+=f'<path d="M{x} {410}q{r.uniform(-4,8):.0f} -26 {r.uniform(2,14):.0f} -{r.uniform(40,62):.0f}" fill="none" stroke="#dfe6c9" stroke-width="3.4" stroke-linecap="round"/>'
        if k%3==1: b+=f'<path d="M{x+7} 408v-13" stroke="{LFD}" stroke-width="3"/><circle cx="{x+7}" cy="390" r="8" fill="#e0a63c" stroke="#fff" stroke-width="1.5"/>'
    b+=tx(805,516,'Flower head',24,INK,700,'middle')+flower(805,592,1.55,9)
    b+=ld(470,392,560,400)+num(1,584,402)+ld(338,520,180,660)+num(2,160,668)+ld(434,295,556,262)+num(3,580,256)+num(4,700,172)+num(5,706,344)+num(6,720,592)
    svg('fever-tea-plant.svg',W,H,'How to recognise wild fever tea','A flowering stem with opposite, toothed, strongly veined leaves and small round cream flower heads on stalks. Insets show the square stem, the hairy leaf surface with oil glands, and one flower head.',b)
def oils():
    W,H=1000,470; X=lambda p:330+p*6.1; b=f'<rect width="{W}" height="{H}" fill="#fbf8ef"/>'
    for p in range(0,101,20): b+=f'<path d="M{X(p):.0f} 40V392" stroke="#ddd5bb" stroke-width="2"/>'+tx(X(p),424,f'{p}%',22,'#5b665e',500,'middle')
    for i,(n,a,z) in enumerate([('Carvone',61,73),('Myrcenone',36,62),('Ipsdienone',42,61),('Piperitenone',32,48),('Linalool',65,None)]):
        y=76+i*68; b+=tx(310,y+8,n,26,INK,600,'end')
        if z: b+=f'<rect x="{X(a):.0f}" y="{y-17}" width="{(z-a)*6.1:.0f}" height="34" rx="9" fill="#4f7f3c"/>'+tx(X(z)+14,y+8,f'{a}–{z}%',24,INK,500)
        else: b+=f'<circle cx="{X(a):.0f}" cy="{y}" r="13" fill="#4f7f3c"/><path d="M{X(a)+18:.0f} {y}H{X(a)+66:.0f}m-12 -9l12 9l-12 9" fill="none" stroke="#4f7f3c" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'+tx(X(a)+82,y+8,'over 65%',24,INK,500)
    b+=tx(X(50),456,'share of the oil made up by the main compound',22,'#5b665e',500,'middle')
    svg('fever-tea-oils.svg',W,H,'Five kinds of oil in one species','Range of the main compound in each of five oil types: carvone 61 to 73 percent, myrcenone 36 to 62, ipsdienone 42 to 61, piperitenone 32 to 48, linalool over 65.',b)
def bush(x,y,s,seed):
    r=random.Random(seed); o=f'<g transform="translate({x} {y}) scale({s})">'
    for k in range(13):
        a=-90+(k-6)*10+r.uniform(-4,4); L=r.uniform(100,160); ex,ey=L*math.cos(math.radians(a)),L*math.sin(math.radians(a))
        o+=f'<path d="M0 0Q{ex*.35:.0f} {ey*.6:.0f} {ex:.0f} {ey:.0f}" fill="none" stroke="{ST}" stroke-width="4"/>'
        for t in (.45,.65,.85,1):
            for d in (-1,1): o+=f'<ellipse cx="{ex*t+d*9:.0f}" cy="{ey*t:.0f}" rx="13" ry="5.5" transform="rotate({d*-28} {ex*t+d*9:.0f} {ey*t:.0f})" fill="{r.choice([LF,LFD,LFL])}"/>'
        if k%2==0:
            for d in (-8,8): o+=f'<circle cx="{ex+d:.0f}" cy="{ey-8:.0f}" r="6.5" fill="{CR}" stroke="#c9bf94" stroke-width="1.3"/>'
    return o+'</g>'
def bfly(x,y,s,c,a=0): return f'<g transform="translate({x} {y}) rotate({a}) scale({s})"><path d="M0 0C-10 -26 -38 -30 -36 -8C-35 4 -14 6 0 2C-16 8 -26 22 -12 26C-4 27 0 14 0 4C0 14 4 27 12 26C26 22 16 8 0 2C14 6 35 4 36 -8C38 -30 10 -26 0 0Z" fill="{c}" stroke="#3a2c1c" stroke-width="2"/><path d="M0 -8V16" stroke="#2b2015" stroke-width="4" stroke-linecap="round"/></g>'
def place():
    W,H=1000,600; r=random.Random(4)
    b=f'<rect width="{W}" height="{H}" fill="url(#sky)"/><path d="M0 300C200 268 380 292 560 274C740 258 880 280 1000 266V600H0Z" fill="#c8cf9c"/><path d="M0 372C240 350 520 372 1000 350V600H0Z" fill="#c2b06e"/><path d="M0 600C170 520 300 470 420 372H520C470 470 420 540 370 600Z" fill="#c98f5e"/><path d="M90 600C240 520 360 460 450 372M250 600C350 530 430 460 490 372" fill="none" stroke="#a87046" stroke-width="6" opacity=".6"/>'
    b+='<path d="M760 410C770 330 800 268 836 262C872 268 900 330 918 410Z" fill="#a5764c"/><path d="M790 410C796 340 816 290 838 276C826 320 822 370 826 410Z" fill="#c4966a"/>'
    b+=reeds(r,0,330,404,60,18,48,['#a3924f','#b9a763','#8b7f45'])+reeds(r,560,1000,420,70,18,48,['#a3924f','#b9a763','#8b7f45'])
    b+=bush(215,470,1.0,2)+bush(600,500,1.35,5)+bush(890,412,.6,8)+bush(360,388,.5,3)
    b+=bfly(560,258,.72,'#e08a2c',-18)+bfly(690,300,.62,'#f0e7b6',22)+bfly(650,226,.5,'#3f78a8',8)
    b+=num(1,345,560)+num(2,722,420)+num(3,742,262)+num(4,954,318)
    svg('fever-tea-place.svg',W,H,'Where wild fever tea grows','A track through savanna with fever tea bushes on the disturbed edges and on a termite mound, and butterflies at the flowers.',b,sky(W,H))
def sun():
    W,H=1000,430; b=f'<rect width="{W}" height="{H}" fill="#fbf8ef"/>'
    def box(x,c): return f'<rect x="{x}" y="62" width="212" height="250" rx="20" fill="{c}"/>'
    for x,c in ((20,'#e9f0d6'),(269,'#f3dcd2'),(518,'#e6ead2'),(767,'#fbeec4')): b+=box(x,c)
    for x in (236,485,734): b+=f'<path d="M{x} 187h22m-9 -9l9 9l-9 9" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
    b+=leaf(62,214,-24,1.05)+leaf(70,232,8,.8)
    b+='<path d="M300 176C318 130 420 118 452 150C466 190 420 210 396 232C370 256 320 246 304 222C296 208 296 190 300 176Z" fill="#8f3f34"/><path d="M322 172C346 144 400 138 428 152" fill="none" stroke="#c9776a" stroke-width="8" stroke-linecap="round"/><path d="M392 228C404 262 430 262 428 236C426 222 408 216 392 228Z" fill="#7d9a3c"/><path d="M352 168l34 44M386 168l-34 44" stroke="#fff" stroke-width="7" stroke-linecap="round"/>'
    r=random.Random(7); b+='<path d="M534 158C580 142 620 172 714 154V222C660 238 600 208 534 226Z" fill="#c0584a"/>'
    for _ in range(26): b+=f'<circle cx="{r.uniform(546,704):.0f}" cy="{r.uniform(172,206):.0f}" r="7" fill="#5d8f3a" stroke="#fff" stroke-width="1.5"/>'
    b+='<circle cx="873" cy="122" r="27" fill="#f2b632"/>'+''.join(f'<path d="M{873+38*math.cos(a):.0f} {122+38*math.sin(a):.0f}L{873+52*math.cos(a):.0f} {122+52*math.sin(a):.0f}" stroke="#f2b632" stroke-width="6" stroke-linecap="round"/>' for a in [k*math.pi/4 for k in range(8)])
    b+='<path d="M788 214C830 200 916 200 958 214V282H788Z" fill="#f0c9ae"/><path d="M806 222q20 -16 40 0t40 0t40 0" fill="none" stroke="#c0452e" stroke-width="8" stroke-linecap="round"/><path d="M812 250q20 -14 40 0t40 0t40 0" fill="none" stroke="#c0452e" stroke-width="6" stroke-linecap="round"/>'
    for n,x,t in ((1,126,'Leaves eaten'),(2,375,'Bile held back'),(3,624,'Pigment in blood'),(4,873,'Skin burns')): b+=num(n,x,340)+tx(x,394,t,24,INK,600,'middle')
    svg('fever-tea-livestock.svg',W,H,'How Lippia poisoning makes the sun dangerous to livestock','Four steps: an animal eats the leaves, the liver holds back bile, a pigment made from chlorophyll builds up in the blood, and sunlight on pale skin then causes burns.',b)
plant();oils();place();sun()
