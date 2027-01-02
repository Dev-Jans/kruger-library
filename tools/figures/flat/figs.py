import random,math,os,sys
OUT='../../../assets/img/'
F='font-family="Inter,Segoe UI,Roboto,Helvetica,Arial,sans-serif"'
INK='#1d2620'; NAVY='#1c2b45'; CLAY='#a4492c'; GREEN='#1f4d3a'
DEFS='''<linearGradient id="skin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9a8a80"/><stop offset=".45" stop-color="#76675f"/><stop offset="1" stop-color="#4d423d"/></linearGradient>
<linearGradient id="far" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a4e48"/><stop offset="1" stop-color="#39312d"/></linearGradient>
<radialGradient id="pink" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#c98f80" stop-opacity=".75"/><stop offset="1" stop-color="#c98f80" stop-opacity="0"/></radialGradient>
<radialGradient id="hi" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff" stop-opacity=".38"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<radialGradient id="sh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#000" stop-opacity=".38"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
<filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="5"/></filter>'''
BODY='M38 132C46 78 120 42 232 44C300 45 342 58 384 70C398 72 410 72 424 72C436 60 458 60 468 76C492 86 516 92 534 92C542 82 560 82 568 94C588 102 600 124 598 150C597 172 584 186 560 190C530 196 500 192 470 194C448 197 432 208 420 226C414 246 414 276 412 300C413 312 408 320 396 320L356 320C346 320 343 313 345 304C348 288 344 272 336 262C292 280 222 282 176 262C172 276 176 292 174 304C175 314 170 320 160 320L120 320C110 320 107 313 109 304C113 280 100 256 76 236C46 212 30 176 38 132Z'
def hippo(x,y,s=1,flip=False,op=1,uid='b',eye='open',legs=True):
    t=f'translate({x} {y}) scale({-s if flip else s} {s})'
    o=f'<g transform="{t}" opacity="{op}">'
    o+='<path d="M300 250C306 276 300 296 296 308C296 318 290 320 280 320L246 320C238 320 236 312 240 302C248 280 240 262 236 250Z" fill="url(#far)"/><path d="M92 226C76 256 66 282 62 304C60 314 66 320 76 320L104 320C112 312 118 280 130 250Z" fill="url(#far)"/>'
    o+=f'<clipPath id="c{uid}"><path d="{BODY}"/></clipPath><path d="M40 118C26 124 22 146 28 168C32 160 38 150 44 140Z" fill="#4d423d"/>'
    o+='<path d="M404 74C396 56 402 42 414 42C424 44 428 58 424 74Z" fill="#6a5c55"/><path d="M409 68C405 56 409 48 414 49C419 51 420 60 418 69Z" fill="#b98575"/>'
    o+=f'<path d="{BODY}" fill="url(#skin)"/><g clip-path="url(#c{uid})">'
    o+='<ellipse cx="225" cy="62" rx="180" ry="36" fill="url(#hi)"/><ellipse cx="250" cy="276" rx="190" ry="52" fill="url(#sh)"/><ellipse cx="540" cy="176" rx="80" ry="36" fill="url(#pink)"/><ellipse cx="452" cy="188" rx="60" ry="30" fill="url(#pink)"/><ellipse cx="376" cy="252" rx="44" ry="40" fill="url(#pink)" opacity=".6"/><ellipse cx="395" cy="170" rx="30" ry="90" fill="url(#sh)" opacity=".6"/><ellipse cx="120" cy="170" rx="70" ry="80" fill="url(#hi)" opacity=".35"/>'
    o+='<g fill="none" stroke="#3a312d" stroke-opacity=".5" stroke-width="2.4" stroke-linecap="round"><path d="M390 78C378 110 378 150 396 196"/><path d="M374 76C360 112 362 160 382 206"/><path d="M406 84C398 112 398 140 410 176"/><path d="M344 262C352 240 352 216 344 192"/><path d="M176 262C166 242 164 222 170 200"/><path d="M350 300C368 306 392 306 410 300"/><path d="M114 300C132 306 156 306 172 300"/></g>'
    o+='<path d="M596 156C572 166 540 158 514 160C496 162 486 168 478 160" fill="none" stroke="#2c2421" stroke-width="3.4" stroke-linecap="round"/>'
    for i,(a,b) in enumerate([(528,112),(540,122),(552,114),(560,130),(534,134),(572,124),(548,142),(566,144)]): o+=f'<circle cx="{a}" cy="{b}" r="1.8" fill="#3a312d" opacity=".7"/>'
    o+='</g><g stroke="#2c2421" stroke-opacity=".45" stroke-width="1.6"><path d="M360 320v-7M374 320v-8M388 320v-7M124 320v-7M138 320v-8M152 320v-7"/></g>'
    o+='<ellipse cx="554" cy="92" rx="8" ry="4.6" fill="#241c19" transform="rotate(16 554 92)"/>'
    if eye=='open': o+='<ellipse cx="449" cy="79" rx="9" ry="7.4" fill="#2a211d"/><circle cx="451" cy="78" r="5.2" fill="#6e4a24"/><circle cx="452" cy="78" r="2.8" fill="#100c0a"/><circle cx="454" cy="76" r="1.5" fill="#fff"/><path d="M438 74C444 66 456 66 462 75" fill="none" stroke="#3a312d" stroke-width="2.6"/>'
    return o+'</g>'
def num(n,x,y,c=NAVY): return f'<circle cx="{x}" cy="{y}" r="22" fill="{c}" stroke="#fff" stroke-width="3.5"/><text x="{x}" y="{y+9}" {F} font-size="26" font-weight="700" fill="#fff" text-anchor="middle">{n}</text>'
def tx(x,y,s,sz=26,c=INK,w=600,a='start',halo=None):
    h=f' stroke="{halo}" stroke-width="6" stroke-linejoin="round" paint-order="stroke"' if halo else ''
    return f'<text x="{x}" y="{y}" {F} font-size="{sz}" font-weight="{w}" fill="{c}" text-anchor="{a}"{h}>{s}</text>'
def svg(n,w,h,title,desc,body,defs=''):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="t d"><title id="t">{title}</title><desc id="d">{desc}</desc><defs>{DEFS}{defs}<clipPath id="frame"><rect width="{w}" height="{h}" rx="14"/></clipPath></defs><g clip-path="url(#frame)">{body}</g></svg>'
    open(OUT+n,'w').write(s)
def reeds(rnd,x0,x1,y,n,hmin,hmax,cols):
    o=''
    for i in range(n):
        x=rnd.uniform(x0,x1);h=rnd.uniform(hmin,hmax);b=rnd.uniform(-22,22);c=rnd.choice(cols)
        o+=f'<path d="M{x-3:.0f} {y}Q{x+b*.3:.0f} {y-h*.6:.0f} {x+b:.0f} {y-h:.0f}Q{x+b*.3+4:.0f} {y-h*.55:.0f} {x+3:.0f} {y}Z" fill="{c}"/>'
        if rnd.random()<.28: o+=f'<ellipse cx="{x+b:.0f}" cy="{y-h:.0f}" rx="5" ry="17" fill="#b59a68" transform="rotate({b*.7:.0f} {x+b:.0f} {y-h:.0f})"/>'
    return o
def sky(w,h,a='#dcebf2',b='#fbf3e2'): return f'<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
WATER='<linearGradient id="wat" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fb0b4"/><stop offset=".35" stop-color="#4b8390"/><stop offset="1" stop-color="#1f4557"/></linearGradient>'
def rays(w,y,h,rnd,n=7):
    return ''.join(f'<path d="M{x} {y}l{40+k*6} 0l{-90} {h}l{-90} 0Z" fill="#fff" opacity=".055"/>' for k,x in enumerate([rnd.uniform(60,w) for _ in range(n)]))

# ---------- 1 call
def call():
    r=random.Random(4);W,H=1000,640;wl=300
    b=f'<rect width="{W}" height="{H}" fill="url(#sky)"/><path d="M0 232C120 206 250 222 380 206C540 188 700 214 1000 190V310H0Z" fill="#c3cfb0"/><path d="M0 262C180 240 360 258 560 244C740 234 860 250 1000 236V320H0Z" fill="#9db184"/>'
    b+=reeds(r,0,150,306,26,60,150,['#6f8a4c','#86a05c','#5b7640'])+reeds(r,820,1000,306,32,60,140,['#6f8a4c','#86a05c','#5b7640'])
    # above-water hippo then water overlay so the submerged part is tinted
    hp=hippo(40,176,1.12,uid='h1')
    b+=f'<rect y="{wl}" width="{W}" height="{H-wl}" fill="url(#wat)"/>'+rays(W,wl,H-wl,r)
    b+=hp
    b+=f'<rect y="{wl}" width="{W}" height="{H-wl}" fill="#2f6676" opacity=".42"/>'
    b+=f'<path d="M0 {H-62}C160 {H-84} 320 {H-52} 520 {H-66}C720 {H-82} 860 {H-54} 1000 {H-70}V{H}H0Z" fill="#8b7a55"/><path d="M0 {H-30}C200 {H-48} 420 {H-22} 640 {H-36}C800 {H-44} 900 {H-26} 1000 {H-34}V{H}H0Z" fill="#6d5d3e"/>'
    wave='M0 {y}'+''.join(f'q25 {(-5 if i%2 else 5)} 50 0' for i in range(20))
    b+=f'<path d="{wave.format(y=wl)}" fill="none" stroke="#fff" stroke-width="4" opacity=".85"/><path d="{wave.format(y=wl+10)}" fill="none" stroke="#dff0f0" stroke-width="2" opacity=".5"/>'
    # sound
    for i in range(5):
        R=56+i*36; b+=f'<path d="M{708+R*math.cos(math.radians(-72)):.0f} {282+R*math.sin(math.radians(-72)):.0f}A{R} {R} 0 0 1 {708+R*math.cos(math.radians(-4)):.0f} {282+R*math.sin(math.radians(-4)):.0f}" fill="none" stroke="{CLAY}" stroke-width="{7-i}" opacity="{1-i*.15}" stroke-linecap="round"/>'
        b+=f'<path d="M{690+R*math.cos(math.radians(8)):.0f} {372+R*math.sin(math.radians(8)):.0f}A{R} {R} 0 0 1 {690+R*math.cos(math.radians(74)):.0f} {372+R*math.sin(math.radians(74)):.0f}" fill="none" stroke="#ffe3a3" stroke-width="{7-i}" opacity="{1-i*.15}" stroke-linecap="round"/>'
    b+=num(1,590,206)+num(2,566,470)+num(3,884,150,CLAY)+num(4,872,478,'#8a6512')
    b+=tx(916,159,'air',28,CLAY,700)+tx(904,487,'water',28,'#fff',700)
    b+=f'<path d="M590 228V252" stroke="{NAVY}" stroke-width="3"/><path d="M566 448V396" stroke="#fff" stroke-width="3"/>'
    svg('hippo-call.svg',W,H,'How a hippo calls into air and water at once','Side view of a hippo at the surface with eyes, ears and nostrils above the water and mouth and throat below. Sound waves spread from it into the air and into the water.',b,sky(W,H)+WATER)

# ---------- 2 punting
def walk():
    r=random.Random(9);W,H=1000,560;fl=486
    b=f'<rect width="{W}" height="{H}" fill="url(#wat)"/>'+rays(W,0,H,r,9)
    b+=f'<path d="M0 {fl-6}C180 {fl-18} 380 {fl+2} 560 {fl-6}C740 {fl-14} 880 {fl} 1000 {fl-8}V{H}H0Z" fill="#a08c61"/><path d="M0 {fl+30}C200 {fl+16} 420 {fl+40} 640 {fl+26}C800 {fl+18} 900 {fl+36} 1000 {fl+28}V{H}H0Z" fill="#7d6b47"/>'
    for _ in range(36):
        x=r.uniform(0,W);y=r.uniform(fl+4,H-6);b+=f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(4,13):.0f}" ry="{r.uniform(3,7):.0f}" fill="{r.choice(["#6a5a3c","#b7a377","#8d7b55"])}"/>'
    s=.62
    b+=f'<ellipse cx="190" cy="{fl}" rx="150" ry="14" fill="#000" opacity=".25" filter="url(#soft)"/><ellipse cx="790" cy="{fl}" rx="150" ry="14" fill="#000" opacity=".25" filter="url(#soft)"/><ellipse cx="490" cy="{fl}" rx="120" ry="9" fill="#000" opacity=".14" filter="url(#soft)"/>'
    b+=hippo(10,fl-320*s,s,uid='w1')+hippo(308,fl-320*s-118,s,uid='w2')+hippo(610,fl-320*s,s,uid='w3')
    b+=f'<rect width="{W}" height="{H}" fill="#2f6676" opacity=".2"/>'
    for x,y in [(70,fl-6),(96,fl-14),(54,fl-20),(112,fl-2)]: b+=f'<circle cx="{x}" cy="{y}" r="{r.uniform(8,15):.0f}" fill="#cdbb8e" opacity=".5"/>'
    b+='<defs><marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#ffe3a3"/></marker></defs>'
    b+=f'<path d="M210 250C300 96 660 96 772 244" fill="none" stroke="#ffe3a3" stroke-width="5" stroke-dasharray="3 12" stroke-linecap="round" marker-end="url(#ar)"/>'
    b+=num(1,190,236)+num(2,490,86)+num(3,800,222)
    b+=f'<path d="M190 {H-28}H790M190 {H-38}v20M790 {H-38}v20" stroke="#fff" stroke-width="4"/>'+f'<rect x="318" y="{H-50}" width="344" height="42" rx="8" fill="{NAVY}"/>'+tx(490,H-20,'glide: 1.45 m on average',26,'#fff',700,'middle')
    svg('hippo-walk.svg',W,H,'How a hippo moves along the river bed','Three positions of one hippo under water: pushing off the bottom, gliding with no foot on the bottom, and landing again.',b,WATER)

# ---------- 3 dung
def fish(x,y,s,c='#d6c48f',dead=False):
    return f'<g transform="translate({x} {y}) scale({s} {-s if dead else s})" opacity="{.75 if dead else 1}"><path d="M0 0C14 -16 48 -18 70 -2L90 -15C86 -4 86 6 90 15L70 3C48 18 14 16 0 0Z" fill="{c}"/><path d="M26 -13C36 -24 50 -22 56 -11Z" fill="{c}" opacity=".8"/><path d="M8 3C26 12 48 12 66 2" stroke="#fff" stroke-opacity=".4" stroke-width="3" fill="none"/><circle cx="12" cy="-3" r="2.8" fill="#1b1b1b"/></g>'
def dung():
    r=random.Random(12);W,H=1000,900
    b=f'<rect width="{W}" height="{H}" fill="#f6f2e6"/>'
    # night panel
    b+=f'<g><rect width="{W}" height="372" fill="url(#night)"/>'
    for _ in range(70): b+=f'<circle cx="{r.uniform(0,W):.0f}" cy="{r.uniform(0,190):.0f}" r="{r.uniform(.8,2.3):.1f}" fill="#fff" opacity="{r.uniform(.4,.95):.2f}"/>'
    b+='<circle cx="872" cy="76" r="36" fill="#f5ecc9"/><circle cx="889" cy="67" r="33" fill="#1c2947"/><path d="M0 232C140 206 260 228 400 210C560 192 760 222 1000 200V372H0Z" fill="#22322f"/>'
    for x,s in [(90,1),(330,.7),(930,.9)]: b+=f'<g transform="translate({x} 232) scale({s})" fill="#16221f"><path d="M-5 0C-3 -40 -8 -60 0 -84L8 -84C6 -56 6 -30 8 0Z"/><path d="M-82 -84C-60 -116 -20 -122 6 -116C40 -126 74 -112 88 -86C40 -96 -30 -98 -82 -84Z"/></g>'
    b+='<path d="M0 302C200 284 420 306 640 290C800 282 920 296 1000 288V372H0Z" fill="#49663f"/>'
    for _ in range(330):
        x=r.uniform(0,W);y=r.uniform(304,372);h=r.uniform(6,15);b+=f'<path d="M{x:.0f} {y:.0f}l{r.uniform(-4,4):.0f} {-h:.0f}" stroke="{r.choice(["#6f9458","#86a867","#587a48"])}" stroke-width="2.4" stroke-linecap="round"/>'
    for x in list(range(4,150,9))+list(range(840,1000,9)):
        h=r.uniform(34,74);b+=f'<path d="M{x} 352q{r.uniform(-8,8):.0f} {-h*.6:.0f} {r.uniform(-14,14):.0f} {-h:.0f}" stroke="#7f8f55" stroke-width="3.2" fill="none" stroke-linecap="round"/>'
    b+='<ellipse cx="470" cy="352" rx="210" ry="13" fill="#000" opacity=".35" filter="url(#soft)"/>'+hippo(226,138,.67,uid='d1')+'</g>'
    b+=num(1,44,44)+tx(80,54,'Night: grass is eaten on land',28,'#fff',700)
    # two pools
    def pool(x,w,uid,g,hips,nfish,dead,nd):
        o=f'<clipPath id="p{uid}"><rect x="{x}" y="440" width="{w}" height="436" rx="14"/></clipPath><g clip-path="url(#p{uid})"><rect x="{x}" y="440" width="{w}" height="436" fill="#dfe9e4"/><rect x="{x}" y="532" width="{w}" height="344" fill="url(#{g})"/>'
        for i,(hx,hs,fl) in enumerate(hips):
            o+=f'<clipPath id="q{uid}{i}"><rect x="{x}" y="440" width="{w}" height="{92}"/></clipPath><g clip-path="url(#q{uid}{i})">'+hippo(hx,532-96*hs,hs,uid=f'{uid}{i}',flip=fl)+'</g>'
        for _ in range(nd):
            a=r.uniform(x+14,x+w-14);c=r.uniform(560,862);o+=f'<ellipse cx="{a:.0f}" cy="{c:.0f}" rx="{r.uniform(3,8):.0f}" ry="{r.uniform(3,6):.0f}" fill="{r.choice(["#6b5330","#8a6d40","#54401f"])}" opacity=".85"/>'
        for i in range(nfish):
            o+=fish(x+30+(i%3)*(w-90)/3+r.uniform(0,24),600+(i//3)*68+r.uniform(-14,14),r.uniform(.72,1.05),r.choice(['#d6c48f','#c9d3c0','#e0b887']))
        for i in range(dead): o+=fish(x+50+i*125,550+r.uniform(-4,6),.9,'#cfcabb',True)
        o+=f'<path d="M{x} 532'+''.join(f'q20 {(-4 if i%2 else 4)} 40 0' for i in range(13))+'" fill="none" stroke="#fff" stroke-width="3.5" opacity=".9"/></g>'
        return o
    b+=pool(20,470,'A','good',[(110,.52,False)],9,0,16)+pool(510,470,'B','bad',[(748,.42,False),(624,.42,False),(498,.42,False)],2,0,120)
    b+=num(2,56,420)+tx(90,430,'Few hippos: varied fish',27,INK,700)+num(3,546,420,CLAY)+tx(580,430,'Crowded pool: little oxygen',27,INK,700)
    svg('hippo-dung.svg',W,H,'One supply of dung, two outcomes','Top: a hippo grazing at night. Lower left: a pool with one hippo, many fish and little dung. Lower right: a brown pool crowded with hippos, full of dung, with only two fish.',b,'<linearGradient id="night" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#141d38"/><stop offset="1" stop-color="#3a4a66"/></linearGradient><linearGradient id="good" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8cc0bf"/><stop offset="1" stop-color="#2d6475"/></linearGradient><linearGradient id="bad" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8d8453"/><stop offset="1" stop-color="#3b2f1f"/></linearGradient>')

# ---------- 4 counts
def counts():
    W,H=1000,560;x0,x1,y0,y1=96,970,470,96
    X=lambda yr:x0+(yr-1980)/(2020-1980)*(x1-x0);Y=lambda v:y0-v/8000*(y0-y1)
    b=f'<rect width="{W}" height="{H}" fill="#fcfcfb"/>'
    for a,c,l in [(1982,1984,'1982/83'),(1991,1993,'1991/92'),(2015,2017,'2015/16')]:
        b+=f'<rect x="{X(a):.0f}" y="{y1-36}" width="{X(c)-X(a):.0f}" height="{y0-y1+36}" fill="#f3e3c4"/>'
    b+=f'<rect x="{x0}" y="18" width="26" height="22" fill="#f3e3c4"/>'+tx(x0+36,38,'drought years',24,'#52514e',500)
    for v in (0,2000,4000,6000,8000): b+=f'<path d="M{x0} {Y(v):.0f}H{x1}" stroke="{"#8b8a84" if v==0 else "#e1e0d9"}" stroke-width="{2 if v==0 else 1.4}"/>'+tx(x0-12,Y(v)+8,f'{v:,}',22,'#696862',500,'end')
    for yr in (1980,1990,2000,2010,2020): b+=tx(min(X(yr),x1-28),y0+36,str(yr),24,'#52514e',500,'middle')
    for yr,v,a,dx in [(1986,2510,'middle',0),(2008,3100,'middle',0),(2015,7270,'end',10),(2017,3986,'start',-8)]:
        x=X(yr);y=Y(v);b+=f'<path d="M{x-12:.0f} {y0}V{y+5:.0f}a5 5 0 0 1 5 -5h14a5 5 0 0 1 5 5V{y0}Z" fill="#2f6f55" stroke="#fcfcfb" stroke-width="2"/>'+tx(x+dx,y-14,f'{v:,}',28,INK,700,a,'#fcfcfb')
    b+=tx((x0+x1)/2,y0+76,'Hippos counted or estimated, by year',24,'#52514e',500,'middle')
    svg('hippo-counts.svg',W,H,'Hippos counted in Kruger National Park','Columns: 2,510 in 1986, 3,100 in 2008, 7,270 in 2015 and about 3,986 at the end of 2017. Drought years 1982/83, 1991/92 and 2015/16 are shaded.',b)

# ---------- 5 origins
def origins():
    W,H=1000,620;x0,x1=70,950;X=lambda ma:x1-ma/50*(x1-x0)
    b=f'<rect width="{W}" height="{H}" fill="#fbf8ef"/>'
    for a,c,l,f in [(50,33.9,'Eocene','#efe3c2'),(33.9,23,'Oligocene','#e9ecd2'),(23,5.3,'Miocene','#dcebdd'),(5.3,0,'','#d3e4ea')]:
        b+=f'<rect x="{X(a):.0f}" y="0" width="{X(c)-X(a):.0f}" height="520" fill="{f}"/>'+(tx((X(a)+X(c))/2,42,l,24,'#5b665e',600,'middle') if l else '')
    b+=f'<path d="M{x0} 520H{x1}" stroke="#5b665e" stroke-width="2"/>'
    for m in (50,40,30,20,10,0): b+=f'<path d="M{X(m):.0f} 520v10" stroke="#5b665e" stroke-width="2"/>'+tx(X(m),558,'now' if m==0 else str(m),24,'#5b665e',500,'middle')
    b+=tx((x0+x1)/2,600,'millions of years ago',24,'#5b665e',500,'middle')
    b+=f'<path d="M{x0-70} 300C{X(49):.0f} 300 {X(48):.0f} 296 {X(46):.0f} 250C{X(44):.0f} 190 {X(42):.0f} 168 {X(38):.0f} 166" fill="none" stroke="#9aa79d" stroke-width="9" stroke-dasharray="2 17" stroke-linecap="round"/><path d="M{X(38):.0f} 166H{X(1.2):.0f}" fill="none" stroke="#3f7c99" stroke-width="12" stroke-linecap="round"/>'
    b+=f'<path d="M{x0-70} 300C{X(47):.0f} 300 {X(44):.0f} 340 {X(36):.0f} 360" fill="none" stroke="#9aa79d" stroke-width="9" stroke-dasharray="2 17" stroke-linecap="round"/><path d="M{X(36):.0f} 360C{X(30):.0f} 372 {X(20):.0f} 372 {X(6):.0f} 372" fill="none" stroke="#a4492c" stroke-width="12" stroke-linecap="round"/>'
    b+='<g transform="translate(720 92) scale(.86)"><path d="M0 46C20 10 96 -4 168 14C196 20 214 34 232 30C240 18 254 10 268 10C262 24 262 34 272 48C256 50 242 46 230 42C206 62 150 74 92 70C48 68 10 62 0 46Z" fill="#46606f"/><path d="M4 50C40 66 120 74 196 54C150 76 60 78 4 50Z" fill="#c9d3d6"/><path d="M92 66C96 84 112 94 128 94C124 82 120 74 118 66Z" fill="#35505f"/><circle cx="40" cy="40" r="3.4" fill="#14202a"/></g>'
    b+=hippo(712,312,.4,uid='o1')
    def mk(ma,y,n): return f'<circle cx="{X(ma):.0f}" cy="{y}" r="13" fill="#fbf8ef" stroke="#a4492c" stroke-width="6"/>'+num(n,X(ma),y+62,CLAY)+f'<path d="M{X(ma):.0f} {y+15}v24" stroke="{CLAY}" stroke-width="3"/>'
    b+=num(1,X(44),300-4)+mk(28,370,3)+mk(17.5,372,4)+num(2,X(36),296,CLAY)+f'<path d="M{X(36):.0f} 318v30" stroke="{CLAY}" stroke-width="3"/>'
    b+=tx(X(33),136,'whales and dolphins',26,'#27566f',700)+tx(X(13),470,'hippos',26,CLAY,700)
    svg('hippo-origins.svg',W,H,'Where hippos come from','A branching timeline over the last 50 million years. One branch leads to whales and dolphins. The other leads through African fossils about 28 and 17.5 million years old to the living hippo.',b)

# ---------- 6 distance
def reach():
    r=random.Random(3);W,H=1000,470;x0,x1=150,950;X=lambda k:x0+k/5*(x1-x0);gy=300
    b=f'<rect width="{W}" height="{H}" fill="url(#night2)"/>'
    for _ in range(60): b+=f'<circle cx="{r.uniform(0,W):.0f}" cy="{r.uniform(0,150):.0f}" r="{r.uniform(.8,2.2):.1f}" fill="#fff" opacity="{r.uniform(.4,.9):.2f}"/>'
    b+=f'<path d="M0 214C200 196 420 218 620 204C800 194 900 212 1000 200V{H}H0Z" fill="#22322f"/><path d="M{x0-22} {gy}H1000V{H}H0V{gy+44}C60 {gy+44} 110 {gy+34} {x0-22} {gy}Z" fill="#4b6641"/><path d="M0 {gy+16}H{x0-30}C110 {gy+40} 60 {gy+52} 0 {gy+52}Z" fill="#3f7c8b"/><path d="M0 {gy+17}H{x0-32}" stroke="#d8ecee" stroke-width="3"/>'
    for _ in range(260):
        x=r.uniform(x0-10,W);y=r.uniform(gy+4,gy+40);d=(x-x0)/(x1-x0);h=r.uniform(4,7)+max(0,d)*26*r.uniform(.5,1);b+=f'<path d="M{x:.0f} {y:.0f}l{r.uniform(-4,4):.0f} {-h:.0f}" stroke="{r.choice(["#7c9a5c","#8fae6c","#678751"])}" stroke-width="2.4" stroke-linecap="round"/>'
    b+=f'<rect y="{gy+50}" width="{W}" height="{H-gy-50}" fill="#f6f2e6"/>'
    b+=f'<path d="M{x0} {gy+78}H{x1}" stroke="{INK}" stroke-width="3"/>'+''.join(f'<path d="M{X(k):.0f} {gy+70}v16" stroke="{INK}" stroke-width="3"/>'+tx(X(k),gy+116,str(k),24,'#52514e',600,'middle') for k in range(6))+tx((x0+x1)/2,gy+152,'km from the river',24,'#52514e',500,'middle')+tx(64,gy+92,'river',24,'#27566f',700,'middle')
    for k,n,s,o in [(4.7,3,.25,.8),(1.9,2,.3,.9),(.5,1,.34,1)]:
        x=X(k);b+=hippo(x-310*s,gy+18-320*s,s,uid=f'r{n}',op=1)+f'<path d="M{x:.0f} {gy+26}v44" stroke="#f0c46a" stroke-width="5"/>'+num(n,x,gy-136 if n!=3 else gy-120,'#8a6512')
    svg('hippo-reach.svg',W,H,'How far hippos walk from the river at night','Distances from the river: 0.5 km on average, 1.9 km for the average farthest point, and 4.7 km for the record.',b,'<linearGradient id="night2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#141d38"/><stop offset=".6" stop-color="#3a4a66"/></linearGradient>')
call();walk();dung();counts();origins();reach()
