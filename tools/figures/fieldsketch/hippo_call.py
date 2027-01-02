from pen import *; import outlines as Z, outlines as Q
W,H=3000,1920; sh=start(W,H,11); R=sh.r; deg=31
im,tf=Z.rotated(photo('hippo-glide'),Q.PG,deg); G=tf(Q.PG); print(im.shape,np.min(G,0),np.max(G,0),tf([(2138,1147),(2385,1350),(1935,1030),(1640,795),(900,490),(2160,1320)]))
S0=1.12; eye=tf([(2138,1147)])[0]; X0=int(1420-eye[0]*S0); Y0=int(560-eye[1]*S0); yw=int(560+(tf([(2385,1350)])[0][1]-eye[1])*S0+62); print(X0,Y0,yw)
hg=[[(0,950),(740,950),(740,1010),(0,1010)],[(190,950),(225,950),(225,1180),(190,1180)],[(430,950),(480,950),(480,1180),(430,1180)],[(150,1140),(560,1140),(560,1185),(150,1185)],[(590,1060),(670,1060),(670,1140),(590,1140)],[(980,990),(1180,990),(1180,1110),(980,1110)],[(1140,930),(1300,930),(1300,985),(1140,985)],[(1180,1110),(1340,1110),(1340,1150),(1180,1150)],[(1200,1270),(1400,1270),(1400,1310),(1200,1310)],[(1060,1300),(1170,1300),(1170,1380),(1060,1380)],[(1500,1165),(1630,1165),(1630,1275),(1500,1275)],[(1490,1090),(1560,1090),(1560,1130),(1490,1130)],[(1380,1320),(1500,1320),(1500,1370),(1420,1370)]]
h_,w_=im.shape[:2]; yy,xx=np.mgrid[0:h_,0:w_].astype(np.float32); fx=(140-X0)/S0; fade=sst(fx,fx+420,xx+.25*(yy-900)*(yy>900)*-1).astype(np.float32); fade*=1-sst((1640-Y0)/S0,(1830-Y0)/S0,yy)
o=place(sh,im,G,S0,X0,Y0,hide=[tf(p) for p in hg],fade=fade,prior=84-deg,S=1.45,hatch=(.33,.56,.76),calm=[(*eye,75,.8),(*tf([(1950,1060)])[0],60,.5),(*tf([(2250,1420)])[0],150,.3)])
h=lambda w,*L:[hand(sh,o,tf(p),w) for p in L]
h(2.5,[(2096,1162),(2106,1134),(2138,1124),(2166,1136),(2176,1168)],[(2096,1162),(2128,1180),(2176,1168)]); h(1.7,[(2078,1150),(2096,1092),(2150,1076),(2186,1112)],[(2082,1176),(2112,1208),(2168,1218)],[(2070,1190),(2104,1226),(2150,1236)])
dark(sh,o,tf([(2139,1150)])[0],17,90,.95,w=1.8); h(3.2,[(2096,1160),(2108,1133),(2139,1124),(2166,1136),(2177,1166)]); glint(sh,o,tf([(2133,1145)])[0],3.4)
h(2.6,[(1905,1075),(1912,1036),(1938,1012),(1972,1020),(1988,1052),(1968,1086),(1934,1094)],[(2118,1222),(2134,1280),(2160,1322),(2146,1370),(2140,1430),(2164,1494),(2204,1542),(2262,1578)],[(2330,1338),(2372,1344),(2398,1376)],[(2342,1352),(2366,1362),(2380,1384)]); h(1.8,[(1930,1040),(1952,1032),(1966,1052)],[(2146,1326),(2100,1372),(2070,1440),(2080,1500),(2130,1552)]); dark(sh,o,tf([(1957,1074)])[0],11,26,.6); dark(sh,o,tf([(2372,1366)])[0],9,20,.5)
for _ in range(80):
    q=xy(o,tf([(R.uniform(2190,2385),R.uniform(1400,1555))]))[0]; sh.pen([q,q+[R.uniform(1.5,3),R.uniform(4,7)]],w=2.2,taper=(.01,.3))
for p0 in [(2405,1390),(2410,1430),(2400,1470),(2380,1510),(2350,1540)]:
    for _ in range(4): q=xy(o,tf([(p0[0]+R.uniform(-8,4),p0[1]+R.uniform(-16,16))]))[0]; L=R.uniform(16,32); sh.pen([q,q+[L*.6,L*.1],q+[L,L*.5]],w=1.2,taper=(.01,.7))
B=skin(sh,o); pk=np.zeros((H,W),np.float32)
for x,y,a,b in [(2138,1150,70,60),(1950,1060,60,50),(2110,1450,80,110),(2030,1480,90,50)]: (cx,cy),=xy(o,tf([(x,y)])); pk=np.maximum(pk,blob(sh,cx,cy,a*S0,b*S0,1.)*.8)
wsh(sh,pk*gb(B,2)*sst(.15,.4,pk+.05*sh.fine),(224,170,154),.42,.3)
# the water: a loose wash over everything below the surface, paler over the animal
uw=sst(-3,3,sh.yy-yw-3*np.sin(sh.xx/23)); bx=sst(.22,.5,np.minimum(1,1.25*blob(sh,1400,yw+400,1000,560,2.2))+.13*sh.st*blob(sh,1400,yw+400,1150,640,2.5)); wsh(sh,uw*bx*(1-.45*gb(B,2)),(200,218,217),.72,.5,8,.4); wsh(sh,uw*bx*sst(.3,.7,(sh.yy-yw)/900+.20*sh.st)*(1-.4*gb(B,2)),(168,198,202),.42,.5,10,.4); wsh(sh,uw*sst(70,0,sh.yy-yw)*bx,(130,172,180),.45,.3,5)
sh.P*=1-.22*uw
ripple(sh,170,2520,yw,1,2.3,3.5); ripple(sh,420,1020,yw+13,1,1.4,3); ripple(sh,1800,2380,yw+14,2,1.4,3)
for a,b in ((690,960),(1560,1790)): ripple(sh,a,b,yw-12,1,1.2,2)
# reeds at the edge, background kept to a minimum
for x,n,hh in ((215,9,300),(300,7,240),(2620,10,330),(2710,8,260)):
    tuft(sh,x,yw+4,n,hh,spread=.13,w=1.7)
    for _ in range(2): bx_=x+R.uniform(-50,50); ty=yw-hh*R.uniform(.75,1.0); sh.pen([(bx_-6,yw),(bx_,ty)],w=1.7); [sh.pen([(bx_-7+i*3.4,ty-4),(bx_-6+i*3.4,ty-66)],w=2.0,jit=.7) for i in range(5)]; wsh(sh,blob(sh,bx_,ty-35,11,38,2),(176,136,92),.7)
# sound, in coloured pencil
nose=np.array(xy(o,tf([(2400,1380)]))[0]); mo=np.array(xy(o,tf([(2262,1578)]))[0]); 
for i,r_ in enumerate((120,230,345,465)):
    a=np.linspace(-1.22+.03*i,-.24,30); colour_line(sh,np.column_stack([nose[0]+40+r_*np.cos(a),nose[1]-20+r_*np.sin(a)]),5.2-i*.7,(176,74,44),.95-.13*i)
for i,r_ in enumerate((130,250,375,505)):
    a=np.linspace(-.06,.95,30); colour_line(sh,np.column_stack([mo[0]+120+r_*np.cos(a),mo[1]-40+r_*np.sin(a)]),5.2-i*.7,(30,96,128),.95-.13*i)
# pencil
(ex,ey),(nx,ny),(rx,ry)=xy(o,tf([(2138,1147),(2385,1350),(1935,1030)]))
sh.pencil([(rx-90,ry-95),(ex,ey-120),(nx+40,ny-90)],w=1.5,p=.42,jit=1); [sh.pencil([(a,b),(a,b+d)],w=1.6,p=.6) for a,b,d in ((rx-20,ry-98,40),(ex,ey-118,46),(nx,ny-98,42))]
num(sh,ex-500,ey-270,1); label(sh,(ex-450,ey-250),'eyes, ears and nostrils above'); sh.pencil([(ex-90,ey-232),(ex-20,ey-128)],w=1.6,p=.6)
(tx_,ty_),=xy(o,tf([(1950,1440)])); num(sh,tx_-250,ty_+330,2); label(sh,(tx_-200,ty_+350),'mouth and throat below'); sh.pencil([(tx_-225,ty_+292),(tx_-120,ty_+160),(tx_-30,ty_+30)],w=1.6,p=.6); sh.pencil([(tx_-190,ty_+300),(tx_+120,ty_+230),(mo[0]-40,mo[1]+20)],w=1.6,p=.5)
num(sh,2330,230,3,RED); label(sh,(2385,250),'sound in air',72,RED); num(sh,2350,1560,4,BLUE); label(sh,(2405,1580),'sound in water',72,BLUE)
label(sh,(2860,yw-24) if 0 else (2560,yw+62),'surface',54,BLUE); label(sh,(150,1800),'Hippopotamus amphibius, calling',82,PEN,'l',1.1)
save(sh,'hippo-call','How a hippo calls into air and water at once','Side view of a hippo at the surface with eyes, ears and nostrils above the water and mouth and throat below. Sound waves spread from it into the air and into the water.',credit='Redrawn from a photograph by Famartin, Wikimedia Commons, CC BY-SA 4.0. This drawing: CC BY-SA 4.0.')
