from pen import *; import outlines as Z; from hippo_parts import *
W,H=3000,2700; sh=start(W,H,5); R=sh.r
# ---- 1 night: grazing
S0=.80; im=photo('hippo-grazing'); mk=cv2.imread(HERE+'photos/hippo-grazing-mask.png',0); X0,Y0=560,120
lum=blob(sh,1480,420,1250,330,2.); wsh(sh,sst(.35,.62,lum+.14*sh.st*lum),(186,194,208),.72,.5,9,.5); wsh(sh,sst(.72,.98,lum+.16*np.roll(sh.st,200,0)*lum),(154,166,188),.38,.5,9,.5)
sh.D*=(1-np.clip(blob(sh,2420,250,78,78,6)*1.05,0,1)*(1-.0))[...,None]
a=np.linspace(-1.45,1.62,30); sh.pen(np.column_stack([2420+78*np.cos(a),250+78*np.sin(a)]),w=2.2); a=np.linspace(-1.35,1.5,26); sh.pen(np.column_stack([2372+92*np.cos(a)-4,250+84*np.sin(a)]),w=1.8)
m_=np.clip(blob(sh,2420,250,78,78,6)-blob(sh,2360,250,96,92,6),0,1); wsh(sh,m_,(240,214,140),.8); 
for _ in range(34):
    x,y=R.uniform(330,2760),R.uniform(95,420)
    if 700<x<2050 and y>150 or abs(x-2420)<130: continue
    s_=R.uniform(4,9); [sh.pen([(x-s_*c,y-s_*d),(x+s_*c,y+s_*d)],w=1.2) for c,d in ((1,0),(0,1))]
def tree(x,y,s,w=1.3):
    sh.pen([(x-4*s,y),(x+2*s,y-50*s),(x-2*s,y-92*s)],w=w*1.5); sh.pen([(x+5*s,y),(x+7*s,y-46*s),(x+8*s,y-92*s)],w=w*1.5); [sh.pen([(x+2*s,y-70*s),(x+d*s,y-112*s)],w=w) for d in (-70,-34,38,80)]
    for _ in range(int(46*s)): u=R.uniform(-1,1); px=x+u*118*s; py=y-118*s-22*s*(1-u*u)*R.uniform(-.2,1.1); L=R.uniform(8,20)*s; sh.pen([(px-L,py+3),(px,py-4*s),(px+L,py+3)],w=w,jit=.8)
    wsh(sh,blob(sh,x,y-126*s,125*s,24*s,2),(178,182,150),.6)
tree(330,905,1.25); tree(2640,915,1.45); ripple(sh,160,520,912,1,1.3,2); ripple(sh,2260,2860,918,1,1.3,2)
o=grazing(sh,X0,Y0,S0)
B=skin(sh,o); pk=np.zeros((H,W),np.float32)
for x,y,a_,b_ in [(1262,630,70,60),(1235,485,45,45),(1500,478,40,40),(1080,780,70,110),(1380,1040,150,50)]: (cx,cy),=xy(o,[(x,y)]); pk=np.maximum(pk,blob(sh,cx,cy,a_*S0,b_*S0,1.)*.8)
wsh(sh,pk*gb(B,2)*sst(.15,.4,pk+.05*sh.fine),(224,166,148),.45,.3)
# grass: the muzzle is down in it
gy=lambda x:1010+8*np.sin(x/170.)
out=1-gb(B,1.); g=np.clip(blob(sh,1500,1020,1330,70,2.4),0,1); wsh(sh,sst(.3,.55,g+.10*sh.st*g)*out,(212,210,172),.62,.6,10,.5); wsh(sh,sst(.35,.6,blob(sh,1180,1010,560,34)+.08*sh.fine*blob(sh,1180,1010,600,60))*out,(176,172,146),.6,.5,8)
for cx,cy,rx,n in ((1180,1008,430,90),(1900,1012,160,26)):
    for _ in range(n): x,y=cx+R.normal(0,rx*.5),cy+R.normal(0,9); L=R.uniform(24,70); z=sh.P.copy() if 0 else None; sh.pen([(x-L,y),(x+L,y+R.normal(0,2))],w=1.0,p=.8)
for x in np.arange(200,2840,46):
    hh=R.uniform(50,95)*(1.25 if 1500<x<2010 else 1); tuft(sh,x+R.normal(0,18),gy(x)+R.uniform(-4,46),int(R.integers(5,9)),hh,(190,190,128),.28,1.4)
mz=xy(o,[(1380,1075)])[0]; [tuft(sh,mz[0]+d,mz[1]+24,8,70,(186,190,120),.5,1.6) for d in (-120,-40,40,120)]
num(sh,215,205,1); label(sh,(268,226),'night: grass is eaten on land',74)
# ---- pools
fl=lambda x,y,s,k,fp:fish(sh,x,y,s,k,fp)
def pool(x0,x1,yw,cols,body):
    c=(x0+x1)/2; rx=(x1-x0)/2; e=blob(sh,c,yw+430,rx,470,3.2); uw=sst(-3,3,sh.yy-yw-3*np.sin(sh.xx/23)); wsh(sh,uw*sst(.35,.6,e+.10*sh.st*e),cols[0],.8,.6,9,.4); wsh(sh,uw*sst(.35,.6,e)*sst(.35,.8,(sh.yy-yw)/860+.18*sh.st),cols[1],.6,.5,10,.4); ripple(sh,x0+20,x1-20,yw,1,2.1,3.2); ripple(sh,x0+150,x0+430,yw+12,1,1.3,2.5); ripple(sh,x1-430,x1-170,yw+13,1,1.3,2.5)
ywA=ywB=1640
pool(150,1430,ywA,((196,216,216),(158,192,198)),None); pool(1570,2850,ywB,((212,200,164),(176,156,116)),None)
c=surface(sh,430,ywA,.62); skin(sh,c,.9); ripple(sh,400,1290,ywA,1,2.1,3.2)
crowd(sh,1590,ywB,.55)
for x,y,L in ((1690,ywB+14,130),(1900,ywB+22,200),(2130,ywB+14,180),(2360,ywB+30,190),(2640,ywB+110,220),(2700,ywB-16,160)): ripple(sh,x-L/2,x+L/2,y,1,1.3,2)
# fish and dung
for x,y,s,kd,fp in ((230,1800,250,'tilapia',False),(590,1770,300,'tilapia',True),(980,1795,330,'clarias',False),(330,1985,400,'clarias',True),(800,2000,210,'tilapia',False),(1090,1985,240,'tilapia',False),(250,2180,290,'tilapia',False),(640,2210,420,'clarias',False),(1120,2190,200,'tilapia',True)): fl(x,y,s,kd,fp)
for x,y,s,kd,fp in ((1760,1925,250,'tilapia',False),(2350,2130,330,'clarias',True)): fl(x,y,s,kd,fp)
busy=gb((sh.P>.3).astype(np.float32),14)>.10
def flecks(x0,x1,y0,y1,n,col):
    k_=0
    while k_<n:
        x,y=R.uniform(x0,x1),R.uniform(y0,y1); t=((x-(x0+x1)/2)/((x1-x0)/2))**2+((y-(y0+y1)/2)/((y1-y0)/2))**4
        if t>.95 or busy[int(y),int(x)]: k_+=.1; continue
        r_=R.uniform(4,12); a=np.linspace(0,6.2,9)+R.uniform(0,3); q=np.column_stack([x+r_*1.3*np.cos(a)*R.uniform(.8,1.1,9),y+r_*.8*np.sin(a)*R.uniform(.8,1.1,9)]); sh.pen(q,w=1.2); [sh.pen([(x-r_*.6,y+d),(x+r_*.7,y+d-2)],w=.9) for d in (-2,2)]; wsh_[int(y-r_):int(y+r_),int(x-r_):int(x+r_)]=1; k_+=1
wsh_=np.zeros((H,W),np.float32); flecks(180,1400,1760,2480,16,None); flecks(1600,2820,1760,2480,150,None); wsh(sh,gb(wsh_,3),(146,110,64),.7,.3,3)
num(sh,215,1300,2); label(sh,(268,1321),'few hippos: varied fish',74); num(sh,1635,1300,3,RED); label(sh,(1688,1321),'crowded pool: little oxygen',74,RED)
sh.pencil([(150,1180),(1500,1172),(2850,1182)],w=1.1,p=.35,jit=2)
label(sh,(250,2640),'fish drawn from tilapia and sharptooth catfish; numbers illustrative',54,PEN)
save(sh,'hippo-dung','One supply of dung, two outcomes','Top: a hippo grazing at night. Lower left: a pool with one hippo, varied fish and little dung. Lower right: a brown pool crowded with hippos, full of dung, with only two fish.',credit='Redrawn from photographs by Kabacchi (CC BY 2.0), Diego Delso (CC BY-SA 4.0) and Chris Eason (CC BY 2.0), Wikimedia Commons; fish from public-domain plates. This drawing: CC BY-SA 4.0.')
