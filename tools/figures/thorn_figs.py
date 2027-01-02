import sys
from plantbits import *
def pods():
    W,H=1000,900; S=21; a=paper(W,H); l=''; y=92
    X=[84,222,360,500,642,788,926]
    a+=pod(X[0],y,17*S,2.5*S,'#96503a',turn=5)+pod(X[1],y,17*S,2.4*S,'#54402f',turn=-5,a0=1)+pod(X[2],y,15*S,1.5*S,'#a5794a',turn=6,seeds=9)
    a+=pod(X[3],y,17*S,1.65*S,'#3d332a',beads=12,dip=.5,turn=8)+pod(X[4]-16,y,15*S,1.6*S,'#85492f',turn=50,a0=-6,seeds=9)+pod(X[5]-16,y,15*S,1.2*S,'#94866f',turn=62,a0=-6,seeds=11)+pod(X[6],y,13*S,1.4*S,'#cbb183',turn=-4,seeds=8)
    for i,(x,t) in enumerate(zip(X,('Black monkey|thorn','Knob thorn','Common|hook thorn','Scented-pod','River thorn','Red thorn','Fever tree'))): l+=num(i+1,x,36)+lab(x,478,t)
    l+=ln('M30 524H970','#cdbd92',1.6); y=612; X=[84,236,388,530,670,806,922]
    a+=pod(X[0]-16,y,12.8*S*.86,1.1*S,'#875440',turn=72,a0=-6,seeds=9)+pod(X[1]-14,y,10*S,.72*S,'#94703f',turn=78,beads=10,dip=.35,a0=-6)+pod(X[2]-24,y,7.5*S,.85*S,'#a0692f',turn=250,beads=8,dip=.38,a0=34,gl=2.4)
    a+=pod(X[3]-4,y,3.6*S,.95*S,'#ab7c43',turn=78,beads=4,dip=.22)+pod(X[4],y,7*S,3*S,'#c0a577',beak=1,seeds=4)+coil(X[5],y+10,15,33,4,31,'#d2b87c')
    for i,(x,t) in enumerate(zip(X,('Horned thorn','Sweet thorn','Sticky thorn','Flaky-|barked','Three-|hooked','Umbrella|thorn'))): l+=num(i+8,x,562)+lab(x,852,t)
    l+=ln(f'M880 612v{5*S}M872 612h16M872 {612+5*S}h16',INK,3)+tx(896,612+2.5*S+8,'5 cm',21,INK,700)
    fig('thorn-pods.svg',W,H,'The pods of the thirteen thorn trees, to one scale','Top row: three long straight flat pods, black monkey thorn, knob thorn and common hook thorn; the black string-of-beads pod of scented-pod acacia; the curved pods of river thorn and red thorn; and the straight pale pod of the fever tree. Bottom row: curved pods of horned thorn and sweet thorn; the sticky thorn pod curled almost into a circle; the very short pod of flaky-barked thorn; the broad beaked pod of the three-hooked thorn; and the coiled pod of the umbrella thorn.',a,l)
def sprig(x,y,d,n,L,c,sd=1,a0=0):
    """a feathery leaf: n pairs of side stalks, each with paired leaflets"""
    r=random.Random(sd); L*=1.25; aa=math.radians(a0); ux,uy=d*math.cos(aa),-math.sin(aa); st=mix(c,'#5a5a20',.45); o=ln(f'M{x} {y}L{x+ux*L:.1f} {y+uy*L:.1f}',st,1.7)
    for k in range(n):
        t=.3+.7*k/max(1,n-1); px,py=x+ux*L*t,y+uy*L*t
        for s in (-1,1):
            l=L*.5*(1-.25*abs(t-.6)); b=math.atan2(uy,ux)+s*math.radians(64); qx,qy=px+l*math.cos(b),py+l*math.sin(b); o+=ln(f'M{px:.1f} {py:.1f}L{qx:.1f} {qy:.1f}',st,1)
            for j in range(1,10):
                u=j/9.2; mx,my=px+(qx-px)*u,py+(qy-py)*u
                for s2 in (-1,1): an=b+s2*1.15; ll=3.5*(1-.35*u); o+=f'<ellipse cx="{mx+ll*math.cos(an):.1f}" cy="{my+ll*math.sin(an):.1f}" rx="{ll*.95:.1f}" ry="1.25" transform="rotate({math.degrees(an):.0f} {mx+ll*math.cos(an):.1f} {my+ll*math.sin(an):.1f})" fill="{jit(c,r,.2)}"/>'
    return o
def thorns():
    W,H=1000,660; a=paper(W,H); l=''
    for i in range(1,5): l+=ln(f'M{i*200} 76V620','#cdbd92',1.6)
    G='#7d9f4a'
    def tw(x,c,sd): return twig([(x+2.2*math.sin(i*.42+sd),470-i*13) for i in range(31)],20,12,c)
    a+=''.join(sprig(x,y-4,d,3,52,G,sd,24) for x,y,d,sd in ((106,392,1,1),(94,292,-1,2),(106,192,1,3),(306,392,1,4),(294,292,-1,5),(306,192,1,6),(506,392,1,7),(494,292,-1,8),(506,192,1,9),(706,412,1,10),(694,312,-1,11),(706,212,1,12)))
    a+=tw(100,'#97826a',0)+tw(300,'#7d6449',1)+tw(500,'#9a927e',2)+tw(700,'#8d775b',3)
    for y in (400,300,200):
        a+=spine(108,y,-24,78,12)+spine(92,y,204,78,12)+hook(308,y+6,1)+hook(292,y+6,-1)+hook(509,y-10,1,30,True)+hook(491,y-10,-1,30,True)+g(f'<path d="M489 {y+8}C486 {y+30} 492 {y+48} 506 {y+58}C502 {y+42} 508 {y+28} 511 {y+8}Z" fill="#4a2f20"/>','hook')
    a+=hook(708,420,1,26)+hook(692,420,-1,26)+spine(708,318,-22,84,11)+spine(692,318,202,84,11)+hook(708,218,1,26)+hook(692,218,-1,26)
    a+=g(g('<path d="M836 470C842 380 834 270 840 78H962C958 200 968 340 960 470Z" fill="#8f8570"/>','barkV'),'ds')
    for x,y,k in ((874,150,1),(926,206,.9),(866,268,1.05),(926,326,1),(878,392,.95),(934,112,.8),(930,430,.8)):
        a+=g(g(f'<ellipse cx="{x}" cy="{y}" rx="{27*k}" ry="{22*k}" fill="#a79b82"/>','v8')+f'<ellipse cx="{x}" cy="{y}" rx="{27*k}" ry="{22*k}" fill="none" stroke="#4d4433" stroke-width="2" opacity=".5"/><ellipse cx="{x}" cy="{y}" rx="{18*k}" ry="{14*k}" fill="none" stroke="#4d4433" stroke-width="1.2" opacity=".45"/>'+hook(x-3,y,1,25*k),'dsS')
    for i,(x,t,u) in enumerate(((100,'Straight pairs','most of them'),(300,'Hooked pairs','3 species'),(500,'Hooked threes','1 species'),(700,'Mixed pairs','umbrella thorn'),(900,'Knobs on trunk','knob thorn'))): l+=num(i+1,x,40)+tx(x,546,t,22,INK,700,'middle')+tx(x,578,u,20,'#5b5140',600,'middle')
    fig('thorn-thorns.svg',W,H,'Five kinds of thorn armour','Five panels. A twig with pairs of long straight white spines. A twig with pairs of short dark hooks. A twig with hooks in threes, the middle one pointing down and the outer two up. A twig that carries both small hooks and long white spines. And a grey trunk studded with knobs, each with a hook on it.',a,l)
def leaflets():
    W,H=1000,760; S=8.5; a=paper(W,H); l=''
    A=[(1,'Knob thorn',27,22,'2–4'),(2,'Black monkey|thorn',20,13,'3–13'),(3,'Sweet thorn',8,3,'2–6'),(4,'Horned thorn',8,2.5,'2–3'),(5,'River thorn',7.5,3.5,'5–7')]
    B=[(6,'Flaky-|barked',7,3,'2–4'),(7,'Three-|hooked',7,2,'3–8'),(8,'Common|hook thorn',7,2,'8–26'),(9,'Fever tree',6.5,2,'3–6'),(10,'Red thorn',6,2,'5–10'),(11,'Scented-|pod',5.5,1.5,'5–11'),(12,'Sticky|thorn',5,2.2,'5–10'),(13,'Umbrella|thorn',4,1,'2–10')]
    C=['#6f9440','#7c9c48','#78a04a','#6b9146','#6a953f']
    for R,y,X in ((A,300,(140,380,570,730,890)),(B,586,(70,193,316,439,562,685,808,931))):
        for (n,t,L,w,p),x in zip(R,X):
            a+=leaflet(x,y,-90,L*S,w*S,C[n%5],veins=w*S>20,sc=6 if n==12 else 0)
            l+=num(n,x+(w*S/2+36 if n<3 else 44),y-L*S+(24 if n<3 else -4))+lab(x,y+42,t)+tx(x,y+(42+25*t.count('|'))+30,p,21,'#7a4a1c',700,'middle')
    l+=ln('M30 414H970','#cdbd92',1.6)+ln(f'M30 724h{10*S}M30 716v16M{30+10*S} 716v16',INK,3)+tx(44+10*S,732,'1 cm',21,INK,700)+tx(970,732,'brown numbers: pairs of side stalks on one leaf',21,'#7a4a1c',700,'end')
    fig('thorn-leaflets.svg',W,H,'One leaflet of each of the thirteen thorn trees, to one scale','Thirteen leaflets near their largest usual size. Knob thorn has by far the largest, almost three centimetres long and broad; black monkey thorn up to two centimetres. All the rest are under one centimetre, down to four millimetres in the umbrella thorn. Under each name is the number of pairs of side stalks on a leaf, from two to four in knob thorn to eight to twenty-six in common hook thorn.',a,l)
YE,WH,CRM='#f0b81f','#f6f1dc','#f0dfa0'
def cal():
    W,H=1000,830; a=paper(W,H); l=''; x0,w=340,54; M='MJJASONDJFMA'
    for i,m in enumerate(M): a+=f'<rect x="{x0+i*w}" y="64" width="{w-3}" height="704" fill="{"#e9dcb6" if i%2 else "#f3ead0"}" opacity=".75"/>'; l+=tx(x0+i*w+w/2,48,m,23,INK,700,'middle')
    D=[('Three-hooked',0,6,WH,1,1),('River thorn',1,5,WH,0,1),('Knob thorn',3,7,CRM,1,0),('Fever tree',3,7,YE,0,0),('Common hook thorn',4,8,CRM,1,0),('Black monkey thorn',4,9,CRM,1,0),('Red thorn',4,11,WH,0,0),('Scented-pod',4,12,YE,0,0),('Umbrella thorn',5,10,WH,0,0),('Sweet thorn',6,10,YE,0,0),('Horned thorn',None,'dry-season end and rains, Skukuza',WH,0,0),('Flaky-barked thorn',None,'rainy season, Skukuza',YE,0,0),('Sticky thorn',None,'no months found',YE,0,0)]
    for k,(t,q,z,c,sp,da) in enumerate(D):
        y=78+k*53; e=mix(c,'#6b5310',.55)
        a+=spike(18,y+19,0,62,15,c,k) if sp else ln(f'M50 {y+19}q12 14 8 26','#7f8a45',2.4)+ball(50,y+19,20,c,k)
        l+=tx(94,y+28,t,22,INK,700)
        if q is not None: a+=('' if da else g(f'<rect x="{x0+q*w+3}" y="{y}" width="{(z-q)*w-9}" height="38" rx="19" fill="{c}"/>','dsS')); l+=f'<rect x="{x0+q*w+3}" y="{y}" width="{(z-q)*w-9}" height="38" rx="19" fill="{"#fffdf2" if da else "none"}" fill-opacity=".7" stroke="{e}" stroke-width="2.2" {"stroke-dasharray=\'7 6\'" if da else ""}/>'
        else: l+=tx(x0+14,y+28,z,21,'#5b5140',600)
    l+=tx(20,806,'ball or spike: shape of the flower head',20,'#5b5140',600)+tx(980,806,'dashed: page is about the other form',20,'#5b5140',600,'end')
    fig('thorn-calendar.svg',W,H,'When each of the thirteen thorn trees flowers, and the shape and colour of its flowers','A chart from May to April. Three-hooked thorn May to October and river thorn June to September, both dashed because the source page describes the other form. Knob thorn and fever tree August to November. Common hook thorn September to December. Black monkey thorn September to January. Red thorn September to March. Scented-pod acacia September to April. Umbrella thorn October to February. Sweet thorn November to February. Horned thorn and flaky-barked thorn have no months, only the season at Skukuza. None found for sticky thorn. Spikes: three-hooked, knob, common hook and black monkey thorn. Balls: all others. Yellow: fever tree, scented-pod, sweet, flaky-barked and sticky thorn.',a,l)
def slope():
    W,H=1000,640; hz=250; L=''
    Y=lambda x: 290+(0 if x<180 else (x-180)*.2 if x<560 else 76+(x-560)*.16 if x<800 else 114.4+(x-800)*.95 if x<870 else 181+(x-870)*.03)
    gd='M0 290'+''.join(f'L{x} {Y(x):.0f}' for x in range(0,1001,10))+'V640H0Z'
    a=skyb(W,300,300,treeline=False,full=480)+''.join(f'<ellipse cx="{x}" cy="{300-(x%7)}" rx="26" ry="10" fill="#8b9d72" filter="url(#b3)" opacity=".8"/>' for x in range(0,900,24))
    a+=soil(gd,'#b98f57','#6e5033')+'<path d="M560 367L800 405V437L560 399Z" fill="#e8dfc8" opacity=".9" filter="url(#b2)"/>'+''.join(f'<path d="M{x} {Y(x)+3:.0f}q2 {12+x%9} -2 {22+x%11}" stroke="#a2916c" stroke-width="1.6" fill="none"/>' for x in range(570,800,17))+stones(0,500,330,620,40,3)
    a+='<path d="M868 470C900 462 960 462 1000 464V540C950 548 900 548 884 540Z" fill="#6d9aa3"/><path d="M868 470C900 462 960 462 1000 464V482C950 476 900 480 872 484Z" fill="#cfe3e4" opacity=".6" filter="url(#b2)"/>'
    a+=grass(0,560,Y,620,17,DRY,2)+grass(800,872,Y,110,17,GRN,3)+grass(560,800,Y,60,8,DRY,4)
    T=[(66,96,84,'#93a552','#b0935f','round',2,3),(150,84,74,'#93a552','#b0935f','round',3,3),(292,214,124,'#73934a','#7d7263','up',4,1),(424,132,108,'#7fa13f','#4f3d2b','round',6,1),(566,146,104,'#7f9a5c','#5d554a','round',7,1),(672,84,108,'#8fa86c','#a8a08c','flat',8,3),(764,104,92,'#78924c','#2f2820','round',9,1),(846,218,138,'#54813c','#776b5a','spread',11,1),(954,196,92,'#a8b548','#cdbf3c','up',12,1)]
    for x,h,w,c,b,s,sd,st in T: a+=tree(x,Y(x)+2,h,w,c,b,s,sd,stems=st,dens=1.3)
    a+=grass(0,560,lambda x:Y(x)+5,260,13,DRY,9)+grass(900,1000,lambda x:474,50,26,GRN,5)
    for n,x,y in ((1,66,160),(1,150,174),(2,292,70),(3,424,178),(4,566,194),(5,672,272),(6,764,266),(7,846,190),(8,954,246)): L+=num(n,x,y)
    for x,t,y in ((108,'crest',372),(350,'midslope',402),(676,'sodic footslope',468),(934,'river',584)): L+=tx(x,y,t,23,'#fff',700,'middle','#4a3520')
    L+=tx(20,620,'pale band: clay soil rich in sodium',21,'#fff',600,'start','#4a3520')
    fig('thorn-slope.svg',W,H,'Where eight of the thorn trees stand at Nkhuhlu, from the crest down to the Sabie River','A section from a dry crest on the left to the river on the right. Flaky-barked thorn on the crest; tall scattered knob thorn and sweet thorn lower down; horned thorn, three-hooked thorn and scented-pod acacia on a pale band of sodic soil at the foot of the slope; river thorn on the bank; and a fever tree by the water.',a,L)
def knob():
    W,H=1000,700; a=skyb(W,H,520)+soil('M0 520C300 508 700 530 1000 516V700H0Z','#c9a468','#94703f')+grass(0,1000,lambda x:524,800,16,DRY,2)
    tb='#857a68'; r=random.Random(3)
    tr=[((660,640),(652,470),(668,300),36,20),((668,300),(664,210),(660,92),20,5),((666,330),(560,310),(486,262),15,4),((666,345),(780,330),(872,262),15,4),((666,300),(600,210),(548,130),13,3.5),((666,290),(730,200),(786,120),13,3.5),((664,420),(540,410),(452,352),13,3.5),((664,430),(780,425),(858,360),13,3.5)]
    w=''.join(f'<path d="{taper(bez(p,q,s,14),w0,w1)}"/>' for p,q,s,w0,w1 in tr)
    E=[]
    for p,q,s,w0,w1 in tr[1:]:
        B=bez(p,q,s,12)
        for i in range(4,13):
            for _ in range(2): e=(B[i][0]+r.uniform(-46,46),B[i][1]-r.uniform(-12,44)); w+=f'<path d="{taper(bez(B[i],((B[i][0]+e[0])/2+r.uniform(-8,8),(B[i][1]+e[1])/2),e,5),4,1)}"/>'; E.append(e)
    a+='<ellipse cx="740" cy="642" rx="170" ry="12" fill="#2b2110" opacity=".35" filter="url(#b8)"/>'+g(w,'bark',f'fill="{tb}"')+g(''.join(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="7" fill="#a79b82"/>' for x,y in ((646,590),(664,560),(650,520),(668,486),(654,450),(670,410),(656,380))),'v2')
    line=262; k=0
    for i,(x,y) in enumerate(E):
        if y>line+6:
            a+=ln(f'M{x:.0f} {y:.0f}q3 5 1 9','#8d7f5b',2)
        else:
            a+=spike(x,y,r.uniform(50,130),30,8,'#f0dfa8',i)
            if i%3==0 and y<line-70: a+=pod(x+9,y+4,58,11,'#54402f',turn=r.uniform(-14,14),seeds=5,sd=i)
    a+=''.join(bug(x,y,.9,q,kd) for x,y,q,kd in ((470,150,10,'wasp'),(430,196,-12,'bee'),(600,58,20,'bee'),(880,166,186,'wasp')))
    a+=grass(0,1000,lambda x:600,900,26,DRY,5)+giraffe(262,668,.84,seed=5)+grass(590,740,lambda x:644,120,30,DRY,11)+grass(0,1000,lambda x:676,800,32,DRY+GRN[:1],7)
    l=ln(f'M40 {line}H960','#fff',6,'stroke-dasharray="14 10" opacity=".85"')+ln(f'M40 {line}H960',NAVY,3,'stroke-dasharray="14 10"')+tx(40,line-14,'as high as a giraffe can reach',22,NAVY,700,halo='#f2ede0')
    l+=lead(930,410,858,352)+lead(884,64,800,112)+lead(452,92,530,128)+num(1,938,418)+num(2,890,58)+num(3,446,84)
    fig('thorn-knob.svg',W,H,'Giraffes eat the flowers they can reach; pods form above them','A knob thorn with a dashed line at the height a giraffe can reach. Below the line the flower spikes have been eaten down to stubs. Above it the cream spikes are whole, small insects visit them, and dark pods hang. A giraffe stands beside the tree.',a,l)
def seeds():
    W,H=1000,660; a=paper(W,H); r=random.Random(7)
    l=tx(250,46,'Seeds in a square metre of soil',24,INK,700,'middle')+tx(760,46,'Seeds found in dung',24,INK,700,'middle')+ln('M500 30V630','#cdbd92',1.6)
    sd=lambda x,y,c:f'<g transform="translate({x:.1f} {y:.1f}) rotate({r.uniform(-50,50):.0f})"><ellipse rx="8.6" ry="6.4" fill="{c}"/><ellipse rx="4.8" ry="3.2" fill="none" stroke="#2c1a0a" stroke-width=".8" opacity=".55"/></g>'
    for i,(t,s,v,d) in enumerate((('Umbrella thorn',19.5,77,55),('Horned thorn',12.1,58,1),('Scented-pod',4.9,61,11),('Three-hooked',.6,0,0))):
        y=84+i*136; l+=tx(24,y+18,t,22,INK,700); wd=max(12,s*19)
        b=f'<rect x="24" y="{y+30}" width="{wd:.0f}" height="42" rx="5"'; a+=b+' fill="#a57c48"/>'+b+' filter="url(#soilT)"/>'+b+' filter="url(#soilG)"/>'
        if v: a+=f'<rect x="24" y="{y+30}" width="{s*19*v/100:.0f}" height="42" rx="5" fill="#5f8f4f" opacity=".78"/>'
        n=round(s) if s>1 else 1; a+=g(''.join(sd(24+9+(wd-18)*(k+.5)/n if n>1 else 30,y+51+r.uniform(-12,12),'#7c4d22' if (k+.5)/n>v/100 else '#8a5a28') for k in range(n)),'v2')
        l+=tx(24+wd+12,y+60,str(s),23,INK,700)+tx(24,y+100,f'{v}% of them alive' if v else 'the 4 tested were dead',20,'#3f5c2c' if v else '#8a3b22',600)
        a+=g(g(''.join(sd(546+k%19*23,y+32+k//19*27,'#7c4d22') for k in range(d)),'v2'),'dsS')
        l+=tx(540,y+(34 if d==0 else 32+((d-1)//19)*27+36),str(d) if d else 'none reported',22,INK,700)
    l+=tx(24,642,'green: part of the sample that was alive',20,'#3f5c2c',600)
    fig('thorn-seeds.svg',W,H,'Seeds of four thorn trees in the soil and in dung around Skukuza','Left, bars for seeds in a square metre of soil: umbrella thorn nineteen and a half, horned thorn twelve, scented-pod acacia almost five, three-hooked thorn under one. Part of each bar is green for living seeds: 77, 58, 61 and zero per cent. Right, dots for the seeds found in the dung of large plant-eaters: fifty-five umbrella thorn, one horned thorn, eleven scented-pod, and none reported for three-hooked thorn.',a,l)
def ithala():
    W,H=1000,660; a=skyb(W,H,440,clouds=6,seed=8)+'<rect y="466" width="1000" height="200" fill="#b08c55"/>'
    a+=soil('M560 560C660 470 700 330 790 260C860 206 930 150 1000 96V660H520Z','#a98a62','#6f5438','s2')+stones(660,1000,300,560,46,4,(8,26),('#9c8b70','#857460','#b3a286'))
    a+=grass(780,1000,lambda x:262-(x-790)*.8,160,14,GRN+DRY,3)
    for x,y,h,sd in ((812,246,118,3),(886,192,108,4),(958,136,104,5),(770,330,84,9)): a+=tree(x,y+6,h,h*.82,'#7ba24a','#6b5844','round',sd,dens=1.4)
    a+=soil('M0 470C240 456 480 470 600 486C640 500 680 530 700 560H1000V660H0Z','#c9a468','#94703f')+grass(0,640,lambda x:474,520,18,DRY,2)
    for x,y,h,sd in ((90,560,190,3),(206,540,160,7),(300,566,180,11)): a+=tree(x,y,h,h*.9,'#000','#9c907e','round',sd,bare=True,trunk=.07)
    a+=grass(0,1000,lambda x:560,900,22,DRY,5)+tree(590,590,230,280,'#6f8f45','#5a4a38','flat',6,fine=.5,dens=2.6)+giraffe(420,618,.62,seed=4)+grass(0,1000,lambda x:624,800,28,DRY,7)
    l=num(1,206,340)+num(2,590,322)+num(3,886,54)+''.join(tx(x,644,t,22,'#fff',700,'middle','#4a3520') for x,t in ((186,'dead where giraffe can reach'),(560,'umbrella thorn'),(862,'too steep for giraffe')))
    fig('thorn-ithala.svg',W,H,'Giraffe and thorn trees at Ithala Game Reserve, KwaZulu-Natal','On level ground a giraffe stands among leafless dead hook thorns and beside a healthy flat-topped umbrella thorn. On the steep rocky slope to the right, out of its reach, hook thorns are green.',a,l)
def spines():
    W,H=1000,620; a=paper(W,H); l=ln('M500 30V500','#cdbd92',1.6)
    for x0,t,c,A in ((0,'Flaky-barked thorn','#c08a4c',(100,61)),(500,'Horned thorn','#7d766a',(100,100))):
        l+=tx(x0+250,50,t,25,INK,700,'middle')
        for j,(v,t2) in enumerate(zip(A,('all browsers','no browsers'))):
            x=x0+130+j*240; a+=''.join(sprig(x+d*8,y-8,d,3,48,'#86a04c',int(x+y),34) for y,d in ((350,1),(250,-1),(150,1)))
            a+=twig([(x+2*math.sin(i*.4+j),440-i*12) for i in range(29)],21,13,c)
            if x0==0: a+=g(''.join(f'<path d="M{x-7+q%3*5} {110+q*46}c9 6 12 18 9 32c-6 -6 -10 -18 -9 -32Z" fill="#e3bd86"/>' for q in range(7)),'v2')
            for y in (380,280,180): a+=spine(x+9,y,-20,.98*v,15 if x0 else 11)+spine(x-9,y,200,.98*v,15 if x0 else 11)
            l+=tx(x,478,t2,22,INK,700,'middle')
    l+=num(1,130,514)+num(2,370,514)+num(3,630,514)+num(4,870,514)+tx(250,580,'39% shorter without browsers',23,'#8a3b22',700,'middle')+tx(750,580,'no clear difference',23,'#3d5a2b',700,'middle')
    fig('thorn-spines.svg',W,H,'Spine length of two thorn trees with and without browsing animals at Nkhuhlu','Left, two twigs of flaky-barked thorn: the one open to all browsers has longer spines than the one from a fenced plot. Right, two twigs of horned thorn with spines of the same length in both places.',a,l)
def soils():
    W,H=1000,660; r=random.Random(4); a=skyb(W,H,330,clouds=5,seed=5)
    a+=soil('M0 352C160 344 340 350 498 358V660H0Z','#e0bf87','#c49a5c','s1')+soil('M502 360C660 366 840 368 1000 364V660H502Z','#72624e','#463a2c','s2')
    a+=stones(0,490,380,650,70,3,(2,6),('#f0dcae','#a98348','#caa466'))+''.join(f'<path d="M{x} 364q{r.randint(-14,14)} 50 {r.randint(-10,14)} {r.randint(80,150)}" stroke="#2c241a" stroke-width="{r.uniform(3,6):.1f}" fill="none" stroke-linecap="round" filter="url(#b1)"/>' for x in range(524,1000,48))
    a+=g(''.join(f'<path d="M{x+r.randint(-8,8)} {520+r.randint(-26,26)}l6 -7l7 5l-3 8l-8 1Z" fill="#f4efe0"/>' for x in range(514,1000,13)),'v2')
    a+=grass(0,498,lambda x:354,420,20,DRY,2)+grass(502,1000,lambda x:366,160,12,DRY+GRN,3)
    for x,h,w,c,b,s,sd,st in ((90,136,112,'#93a552','#b0935f','round',2,3),(214,150,116,'#95a04a','#6b5844','round',4,1),(330,160,104,'#aebfae','#6b6250','spread',5,1),(440,112,92,'#93a552','#b0935f','round',9,3),(600,164,150,'#8fa86c','#94492f','flat',6,1),(762,258,158,'#73934a','#7d7263','up',7,1),(914,152,140,'#8fa86c','#94492f','flat',8,1)): a+=tree(x,360,h,w,c,b,s,sd,stems=st,dens=1.5)
    a+=grass(0,498,lambda x:358,160,15,DRY,8)
    l=''.join(num(n,x,y) for n,x,y in ((1,90,188),(1,440,214),(2,600,164),(2,914,176),(3,762,66)))+tx(248,470,'sandy, acid, rain-washed',23,'#fff',700,'middle','#6b4a20')+tx(248,502,'little salt',22,'#fff',600,'middle','#6b4a20')+tx(752,610,'clay, alkaline, rich in sodium',23,'#fff',700,'middle','#2c241a')
    fig('thorn-soils.svg',W,H,'Two soils in Manyeleti and the thorn trees that mark them','Left, pale sandy soil with small flaky-barked thorns among bushwillows and silver cluster-leaf. Right, dark cracked clay with white salt crystals, flat-topped red thorns and a tall knob thorn.',a,l)
def sticky():
    W,H=1000,620; r=random.Random(2); a=paper(W,H); l=ln('M640 30V590','#cdbd92',1.6)
    a+=leaflet(160,520,-90,420,178,'#7ba24a',sc=7)+leaflet(450,520,-90,420,158,'#6f9a45')
    gs=''
    for k in range(7):
        t=(k+.5)/7; w=89*lw(t)
        for s in (1,-1): gs+=f'<circle cx="{160+s*w*.95:.1f}" cy="{520-420*t:.1f}" r="8" fill="#e9b93f"/>'
    for _ in range(24): t=r.uniform(.1,.9); w=89*lw(t); gs+=f'<circle cx="{160+r.uniform(-.74,.74)*w:.1f}" cy="{520-420*t:.1f}" r="{r.uniform(3.5,5.5):.1f}" fill="#f0c95c"/>'
    a+=g(gs,'podS')+pod(790,130,440,54,'#a0692f',turn=250,a0=34,beads=8,dip=.38,gl=6)
    l+=lead(300,96,240,176)+num(1,306,88)+num(2,566,88)+num(3,720,70)+''.join(tx(x,578,t,24,INK,700,'middle') for x,t in ((160,'Sticky thorn'),(450,'Sweet thorn'),(820,'Sticky thorn pod')))
    fig('thorn-sticky.svg',W,H,'The leaflet and pod of the sticky thorn','Left, a greatly enlarged leaflet of the sticky thorn with a scalloped edge and small glands on the margin and the surface. Next to it a leaflet of sweet thorn with a smooth edge. Right, a sticky thorn pod curled into a ring, pinched between the seeds and dotted with glands.',a,l)
def mosq(x,y,s=1): return f'<g transform="translate({x} {y}) scale({s})" stroke="#2b2018" fill="none" stroke-linecap="round"><path d="M-2 2l-14 16l-6 14M2 2l-2 20l-8 12M6 2l12 14l4 16M10 0l18 4l10 14" stroke-width="1.4"/><path d="M8 -4l14 8" stroke-width="2"/><ellipse cx="-12" cy="-6" rx="15" ry="4" transform="rotate(24 -12 -6)" fill="#4a3626" stroke="none"/><ellipse cx="4" cy="-3" rx="7" ry="5" fill="#2b2018" stroke="none"/><path d="M2 -6C-8 -22 -26 -28 -32 -22C-28 -14 -12 -6 2 -6Z" fill="#e8eef0" opacity=".75" stroke="#9aa5a8" stroke-width=".8"/></g>'
def fever():
    W,H=1000,680; r=random.Random(5); a=skyb(W,H,400,clouds=5,seed=6)+soil('M0 404C300 392 700 412 1000 400V680H0Z','#b9a15c','#8a7440')+grass(0,660,lambda x:410,700,20,GRN+DRY,2)
    for x,y,h,w,sd in ((96,470,360,190,3),(480,476,330,180,8),(286,500,420,236,5)): a+=tree(x,y,h,w,'#a3b248','#cfc14a','up',sd,low=.36,trunk=.05,dens=1.5)
    a+='<path d="M0 560C200 516 500 520 630 552C690 590 560 680 0 680Z" fill="#4f7c84"/><path d="M0 560C200 516 500 520 630 552C600 560 300 548 0 590Z" fill="#cfe3e0" opacity=".65" filter="url(#b5)"/>'+''.join(f'<path d="M{x-5} 575C{x-9} 610 {x+9} 640 {x} 676H{x+20}C{x+26} 640 {x+14} 610 {x+12} 575Z" fill="#c9be56" opacity=".28" filter="url(#b3)"/>' for x in (96,286,480))
    a+=''.join(f'<g transform="translate({x} {y})" stroke="#1e2f33" stroke-width="3.2" fill="none" stroke-linecap="round"><path d="M0 0q6 10 3 24"/><path d="M0 0l-4 -5M3 24l-5 5M4 24l6 4M1 12l-7 3M3 14l8 2" stroke-width="1.6"/></g>' for x,y in ((80,600),(150,622),(250,596),(330,626),(430,600),(200,640)))
    a+=grass(0,640,lambda x:566-40*math.sin(math.pi*min(1,x/640)),300,34,GRN,6)+mosq(190,470,1.15)+mosq(360,500,1)+mosq(566,500,1.1)
    a+='<g filter="url(#ds)"><rect x="664" y="60" width="304" height="580" rx="10" fill="#f8f2e1"/></g>'
    a+='<clipPath id="bk"><rect x="690" y="132" width="252" height="286" rx="4"/></clipPath><g clip-path="url(#bk)"><rect x="690" y="132" width="252" height="286" fill="#b0854f"/><rect x="690" y="132" width="252" height="206" fill="#d8bd78"/><rect x="690" y="156" width="252" height="64" fill="#7fa63a"/><rect x="690" y="132" width="252" height="26" fill="#eedd6a"/><rect x="690" y="132" width="252" height="286" filter="url(#soilT)" opacity=".5"/>'+''.join(f'<ellipse cx="{r.uniform(690,942):.0f}" cy="{r.uniform(162,216):.0f}" rx="6" ry="4.4" fill="{jit("#8fbb3f",r,.2)}" stroke="#4f7a1e" stroke-width=".8"/>' for _ in range(120))+''.join(f'<path d="M{x} 224v110" stroke="#a5823f" stroke-width="1.4" opacity=".6"/>' for x in range(694,942,7))+'</g>'
    a+=g(''.join(f'<circle cx="{r.uniform(692,940):.0f}" cy="{r.uniform(124,136):.0f}" r="{r.uniform(3,6):.1f}" fill="{jit("#f2e36c",r,.15)}"/>' for _ in range(90)),'v2')
    a+=g('<path d="M784 120C790 150 796 190 806 222C816 230 828 228 836 216C844 186 850 150 858 120Z" fill="#33271c"/>','barkV')
    l=tx(816,100,'Bark under a lens',24,INK,700,'middle')+num(3,718,146)+num(4,718,196)+lead(820,278,820,226)+num(5,820,284)+tx(690,466,'yellow powder outside',21,INK,600)+tx(690,498,'green, feeding layer',21,INK,600)+tx(690,530,'wound turns black',21,INK,600)+num(1,286,60)+num(2,560,604)
    fig('thorn-fever.svg',W,H,'Why the fever tree got its name, and what its bark does','Left, yellow-barked trees stand beside a shallow pan where mosquito larvae hang under the surface and mosquitoes fly above it. Right, a block of bark: yellow powder on the outside, a green layer that makes food, and a black scar where the bark was damaged.',a,l)
def eles():
    W,H=1000,560; a=''; l=''
    for i,(yr,v,t) in enumerate(((1993,1,'fence removed'),(1996,3,'first count of damage'),(1998,7,'damage up 73%'))):
        x=i*333.4
        a+=f'<svg x="{x}" y="0" width="333" height="420" viewBox="0 0 333 420">'+skyb(333,420,170,clouds=2,seed=3+i).replace('skyg',f'sg{i}')+soil('M0 170C110 164 220 176 333 168V420H0Z','#c9a468','#94703f',f'so{i}')+grass(0,333,lambda x:174,240,12,DRY,2+i)
        a+=tree(60,206,110,84,'#7f9a45','#6b5844','round',3+i,dens=1.2)+(tree(276,200,120,90,'#8a9a4c','#6b5844','spread',6+i,dens=1.2) if i<2 else tree(276,200,110,90,'#000','#8d8272','round',9,bare=True))+grass(0,333,lambda x:230,260,15,DRY,5+i)
        for k,(ex,ey,s,fl) in enumerate({1:[(166,340,.5,0)],3:[(84,262,.33,0),(246,284,.36,1),(150,370,.42,0)],7:[(58,246,.27,0),(168,240,.27,0),(276,250,.27,1),(84,316,.31,0),(236,322,.31,1),(92,392,.34,0),(236,396,.34,0)]}[v]): a+=elephant(ex,ey,s,fl)
        a+=grass(0,333,lambda x:396,300,22,DRY,8+i)+'</svg>'
        l+=(f'<rect x="{x-2}" y="0" width="4" height="420" fill="#f8f2e1"/>' if i else '')+tx(x+166,46,str(yr),30,'#fff',700,'middle','#3a5260')+tx(x+166,462,'about '+str(v),30,'#1f3b57',700,'middle')+tx(x+166,498,t,22,'#5b5140',600,'middle')
    l+=tx(500,540,'elephants for every 1 000 hectares',22,INK,700,'middle')
    fig('thorn-elephants.svg',W,H,'Elephants in the Sabi Sand after the fence with Kruger came down','Three panels. In 1993, about one elephant for every thousand hectares; in 1996, about three; in 1998, about seven. Visible damage to trees on a road transect in the south rose by 73 per cent between 1996 and 1998.',paper(W,H)+a,l)
A=sys.argv[1:] or 'pods thorns leaflets cal slope knob seeds ithala spines soils sticky fever eles'.split()
for n in A: globals()[n]()
run()
