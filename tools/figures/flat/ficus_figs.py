import math,random
src=open('figs.py').read(); exec(src[:src.index('# ---------- 1 call')])
CR='#fbf8ef'; GY='#5b665e'
ld=lambda a,b,c,d: f'<path d="M{a} {b}L{c} {d}" stroke="{NAVY}" stroke-width="3"/>'
# ---------- fig and wasp
def wasp(x,y,a,s=1,wings=True,c='#2b2118'):
    o=f'<g transform="translate({x} {y}) rotate({a}) scale({s})">'
    if wings: o+='<ellipse cx="-16" cy="-15" rx="24" ry="9" transform="rotate(24 -16 -15)" fill="#dfe9ee" stroke="#7c8b92" stroke-width="1.5" opacity=".9"/><ellipse cx="-16" cy="15" rx="24" ry="9" transform="rotate(-24 -16 15)" fill="#dfe9ee" stroke="#7c8b92" stroke-width="1.5" opacity=".9"/>'
    return o+f'<ellipse cx="-17" cy="0" rx="14" ry="7.5" fill="{c}"/><ellipse cx="2" cy="0" rx="9" ry="7" fill="{c}"/><circle cx="15" cy="0" r="6.5" fill="{c}"/><path d="M19 -4L28 -12M19 4L28 12M-31 0L-44 0" stroke="{c}" stroke-width="2"/></g>'
def figcut(cx,cy,R,stage):
    rind={1:'#8fae57',2:'#8fae57',3:'#a9a552',4:'#c9633a'}[stage]; inn={1:'#f1efd2',2:'#f1efd2',3:'#f0dfc0',4:'#f3cfae'}[stage]
    # ostiole at the bottom
    o=f'<path d="M{cx-9} {cy-R-26}h18v32h-18Z" fill="#7a6248" stroke="#4f3e2c" stroke-width="2"/>'
    o+=f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{rind}" stroke="#4f5a2c" stroke-width="3"/><circle cx="{cx}" cy="{cy}" r="{R-15}" fill="{inn}"/>'
    n=34
    for k in range(n):
        a=90+14+(360-28)*k/(n-1); t=math.radians(a); r0=R-15; L=24 if k%2 else 15
        x0,y0=cx+r0*math.cos(t),cy+r0*math.sin(t); x1,y1=cx+(r0-L)*math.cos(t),cy+(r0-L)*math.sin(t)
        if stage<3 or k%2: o+=f'<path d="M{x0:.0f} {y0:.0f}L{x1:.0f} {y1:.0f}" stroke="#b9786a" stroke-width="2.6"/><circle cx="{x1:.0f}" cy="{y1:.0f}" r="3" fill="#8d4a42"/>'
        if stage>=3:
            if k%2: o+=f'<ellipse cx="{x1:.0f}" cy="{y1:.0f}" rx="4.5" ry="4.5" fill="#e7c65a" stroke="#8a6d1d" stroke-width="1.5"/>'
            else:
                x2,y2=cx+(r0-11)*math.cos(t),cy+(r0-11)*math.sin(t); o+=f'<circle cx="{x2:.0f}" cy="{y2:.0f}" r="9" fill="{"#d9b98a" if stage==3 else "#efe2c6"}" stroke="#8a6b42" stroke-width="2"/>'+(f'<circle cx="{x2:.0f}" cy="{y2:.0f}" r="3.6" fill="#3b2c1c"/>' if stage==3 else '')
    # ostiole scales / opening
    o+=f'<path d="M{cx-16} {cy+R-18}L{cx} {cy+R-2}L{cx+16} {cy+R-18}V{cy+R+3}H{cx-16}Z" fill="#66793a" stroke="#4f5a2c" stroke-width="2"/><path d="M{cx} {cy+R-20}V{cy+R+4}" stroke="{inn}" stroke-width="6"/>'
    return o
def cycle():
    W,H=1000,830; b=f'<rect width="{W}" height="{H}" fill="{CR}"/>'
    P=[(265,180),(735,180),(735,590),(265,590)]; R=122
    for i,(x,y) in enumerate(P,1): b+=figcut(x,y,R,i)
    b+=wasp(265,346,-90,1.0)+wasp(338,366,-120,.8)
    b+=wasp(724,206,-28,1.15,False)+wasp(762,160,140,1.0,False)
    b+=wasp(712,570,20,.8,False,'#b98a3c')+wasp(760,610,-150,.8,False,'#b98a3c')+wasp(738,544,90,.8,False,'#b98a3c')
    # tunnel
    b+=f'<path d="M330 662L370 704" stroke="#f3cfae" stroke-width="20"/><path d="M322 670L362 712M338 655L377 696" stroke="#7a3a1c" stroke-width="3"/>'
    b+=wasp(308,630,45,.85)+wasp(384,716,45,.9)+wasp(440,680,-12,.9)+wasp(270,570,60,.8)
    ar=lambda d,h:f'<path d="{d}" fill="none" stroke="{NAVY}" stroke-width="5" stroke-linecap="round"/><path d="{h}" fill="{NAVY}"/>'
    b+=ar('M425 190H562','M580 190l-24 -12v24Z')+ar('M735 322V406','M735 426l-12 -24h24Z')+ar('M575 590H438','M420 590l24 -12v24Z')
    b+=num(1,122,84)+num(2,592,84)+num(3,592,484)+num(4,122,484)
    for x,y,t in [(265,400,''),]: pass
    b+=tx(500,794,'Wasps enlarged. Most are only a few millimetres long.',22,GY,500,'middle')
    return W,H,b
def cyc(): 
    W,H,b=cycle(); svg('fig-and-wasp.svg',W,H,'How a fig and its wasp live together','Four cut figs in a cycle. One: a green fig lined with tiny flowers, a wasp at the small opening. Two: wasps inside among the flowers. Three: round galls and yellow seeds, with male wasps. Four: a ripe red fig with a tunnel through the wall and winged females leaving.',b.replace('Wasps enlarged. Most are only a few millimetres long.','Wasps drawn far too large, so that they can be seen.'))
# ---------- growth forms
def crown(cx,cy,w,h,r,cols=('#55743a','#688a45','#7d9c52')):
    o=''
    for k in range(70):
        a=r.uniform(0,6.283); q=math.sqrt(r.random()); o+=f'<ellipse cx="{cx+w*q*math.cos(a):.0f}" cy="{cy+h*q*math.sin(a):.0f}" rx="{r.uniform(24,42):.0f}" ry="{r.uniform(16,28):.0f}" fill="{r.choice(cols)}"/>'
    return o
def growth():
    W,H=1000,600; r=random.Random(5); gy=470
    b=f'<rect width="{W}" height="{H}" fill="url(#sky)"/><path d="M0 {gy}C200 {gy-10} 400 {gy+8} 640 {gy}S900 {gy-8} {W} {gy}V{H}H0Z" fill="#b99a63"/><path d="M0 {gy+50}C300 {gy+36} 600 {gy+64} {W} {gy+44}V{H}H0Z" fill="#a5854f"/>'
    FT='#cdbf9f'; FD='#8c7c5d'
    # 1 free standing on termite mound
    b+=f'<path d="M30 {gy+8}C70 {gy-52} 110 {gy-70} 165 {gy-72}C225 {gy-70} 262 {gy-44} 300 {gy+8}Z" fill="#a0603a" stroke="#74411f" stroke-width="3"/>'
    b+=f'<path d="M140 {gy-64}C150 {gy-120} 146 {gy-150} 110 {gy-210}L128 {gy-216}C146 {gy-186} 156 {gy-170} 164 {gy-160}C172 {gy-180} 190 {gy-200} 214 {gy-216}L230 {gy-206}C200 {gy-170} 188 {gy-140} 196 {gy-64}Z" fill="{FT}" stroke="{FD}" stroke-width="3"/>'+crown(168,210,124,66,r)
    # 2 strangler: host trunk dark, fig net pale
    b+=f'<path d="M470 {gy+4}C484 380 482 300 480 210H528C526 300 526 380 542 {gy+4}Z" fill="#5d4632" stroke="#3a2b1e" stroke-width="3"/><path d="M482 220L420 130M524 220L590 120M504 210L508 96" stroke="#5d4632" stroke-width="16" stroke-linecap="round"/><path d="M590 120L628 84M590 120L640 128" stroke="#5d4632" stroke-width="8" stroke-linecap="round"/>'
    for p in ['M500 200C470 260 500 300 482 350S470 430 456 474','M508 200C540 250 506 300 532 352S540 430 558 474','M500 200C516 260 486 330 508 380S508 440 506 474','M484 262C500 280 516 280 530 268','M480 352C500 340 516 352 532 350','M474 408C494 424 520 416 540 408']: b+=f'<path d="{p}" fill="none" stroke="{FD}" stroke-width="17" stroke-linecap="round"/><path d="{p}" fill="none" stroke="{FT}" stroke-width="12" stroke-linecap="round"/>'
    b+=crown(474,150,86,50,r)
    # 3 rock splitter
    b+=f'<path d="M690 {gy+14}C688 400 706 330 770 300C830 276 826 300 836 330L822 {gy+18}Z" fill="#a79c8c" stroke="#6d6458" stroke-width="3"/><path d="M846 {gy+18}C846 380 842 330 862 296C900 270 960 300 976 360C986 400 984 440 982 {gy+14}Z" fill="#978b7b" stroke="#6d6458" stroke-width="3"/>'
    for p in ['M842 292C838 350 842 410 834 486','M842 292C800 306 752 340 726 400S704 450 700 478','M846 292C900 300 936 340 950 392S962 450 966 480','M812 308C806 350 782 380 770 420','M900 316C896 352 906 380 902 420']: b+=f'<path d="{p}" fill="none" stroke="#a69463" stroke-width="15" stroke-linecap="round"/><path d="{p}" fill="none" stroke="#efe6c8" stroke-width="10" stroke-linecap="round"/>'
    b+=f'<path d="M842 300C846 260 836 240 812 214M842 268C856 240 872 226 892 212" fill="none" stroke="#a69463" stroke-width="21" stroke-linecap="round"/><path d="M842 300C846 260 836 240 812 214M842 268C856 240 872 226 892 212" fill="none" stroke="#efe6c8" stroke-width="15" stroke-linecap="round"/>'+crown(850,176,92,52,r)
    for i,(x,t) in enumerate([(168,'On its own'),(506,'Strangler'),(838,'Rock-splitter')],1): b+=num(i,x-112,62)+tx(x,568,t,28,'#2b2013',700,'middle')
    svg('fig-growth-forms.svg',W,H,'Three ways a fig can grow','Left, a fig with its own trunk on a termite mound. Middle, pale fig roots wrapped like a net round a darker host tree. Right, pale roots spread over and down a cracked boulder.',b,sky(W,H))
# ---------- leaves to scale: 1 cm = 13 px
def leaf(cx,base,L,Wd,kind,col,edge):
    k=15; l=L*k; w=Wd*k/2; y=base; top=y-l
    if kind=='ell': d=f'M{cx} {y}C{cx-w*.9:.0f} {y-l*.10:.0f} {cx-w*1.28:.0f} {y-l*.62:.0f} {cx} {top:.0f}C{cx+w*1.28:.0f} {y-l*.62:.0f} {cx+w*.9:.0f} {y-l*.10:.0f} {cx} {y}Z'
    if kind=='heart': d=f'M{cx} {y-l*.10:.0f}C{cx-w*.35:.0f} {y+l*.09:.0f} {cx-w*1.1:.0f} {y+l*.02:.0f} {cx-w:.0f} {y-l*.36:.0f}C{cx-w*.92:.0f} {y-l*.68:.0f} {cx-w*.34:.0f} {y-l*.86:.0f} {cx} {top:.0f}C{cx+w*.34:.0f} {y-l*.86:.0f} {cx+w*.92:.0f} {y-l*.68:.0f} {cx+w:.0f} {y-l*.36:.0f}C{cx+w*1.1:.0f} {y+l*.02:.0f} {cx+w*.35:.0f} {y+l*.09:.0f} {cx} {y-l*.10:.0f}Z'
    if kind=='obl': d=f'M{cx} {y-l*.03:.0f}C{cx-w*.5:.0f} {y+l*.03:.0f} {cx-w*1.0:.0f} {y-l*.03:.0f} {cx-w:.0f} {y-l*.3:.0f}C{cx-w*1.05:.0f} {y-l*.7:.0f} {cx-w*.8:.0f} {top:.0f} {cx} {top:.0f}C{cx+w*.8:.0f} {top:.0f} {cx+w*1.05:.0f} {y-l*.7:.0f} {cx+w:.0f} {y-l*.3:.0f}C{cx+w*1.0:.0f} {y-l*.03:.0f} {cx+w*.5:.0f} {y+l*.03:.0f} {cx} {y-l*.03:.0f}Z'
    if kind=='ov': d=f'M{cx} {y-l*.03:.0f}C{cx-w*.6:.0f} {y+l*.05:.0f} {cx-w*1.15:.0f} {y-l*.06:.0f} {cx-w:.0f} {y-l*.36:.0f}C{cx-w*.85:.0f} {y-l*.66:.0f} {cx-w*.22:.0f} {y-l*.84:.0f} {cx} {top:.0f}C{cx+w*.22:.0f} {y-l*.84:.0f} {cx+w*.85:.0f} {y-l*.66:.0f} {cx+w:.0f} {y-l*.36:.0f}C{cx+w*1.15:.0f} {y-l*.06:.0f} {cx+w*.6:.0f} {y+l*.05:.0f} {cx} {y-l*.03:.0f}Z'
    if kind=='rnd': d=f'M{cx} {y-l*.04:.0f}C{cx-w*.5:.0f} {y+l*.05:.0f} {cx-w*1.05:.0f} {y-l*.08:.0f} {cx-w:.0f} {y-l*.45:.0f}C{cx-w*.98:.0f} {y-l*.84:.0f} {cx-w*.5:.0f} {top:.0f} {cx} {top:.0f}C{cx+w*.5:.0f} {top:.0f} {cx+w*.98:.0f} {y-l*.84:.0f} {cx+w:.0f} {y-l*.45:.0f}C{cx+w*1.05:.0f} {y-l*.08:.0f} {cx+w*.5:.0f} {y+l*.05:.0f} {cx} {y-l*.04:.0f}Z'
    return d,l,w
def leaves():
    W,H=1000,640; b=f'<rect width="{W}" height="{H}" fill="{CR}"/>'; base=356; r=random.Random(4)
    S=[('Common wild',105,12,6,'ell','#4f7a3a','#2f4d22',9,0,45,1.8,'#c56a45',0,1),('Large-leaved rock',318,19,19.5,'heart','#87a65a','#55703a',8,0,70,1.7,'#c9604a',12,0),('Lowveld',545,16,8,'obl','#7f9a62','#55703f',6,1,42,2,'#b9758a',0,1),('Red-leaved',713,16,9,'ov','#62883f','#3d5a27',9,0,42,1.3,'#8d5276',3,1),('Sycomore',893,15,11,'rnd','#6d8f48','#45602d',7,1,42,3,'#d8703a',10,0)]
    for i,(n,cx,L,Wd,kd,c,e,nv,hairy,pet,fd,fc,ped,_) in enumerate(S,1):
        d,l,w=leaf(cx,base,L,Wd,kd,c,e); y0=base-(l*.10 if kd=='heart' else 0)
        b+=f'<path d="M{cx} {y0:.0f}V{base+pet}" stroke="{"#c77a63" if i==2 else e}" stroke-width="{7 if i==2 else 5}"/>'
        b+=f'<clipPath id="lf{i}"><path d="{d}"/></clipPath><path d="{d}" fill="{c}"/><g clip-path="url(#lf{i})" stroke="#e9efcf" fill="none">'
        b+=f'<path d="M{cx} {base+4}V{base-l:.0f}" stroke-width="4"/>'
        for q in range(1,nv):
            yy=y0-(l*.82)*q/nv
            for s in (-1,1): b+=f'<path d="M{cx} {yy:.0f}C{cx+s*w*.4:.0f} {yy-l*.05:.0f} {cx+s*w*.8:.0f} {yy-l*.09:.0f} {cx+s*w*1.1:.0f} {yy-l*.17:.0f}" stroke-width="1.8"/>'
        if i in (4,5,2):
            for s in (-1,1): b+=f'<path d="M{cx} {y0:.0f}C{cx+s*w*.35:.0f} {y0-l*.12:.0f} {cx+s*w*.62:.0f} {y0-l*.3:.0f} {cx+s*w*.9:.0f} {y0-l*.52:.0f}" stroke-width="3.6"/>'
        b+='</g>'
        if hairy:
            b+=f'<g clip-path="url(#lf{i})">'+''.join(f'<path d="M{r.uniform(cx-w,cx+w):.0f} {r.uniform(base-l,base):.0f}l3 -7" stroke="#f6f7e6" stroke-width="1.6" opacity=".85"/>' for _ in range(150))+'</g>'
        b+=f'<path d="{d}" fill="none" stroke="{e}" stroke-width="3"/>'
        # fig
        R=fd*15/2; fy=482; b+=f'<path d="M{cx} {fy-R-ped-10:.0f}V{fy-R+3:.0f}" stroke="#7a6248" stroke-width="5"/><path d="M{cx-34} {fy-R-ped-12:.0f}H{cx+34}" stroke="#7a6248" stroke-width="9" stroke-linecap="round"/><circle cx="{cx}" cy="{fy}" r="{R:.1f}" fill="{fc}" stroke="#5c2f22" stroke-width="2"/>'
        if i in (1,3): b+=''.join(f'<path d="M{cx+R*math.cos(t/16*6.283):.1f} {fy+R*math.sin(t/16*6.283):.1f}l{5*math.cos(t/16*6.283):.1f} {5*math.sin(t/16*6.283):.1f}" stroke="#a99a8a" stroke-width="2"/>' for t in range(16))
        b+=num(i,cx,556)+tx(cx,604,n,21,INK,700,'middle')
    b+=f'<path d="M24 62H99M24 54V70M99 54V70" stroke="{INK}" stroke-width="3"/>'+tx(62,42,'5 cm',20,INK,600,'middle')
    svg('fig-leaves.svg',W,H,'Leaves and figs of the five wild figs on the list','Five leaves drawn to one scale with a fig below each: a small smooth oval leaf; a very large heart-shaped leaf with a thick pink stalk; an oblong hairy leaf; a pointed leaf with three strong veins from the base; and a rounded rough leaf with the largest fig.',b)
# ---------- Sabie river
def sabie():
    W,H=1000,560; r=random.Random(9)
    b=f'<rect width="{W}" height="{H}" fill="url(#sky)"/>'
    g='M0 300C90 296 150 300 200 316C250 332 262 350 320 356C420 362 520 364 600 380C640 390 650 424 680 430C760 440 820 438 860 424C900 400 930 360 1000 350V560H0Z'
    b+=f'<path d="M640 404H900V440H640Z" fill="#6fa5ad"/><path d="{g}" fill="#c6a66d"/><path d="M0 360C200 372 300 420 560 430C620 440 640 480 760 486C860 480 920 440 1000 420V560H0Z" fill="#aa8850"/>'
    b+='<path d="M668 408H890C876 426 850 432 800 436C740 438 690 434 668 408Z" fill="#4b8390"/>'
    def t(x,y,s):
        o=f'<path d="M{x-9*s:.0f} {y}C{x-5*s:.0f} {y-30*s:.0f} {x-6*s:.0f} {y-46*s:.0f} {x-26*s:.0f} {y-66*s:.0f}L{x-18*s:.0f} {y-70*s:.0f}C{x-6*s:.0f} {y-58*s:.0f} {x:.0f} {y-52*s:.0f} {x+2*s:.0f} {y-48*s:.0f}C{x+8*s:.0f} {y-58*s:.0f} {x+16*s:.0f} {y-64*s:.0f} {x+26*s:.0f} {y-70*s:.0f}L{x+32*s:.0f} {y-62*s:.0f}C{x+12*s:.0f} {y-44*s:.0f} {x+8*s:.0f} {y-30*s:.0f} {x+11*s:.0f} {y}Z" fill="#d6b96c" stroke="#8d7433" stroke-width="2"/>'
        for k in range(26):
            a=r.uniform(0,6.283);q=math.sqrt(r.random()); o+=f'<ellipse cx="{x+46*s*q*math.cos(a):.0f}" cy="{y-88*s+24*s*q*math.sin(a):.0f}" rx="{15*s:.0f}" ry="{10*s:.0f}" fill="{r.choice(["#55743a","#688a45","#7d9c52"])}"/>'
        return o
    # one tree per ~30 trees: 185->6, 275->9, 29->1
    for x in (26,58,92,124,158,188): b+=t(x,300+(0 if x<160 else 12),.62)
    for x in (290,326,362,398,434,470,506,542,578): b+=t(x,358+(x-290)*.05,.62)
    b+=t(646,404,.62)
    for x0,x1,t1,n,k in [(10,214,'','185',1),(262,606,'','275',2),(628,900,'','29',3)]:
        cx=(x0+x1)/2; b+=f'<path d="M{x0} 176V164H{x1}V176" fill="none" stroke="{INK}" stroke-width="2.5"/>'+tx(cx,146,n,44,INK,700,'middle')+num(k,cx-72 if k!=3 else cx-58,130)
    b+=tx(112,516,'Ephemeral',24,'#2b2013',700,'middle')+tx(434,516,'Seasonal',24,'#2b2013',700,'middle')+tx(776,516,'Active channel',24,'#2b2013',700,'middle')+tx(500,60,'Sycomore figs counted along 40 km of the Sabie River',25,INK,600,'middle')
    svg('sycomore-sabie.svg',W,H,'Where the sycomore figs stand along the Sabie River','Cross-section of a river. 185 trees stood on the high, dry ephemeral ground, 275 on seasonal ground, and 29 on the active channel.',b,sky(W,H))
# ---------- bats
def bats():
    W,H=1000,400; X=lambda p:250+p*11.4; b=f'<rect width="{W}" height="{H}" fill="{CR}"/>'
    for i,(n,p) in enumerate([('Skukuza',16.0),('Shingwedzi',19.9),('Babalala',52.4)]):
        y=72+i*84; b+=tx(232,y+9,n,28,INK,700,'end')+f'<path d="M250 {y-22}H{X(p)-6:.0f}q6 0 6 6V{y+16}q0 6 -6 6H250Z" fill="#6b4a7a"/>'+tx(X(p)+14,y+10,f'{p} ha',28,INK,700)
    b+=f'<path d="M250 32V286" stroke="{INK}" stroke-width="2"/>'+tx(540,346,'average area used for feeding',23,GY,500,'middle')
    svg('sycomore-bats.svg',W,H,'Feeding areas of fruit bats in Kruger','Bars: Skukuza 16.0 hectares, Shingwedzi 19.9 hectares, Babalala 52.4 hectares.',b)
# ---------- inhabited tree
def huts():
    W,H=1000,620; r=random.Random(12); gy=520
    b=f'<rect width="{W}" height="{H}" fill="url(#sky)"/><path d="M0 430C180 380 300 420 470 396S820 380 1000 420V{H}H0Z" fill="#c9bd8d"/><path d="M0 {gy}C300 {gy-14} 700 {gy+10} {W} {gy-4}V{H}H0Z" fill="#b2925a"/>'
    T='#9d8f78'; D='#63584a'
    lim=['M500 470C480 400 420 380 300 352S170 330 120 318','M510 460C520 390 600 372 720 350S850 326 900 310','M490 440C470 350 420 300 330 250S250 214 220 200','M510 440C530 350 590 300 680 256S770 220 800 200','M500 440C498 320 494 240 480 130','M500 400C520 300 560 220 590 150']
    b+=crown(500,210,400,140,r,('#4d6b36','#5f8040','#77964e'))+crown(180,290,120,50,r)+crown(830,280,120,50,r)
    for p,w in zip(lim,(40,40,34,34,30,26)): b+=f'<path d="{p}" fill="none" stroke="{D}" stroke-width="{w+5}" stroke-linecap="round"/><path d="{p}" fill="none" stroke="{T}" stroke-width="{w}" stroke-linecap="round"/>'
    b+=f'<path d="M420 {gy+6}C458 490 462 440 458 390H546C544 440 548 490 586 {gy+6}Z" fill="{T}" stroke="{D}" stroke-width="4"/><path d="M482 500v-26M482 452v-22M520 480v-24" stroke="{D}" stroke-width="5" stroke-linecap="round"/>'
    def hut(x,y,s=1): return f'<path d="M{x-46*s:.0f} {y}H{x+46*s:.0f}" stroke="#5a4330" stroke-width="7"/><path d="M{x-34*s:.0f} {y-3}C{x-34*s:.0f} {y-34*s:.0f} {x-12*s:.0f} {y-58*s:.0f} {x} {y-68*s:.0f}C{x+12*s:.0f} {y-58*s:.0f} {x+34*s:.0f} {y-34*s:.0f} {x+34*s:.0f} {y-3}Z" fill="#dcc07a" stroke="#8f7435" stroke-width="3"/><path d="M{x-10*s:.0f} {y-3}V{y-22*s:.0f}Q{x} {y-34*s:.0f} {x+10*s:.0f} {y-22*s:.0f}V{y-3}Z" fill="#3d2e1b"/><path d="M{x-20*s:.0f} {y-40*s:.0f}L{x-26*s:.0f} {y-8}M{x+20*s:.0f} {y-40*s:.0f}L{x+26*s:.0f} {y-8}" stroke="#a98b45" stroke-width="2"/>'
    low=[(150,326),(240,342),(330,360),(420,386),(590,382),(680,360),(770,342),(860,322)]; mid=[(250,214),(330,252),(410,296),(600,294),(680,254),(760,218)]; up=[(440,176),(520,176),(600,164)]
    for x,y in up: b+=hut(x,y,.82)
    for x,y in mid: b+=hut(x,y,.86)
    for x,y in low: b+=hut(x,y-6,.9)
    assert len(low+mid+up)==17
    b+=num(1,600,76)+num(2,640,470)+ld(618,470,546,478)
    svg('inhabited-tree.svg',W,H,'The inhabited tree','A huge spreading fig tree with seventeen small thatched huts on platforms in its branches, in three layers.',b,sky(W,H))
cyc();growth();leaves();sabie();bats();huts()
