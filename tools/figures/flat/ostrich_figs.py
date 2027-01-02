import random,math
src=open('figs.py').read(); exec(src[:src.index('# ---------- 1 call')])
DK='#1d1b1c'
def ln(x1,y1,x2,y2): return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{NAVY}" stroke-width="3.5"/>'
def plumes(rnd,n,cx,cy,rx,ry,cols,L=46,a0=0,a1=360,dr=35):
    o=''
    for _ in range(n):
        t=rnd.uniform(0,6.283); q=math.sqrt(rnd.random()); x=cx+rx*q*math.cos(t); y=cy+ry*q*math.sin(t); l=rnd.uniform(.6,1.2)*L
        o+=f'<path d="M{x:.0f} {y:.0f}q{-l*.5:.0f} {rnd.uniform(-4,8):.0f} {-l:.0f} {rnd.uniform(6,dr):.0f}" fill="none" stroke="{rnd.choice(cols)}" stroke-width="{rnd.uniform(2,4.5):.1f}" stroke-linecap="round" opacity=".75"/>'
    return o
def head(x,y,s,skin,sk2,bill,closed=False,rot=0):
    o=f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-30 14C-36 -14 -16 -32 8 -30C26 -28 36 -18 42 -8L84 2C88 6 86 10 80 11L40 16C24 26 -14 32 -30 14Z" fill="{skin}" stroke="{DK}" stroke-width="2.5"/><path d="M40 -8L84 2C88 6 86 10 80 11L40 15C36 8 36 0 40 -8Z" fill="{bill}"/><path d="M34 10L80 8" stroke="{DK}" stroke-width="2"/>'
    o+=''.join(f'<path d="M{-26+i*7} {-20-7*math.sin((i+1)/8*3.14):.0f}l{-3+i*.6:.1f} -9" stroke="{sk2}" stroke-width="2"/>' for i in range(8))
    o+='<path d="M-2 -6C6 0 18 0 24 -6" fill="none" stroke="#1d1b1c" stroke-width="3.5"/>' if closed else '<ellipse cx="11" cy="-7" rx="13" ry="11.5" fill="#f4ead2"/><circle cx="11" cy="-7" r="10" fill="#4a2e18"/><circle cx="12" cy="-7" r="6.5" fill="#0c0b0b"/><circle cx="15" cy="-10" r="2.6" fill="#fff"/><path d="M-4 -15C4 -23 20 -22 27 -13" fill="none" stroke="#1d1b1c" stroke-width="3"/>'
    return o+'</g>'
def leg(hx,hy,kx,ky,ax,ay,fx,fy,c,c2,far=False):
    # hip, hidden knee region -> ankle -> foot
    o=f'<path d="M{hx-44} {hy}C{hx-44} {hy+60} {kx-20} {ky-30} {ax-11} {ay-6}L{ax+13} {ay-4}C{kx+34} {ky-20} {hx+56} {hy+50} {hx+50} {hy}Z" fill="{c}" stroke="{DK}" stroke-width="2.5"/>'
    o+=f'<path d="M{ax} {ay}L{fx} {fy-12}" stroke="{DK}" stroke-width="21" stroke-linecap="round"/><path d="M{ax} {ay}L{fx} {fy-12}" stroke="{c}" stroke-width="16" stroke-linecap="round"/><path d="M{ax+4} {ay+6}L{fx+4} {fy-20}" stroke="{c2}" stroke-width="5" stroke-dasharray="6 4"/>'
    o+=f'<ellipse cx="{ax}" cy="{ay}" rx="15" ry="17" fill="{c}" stroke="{DK}" stroke-width="2.5"/>'
    o+=f'<path d="M{fx-10} {fy-16}C{fx+10} {fy-20} {fx+40} {fy-10} {fx+56} {fy}C{fx+50} {fy+7} {fx+6} {fy+7} {fx-12} {fy+2}Z" fill="{c}" stroke="{DK}" stroke-width="2.5"/><path d="M{fx+46} {fy-6}l20 6l-18 3Z" fill="#3a3330"/><path d="M{fx-6} {fy-4}C{fx+8} {fy-2} {fx+22} {fy+6} {fx+30} {fy+12}C{fx+16} {fy+16} {fx} {fy+10} {fx-10} {fy+4}Z" fill="{c2}" stroke="{DK}" stroke-width="2"/>'
    return o
def bird(x,y,s,male,seed):
    r=random.Random(seed)
    if male: body,hi,lo,skin,sk2,legc,leg2,bill='#211e20','#4a454a','#0f0d0e','#c9a79b','#6a5048','#c89a8c','#c0573f','#c0573f'
    else: body,hi,lo,skin,sk2,legc,leg2,bill='#7d6b58','#a39078','#54463a','#b9a48f','#5f5043','#a8937f','#84705d','#a08a72'
    o=f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="388" rx="190" ry="15" fill="#5b4e2c" opacity=".3"/>'
    o+=leg(-20,70,30,170,-34,232,-4,380,legc,leg2)+leg(40,70,70,170,62,226,84,386,legc,leg2)
    tail=['#fff','#f2ece0','#e2d9c8'] if male else ['#b5a48f','#9a8871','#cbbca6']
    o+=plumes(r,46,-168,6,34,44,tail,L=62,dr=46)
    o+=f'<path d="M-182 -6C-176 -74 -96 -112 -6 -108C66 -106 122 -84 140 -44C152 -6 128 62 70 92C10 116 -84 112 -134 78C-168 54 -186 26 -182 -6Z" fill="{body}" stroke="{DK}" stroke-width="3"/>'
    o+=f'<path d="M-160 30C-120 92 40 116 124 20C110 76 50 104 -10 104C-80 106 -140 82 -160 30Z" fill="{lo}" opacity=".55"/>'
    o+=plumes(r,90,-20,-10,118,80,[hi,lo,hi],L=40,dr=26)
    wing=['#fff','#f6f0e6','#ddd3c2'] if male else ['#c4b49e','#a8967f','#8f7d68']
    o+=f'<path d="M70 -52C10 -76 -80 -58 -128 -4C-92 26 -10 34 46 8C72 -6 84 -34 70 -52Z" fill="{body}" stroke="{hi}" stroke-width="2.5"/>'+plumes(r,26,-20,-22,70,22,[hi,lo],L=34,dr=20)+plumes(r,44,-96,14,44,16,wing,L=58,dr=44)
    o+=f'<path d="M104 -66C142 -118 124 -190 132 -262C134 -296 140 -322 152 -340L180 -330C172 -300 170 -262 172 -222C176 -150 184 -80 138 -18Z" fill="{DK}"/><path d="M106 -62C145 -116 128 -190 135.500 -262C138 -294 143 -318 154 -336L176.500 -328C169 -300 167 -262 169 -222C173 -152 180 -82 136 -22Z" fill="{skin}"/><path d="M152 -330C141 -290 142 -230 144 -180C146 -130 140 -100 120 -64" fill="none" stroke="#fff" stroke-width="7" opacity=".28"/>'
    o+=''.join(f'<path d="M{r.uniform(136,168):.0f} {-310+i*9:.0f}l-5 6" stroke="{sk2}" stroke-width="1.6" opacity=".6"/>' for i in range(26))
    o+=f'<path d="M96 -70C120 -92 158 -84 172 -62C168 -30 150 -8 132 -4Z" fill="{body}"/>'+plumes(r,24,134,-50,24,26,[hi,lo],L=24,dr=20)
    return o+head(166,-350,1,skin,sk2,bill)+'</g>'
def fig_body():
    W,H=1000,720; r=random.Random(4)
    b=f'<rect width="{W}" height="{H}" fill="url(#sky)"/><path d="M0 430C180 404 360 424 560 408C740 396 880 414 1000 402V720H0Z" fill="#d3c795"/><path d="M0 520C220 494 420 514 640 500C800 492 900 506 1000 498V720H0Z" fill="#b9a869"/>'
    def t(x,y,s): return f'<g transform="translate({x} {y}) scale({s})"><path d="M-5 0C-3 -40 -10 -70 -28 -96M0 0C4 -44 12 -74 36 -98" fill="none" stroke="#6b5a42" stroke-width="8" stroke-linecap="round"/><path d="M-110 -92C-96 -124 -40 -138 4 -136C56 -138 104 -122 116 -94C70 -104 -66 -104 -110 -92Z" fill="#7f8f5a"/></g>'
    b+=t(520,418,.8)+t(930,404,.6)+t(60,426,.5)
    b+=bird(720,352,.82,False,7)+bird(300,312,1,True,3)
    b+=reeds(r,0,1000,716,110,12,46,['#8f7c3f','#a8934e','#cbb873'])
    b+=ln(480,-46+4,0,0)[:0]
    b+=ln(484,-40,0,0)[:0]
    # labels
    b+=ln(486,-46,486,-46)[:0]
    return W,H,b
def shift(b,dy): return f'<g transform="translate(0 {dy})">{b}</g>'
def body_fig():
    W,H,b=fig_body()
    H=720
    # the male is 0.9 tall so that its head fits
    r=random.Random(4)
    i=b.index('<g transform="translate(720 352)'); j=b.index('<path d="M',b.rindex('</g></g>')) if '</g></g>' in b else len(b)
    b=b[:i]+bird(735,378,.76,False,7)+bird(290,352,.86,True,3)+reeds(r,0,1000,718,110,12,42,['#8f7c3f','#a8934e','#cbb873'])
    b+=ln(446,40,540,40)+num(1,562,40)+ln(424,190,520,190)+num(2,544,190)+ln(190,372,72,300)+num(3,54,288)
    b+=ln(262,478,110,520)+num(4,88,526)+ln(252,552,140,606)+num(5,118,616)+ln(392,690,470,660)+num(6,490,650)+ln(800,350,920,300)+num(7,940,290)
    svg('ostrich-body.svg',W,H,'Male and female ostrich','Side view of a black male with white wing and tail plumes and a smaller-drawn grey-brown female, in short dry grass.',b,sky(W,H))
def foot():
    W,H=1000,600; b=f'<rect width="{W}" height="{H}" fill="#f6efe0"/><path d="M0 470H1000V600H0Z" fill="#c9b27a"/><path d="M0 470H1000" stroke="#8f7c3f" stroke-width="4"/>'
    r=random.Random(3); b+=''.join(f'<circle cx="{r.uniform(0,1000):.0f}" cy="{r.uniform(486,596):.0f}" r="{r.uniform(1.5,4):.1f}" fill="#a48c52"/>' for _ in range(130))
    S='#c79a86'; S2='#a87766'; BN='#f6eedb'; TN='#d9482f'
    def limb(A,M,T,claw,small,stretch):
        ax,ay=A; mx,my=M; tx_,ty=T
        o=f'<path d="M{ax-30} {ay-150}L{ax} {ay}L{mx} {my}" fill="none" stroke="{DK}" stroke-width="66" stroke-linejoin="round" stroke-linecap="round"/><path d="M{ax-30} {ay-150}L{ax} {ay}L{mx} {my}" fill="none" stroke="{S}" stroke-width="59" stroke-linejoin="round" stroke-linecap="round"/>'
        o+=f'<path d="M{mx} {my}L{tx_} {ty}" stroke="{DK}" stroke-width="62" stroke-linecap="round"/><path d="M{mx} {my}L{tx_} {ty}" stroke="{S}" stroke-width="55" stroke-linecap="round"/>'
        # bones
        o+=f'<path d="M{ax-26} {ay-150}L{ax} {ay-4}M{ax+2} {ay+6}L{mx} {my-6}" stroke="#b7a587" stroke-width="23" stroke-linecap="round"/><path d="M{ax-26} {ay-150}L{ax} {ay-4}M{ax+2} {ay+6}L{mx} {my-6}" stroke="{BN}" stroke-width="18" stroke-linecap="round"/>'
        for k in range(3):
            u,v=.12+k*.3,.34+k*.3; o+=f'<path d="M{mx+(tx_-mx)*u:.0f} {my+(ty-my)*u:.0f}L{mx+(tx_-mx)*v:.0f} {my+(ty-my)*v:.0f}" stroke="{BN}" stroke-width="17" stroke-linecap="round"/>'
        o+=f'<path d="{claw}" fill="#3a3330" stroke="{DK}" stroke-width="2"/><path d="{small}" fill="{S2}" stroke="{DK}" stroke-width="3"/>'
        o+=f'<path d="{stretch}" fill="none" stroke="#fff" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/><path d="{stretch}" fill="none" stroke="{TN}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
        return o
    b+=limb((170,190),(232,392),(374,440),'M396 418L446 462L388 466Z','M232 424C262 424 290 440 306 462C280 474 244 470 222 452Z','M118 40L146 196C166 300 184 372 212 420C262 448 320 462 378 462')
    b+=limb((600,180),(716,340),(830,418),'M846 394L902 470L832 446Z','M716 372C744 376 762 396 770 424C746 426 718 408 704 392Z','M546 32L572 190C608 262 650 326 694 372C740 402 786 430 826 446')
    b+=f'<path d="M300 210V330M300 330l-16 -24M300 330l16 -24" fill="none" stroke="{NAVY}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'+f'<path d="M790 280L862 190M862 190l-30 9M862 190l-4 31" fill="none" stroke="{NAVY}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
    b+=f'<path d="M500 30V560" stroke="#cbbd95" stroke-width="3" stroke-dasharray="8 10"/>'
    b+=tx(330,60,'Landing',30,INK,700)+tx(330,92,'tendon stretched',23,'#5b665e',500)+tx(700,60,'Pushing off',30,INK,700)+tx(700,92,'tendon springs back',23,'#5b665e',500)
    b+=ln(176,190,236,150)+num(1,254,138)+ln(166,300,80,330)+num(2,58,338)+ln(232,392,120,430)+num(3,98,438)+ln(330,426,384,352)+num(4,396,334)+ln(262,452,240,530)+num(5,234,548)+ln(424,458,450,524)+num(6,456,542)
    svg('ostrich-foot.svg',W,H,'The spring in an ostrich foot','Two views of a foot with bones and a red tendon. On landing the tendon is stretched as weight presses down. At push-off it springs back and the claw digs in.',b)
def sitting(x,y,s,rem,seed):
    r=random.Random(seed); skin,sk2='#b9a48f','#5f5043'
    o=f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="62" rx="210" ry="16" fill="#1b2130" opacity=".35"/>'
    neck='M110 -20C150 -70 138 -150 142 -230' if not rem else 'M108 -16C150 -72 196 -96 232 -62C252 -42 262 -14 268 12'
    o+=f'<path d="{neck}" fill="none" stroke="{DK}" stroke-width="36" stroke-linecap="round"/><path d="{neck}" fill="none" stroke="{skin}" stroke-width="30" stroke-linecap="round"/>'
    o+=plumes(r,36,-170,14,30,30,['#b5a48f','#9a8871','#cbbca6'],L=52,dr=40)
    o+=f'<path d="M-186 24C-180 -46 -100 -92 -6 -88C72 -84 130 -58 140 -10C146 34 100 62 20 64C-80 66 -184 66 -186 24Z" fill="#7d6b58" stroke="{DK}" stroke-width="3"/>'+plumes(r,110,-20,-10,124,58,['#a39078','#54463a','#8d7a65'],L=40,dr=22)
    o+='<path d="M40 60C80 50 130 54 168 62L150 70H40Z" fill="#a8937f" stroke="#1d1b1c" stroke-width="2.5"/>'
    o+=head(140,-246,.95,skin,sk2,'#a08a72') if not rem else head(276,30,.95,skin,sk2,'#a08a72',True,62)
    return o+'</g>'
def sleep():
    W,H=1000,620; r=random.Random(6)
    b=f'<rect width="{W}" height="{H}" fill="url(#nite)"/>'+''.join(f'<circle cx="{r.uniform(0,1000):.0f}" cy="{r.uniform(8,190):.0f}" r="{r.uniform(.8,2.2):.1f}" fill="#fff" opacity="{r.uniform(.4,.95):.2f}"/>' for _ in range(90))
    b+='<path d="M0 262C200 240 420 256 620 244C800 236 900 248 1000 240V420H0Z" fill="#39465a"/><path d="M0 334C240 318 480 332 700 322C840 316 920 324 1000 320V420H0Z" fill="#5a5a4c"/>'
    b+=sitting(220,322,.86,False,5)+sitting(660,322,.86,True,9)+reeds(r,0,1000,402,70,10,26,['#77714f','#8a8259','#68634a'])
    b+=ln(372,150,430,150)+num(1,452,150)+ln(908,338,944,290)+num(2,952,270)
    b+=f'<rect y="398" width="{W}" height="222" fill="#fbf8ef"/>'
    A,SW,RM='#e0a63c','#3c6ea8','#8c3f74'
    def bar(y,lab,parts):
        o=tx(40,y+33,lab,25,INK,700); x=150; w=810
        for v,c in parts:
            ww=w*v/100; o+=f'<rect x="{x:.1f}" y="{y}" width="{max(ww-3,2):.1f}" height="48" rx="5" fill="{c}"/>'
            if v>8: o+=tx(x+ww/2,y+33,f'{v:.0f}%',24,INK if c==A else '#fff',700,'middle')
            x+=ww
        return o
    b+=bar(420,'Day',[(88.6,A),(9.5,SW),(1.9,RM)])+bar(486,'Night',[(13.8,A),(62.2,SW),(24.0,RM)])
    for x,c,l in [(150,A,'awake'),(330,SW,'slow-wave sleep'),(620,RM,'REM sleep')]: b+=f'<rect x="{x}" y="562" width="26" height="26" rx="5" fill="{c}"/>'+tx(x+38,584,l,23,INK,500)
    svg('ostrich-sleep.svg',W,H,'Two kinds of ostrich sleep','Two sitting ostriches at night: one with neck upright and eyes open, one with neck drooping and eyes closed. Bars show the share of day and night spent awake, in slow-wave sleep and in REM sleep.',b,'<linearGradient id="nite" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#141c33"/><stop offset=".7" stop-color="#4a5876"/></linearGradient>')
def nest():
    W,H=1000,640; r=random.Random(12)
    b=f'<rect width="{W}" height="{H}" fill="#cdb684"/>'+''.join(f'<circle cx="{r.uniform(0,1000):.0f}" cy="{r.uniform(0,640):.0f}" r="{r.uniform(1,4):.1f}" fill="{r.choice(["#b29a63","#e0cda0","#a58d58"])}"/>' for _ in range(520))
    b+='<ellipse cx="430" cy="320" rx="288" ry="252" fill="#b99f68"/><ellipse cx="430" cy="324" rx="262" ry="228" fill="#a88e58"/><ellipse cx="430" cy="330" rx="232" ry="200" fill="#98804d"/>'
    def egg(x,y,c,rot): return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot:.0f})"><ellipse cx="4" cy="7" rx="37" ry="31" fill="#4b3d20" opacity=".35"/><ellipse rx="37" ry="31" fill="{c}" stroke="#3a3330" stroke-width="2.5"/><ellipse cx="-11" cy="-10" rx="13" ry="8" fill="#fff" opacity=".4"/></g>'
    pos=[]
    for n,R in [(1,0),(6,78),(13,154)]:
        for k in range(n): a=k/n*6.283+R*.01; pos.append((430+R*1.12*math.cos(a),330+R*.98*math.sin(a)))
    both={0,1,3,5,9,14}
    for i,(x,y) in enumerate(pos): b+=egg(x,y,'#2f5d86' if i in both else '#f0c987',r.uniform(-40,40))
    for a in (20,62,118,165,214,262,318): 
        t=math.radians(a); b+=egg(430+352*math.cos(t) if math.cos(t)<.5 else 430+326*math.cos(t),322+268*math.sin(t),'#d9d2c4',r.uniform(-40,40))
    b+=reeds(r,0,1000,636,60,20,60,['#8f7c3f','#a8934e','#7d6c35'])
    b+=f'<rect x="776" y="150" width="204" height="330" rx="12" fill="#fbf8ef" opacity=".94"/>'
    b+=egg(820,196,'#2f5d86',0)+tx(868,190,'young of',21,INK,600)+tx(868,216,'both',21,INK,600)+egg(820,300,'#f0c987',0)+tx(868,294,'another',21,INK,600)+tx(868,320,'parent',21,INK,600)+egg(820,404,'#d9d2c4',0)+tx(868,398,'rolled',21,INK,600)+tx(868,424,'out',21,INK,600)
    b+=num(1,430,330)+ln(118,160,70,90)+num(2,58,70)
    svg('ostrich-nest.svg',W,H,'A communal ostrich nest from above','Twenty eggs in the middle of a scrape, six of them dark for the young of both the main pair and fourteen pale for eggs with another parent, with seven grey surplus eggs lying around the edge.',b)
body_fig(); foot(); sleep(); nest()
