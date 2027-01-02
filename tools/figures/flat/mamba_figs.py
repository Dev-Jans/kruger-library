import re
src=open('figs.py').read(); i=src.index('# ---------- 1 call'); exec(src[:i])
SK='#6f6a55'; SKD='#45412f'; SKL='#a29b7d'; BEL='#ded8c0'
def body(d,w,uid='',belly=True):
    o=f'<path d="{d}" fill="none" stroke="#2b2819" stroke-width="{w+5}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{SK}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    o+=f'<path d="{d}" fill="none" stroke="{SKD}" stroke-width="{w*.5:.1f}" stroke-linecap="round" opacity=".35" transform="translate(0 {w*.16:.1f})"/><path d="{d}" fill="none" stroke="{SKL}" stroke-width="{w*.26:.1f}" stroke-linecap="round" opacity=".8" transform="translate(0 {-w*.2:.1f})"/>'
    return o+f'<path d="{d}" fill="none" stroke="#2b2819" stroke-width="{w*.9:.1f}" stroke-dasharray="1.6 {w*.34:.1f}" opacity=".16"/>'
def head():
    W,H=1000,640
    b=f'<rect width="{W}" height="{H}" fill="url(#sky)"/><path d="M0 470C160 430 330 452 520 436C700 420 860 446 1000 424V{H}H0Z" fill="#cbbf8f"/><path d="M0 540C200 508 420 530 640 512C800 500 900 520 1000 508V{H}H0Z" fill="#a8965f"/>'
    r=random.Random(8); b+=reeds(r,0,1000,560,46,30,96,['#b9a763','#a3924f','#c9b978'])
    # raised neck with the narrow hood
    b+='<path d="M120 640C150 560 196 520 236 470C282 412 284 330 318 268C338 232 378 214 420 222L470 300C446 330 430 372 424 420C414 500 380 560 352 640Z" fill="#2b2819"/>'
    b+='<path d="M128 640C158 562 204 524 243 474C289 414 291 334 324 274C343 240 380 222 418 229L462 298C439 330 423 372 417 418C407 498 374 560 345 640Z" fill="url(#neck)"/>'
    b+='<path d="M254 640C300 560 344 500 356 420C364 366 388 320 432 290L462 298C439 330 423 372 417 418C407 498 374 560 345 640Z" fill="#ded8c0"/>'
    for k in range(11):
        t=k/10; x=300+(1-t)*-8+t*120; y=612-t*300; b+=f'<path d="M{262+t*130:.0f} {622-t*306:.0f}q{44-t*8:.0f} {-6} {92-t*36:.0f} {10-t*8:.0f}" fill="none" stroke="#a79f80" stroke-width="2.6"/>'
    # lower jaw
    b+='<path d="M396 268C420 330 470 372 536 408C580 430 622 446 656 444C668 442 668 430 660 424C610 398 560 356 520 300Z" fill="#2b2819"/><path d="M404 268C428 326 474 364 538 400C582 424 622 438 650 437C606 408 560 366 518 304Z" fill="#cfc8ab"/>'
    # black lining of the mouth
    b+='<path d="M428 250C470 300 520 350 574 392C606 414 634 428 652 432C640 408 600 380 570 342C548 312 530 284 536 262C580 262 640 250 690 232C640 214 520 208 428 250Z" fill="#15131a"/><path d="M470 270C510 320 560 366 612 400C580 356 548 318 524 272Z" fill="#33303f"/><path d="M540 262C590 258 640 248 676 234C630 228 570 232 520 246Z" fill="#26232e"/>'
    b+='<path d="M700 232C690 246 660 254 620 262C580 270 552 274 530 276L520 246C580 250 640 240 700 224Z" fill="#15131a"/>'
    # tongue
    b+='<path d="M560 350C610 352 660 346 706 356M706 356C724 352 738 342 748 330M706 356C726 362 742 372 750 386" fill="none" stroke="#1a1118" stroke-width="7" stroke-linecap="round"/>'
    # upper head, coffin-shaped
    b+='<path d="M330 260C340 196 400 142 480 126C570 108 660 120 716 158C748 180 752 214 726 228C680 250 600 262 540 264C500 262 470 270 440 292C400 300 350 292 330 260Z" fill="#2b2819"/><path d="M338 258C350 200 404 150 482 134C568 116 654 128 708 163C736 184 740 208 720 220C676 241 600 254 538 256C496 254 464 262 434 284C400 291 356 284 338 258Z" fill="url(#hd)"/>'
    b+='<path d="M724 214C680 238 600 252 538 255C510 255 488 258 466 266C520 236 640 236 716 196Z" fill="#cfc8ab"/>'
    b+='<g fill="none" stroke="#2b2819" stroke-opacity=".4" stroke-width="2.6"><path d="M520 132C524 160 520 186 500 206"/><path d="M590 126C592 150 600 166 626 178"/><path d="M452 146C462 176 456 210 436 240"/><path d="M500 206C560 208 640 200 716 184"/><path d="M660 138C664 160 676 172 700 176"/></g>'
    b+='<circle cx="596" cy="180" r="21" fill="#2b2819"/><circle cx="596" cy="180" r="17" fill="#8d8a77"/><circle cx="597" cy="180" r="12.5" fill="#0d0c0b"/><circle cx="602" cy="174" r="3.8" fill="#fff"/><path d="M572 166C586 154 610 154 624 168" fill="none" stroke="#2b2819" stroke-width="6" stroke-linecap="round"/><ellipse cx="704" cy="176" rx="7" ry="5" fill="#15131a"/>'
    # fangs
    b+='<path d="M690 226C690 246 686 262 680 274C676 260 672 246 674 231Z" fill="#fff" stroke="#8d8570" stroke-width="2"/><path d="M664 232C664 248 661 260 656 270C652 258 650 246 651 236Z" fill="#f0ead6" stroke="#8d8570" stroke-width="2"/>'
    def ld(x1,y1,x2,y2): return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{NAVY}" stroke-width="3.5"/>'
    b+=ld(484,300,300,120)[:0]
    b+=ld(556,352,690,500)+num(1,706,518)+ld(684,256,812,238)+num(2,836,232)+ld(608,166,740,86)+num(3,762,72)+ld(372,420,196,372)+num(4,172,366)+ld(300,500,120,500)+num(5,96,500)
    svg('mamba-head.svg',W,H,'Warning display of a black mamba','Side view of a black mamba with its neck raised and slightly flattened, its mouth wide open showing a black lining, and two short fixed fangs at the front of the upper jaw.',b,sky(W,H)+f'<linearGradient id="neck" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{SKD}"/><stop offset=".4" stop-color="{SK}"/><stop offset="1" stop-color="{SKL}"/></linearGradient><linearGradient id="hd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SKL}"/><stop offset=".5" stop-color="{SK}"/><stop offset="1" stop-color="{SKD}"/></linearGradient>')
def family():
    W,H=1000,560; X=lambda ma:640-ma*76
    b=f'<rect width="{W}" height="{H}" fill="#fbf8ef"/>'+''.join(f'<rect x="{X(m+1):.0f}" y="40" width="76" height="430" fill="{"#f1ead6" if m%2 else "#f7f2e4"}"/>' for m in range(7))
    ys={'black':96,'east':196,'jam':316,'west':416}; c={'black':'#5a5540','east':'#4f9a3f','jam':'#3f8a55','west':'#7aa83a'}
    L=lambda d,col,w=11: f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    b+=L(f'M{X(6.9):.0f} 256H{X(6):.0f}','#8b8570')+L(f'M{X(6):.0f} 256V146H{X(5):.0f}','#8b8570')+L(f'M{X(6):.0f} 256V366H{X(4.2):.0f}','#8b8570')
    b+=L(f'M{X(5):.0f} 146V96H640',c['black'],14)+L(f'M{X(5):.0f} 146V196H640',c['east'])+f'<path d="M{X(4.2):.0f} 366V316H640M{X(4.2):.0f} 366V416H640" fill="none" stroke="#6d9a4a" stroke-width="11" stroke-dasharray="3 17" stroke-linecap="round"/>'
    for k,n,s in [('black','Black mamba','D. polylepis'),('east','Eastern green mamba','D. angusticeps'),('jam','Jameson’s mamba','D. jamesoni'),('west','Western green mamba','D. viridis')]:
        y=ys[k]; b+=f'<circle cx="648" cy="{y}" r="12" fill="{c[k]}" stroke="#fff" stroke-width="3"/>'+tx(674,y-2,n,26,INK,700)+f'<text x="674" y="{y+28}" {F} font-size="22" font-style="italic" fill="#5b665e">{s}</text>'
    b+=num(1,X(6),256,CLAY)+num(2,X(5),146,CLAY)
    b+=f'<path d="M{X(7):.0f} 486H640" stroke="#5b665e" stroke-width="2.5"/>'+''.join(f'<path d="M{X(m):.0f} 480v12" stroke="#5b665e" stroke-width="2.5"/>'+tx(X(m),518,'now' if m==0 else str(m),22,'#5b665e',500,'middle') for m in range(8))+tx((X(7)+640)/2,546,'millions of years ago',22,'#5b665e',500,'middle')
    svg('mamba-family.svg',W,H,'Family tree of the four mambas','The black mamba and the eastern green mamba share the closest common ancestor, about 5 million years ago. Jameson’s and the western green mamba form the other pair. All four go back to an ancestor about 6 million years ago.',b)
def day():
    r=random.Random(5); W,H=1000,620; X=lambda h:60+(h-5)/15*880
    b=f'<rect width="{W}" height="{H}" fill="url(#sky)"/><circle cx="500" cy="92" r="40" fill="#f6cf6a"/><circle cx="500" cy="92" r="62" fill="#f6cf6a" opacity=".22"/><path d="M0 300C200 262 380 286 560 268C740 252 880 274 1000 258V460H0Z" fill="#c8cf9c"/><path d="M0 352C200 330 420 350 640 336C800 326 900 344 1000 334V470H0Z" fill="#c2b06e"/>'
    def tree(x,y,s): return f'<g transform="translate({x} {y}) scale({s})"><path d="M-6 0C-4 -50 -12 -84 -34 -112M0 0C2 -54 12 -90 40 -116M-2 -60C4 -84 2 -104 0 -124" fill="none" stroke="#5c4a33" stroke-width="10" stroke-linecap="round"/><path d="M-120 -112C-110 -152 -50 -168 0 -166C60 -168 116 -150 124 -112C80 -124 -70 -124 -120 -112Z" fill="#5f7a3c"/><path d="M-100 -124C-70 -150 40 -156 104 -126C50 -138 -50 -138 -100 -124Z" fill="#86a05c"/></g>'
    b+=tree(820,352,1.05)+tree(640,338,.6)+reeds(r,420,1000,400,60,20,58,['#a3924f','#b9a763','#8b7f45'])
    # boulders and the hole
    b+='<ellipse cx="190" cy="414" rx="190" ry="20" fill="#6d5d3e" opacity=".4"/><path d="M28 412C20 340 74 286 140 292C196 298 222 346 214 412Z" fill="#8c857a"/><path d="M50 372C58 322 96 300 140 302C110 322 80 350 74 404Z" fill="#b5aea1"/><path d="M196 414C190 360 236 322 290 330C340 340 360 380 352 414Z" fill="#7b756b"/><path d="M216 384C226 350 258 336 290 340C262 354 240 378 236 410Z" fill="#a39c90"/><path d="M164 414C166 386 184 374 206 376C226 378 236 396 236 414Z" fill="#1a1712"/>'
    b+=body('M206 404C250 396 268 428 320 424C380 420 392 400 440 408C470 414 470 430 440 432C400 436 372 444 400 450',13)+f'<path d="M396 444C410 438 430 442 438 451C430 459 410 462 396 456Z" fill="{SK}" stroke="#2b2819" stroke-width="2.5"/><circle cx="424" cy="448" r="2.6" fill="#111"/>'
    b+=num(1,160,338)+num(2,330,380)+num(3,760,420)
    y=500; seg=[(5,7.2,'#4a4636',1),(7.2,8.7,'#e0a63c',2),(8.7,13.2,'#8a9a4a',3),(13.2,16.2,'#cbbd8a',0),(16.2,17.7,'#e0a63c',2),(17.7,20,'#4a4636',1)]
    b+=f'<rect x="0" y="474" width="{W}" height="146" fill="#fbf8ef"/>'
    for a,z,c,n in seg: b+=f'<rect x="{X(a)+1.5:.0f}" y="{y}" width="{X(z)-X(a)-3:.0f}" height="46" rx="7" fill="{c}"/>'+(tx((X(a)+X(z))/2,y+32,str(n),26,'#fff' if c!='#e0a63c' else INK,700,'middle') if n else '')
    for h in (6,8,10,12,14,16,18): b+=f'<path d="M{X(h):.0f} {y+52}v10" stroke="#5b665e" stroke-width="2.5"/>'+tx(X(h),y+88,f'{h:02d}:00',21,'#5b665e',500,'middle')
    svg('mamba-day.svg',W,H,'A mamba’s day at its refuge','A snake lies in front of a hole under two boulders in thorn savanna. A bar below shows its day: in the hole until about 07:12, lying out for about an hour and a half, away hunting for four to five hours, lying out again in the afternoon, then back in the hole.',b,sky(W,H))
def venom():
    W,H=1000,640; b=f'<rect width="{W}" height="{H}" fill="#f6efe4"/>'
    b+=f'<path d="M360 0C360 70 330 110 270 150C190 200 170 260 220 300C300 356 700 356 780 300C830 260 810 200 730 150C670 110 640 70 640 0Z" fill="#2c5f7c"/><path d="M376 0C376 78 344 120 282 162C212 208 194 256 234 288C306 338 694 338 766 288C806 256 788 208 718 162C656 120 624 78 624 0Z" fill="#9cc3d6"/><path d="M400 0C402 70 384 110 340 148C420 128 580 128 660 148C616 110 598 70 600 0Z" fill="#c3dce7" opacity=".8"/>'
    b+='<path d="M0 420C80 396 150 404 220 412C300 424 360 400 430 408C520 420 560 400 640 408C720 418 800 396 880 408C930 414 970 404 1000 410V640H0Z" fill="#8f3f34"/><path d="M0 438C80 414 150 422 220 430C300 442 360 418 430 426C520 438 560 418 640 426C720 436 800 414 880 426C930 432 970 422 1000 428V640H0Z" fill="#c9776a"/>'
    for k in range(7): b+=f'<path d="M0 {474+k*26}H1000" stroke="#a9574c" stroke-width="7" opacity=".5"/>'
    r=random.Random(2)
    for x,y in [(300,220),(372,250),(450,222),(530,262),(606,226),(690,246),(640,290),(410,300),(520,310)]:
        b+=f'<circle cx="{x}" cy="{y}" r="27" fill="#fdf7e2" stroke="#3b7390" stroke-width="3.5"/>'+''.join(f'<circle cx="{x+r.uniform(-15,15):.0f}" cy="{y+r.uniform(-15,15):.0f}" r="4.6" fill="#e0a63c"/>' for _ in range(7))
    for _ in range(46): b+=f'<circle cx="{r.uniform(260,740):.0f}" cy="{r.uniform(348,392):.0f}" r="4.8" fill="#e0a63c"/>'
    # potassium channel in the nerve wall with dendrotoxin plug
    def chan(x,y,rot,plug): return f'<g transform="translate({x} {y}) rotate({rot})"><rect x="-24" y="-24" width="17" height="48" rx="7" fill="#6b4fa0" stroke="#fff" stroke-width="2.5"/><rect x="7" y="-24" width="17" height="48" rx="7" fill="#6b4fa0" stroke="#fff" stroke-width="2.5"/>'+(f'<path d="M-17 -30C-18 -50 18 -50 17 -30C12 -20 -12 -20 -17 -30Z" fill="{INK}" stroke="#fff" stroke-width="2.5"/>' if plug else '')+'</g>'
    b+=chan(214,246,-82,1)+chan(786,246,82,1)
    for x in (300,400,500,600,700):
        y=414; b+=f'<g transform="translate({x} {y})"><path d="M-23 -16C-23 10 -15 26 -13 40H-3V-16ZM23 -16C23 10 15 26 13 40H3V-16Z" fill="#2f7d5b" stroke="#fff" stroke-width="2.5"/><path d="M-21 -20C-25 -42 25 -42 21 -20C12 -10 -12 -10 -21 -20Z" fill="{CLAY}" stroke="#fff" stroke-width="2.5"/></g>'
    b+=num(1,500,64)+f'<path d="M150 190L196 232" stroke="{NAVY}" stroke-width="3.5"/>'+num(2,134,176)+f'<path d="M812 372L744 372" stroke="{NAVY}" stroke-width="3.5"/>'+num(3,836,372)+f'<path d="M164 372L274 392" stroke="{NAVY}" stroke-width="3.5"/>'+num(4,140,366)+num(5,500,560)
    svg('mamba-venom.svg',W,H,'Two attacks on one nerve ending','A nerve ending above a muscle. Dendrotoxin plugs potassium channels in the nerve, so it keeps releasing messenger. Alpha-neurotoxins block the receptors on the muscle, so the message does not arrive.',b)
def year():
    W,H=1000,430; M='Jul Aug Sep Oct Nov Dec Jan Feb Mar Apr May Jun'.split(); cw=900/12; X=lambda m:50+m*cw
    b=f'<rect width="{W}" height="{H}" fill="#fbf8ef"/>'
    for i,m in enumerate(M): b+=f'<rect x="{X(i)+1.5:.1f}" y="44" width="{cw-3:.1f}" height="40" rx="6" fill="{"#cfe0e4" if 3<=i<=8 else "#eadfbf"}"/>'+tx(X(i)+cw/2,72,m,22,INK,600,'middle')
    def bar(a,z,y,c,n,d=False): return f'<rect x="{X(a):.0f}" y="{y}" width="{(z-a)*cw:.0f}" height="40" rx="12" fill="{c}"'+(' fill-opacity=".45" stroke="'+c+'" stroke-width="3" stroke-dasharray="7 6"' if d else '')+'/>'+num(n,X(a)-30,y+20)
    b+=bar(10.02,12,118,'#a4492c',1,True)+bar(3.02,3.45,118,'#a4492c',2)+bar(4.06,4.2,178,'#6b4fa0',3)+bar(5,6,238,'#c48a2c',4)+bar(6.7,7,298,'#4f7f3c',5)+bar(7.75,8.3,358,'#2c6b8f',6)
    svg('mamba-year.svg',W,H,'The breeding year of the black mamba','Months from July to June. Mating is reported from May in one source and was seen in early October in another. Males fought in early November, females carried eggs in December, eggs were laid in late January, and young hatch from late February to early March.',b)
head();family();day();venom();year()
