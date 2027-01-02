import math,random
src=open('figs.py').read(); exec(src[:src.index('# ---------- 1 call')])
s2=open('succ_figs.py').read(); exec(s2[s2.index("CR='"):s2.index('# ---------- 1 impala')])
# ---- fruit, drawn by its length and width in px
def fr4(x,y,L,W,c,e,wing=None,rim=None,five=False,stalk=14):
    w=W/2; h=L/2; wing=wing or c
    d=f'M{x} {y-h*.9:.1f}C{x-w*.35:.1f} {y-h*1.04:.1f} {x-w:.1f} {y-h*.9:.1f} {x-w:.1f} {y-h*.05:.1f}C{x-w:.1f} {y+h*.75:.1f} {x-w*.35:.1f} {y+h*1.04:.1f} {x} {y+h*.92:.1f}C{x+w*.35:.1f} {y+h*1.04:.1f} {x+w:.1f} {y+h*.75:.1f} {x+w:.1f} {y-h*.05:.1f}C{x+w:.1f} {y-h*.9:.1f} {x+w*.35:.1f} {y-h*1.04:.1f} {x} {y-h*.9:.1f}Z'
    o=ln(f'M{x} {y-h*.9:.1f}v{-stalk}',e,max(2.2,L*.02))+f'<path d="{d}" fill="{wing}" stroke="{rim or e}" stroke-width="{2.6 if rim else 1.8}"/>'
    n=max(5,int(L/16))
    for k in range(n):
        t=(k+.5)/n; Y=y-h*.72+h*1.42*t; q=math.sqrt(max(0,1-((Y-y)/h)**2))
        for s in (-1,1): o+=ln(f'M{x+s*w*.2:.1f} {y+(Y-y)*.72:.1f}L{x+s*w*q*.9:.1f} {Y:.1f}',e,1,'opacity=".4"')
    o+=f'<ellipse cx="{x}" cy="{y}" rx="{w*.27:.1f}" ry="{h*.72:.1f}" fill="{c}" stroke="{e}" stroke-width="1.6"/>'
    for dx in ((-.13,.13) if five else (0,)): o+=f'<path d="M{x+dx*w:.1f} {y-h*.94:.1f}Q{x+dx*w*1.2+w*.17:.1f} {y} {x+dx*w:.1f} {y+h*.96:.1f}Q{x+dx*w*1.2-w*.17:.1f} {y} {x+dx*w:.1f} {y-h*.94:.1f}Z" fill="{wing}" stroke="{rim or e}" stroke-width="1.6"/>'
    return o
def fr1(x,y,L,W,c,e,nut,stalk=12):
    w=W/2; h=L/2
    d=f'M{x} {y-h:.1f}C{x-w*.7:.1f} {y-h:.1f} {x-w:.1f} {y-h*.5:.1f} {x-w:.1f} {y}C{x-w:.1f} {y+h*.6:.1f} {x-w*.6:.1f} {y+h:.1f} {x-w*.12:.1f} {y+h:.1f}L{x} {y+h*.9:.1f}L{x+w*.12:.1f} {y+h:.1f}C{x+w*.6:.1f} {y+h:.1f} {x+w:.1f} {y+h*.6:.1f} {x+w:.1f} {y}C{x+w:.1f} {y-h*.5:.1f} {x+w*.7:.1f} {y-h:.1f} {x} {y-h:.1f}Z'
    o=ln(f'M{x} {y-h:.1f}v{-stalk}',e,2.6)+f'<path d="{d}" fill="{c}" stroke="{e}" stroke-width="2"/>'
    for k in range(9):
        t=-.72+k*.18; q=math.sqrt(1-t*t)
        for s in (-1,1): o+=ln(f'M{x+s*w*.24:.1f} {y+t*h*.8:.1f}L{x+s*w*q*.9:.1f} {y+t*h:.1f}',e,1.1,'opacity=".45"')
    return o+f'<ellipse cx="{x}" cy="{y}" rx="{w*.27:.1f}" ry="{h*.6:.1f}" fill="{nut}" stroke="{e}" stroke-width="1.8"/>'
COL={'river':('#b9a05c','#7c6530','#d5c180'),'lead':('#a9b08c','#6b7454','#ccd2b4'),'velvet':('#a5562c','#6c3015','#cf8a45'),'russet':('#8d4322','#5a2712','#b86a35'),'flame':('#d99a8a','#9a5a4c','#f1d3c8'),'red':('#8e3f25','#5b2413','#b86746'),'knob':('#b79c62','#7c6530','#e2cf9c'),'weep':('#7c3226','#4f1b13','#b2594a'),'large':('#b08a48','#74562a','#dcc185')}
def f_(k,x,y,L,W,**a): c,e,w=COL[k]; return fr4(x,y,L,W,c,e,w,**a)
def fruits():
    W,H=1000,800; S=38; b=f'<rect width="{W}" height="{H}" fill="{CR}"/>'
    row=[('river',1.5,1.2,'River'),('lead',1.7,1.5,'Leadwood'),('velvet',2,1.7,'Velvet'),('russet',2.4,2,'Russet'),('flame',2.5,2.3,'Flame creeper'),('knob',3,2.5,'Knobbly creeper'),('red',3,2.5,'Red')]
    for i,(k,l,w,t) in enumerate(row):
        x=82+i*139; b+=f_(k,x,150,l*S,w*S,**({'rim':'#d9a441'} if k=='russet' else {'five':True} if k=='knob' else {}))+num(i+1,x,48)
        for j,p in enumerate(t.split(' ')): b+=tx(x,246+j*26,p,21,INK,700,'middle')
    y=520
    b+=f'<ellipse cx="190" cy="{y}" rx="{3.5*S}" ry="{5*S}" fill="none" stroke="#a08a5a" stroke-width="3" stroke-dasharray="9 8"/>'+f_('large',190,y,5.5*S,5*S,stalk=36)+f_('weep',436,y,5.5*S,4.5*S,stalk=22)
    b+=fr1(618,y,4*S,2.6*S,'#e5b3a8','#99584d','#c98577')+fr1(762,y,6*S,2.8*S,'#8c2b45','#561326','#6b1a31')+fr1(906,y,4*S,2.7*S,'#cdc77e','#85803f','#aaa35a')
    for n,x,t in ((8,190,'Large-fruited'),(9,436,'Weeping')): b+=num(n,x+(150 if n==8 else 84),360)+tx(x,752,t,23,INK,700,'middle')
    for n,x,t in ((10,618,'Silver'),(11,762,'Purple-pod'),(12,906,'Lebombo')): b+=num(n,x,350)+tx(x,752,t,23,INK,700,'middle')
    b+=ln(f'M30 782h{2*S}M30 774v16M{30+2*S} 774v16',INK,3)+tx(44+2*S,789,'2 cm',21,INK,700)
    b+=ln('M540 400V770','#c9bfa0',2,'stroke-dasharray="5 7"')
    svg('bush-fruits.svg',W,H,'The winged fruits of the twelve plants, to one scale','Top row, seven small four-winged fruits, from the river bushwillow at one and a half centimetres to the red bushwillow at three; the knobbly creeper has five wings. Below, the large-fruited bushwillow with a dashed line for its biggest fruits of ten centimetres, and the rusty weeping bushwillow. Right, three flat cluster-leaf fruits, each with one wing all the way round: pink, purple-red and greenish yellow.',b)
def lf(x,y,L,W,kind,c,e,mid='#eef3d6'):
    w=W/2; A=lambda p:p
    P={'ell':f'M0 0C{-w*1.05:.1f} {-L*.18:.1f} {-w*1.15:.1f} {-L*.72:.1f} 0 {-L}C{w*1.15:.1f} {-L*.72:.1f} {w*1.05:.1f} {-L*.18:.1f} 0 0Z',
       'obl':f'M0 0C{-w*1.25:.1f} {-L*.04:.1f} {-w*1.2:.1f} {-L*.9:.1f} 0 {-L}C{w*1.2:.1f} {-L*.9:.1f} {w*1.25:.1f} {-L*.04:.1f} 0 0Z',
       'obo':f'M0 0C{-w*.5:.1f} {-L*.28:.1f} {-w*1.5:.1f} {-L*.78:.1f} {-w*.55:.1f} {-L*.95:.1f}Q0 {-L*1.03:.1f} {w*.55:.1f} {-L*.95:.1f}C{w*1.5:.1f} {-L*.78:.1f} {w*.5:.1f} {-L*.28:.1f} 0 0Z',
       'rnd':f'M0 0C{-w*1.3:.1f} {L*.02:.1f} {-w*1.35:.1f} {-L*.96:.1f} 0 {-L}C{w*1.35:.1f} {-L*.96:.1f} {w*1.3:.1f} {L*.02:.1f} 0 0Z',
       'wav':f'M0 0C{-w*.9:.1f} {-L*.1:.1f} {-w*.7:.1f} {-L*.25:.1f} {-w*1.02:.1f} {-L*.38:.1f}C{-w*1.15:.1f} {-L*.5:.1f} {-w*.7:.1f} {-L*.6:.1f} {-w*.85:.1f} {-L*.75:.1f}C{-w*.8:.1f} {-L*.92:.1f} {-w*.3:.1f} {-L:.1f} 0 {-L}C{w*.3:.1f} {-L:.1f} {w*.75:.1f} {-L*.95:.1f} {w*.9:.1f} {-L*.8:.1f}C{w*1.1:.1f} {-L*.66:.1f} {w*.7:.1f} {-L*.55:.1f} {w*.98:.1f} {-L*.42:.1f}C{w*1.1:.1f} {-L*.25:.1f} {w*.6:.1f} {-L*.05:.1f} 0 0Z'}[kind]
    o=f'<g transform="translate({x} {y})">'+ln('M0 0v16',e,4)+f'<path d="{P}" fill="{c}" stroke="{e}" stroke-width="2"/>'+ln(f'M0 0V{-L*.95:.1f}',mid,2.2)
    for k in range(1,6):
        t=k/6.5
        for s in (-1,1): o+=ln(f'M0 {-L*t:.1f}Q{s*w*.45:.1f} {-L*(t+.05):.1f} {s*w*.62:.1f} {-L*(t+.11):.1f}',mid,1.3,'opacity=".8"')
    return o+'</g>'
def leaves():
    W,H=1000,830; S=19; b=f'<rect width="{W}" height="{H}" fill="{CR}"/>'
    A=[(1,'Red',13,7.5,'ell','#6f9a45','#40602a'),(2,'Large-fruited',14,9,'ell','#7ea052','#4b672f'),(3,'Velvet',14,8.5,'obl','#6d8f55','#415c34'),(4,'Weeping',12,4.5,'ell','#7f9c6b','#4a6240'),(5,'Russet',7,3,'ell','#74934e','#5b4326'),(6,'Leadwood',8,3,'wav','#a8b79f','#6d7c66')]
    B=[(7,'River',5,2,'ell','#7fa050','#48642c'),(8,'Flame creeper',4.5,4,'rnd','#4f8142','#2f5428'),(9,'Knobbly creeper',10,5.5,'ell','#5d8a47','#37592c'),(10,'Silver',12,3.6,'obo','#b9c9bd','#73877b'),(11,'Purple-pod',7.5,3,'obo','#5f8f4f','#38592f'),(12,'Lebombo',10,4.5,'obo','#77a04c','#446429')]
    for R,y in ((A,330),(B,690)):
        for i,(n,t,l,w,k,c,e) in enumerate(R):
            x=(92,264,444,606,746,886)[i] if R is A else (82,220,398,572,730,892)[i]
            b+=lf(x,y,l*S,w*S,k,c,e)
            if n==1: b+=ln(f'M{x} {y-l*S}q9 -7 4 -15q-5 -7 7 -13','#40602a',4)
            if n==3:
                for q in range(6): b+=ln(f'M{x-58} {y-50-q*34}q58 -16 116 0','#d9e3bd',1.2,'opacity=".7"') if 50+q*34<l*S-40 else ''
            if n==4: b+=f'<path transform="translate({x} {y})" d="M0 0C45 -41 49 -164 0 -228Z" fill="#d6ddd6" stroke="#4a6240" stroke-width="2"/>'
            if n==5: b+=f'<path transform="translate({x} {y})" d="M0 0C30 -24 33 -96 0 -133Z" fill="#a47748" stroke="#5b4326" stroke-width="2"/>'
            if n==10:
                for q in range(9): b+=ln(f'M{x-16+q*4} {y-110-q%3*18}v-44','#eef4ee',1.3)
            b+=num(n,x+(46 if n in (1,2,3) else 40),y-l*S-(26 if y>400 else 6) if n not in (1,2,3) else 36)
            for j,p in enumerate(t.split(' ')): b+=tx(x,y+46+j*26,p,21,INK,700,'middle')
    b+=ln(f'M860 800h{5*S}M860 792v16M{860+5*S} 792v16',INK,3)+tx(848,808,'5 cm',21,INK,700,'end')
    svg('bush-leaves.svg',W,H,'A leaf of each of the twelve plants, to one scale','Twelve leaves near their largest usual size. Red bushwillow with a small twisted tip; the broad large-fruited bushwillow; velvet bushwillow with a raised net of veins; the narrow weeping bushwillow, silvery underneath; the small russet bushwillow, brown underneath; the wavy grey leaf of leadwood; the small river bushwillow; the almost round flame creeper; knobbly creeper; and the three cluster-leaves, widest near the tip, one of them silvery.',b)
def cal():
    W,H=1000,760; b=f'<rect width="{W}" height="{H}" fill="{CR}"/>'; x0,w=310,54; M='JASONDJFMAMJ'
    for i,m in enumerate(M): b+=f'<rect x="{x0+i*w}" y="64" width="{w-3}" height="660" fill="{"#f1ead2" if i%2 else "#f7f2e2"}"/>'+tx(x0+i*w+w/2,48,m,23,INK,700,'middle')
    D=[('Weeping bushwillow',0,4,'#e9dfa0'),('Flame creeper',1,5,'#d63a2f'),('Knobbly creeper',1,5,'#f7e6dd'),('Large-fruited bushwillow',1,5,'#c8cf6a'),('Velvet bushwillow',1,5,'#d4d27a'),('River bushwillow',2,5,'#efe6b8'),('Russet bushwillow',2,5,'#efe3a4'),('Silver cluster-leaf',2,7,'#eee8b0'),('Red bushwillow',2,8,'#c9d45e'),('Lebombo cluster-leaf',3,8,'#fbfbf2'),('Purple-pod cluster-leaf',4,10,'#fbf7e4'),('Leadwood',4,9,'#efe2a0')]
    for k,(t,a,z,c) in enumerate(D):
        y=78+k*53; b+=tx(18,y+28,t,22,INK,700)+f'<rect x="{x0+a*w+3}" y="{y}" width="{(z-a)*w-9}" height="38" rx="19" fill="{c}" stroke="{"#8f2219" if "Flame" in t else "#8d8248"}" stroke-width="2.2" {"stroke-dasharray=\'7 6\'" if "Purple" in t else ""}/>'
    svg('bush-calendar.svg',W,H,'When each of the twelve plants flowers','A chart from July to June. Weeping bushwillow July to October. Flame creeper, knobbly creeper, large-fruited and velvet bushwillow August to November. River and russet bushwillow September to November. Silver cluster-leaf September to January. Red bushwillow September to February. Lebombo cluster-leaf October to February. Purple-pod cluster-leaf November to April, from Namibia. Leadwood November to March.',b)
def tree(x,y,h,w,c,tr='#6b5844',lean=0,seed=1,bare=False):
    r=random.Random(seed); o=ln(f'M{x} {y}C{x-6} {y-h*.3:.0f} {x+lean} {y-h*.4:.0f} {x+lean} {y-h*.62:.0f}',tr,max(5,h*.055))
    for d in (-1,1): o+=ln(f'M{x+lean*.8:.0f} {y-h*.42:.0f}Q{x+d*w*.2:.0f} {y-h*.55:.0f} {x+d*w*.34:.0f} {y-h*.72:.0f}',tr,max(3,h*.03))
    for _ in range(13): a=r.uniform(0,6.28); R=r.random()**.5; X=x+lean+math.cos(a)*R*w*.38; Y=y-h*.74+math.sin(a)*R*h*.19; q=w*.17; o+=f'<ellipse cx="{X:.0f}" cy="{Y:.0f}" rx="{q:.0f}" ry="{q*.72:.0f}" fill="{c}"/>'
    for _ in range(9): a=r.uniform(0,6.28); R=r.random()**.5; X=x+lean+math.cos(a)*R*w*.32; Y=y-h*.79+math.sin(a)*R*h*.13; q=w*.1; o+=f'<ellipse cx="{X:.0f}" cy="{Y:.0f}" rx="{q:.0f}" ry="{q*.6:.0f}" fill="#fff" opacity=".13"/>'
    return o
def slope():
    W,H=1000,600; b=f'<rect width="{W}" height="{H}" fill="url(#sky)"/>'
    Y=lambda x: 250+ (0 if x<180 else (x-180)*.17 if x<560 else 64.6+(x-560)*.42 if x<700 else 123.4+(x-700)*.35 if x<860 else 179.4+(x-860)*.05)
    b+='<path d="M0 250H180'+''.join(f'L{x} {Y(x):.0f}' for x in range(200,1001,20))+'V600H0Z" fill="#c9a26a"/><path d="M0 268H180'+''.join(f'L{x} {Y(x)+16+ (x/1000)*46:.0f}' for x in range(200,1001,20))+'V600H0Z" fill="#a5885f"/>'
    b+='<path d="M862 418C900 410 960 410 1000 412V470H880Z" fill="#9cc3d0"/>'
    b+=tree(60,252,118,92,'#7b9a4b',seed=2)+tree(150,252,112,84,'#a9bba9',seed=3)+tree(238,262,126,96,'#8f9a3f',seed=4)+tree(318,275,108,86,'#8f9a3f',seed=5)+tree(440,296,112,88,'#94793f',seed=6)+tree(534,312,118,90,'#8f9a3f',seed=7)
    b+=ln('M640 352C626 300 668 290 650 250C640 226 672 214 690 226','#7a6a50',5)+''.join(f'<ellipse cx="{x}" cy="{y}" rx="15" ry="9" fill="#5d8a47"/>' for x,y in ((636,310),(664,284),(642,256),(668,226),(692,232)))
    b+=tree(752,388,214,150,'#9aa88c','#9a958a',seed=8)
    b+=ln('M842 412C824 360 860 330 842 290C832 262 856 246 876 250','#7a6a50',5)+''.join(f'<circle cx="{x}" cy="{y}" r="12" fill="#d63a2f"/>' for x,y in ((838,372),(852,344),(846,312),(840,284),(858,256),(880,254)))
    b+='<path d="M900 424C930 408 975 410 1000 418V436H896Z" fill="#d9bd86"/>'+tree(946,420,120,104,'#7fa050',seed=9)
    for n,x,y in ((1,60,106),(2,150,112),(3,238,108),(3,318,138),(4,440,156),(5,668,186),(6,752,148),(7,876,214),(8,946,272)): b+=num(n,x,y)
    for x,t,y in ((100,'crest',330),(330,'midslope',350),(510,'bottomland',392),(690,'stream bank',470),(910,'river',520)): b+=tx(x,y,t,23,'#2b2013',700,'middle')
    b+=tx(20,570,'dry, shallow soil',21,'#2b2013',600)+tx(980,570,'deep, moister soil',21,'#2b2013',600,'end')
    svg('bush-slope.svg',W,H,'Where eight of the plants stood at Nkhuhlu, from the crest down to the Sabie River','A section from a dry crest on the left to the river on the right. On the crest large-fruited bushwillow, silver cluster-leaf and red bushwillow; red bushwillow on down the slope; russet bushwillow lower down; knobbly creeper on the bank of a seasonal stream; a tall leadwood; flame creeper in red flower on the river bank; and river bushwillow at the water.',b,sky(W,H))
def climbers():
    W,H=1000,760; b=f'<rect width="{W}" height="{H}" fill="{CR}"/>'
    b+=ln('M30 300C170 250 330 270 470 236','#8a7a5c',9)
    r=random.Random(5)
    for i in range(7):
        x=70+i*62; y=300-46*(1-abs(i-3)/3)*.45-i*9+8; b+=ln(f'M{x} {y-8:.0f}v-26','#7f8f4c',6)+f'<ellipse cx="{x}" cy="{y-40:.0f}" rx="9" ry="14" fill="#8fa24e" stroke="#5f6d35" stroke-width="1.5"/>'
        for a in range(-132,-46,12): L=64+r.random()*16; X,Y=x+L*math.cos(math.radians(a)),y-50+L*math.sin(math.radians(a)); b+=ln(f'M{x} {y-50:.0f}L{X:.0f} {Y:.0f}','#d1352a',2.6)+f'<circle cx="{X:.0f}" cy="{Y:.0f}" r="4" fill="#8f2219"/>'
    b+=ln('M540 300C680 262 830 280 980 250','#8a7a5c',9)
    for x,y in ((640,214),(760,206),(884,200)):
        b+=ln(f'M{x} 272V{y}','#7f8f4c',5)
        for k in range(44): a=k*360/44; L=46+r.random()*10; X,Y=x+L*math.cos(math.radians(a)),y+L*math.sin(math.radians(a)); b+=ln(f'M{x} {y}L{X:.0f} {Y:.0f}','#fff',3.6)+ln(f'M{x} {y}L{X:.0f} {Y:.0f}','#d8b3ab',1)+f'<circle cx="{X:.0f}" cy="{Y:.0f}" r="3.6" fill="#d65a2b"/>'
        b+=f'<circle cx="{x}" cy="{y}" r="13" fill="#f3d9d3"/>'
    b+=num(1,46,96)+num(2,566,96)+tx(250,356,'Flame creeper',25,INK,700,'middle')+tx(760,356,'Knobbly creeper',25,INK,700,'middle')
    b+=ln('M30 392H970','#d3c9a9',2)
    for i,x in enumerate((170,500,830)):
        b+=ln(f'M{x-30} 690V430','#9a8a6c',20)
        if i==0: b+=ln(f'M{x-22} 580Q{x+20} 570 {x+44} 540','#6f8f4a',8)+leaf(x+42,542,-40,112,70,'#4f8142','#2f5428')
        if i==1: b+=ln(f'M{x-22} 580Q{x+16} 574 {x+38} 556','#6f8f4a',8)+f'<g transform="translate({x+92} 640) rotate(38)">{leaf(0,0,0,104,64,"#c0a04a","#80682c")}</g>'+ln(f'M{x+46} 566q20 20 34 50','#8b8672',2.4,'stroke-dasharray="5 6"')
        if i==2: b+=f'<path d="M{x-22} 566Q{x+26} 566 {x+46} 604Q{x+10} 590 {x-22} 592Z" fill="#8a7147" stroke="#57452a" stroke-width="2.4"/>'
        b+=num(i+3,x-82,440)
    for x,t in ((170,'leaf on its stalk'),(500,'blade falls'),(830,'stalk hardens to a hook')): b+=tx(x,736,t,23,INK,700,'middle')
    svg('bush-climbers.svg',W,H,'Two climbing bushwillows and how they hold on','Top left, a branch of flame creeper with upright flowers of crimson stamens. Top right, knobbly creeper with round white heads and orange-red tips. Below, three stages: a leaf on its stalk, the blade falling away, and the stalk left behind as a hard curved spine.',b)
def age():
    W,H=1000,560; b=f'<rect width="{W}" height="{H}" fill="{CR}"/>'; S=330
    def disc(x,y,R,n,wob=0):
        o=f'<circle cx="{x}" cy="{y}" r="{R+9:.0f}" fill="#8c8377" stroke="#5d564d" stroke-width="2"/><circle cx="{x}" cy="{y}" r="{R:.0f}" fill="#d2b183"/><circle cx="{x}" cy="{y}" r="{R*.84:.0f}" fill="#5f3f28"/>'
        for k in range(1,n): o+=f'<circle cx="{x}" cy="{y}" r="{R*k/n:.1f}" fill="none" stroke="#3c2616" stroke-width="{1.1 if n<30 else .8}" opacity=".6"/>'
        return o
    b+=disc(250,240,.33*S,44)+disc(720,240,.6*S,11)
    b+=tx(250,470,'more than 1 000 years',26,INK,700,'middle')+tx(250,504,'0.33 mm of wood a year',22,INK,500,'middle')+tx(720,470,'about 300 years',26,INK,700,'middle')+tx(720,504,'2 mm of wood a year',22,INK,500,'middle')
    b+=num(1,104,120)+num(2,480,90)+ln(f'M40 536h{.5*S}M40 528v16M{40+.5*S} 528v16',INK,3)+tx(40+.5*S+14,543,'50 cm',21,INK,700)
    svg('bush-leadwood-age.svg',W,H,'Two leadwood trunks: the smaller one is the older one','Two cut trunks drawn to one scale. The left one is about two thirds of a metre across and more than a thousand years old. The right one, from a moister place, is about one point two metres across and only about three hundred years old.',b)
def browse():
    W,H=1000,640; g=570; S=86; b=f'<rect width="{W}" height="{H}" fill="url(#sky)"/><path d="M0 {g}H{W}V{H}H0Z" fill="#cbab76"/>'
    for a,z,c in ((0,1.5,'#e8c27a'),(1.5,2.5,'#d99a5a'),(2.5,5.5,'#b9673f')): b+=f'<rect x="60" y="{g-z*S:.0f}" width="640" height="{(z-a)*S:.0f}" fill="{c}" opacity=".3"/>'
    b+=tree(330,g,560,470,'#8f9a3f',seed=11)+tree(590,g,190,140,'#8f9a3f',seed=12)
    for z,t,c,n in ((1.5,'impala: 1.5 m','#8a641f',1),(2.5,'kudu: 2.5 m','#8a4a1c',2),(5.5,'giraffe: 5.5 m','#7a2f17',3)): b+=ln(f'M60 {g-z*S:.0f}H716',c,3.5,'stroke-dasharray="10 8"')+num(n,742,g-z*S)+tx(776,g-z*S+9,t,25,INK,700)
    svg('bush-browse.svg',W,H,'How high impala, kudu and giraffe can feed on a bushwillow','A bushwillow about six and a half metres tall with three lines across it. Impala reach one and a half metres, kudu two and a half metres and giraffe five and a half metres. A small bushwillow beside it is within reach of all three.',b,sky(W,H))
def regrow():
    W,H=1000,560; g=420; b=f'<rect width="{W}" height="{H}" fill="url(#sky)"/><path d="M0 {g}H{W}V{H}H0Z" fill="#cfae74"/>'
    def gauge(x,f): return f'<rect x="{x}" y="200" width="44" height="210" rx="9" fill="#fffaf0" stroke="{INK}" stroke-width="3"/><rect x="{x+5}" y="{405-200*f:.0f}" width="34" height="{200*f:.0f}" rx="5" fill="#b3592c"/>'
    b+=tree(150,g+4,330,240,'#aebfae',seed=21)+gauge(272,.92)
    for x,f,hs in ((470,.26,(56,74,64,48)),(800,.3,(150,186,168,130))):
        b+=gauge(x+122,f)+f'<path d="M{x-26} {g+4}V370H{x+26}V{g+4}Z" fill="#7d6850" stroke="#57452f" stroke-width="2.5"/><ellipse cx="{x}" cy="370" rx="26" ry="9" fill="#e0c08f" stroke="#57452f" stroke-width="2"/>'
        for k,h in enumerate(hs): d=(-22,-9,9,22)[k]; b+=ln(f'M{x+d} 372Q{x+d*1.6} {372-h*.5:.0f} {x+d*2.4:.0f} {372-h}','#8a7a5c',4)+''.join(f'<ellipse cx="{x+d*(1+1.4*t)+q*12:.0f}" cy="{372-h*t:.0f}" rx="13" ry="6" transform="rotate({-q*35} {x+d*(1+1.4*t)+q*12:.0f} {372-h*t:.0f})" fill="#aebfae" stroke="#73877b"/>' for t in (.45,.72,1) for q in (-1,1))
    for n,x in ((1,36),(2,390),(3,712)): b+=num(n,x,50)
    b+=tx(294,182,'stored food',20,INK,700,'middle')
    for x,t,u in ((170,'uncut tree','full store'),(510,'cut again and again','store drained'),(840,'18 months later','still not refilled')): b+=tx(x,480,t,24,'#2b2013',700,'middle')+tx(x,512,u,21,'#2b2013',500,'middle')
    svg('bush-regrow.svg',W,H,'What repeated cutting does to a silver cluster-leaf','Three panels, each with a gauge of stored food. A whole tree with a full gauge. A stump with short new shoots after many cuts, the gauge almost empty. A stump eighteen months later with longer shoots, but the gauge still low.',b,sky(W,H))
def wasp(x,y,s=1): return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="20" ry="8" fill="#2b2118"/><ellipse cx="-24" cy="-2" rx="11" ry="9" fill="#2b2118"/><circle cx="-38" cy="-3" r="7.5" fill="#2b2118"/><path d="M-22 -8Q-10 -36 12 -38Q16 -20 -10 -8Z" fill="#fff" opacity=".85" stroke="#6a6a6a" stroke-width="1.5"/>'+ln('M20 2L38 12M-42 -8L-56 -20M-20 6L-28 20M-8 7L-10 22M4 7L10 21','#2b2118',2.4)+'</g>'
def riv():
    W,H=1000,460; b=f'<rect width="{W}" height="{H}" fill="{CR}"/>'
    for x in (334,667): b+=ln(f'M{x} 24V436','#d3c9a9',2)
    b+=f_('river',170,230,230,190,stalk=30)+wasp(246,132,1.25)
    c,e,w=COL['river']; b+=f_('river',500,230,230,190,stalk=30)+f'<ellipse cx="500" cy="230" rx="36" ry="86" fill="#f4ead0" stroke="{e}" stroke-width="3"/><path d="M482 186C470 214 492 222 482 246C474 270 496 284 512 276C528 264 510 250 518 228C526 206 506 176 482 186Z" fill="#fffdf2" stroke="#9a8a5a" stroke-width="2.5"/>'+ln('M484 208h26M482 228h32M484 250h28','#c9bd93',2)+'<circle cx="492" cy="190" r="4" fill="#5b4326"/>'
    b+='<g transform="translate(838 210)"><path d="M-70 40C-60 -18 -18 -50 30 -40C58 -36 66 -16 62 2C56 44 10 66 -30 58Z" fill="#17181b"/><path d="M-62 44L-130 92L-112 100L-40 58Z" fill="#17181b"/><path d="M-50 30C-30 2 6 -4 26 4L-14 34Z" fill="#f4f4f0"/><path d="M62 -18L92 -8L62 0Z" fill="#2c2c2c"/><circle cx="44" cy="-18" r="5" fill="#fff"/><circle cx="45" cy="-18" r="2.6" fill="#111"/></g>'+ln('M824 268v34M850 264v36','#2c2c2c',4)+ln('M700 304H976','#8a7a5c',10)+f_('river',944,236,60,50,stalk=40)
    for n,x in ((1,44),(2,372),(3,706)): b+=num(n,x,52)
    for x,t,u in ((170,'a wasp lays an egg','in the fruit'),(500,'the grub eats the seed',''),(834,'a black tit opens','the fruit for the grub')): b+=tx(x,390,t,23,INK,700,'middle')+tx(x,420,u,23,INK,700,'middle')
    svg('bush-river-wasp.svg',W,H,'A wasp, a seed and a bird at the river bushwillow','Three panels. A small wasp on a winged fruit. The fruit opened to show a pale grub where the seed should be. A southern black tit, black with a white wing bar, beside a fruit on a twig.',b)
def purple():
    W,H=1000,620; b=f'<rect width="{W}" height="{H}" fill="url(#sky)"/>'
    b+=ln('M40 600C120 420 330 250 620 190C760 162 880 190 970 262','#6d6258',15)+ln('M40 600C120 420 330 250 620 190C760 162 880 190 970 262','#8b8077',7)
    pts=[(150,436,-62),(262,338,-58),(380,268,-66),(508,218,-76),(640,186,-90),(770,178,-100),(884,210,-60)]
    for i,(x,y,a) in enumerate(pts):
        q=math.radians(a); X,Y=x+74*math.cos(q),y+74*math.sin(q); b+=ln(f'M{x} {y}L{X:.0f} {Y:.0f}','#6b3145',9)
        for d in (-78,-46,-16,16,46,78): b+=leaf(X,Y,a+d,74,32,'#5f8f4f','#38592f')
        if i in (1,3,5):
            b+=ln(f'M{X:.0f} {Y:.0f}l{86*math.cos(q):.0f} {86*math.sin(q):.0f}','#8f8f58',3)
            for k in range(11): t=.25+k*.07; u=X+86*t*math.cos(q)*1.02; v=Y+86*t*math.sin(q)*1.02; b+=f'<circle cx="{u+(7 if k%2 else -7):.0f}" cy="{v:.0f}" r="6.5" fill="#fffbe6" stroke="#bda84a" stroke-width="1.6"/>'
    for x,y,s in ((330,424,1),(404,452,.95),(366,500,.9)): b+=ln(f'M384 282Q{x} 330 {x} {y-70}','#6b3145',3)+fr1(x,y,140*s,62*s,'#8c2b45','#561326','#6b1a31')
    for x,y,s in ((690,352,1),(768,372,.95)): b+=ln(f'M642 196Q{x} 236 {x} {y-70}','#6b3145',3)+fr1(x,y,140*s,62*s,'#8c2b45','#561326','#6b1a31')
    b+=num(1,90,420)+num(2,606,60)+num(3,500,470)+ln('M476 470H440',NAVY,3)+num(4,860,62)+ln('M838 62L782 40',NAVY,3)
    svg('bush-purplepod.svg',W,H,'A branch of purple-pod cluster-leaf','A long grey arching branch with short stiff purple side twigs standing straight out from it. Each ends in a tight bunch of small leaves. Some carry a slender spike of cream flowers, others hang flat plum-red pods.',b,sky(W,H))
if __name__=='__main__':
    for f in (fruits,leaves,cal,slope,climbers,age,browse,regrow,riv,purple): f()
