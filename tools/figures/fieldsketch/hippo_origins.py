from hippo_parts import *
W,H=3000,1860; sh=start(W,H,13); R=sh.r; X=lambda ma:3*(950-ma/50*880); q=lambda *P:[(3*x,3*y) for x,y in P]
yb=1560
for a,c,l,col in ((50,33.9,'Eocene',(236,220,176)),(33.9,23,'Oligocene',(222,226,186)),(23,5.3,'Miocene',(206,226,206)),(5.3,0,'',(198,218,226))):
    x0,x1=X(a),X(c); m=sst(0,5,sh.xx-x0-4)*sst(0,5,x1-4-sh.xx)*sst(36,90,sh.yy+6*sh.fine)*(1-sst(yb-40,yb-6,sh.yy+5*sh.fine)); wsh(sh,m,col,.42,.4,2.5,.5)
    if l: label(sh,((x0+x1)/2,126),l,72,PEN,'m')
for a in (33.9,23,5.3): sh.pencil([(X(a),70),(X(a),yb/2),(X(a),yb-10)],w=1.3,p=.5,jit=.5)
sh.pen([(X(50),yb),(X(25),yb+2),(X(0),yb)],w=2.5,jit=.6,taper=(.004,.01),wob=220)
for m in (50,40,30,20,10,0): sh.pen([(X(m),yb),(X(m),yb+30)],w=2.3,jit=.2); label(sh,(X(m),yb+108),'now' if m==0 else str(m),70,PEN,'m')
for m in range(5,50,10): sh.pen([(X(m),yb),(X(m),yb+15)],w=1.5,jit=.2)
label(sh,((X(50)+X(0))/2,yb+215),'millions of years ago',70,PEN,'m')
bx=lambda m:X(m)/3
p1=bez(*q((28,300),(bx(49),300),(bx(48),296),(bx(46),250))); p1=np.vstack([p1,bez(*q((bx(46),250),(bx(44),190),(bx(42),168),(bx(38),166)))]); p2=bez(*q((28,300),(bx(47),300),(bx(44),340),(bx(36),360))); dabs(sh,p1,4.6,None,36,.95); dabs(sh,p2,4.6,None,36,.95)
for d in (-7,0,7): colour_line(sh,[(X(38),498+d),(X(20),498+d+2),(X(1.2),498+d)],6.5,(52,112,142),.95,.8,1.2,(.004,.01))
r1=bez(*q((bx(36),360),(bx(30),372),(bx(20),372),(bx(6),372)))
for d in (-7,0,7): colour_line(sh,r1+[0,d],6.5,(170,80,48),.95,.8,1.2,(.004,.01))
im=photo('whale'); mk=Z.white_mask(im); k=.60; w=place(sh,im,None,k,2030,178,mask=mk,prior=82,S=.95,hatch=(.52,.74,.92),lmin=10,specks=False,fine=1.1); M=onpage(sh,w['M'],w); wsh(sh,M,(196,206,214),.7,.4,4,.4); wsh(sh,M*sst(.3,.5,gb(onpage(sh,gb(w['tone'],6),w),8)),(150,166,180),.5,.4,4,.4)
h=lambda wd,*L:[hand(sh,w,p,wd) for p in L]; h(1.7,[(38,118),(120,112),(215,108),(262,112),(290,140),(310,172)],[(405,190),(440,186),(480,205),(520,250),(560,300),(600,360),(640,420)]); h(1.2,[(120,160),(200,190),(300,225),(400,255)],[(150,160),(230,186),(320,214),(410,238)],[(190,150),(260,172),(330,196)],[(308,142),(318,138),(330,142)]); dark(sh,w,(320,144),5,10)
o=grazing(sh,2225,930,.375,.85); B=skin(sh,o,.95)
for x in np.arange(2290,2830,50): tuft(sh,x+R.normal(0,8),1334+R.uniform(0,14),6,R.uniform(26,44),(190,188,128),.26,1.3)
def mark(ma,y,n,up=False):
    x=X(ma); erase(sh,np.clip(blob(sh,x,y,34,34,6)*1.05,0,1)); a=np.linspace(0,6.6,30); sh.pen(np.column_stack([x+33*np.cos(a),y+33*np.sin(a)]),w=3.0); colour_line(sh,np.column_stack([x+27*np.cos(a),y+27*np.sin(a)]),4.,(170,80,48),.9)
    sh.pencil([(x,y+38),(x,y+108)],w=1.8,p=.7); num(sh,x,y+146,n,RED)
mark(28,1112,3); mark(17.5,1116,4); num(sh,X(36),880,2,RED); sh.pencil([(X(36),918),(X(36),1052)],w=1.8,p=.7); num(sh,X(44),870,1)
label(sh,(X(36)+50,900),'in Africa',60,PEN); label(sh,(X(28)+50,1278),'Epirigenys',62,PEN); label(sh,(X(17.5)+50,1282),'Morotochoerus',62,PEN)
label(sh,(X(36),440),'whales and dolphins',78,BLUE); label(sh,(X(0)-20,1455),'hippos',78,RED,'r')
save(sh,'hippo-origins','Where hippos come from','A branching timeline over the last 50 million years. One branch leads to whales and dolphins. The other leads through African fossils about 28 and 17.5 million years old to the living hippo.',credit='Hippo redrawn from a photograph by Kabacchi, Wikimedia Commons, CC BY 2.0; whale from a public-domain plate of the US National Marine Fisheries Service.')
