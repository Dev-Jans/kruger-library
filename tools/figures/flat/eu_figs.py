import math,random
src=open('figs.py').read(); exec(src[:src.index('# ---------- 1 call')])
G1='#6f9a4e'; G2='#4f7a38'; G3='#8fb565'; GD='#33542a'; BK='#6b5f50'; BKD='#4b4238'; GR='#9a9a90'
ld=lambda a,b,c,d: f'<path d="M{a} {b}L{c} {d}" stroke="{NAVY}" stroke-width="3"/>'
def spine(x,y,d,L): return f'<path d="M{x} {y}l{d*L} {-L*.5:.1f}M{x} {y}l{d*L} {L*.35:.1f}" stroke="#3b342c" stroke-width="3" stroke-linecap="round"/>'
def branches():
    W,H=1000,560; b=f'<rect width="{W}" height="{H}" fill="#fbf8ef"/>'
    # 1 cooperi: inverted-heart segments; widest near the base of each segment
    cx=175
    def seg(y,h,w):   # y = bottom
        return f'M{cx-16} {y}C{cx-w*1.02:.0f} {y+6} {cx-w*1.08:.0f} {y-h*.42:.0f} {cx-w*.62:.0f} {y-h*.66:.0f}C{cx-w*.36:.0f} {y-h*.84:.0f} {cx-20} {y-h*.93:.0f} {cx-16} {y-h}H{cx+16}C{cx+20} {y-h*.93:.0f} {cx+w*.36:.0f} {y-h*.84:.0f} {cx+w*.62:.0f} {y-h*.66:.0f}C{cx+w*1.08:.0f} {y-h*.42:.0f} {cx+w*1.02:.0f} {y+6} {cx+16} {y}Z'
    for y,h,w in [(500,160,104),(342,150,98),(194,138,88)]:
        b+=f'<path d="{seg(y,h,w)}" fill="{G1}" stroke="{GR}" stroke-width="9" stroke-linejoin="round"/><path d="{seg(y,h,w)}" fill="none" stroke="#5d5d55" stroke-width="2"/>'
        b+=f'<path d="M{cx-6} {y-4}C{cx-34} {y-h*.3:.0f} {cx-22} {y-h*.7:.0f} {cx-5} {y-h+6}M{cx+6} {y-4}C{cx+34} {y-h*.3:.0f} {cx+22} {y-h*.7:.0f} {cx+5} {y-h+6}" fill="none" stroke="{G2}" stroke-width="7" opacity=".75"/>'
        for t,wx in [(.1,.93),(.28,1.0),(.46,.88),(.62,.68),(.78,.43)]:
            for d in (-1,1): b+=spine(round(cx+d*(w*wx)),round(y-h*t),d,19)
    # 2 ingens: winged, unevenly pinched
    cx=500; pts=[(500,52),(440,80),(372,70),(318,48),(262,76),(196,84),(140,54),(92,72),(58,20)]
    def side(d):
        o=''; 
        for i in range(1,len(pts)):
            (y0,w0),(y1,w1)=pts[i-1],pts[i]; my=(y0+y1)/2; o+=f'C{cx+d*w0} {my:.0f} {cx+d*w1} {my:.0f} {cx+d*w1} {y1}'
        return o
    rv=''.join(f'C{cx+pts[i][1]} {(pts[i][0]+pts[i-1][0])/2:.0f} {cx+pts[i-1][1]} {(pts[i][0]+pts[i-1][0])/2:.0f} {cx+pts[i-1][1]} {pts[i-1][0]}' for i in range(len(pts)-1,0,-1))
    b+=f'<path d="M{cx-52} 500{side(-1)}Q{cx} 40 {cx+20} 58{rv}Z" fill="{G2}" stroke="{GD}" stroke-width="4" stroke-linejoin="round"/>'
    b+=f'<path d="M{cx-14} 498C{cx-30} 380 {cx-8} 250 {cx-20} 150Q{cx-16} 90 {cx-4} 70M{cx+16} 498C{cx+32} 380 {cx+8} 250 {cx+22} 150Q{cx+16} 90 {cx+4} 70" fill="none" stroke="{GD}" stroke-width="7" opacity=".55"/>'
    for y,w in [(452,77),(394,74),(286,66),(232,82),(172,74),(104,70)]:
        for d in (-1,1): b+=f'<ellipse cx="{cx+d*w}" cy="{y}" rx="6" ry="10" fill="{GR}" stroke="#5d5d55" stroke-width="1.5"/>'+spine(cx+d*(w+3),y,d,9)
    # 3 tirucalli
    def tw(x,y,a,L,w,dep,o):
        ex,ey=x+L*math.cos(math.radians(a)),y+L*math.sin(math.radians(a))
        o.append(f'<path d="M{x:.0f} {y:.0f}L{ex:.0f} {ey:.0f}" stroke="{GD}" stroke-width="{w+4}" stroke-linecap="round"/>'); o.append((f'<path d="M{x:.0f} {y:.0f}L{ex:.0f} {ey:.0f}" stroke="{G3 if dep<2 else G1}" stroke-width="{w}" stroke-linecap="round"/>'))
        if dep:
            for da in ((-19,1,20) if dep>1 else (-14,14)): tw(ex,ey,a+da,L*.74,max(10,w*.86),dep-1,o)
        else: o.append(f'<path d="M{ex:.0f} {ey:.0f}l{9*math.cos(math.radians(a-35)):.0f} {9*math.sin(math.radians(a-35)):.0f}M{ex:.0f} {ey:.0f}l{9*math.cos(math.radians(a+35)):.0f} {9*math.sin(math.radians(a+35)):.0f}" stroke="{G2}" stroke-width="5" stroke-linecap="round"/>')
    o=[]; tw(832,500,-90,142,18,3,o); b+=''.join(x for x in o if GD in x[:400] and f'stroke="{GD}"' in x)+''.join(x for x in o if f'stroke="{GD}"' not in x)
    b+=f'<path d="M337 40V520M664 40V520" stroke="#ddd5bb" stroke-width="2"/>'
    b+=num(1,46,46)+num(2,372,46)+num(3,700,46)
    svg('euphorbia-branches.svg',W,H,'Branches of three tree euphorbias','Bushveld candelabra: heart-shaped segments with a continuous spiny grey edge. Naboom: winged branch unevenly pinched, with short spines on separate pads. Rubber hedge: smooth round green twigs without spines.',b)
def rock(x,y,rx): return f'<path d="M{x-rx} {y}C{x-rx} {y-rx*.5:.0f} {x-rx*.5:.0f} {y-rx*.72:.0f} {x} {y-rx*.66:.0f}C{x+rx*.6:.0f} {y-rx*.7:.0f} {x+rx} {y-rx*.36:.0f} {x+rx} {y}Z" fill="#a39682"/><path d="M{x-rx*.7:.0f} {y-rx*.3:.0f}C{x-rx*.4:.0f} {y-rx*.6:.0f} {x+rx*.2:.0f} {y-rx*.6:.0f} {x+rx*.5:.0f} {y-rx*.42:.0f}C{x+rx*.1:.0f} {y-rx*.4:.0f} {x-rx*.3:.0f} {y-rx*.34:.0f} {x-rx*.7:.0f} {y-rx*.3:.0f}Z" fill="#bcb09c"/>'
def chain(p,n,w,c=G1,edge=GR):
    """segments along a cubic curve p"""
    def B(t): u=1-t; return [u**3*p[0][i]+3*u*u*t*p[1][i]+3*u*t*t*p[2][i]+t**3*p[3][i] for i in (0,1)]
    o=''
    for k in range(n):
        x0,y0=B(k/n); x1,y1=B((k+1)/n); a=math.degrees(math.atan2(y1-y0,x1-x0)); L=math.hypot(x1-x0,y1-y0)+2; ww=w*(1-.25*k/n)
        o+=f'<path transform="translate({x0:.1f} {y0:.1f}) rotate({a:.1f})" d="M0 -5C{-L*.04:.1f} {-ww:.1f} {L*.4:.1f} {-ww*1.08:.1f} {L*.64:.1f} {-ww*.62:.1f}Q{L*.9:.1f} -7 {L:.1f} -5V5Q{L*.9:.1f} 7 {L*.64:.1f} {ww*.62:.1f}C{L*.4:.1f} {ww*1.08:.1f} {-L*.04:.1f} {ww:.1f} 0 5Z" fill="{c}" stroke="{edge}" stroke-width="2.6"/><path transform="translate({x0:.1f} {y0:.1f}) rotate({a:.1f})" d="M2 0H{L-2:.1f}" stroke="{G2}" stroke-width="4" opacity=".7"/>'
    return o
def coop():
    W,H=1000,700; b=f'<rect width="{W}" height="{H}" fill="url(#sky)"/><path d="M0 520C180 470 330 520 520 480C700 446 860 500 1000 470V700H0Z" fill="#c9c08f"/><path d="M0 610C260 570 560 622 1000 584V700H0Z" fill="#b6a46e"/>'
    b+=rock(150,640,120)+rock(330,668,90)+rock(640,660,120)
    cx=440; b+=f'<path d="M{cx-34} 640C{cx-26} 520 {cx-24} 400 {cx-18} 292H{cx+18}C{cx+24} 400 {cx+26} 520 {cx+34} 640Z" fill="{BK}" stroke="{BKD}" stroke-width="3"/>'
    for y,dx in [(350,-7),(378,9),(408,-5),(436,8),(470,-9),(500,4),(534,-8),(566,9)]: b+=f'<ellipse cx="{cx+dx}" cy="{y}" rx="9" ry="7" fill="#8c7f6e" stroke="{BKD}" stroke-width="2.5"/>'
    for d,ex,ey,y0 in [(1,262,96,330),(-1,262,96,330),(1,212,74,312),(-1,212,74,312),(1,150,56,300),(-1,150,56,300),(1,84,44,292),(-1,84,44,292),(1,24,36,290),(-1,30,40,290)]:
        b+=chain([(cx+d*12,y0),(cx+d*ex*.75,y0+14),(cx+d*ex,y0-60),(cx+d*ex*.98,ey)],6,19)
        b+=''.join(f'<circle cx="{cx+d*ex*.98+k*7:.0f}" cy="{ey-4}" r="5" fill="#e6c84a" stroke="#a88a1e" stroke-width="1"/>' for k in (-1,0,1))
    b+=f'<g opacity=".95">'+chain([(560,648),(610,628),(670,640),(716,620)],4,15,'#a3925f','#7d7058')+'</g>'
    # inset fruit
    b+=f'<circle cx="850" cy="300" r="118" fill="#fbf8ef" stroke="{NAVY}" stroke-width="3"/>'
    for a in (-90,30,150):
        b+=f'<g transform="translate(850 312) rotate({a+90}) translate(0 -20)"><path d="M0 22C-34 12 -36 -26 0 -38C36 -26 34 12 0 22Z" fill="#b23b2e" stroke="#7c241b" stroke-width="3"/></g>'
    for a,r in ((-90,92),(-28,94),(-152,94)):
        x,y=850+r*math.cos(math.radians(a)),312+r*math.sin(math.radians(a)); x0,y0=850+58*math.cos(math.radians(a)),312+58*math.sin(math.radians(a))
        b+=f'<path d="M{x0:.0f} {y0:.0f}L{x:.0f} {y:.0f}" stroke="#7c6a4a" stroke-width="3" stroke-dasharray="5 6"/><circle cx="{x:.0f}" cy="{y:.0f}" r="8" fill="#7c6a4a" stroke="#4b3f2a" stroke-width="2"/>'
    b+=ld(300,60,150,56)+num(1,128,56)+ld(434,436,250,420)+num(2,228,418)+ld(456,540,600,540)+num(3,622,540)+ld(680,628,780,580)+num(4,800,570)+num(5,942,214)
    svg('candelabra-tree.svg',W,H,'How a bushveld candelabra is built','A bare trunk marked with branch scars carries one crown of segmented branches that curve upwards. An old branch lies on the rocks. An inset shows a ripe three-lobed fruit throwing its seeds.',b,sky(W,H))
def gfowl(x,y,s,d=1): return f'<g transform="translate({x} {y}) scale({d*s} {s})"><path d="M-6 26l-4 26M10 26l4 26" stroke="#4a4a4a" stroke-width="5" stroke-linecap="round"/><path d="M-58 2C-46 -32 0 -38 30 -20C42 -14 44 6 30 18C8 36 -36 34 -58 2Z" fill="#4c5560"/>'+''.join(f'<circle cx="{-38+k%7*11}" cy="{-14+k//7*13+(k%2)*4}" r="2.3" fill="#fff"/>' for k in range(21))+'<path d="M26 -16C36 -24 42 -14 50 6L42 14C34 4 28 2 22 2Z" fill="#3a6f9a"/><circle cx="50" cy="10" r="10" fill="#3a8ac0"/><path d="M44 2l-2 -12l10 8Z" fill="#a86a3a"/><path d="M57 14l12 8l-14 0Z" fill="#c9b48a"/><circle cx="52" cy="8" r="2" fill="#111"/></g>'
def nab():
    W,H=1000,700; r=random.Random(7); b=f'<rect width="{W}" height="{H}" fill="url(#sky)"/><path d="M0 500C220 470 420 506 620 486C780 470 900 490 1000 478V700H0Z" fill="#cfc48f"/><path d="M0 590C260 566 600 604 1000 576V700H0Z" fill="#b9a56c"/>'
    b+='<path d="M640 606C660 500 704 410 748 404C792 412 838 510 866 606Z" fill="#a5764c"/><path d="M690 606C702 510 728 436 750 420C738 480 736 550 744 606Z" fill="#c4966a"/>'
    cx=420; b+=f'<path d="M{cx-48} 640C{cx-40} 590 {cx-40} 540 {cx-34} 470H{cx+34}C{cx+40} 540 {cx+40} 590 {cx+48} 640Z" fill="{BK}" stroke="{BKD}" stroke-width="3"/>'
    def br(x0,y0,x1,y1,w,c):
        mx=x1; my=y0-(y0-y1)*.22; pth=f'M{x0} {y0}C{x0+(x1-x0)*.6:.0f} {y0-8} {mx} {my:.0f} {x1} {y1}'
        return f'<path d="{pth}" fill="none" stroke="{GD}" stroke-width="{w+5}" stroke-linecap="round"/><path d="{pth}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/><path d="{pth}" fill="none" stroke="{GD}" stroke-width="2.5" opacity=".5"/>'
    L=[]
    for k in range(-9,10):
        x1=cx+k*29; y1=70+ (k*k)*2.0; L.append((cx+k*3.2,478-abs(k)*1.0,x1,y1+r.uniform(-8,8),17,G2 if k%2 else '#5f8a44'))
    for k in range(-8,9):
        x1=cx+k*30+14; y1=150+(k*k)*2.3; L.append((cx+k*3.6,486,x1,y1+r.uniform(-8,8),17,G1 if k%2 else '#5f8a44'))
    for k in range(-7,8):
        x1=cx+k*31; y1=250+(k*k)*1.9; L.append((cx+k*4,492,x1,y1+r.uniform(-8,8),16,G3 if k%2 else G1))
    b+=''.join(br(*q) for q in L)
    for q in L[:19:2]: b+=''.join(f'<circle cx="{q[2]+d:.0f}" cy="{q[3]-8:.0f}" r="5.5" fill="#a83c4a"/>' for d in (-6,5))
    # dead branch with hole
    b+=f'<path d="M452 490C520 484 540 440 540 330" fill="none" stroke="#7a6a52" stroke-width="36" stroke-linecap="round"/><path d="M452 490C520 484 540 440 540 330" fill="none" stroke="#a08c6c" stroke-width="28" stroke-linecap="round"/><ellipse cx="540" cy="392" rx="9" ry="11" fill="#2b2118"/>'
    # bush + seedling
    b+='<path d="M170 634V560" stroke="#6b5336" stroke-width="8"/>'+''.join(f'<ellipse cx="{170+dx}" cy="{548+dy}" rx="52" ry="34" fill="{c}"/>' for dx,dy,c in [(-46,10,'#7d8f4a'),(44,12,'#7d8f4a'),(0,-16,'#93a65a'),(-20,18,'#8a9c52'),(30,-4,'#a1b369')])
    b+=f'<path d="M214 640V592" stroke="{GD}" stroke-width="16" stroke-linecap="round"/><path d="M214 640V592" stroke="{G1}" stroke-width="11" stroke-linecap="round"/><path d="M214 590q-14 -12 -20 -4q6 10 20 8M214 590q14 -12 20 -4q-6 10 -20 8" fill="{G3}" stroke="{GD}" stroke-width="1.5"/>'
    b+=gfowl(560,606,.9,1)+''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="#a83c4a"/>' for x,y in [(620,640),(600,650),(640,654),(510,652)])
    b+=ld(250,190,110,120)+num(1,92,110)+ld(548,390,720,330)+num(2,740,322)+ld(800,470,900,430)+num(3,920,422)+ld(208,606,80,660)+num(4,60,664)+ld(540,630,470,672)+num(5,450,676)
    svg('naboom-tree.svg',W,H,'The naboom and its neighbours','A naboom with a short trunk and a massive rounded crown with small red fruits, a dead branch with a nest hole, a termite mound, a seedling under a bush and a guineafowl feeding on fallen fruit.',b,sky(W,H))
def die():
    W,H=1000,430; b=f'<rect width="{W}" height="{H}" fill="#fbf8ef"/>'
    B=[(40,'1','Hot, dry, overused',['Rising temperature','Less rain','Bare, trampled veld'],'#e9c46a'),(365,'2','A thirsty tree',['Needs more water','Gets less','Under stress'],'#a9bf73'),(690,'3','Opportunists arrive',['Beetles','Moth larvae','Fungi'],'#d9906f')]
    for x,n,t,ls,c in B:
        b+=f'<rect x="{x}" y="70" width="270" height="264" rx="18" fill="{c}" opacity=".38"/><rect x="{x}" y="70" width="270" height="264" rx="18" fill="none" stroke="{INK}" stroke-opacity=".35" stroke-width="2"/>'+num(n,x+135,70)+tx(x+135,142,t,25,INK,700,'middle')
        for i,l in enumerate(ls): b+=tx(x+135,194+i*42,l,23,INK,500,'middle')
    for x in (316,641): b+=f'<path d="M{x} 202h36m-14 -13l14 13l-14 13" fill="none" stroke="{NAVY}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
    b+=tx(500,392,'Result: a dead naboom',27,CLAY,700,'middle')
    svg('naboom-dieoff.svg',W,H,'The likely chain behind the naboom die-off','Hotter, drier and overused veld leads to a water-stressed tree, which is then attacked by beetles, moth larvae and fungi and dies.',b)
def two():
    W,H=1000,520; b='<rect width="500" height="520" fill="#e4eff4"/><rect x="500" width="500" height="520" fill="#22304a"/>'
    b+='<circle cx="90" cy="84" r="36" fill="#f2b93b"/>'+''.join(f'<path d="M{90+48*math.cos(a):.0f} {84+48*math.sin(a):.0f}L{90+64*math.cos(a):.0f} {84+64*math.sin(a):.0f}" stroke="#f2b93b" stroke-width="6" stroke-linecap="round"/>' for a in [k*math.pi/4 for k in range(8)])
    b+='<path d="M920 54a38 38 0 1 0 22 66a32 32 0 1 1 -22 -66Z" fill="#f4ecc8"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="#fff"/>' for x,y in [(560,60),(640,110),(720,46),(820,90),(590,170),(960,200),(540,260)])
    def stem(x,night):
        o=''
        for pth in (f'M{x} 500V250',f'M{x} 330C{x+10} 280 {x+70} 250 {x+80} 180',f'M{x} 330C{x-10} 280 {x-70} 250 {x-80} 180',f'M{x} 250V140'):
            o+=f'<path d="{pth}" fill="none" stroke="{GD}" stroke-width="31" stroke-linecap="round"/>'
        for pth in (f'M{x} 500V250',f'M{x} 330C{x+10} 280 {x+70} 250 {x+80} 180',f'M{x} 330C{x-10} 280 {x-70} 250 {x-80} 180',f'M{x} 250V140'):
            o+=f'<path d="{pth}" fill="none" stroke="{G1}" stroke-width="24" stroke-linecap="round"/>'
        for lx,ly,a in ((x,126,-90),(x+84,168,-58),(x-84,168,-122)):
            for da in (-32,32): o+=f'<path transform="translate({lx} {ly}) rotate({a+da})" d="M0 0C14 -11 42 -9 56 0C42 9 14 11 0 0Z" fill="{G3}" stroke="{GD}" stroke-width="2"/>'
        return o
    b+=stem(250,0)+stem(750,1)
    def co(x1,y1,x2,y2,c): 
        a=math.atan2(y2-y1,x2-x1); hx,hy=x2-16*math.cos(a),y2-16*math.sin(a); n=(-math.sin(a)*9,math.cos(a)*9)
        return f'<path d="M{x1} {y1}L{hx:.0f} {hy:.0f}" stroke="{c}" stroke-width="6" stroke-linecap="round"/><path d="M{x2} {y2}L{hx+n[0]:.0f} {hy+n[1]:.0f}L{hx-n[0]:.0f} {hy-n[1]:.0f}Z" fill="{c}"/>'
    b+=co(430,70,372,112,CLAY)+tx(440,62,'CO₂',26,CLAY,700,'middle')
    b+=co(590,392,722,392,'#ffd28a')+tx(560,401,'CO₂',26,'#ffd28a',700,'middle')+co(910,392,778,392,'#ffd28a')+tx(944,401,'CO₂',26,'#ffd28a',700,'middle')
    b+=tx(40,490,'Day: leaves',27,INK,700)+tx(960,490,'Night: stems',27,'#fff',700,'end')
    b+=num(1,440,130)+num(2,680,440)
    b+=f'<path transform="translate(96 410) rotate(24)" d="M0 0C14 -11 42 -9 56 0C42 9 14 11 0 0Z" fill="#c9b06a" stroke="#8a7440" stroke-width="2"/><path d="M120 300q-22 40 -4 84" fill="none" stroke="{NAVY}" stroke-width="3" stroke-dasharray="6 7"/>'+num(3,60,384)
    svg('rubber-hedge-two-ways.svg',W,H,'Two ways of feeding on one plant','By day small leaves take in carbon dioxide. By night the green stems take it in and store it. In the dry season the leaves fall and the stems carry on.',b)
def sap():
    W,H=1000,360; X=lambda p:230+p*9.6; b=f'<rect width="{W}" height="{H}" fill="#fbf8ef"/>'
    for i,(n,p) in enumerate([('Eye',60.9),('Swallowed',31.9),('Skin',17.3)]):
        y=72+i*80; b+=tx(212,y+10,n,28,INK,700,'end')+f'<path d="M230 {y-24}H{X(p)-6:.0f}q6 0 6 6V{y+18}q0 6 -6 6H230Z" fill="{CLAY}"/>'+tx(X(p)+14,y+10,f'{p}%',28,INK,700)
    b+=f'<path d="M230 30V274" stroke="{INK}" stroke-width="2"/>'+tx(520,328,'share of 678 recorded cases',22,'#5b665e',500,'middle')
    svg('rubber-hedge-sap.svg',W,H,'How people were exposed to the sap','Eye 60.9 percent, swallowed 31.9 percent, skin 17.3 percent of 678 cases in Texas.',b)
branches();coop();nab();die();two();sap()
