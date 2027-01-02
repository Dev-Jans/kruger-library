from hippo_parts import *
W,H=3000,1500; sh=start(W,H,9); R=sh.r; X=lambda k:450+k*480; gy=930
lum=blob(sh,1640,330,1270,250,2.); wsh(sh,sst(.35,.62,lum+.14*sh.st*lum),(186,194,208),.72,.5,9,.4); wsh(sh,sst(.72,.98,lum+.16*np.roll(sh.st,200,0)*lum),(154,166,188),.38,.5,9,.4)
mx,my=2200,250; erase(sh,np.clip(blob(sh,mx,my,80,80,6)*1.05,0,1)); a=np.linspace(-1.45,1.62,30); sh.pen(np.column_stack([mx+78*np.cos(a),my+78*np.sin(a)]),w=2.2); a=np.linspace(-1.35,1.5,26); sh.pen(np.column_stack([mx-52+92*np.cos(a),my+84*np.sin(a)]),w=1.8); wsh(sh,np.clip(blob(sh,mx,my,78,78,6)-blob(sh,mx-60,my,96,92,6),0,1),(240,214,140),.8)
for x,y in ((640,210),(980,140),(1180,330),(1620,150),(1830,300),(2420,140),(2560,330),(1420,240),(820,380),(2790,230)): s_=R.uniform(5,9); [sh.pen([(x-s_*c,y-s_*d),(x+s_*c,y+s_*d)],w=1.3) for c,d in ((1,0),(0,1))]
# land and river
g=np.clip(blob(sh,1690,gy+12,1210,78,2.6),0,1)
o1=grazing(sh,int(X(.5)-905*.40),int(gy-1075*.40),.40,.85); B1=skin(sh,o1,.95)
k2=.300; o2=walker(sh,int(X(1.9)-1036*k2),int(gy-1040*k2),k2); B2=skin(sh,o2,.95); o3=walker(sh,int(X(4.7)-1036*.235),int(gy-1040*.235),.235); B3=skin(sh,o3,.95)
B=np.maximum.reduce([B1,B2,B3]); out=1-gb(B,1.2); wsh(sh,sst(.3,.55,g+.10*sh.st*g)*out*sst(430,520,sh.xx),(212,210,172),.62,.6,10,.5)
for cx in (X(.5),X(1.9),X(4.7)):
    for _ in range(36): x,y=cx+R.normal(0,120),gy+R.normal(4,7); L=R.uniform(18,50); sh.pen([(x-L,y),(x+L,y+R.normal(0,2))],w=1.0,p=.8)
for x in np.arange(505,2880,34):
    d=min(1,(x-500)/2300); near=min(abs(x-X(1.9)),abs(x-X(4.7)))<300; tuft(sh,x+R.normal(0,14),gy+R.uniform(-6,44),int(R.integers(5,9)),R.uniform(38,62)+ (62 if near else 0)+20*d,(190,188,128) if d<.6 else (200,186,126),.24,1.35)
rv=sst(0,1,(470-34*np.sin(sh.yy/40)-sh.xx)/26)*sst(gy+6,gy+16,sh.yy)*(1-sst(gy+70,gy+110,sh.yy+.12*(sh.xx)))*sst(110,190,sh.xx); wsh(sh,rv,(178,208,212),.95,.6,5,.4); ripple(sh,140,440,gy+12,1,2.0,2.5); ripple(sh,170,400,gy+34,1,1.3,2.5); ripple(sh,220,390,gy+56,1,1.1,2); sh.pen([(505,gy-4),(480,gy+6),(462,gy+30),(430,gy+64),(360,gy+88)],w=2.0)
for x in (180,250): tuft(sh,x,gy+12,7,170,(184,186,120),.13,1.6)
label(sh,(290,gy+160),'river',68,BLUE,'m')
# the scale: distances measured exactly from the river bank
ay=1150; sh.pen([(X(0),ay),(X(2.5),ay+2),(X(5),ay)],w=2.6,jit=.7,taper=(.005,.01),wob=200)
for k in range(6): sh.pen([(X(k),ay-20),(X(k),ay+20)],w=2.4,jit=.3); label(sh,(X(k),ay+92),str(k),68,PEN,'m')
for k in np.arange(.5,5,1): sh.pen([(X(k),ay-9),(X(k),ay+9)],w=1.5,jit=.2)
label(sh,(X(2.5),ay+180),'km from the river',68,PEN,'m')
for k,t1,ytop,n,t2 in ((.5,'0.5 km, the average',470,1,''),(1.9,'1.9 km, average farthest',560,2,''),(4.7,'4.7 km, the record',590,3,'')):
    x=X(k); colour_line(sh,[(x,gy+66),(x,ay-4)],5.5,(188,120,30),1.,.5,.4,(.01,.02)); colour_line(sh,[(x-13,ay-26),(x,ay-4),(x+13,ay-26)],4.2,(188,120,30),1.,.5,.3,(.01,.02))
    nx={1:x-185,2:x-150,3:x-360}[n]; num(sh,nx,ytop-40,n,BROWN); label(sh,(nx+50,ytop-20),t1,64,PEN)
label(sh,(160,1440),'ten males in Ruaha, Tanzania; distances to scale, animals not',56,PEN)
save(sh,'hippo-reach','How far hippos walk from the river at night','Distances from the river: 0.5 km on average, 1.9 km for the average farthest point, and 4.7 km for the record.',credit='Redrawn from photographs by Kabacchi (CC BY 2.0) and Prof Chen Hualin (CC BY-SA 4.0), Wikimedia Commons. This drawing: CC BY-SA 4.0.')
