from hippo_parts import *
W,H=3000,1680; sh=start(W,H,17); R=sh.r; x0,x1,y0,y1=288,2910,1410,288; X=lambda y:x0+(y-1980)/40*(x1-x0); Y=lambda v:y0-v/8000*(y0-y1)
for a,c in ((1982,1984),(1991,1993),(2015,2017)): m=sst(0,4,sh.xx-X(a))*sst(0,4,X(c)-sh.xx)*sst(y1-110,y1-70,sh.yy+5*sh.fine)*(1-sst(y0-8,y0,sh.yy)); wsh(sh,m,(240,214,164),.85,.35,2.5,.6)
wsh(sh,sst(0,3,sh.xx-x0)*sst(0,3,x0+90-sh.xx)*sst(0,3,sh.yy-66)*sst(0,3,132-sh.yy),(240,214,164),.95,.5,2,.3); sh.pencil([(x0,66),(x0+90,66),(x0+90,132),(x0,132),(x0,66)],w=1.2,p=.5); label(sh,(x0+115,122),'drought years',70,PEN)
for v in (2000,4000,6000,8000): sh.pencil([(x0,Y(v)),((x0+x1)/2,Y(v)),(x1,Y(v))],w=1.2,p=.42,jit=.7,wob=160)
for v in (0,2000,4000,6000,8000): label(sh,(x0-28,Y(v)+21),f'{v:,}',66,PEN,'r')
bars=((1986,2510,'m',0),(2008,3100,'m',0),(2015,7270,'r',28),(2017,3986,'l',-30))
for yr,v,a,dx in bars:
    x,y=X(yr),Y(v); hw=36; erase(sh,sst(0,1.5,sh.xx-(x-hw))*sst(0,1.5,(x+hw)-sh.xx)*sst(0,1.5,sh.yy-y)*sst(0,1.5,y0-sh.yy)); wsh(sh,sst(0,2,sh.xx-(x-hw))*sst(0,2,(x+hw)-sh.xx)*sst(0,2,sh.yy-y)*sst(0,2,y0-sh.yy),(132,168,140),.9,.6,1.5,.5)
    for P in ([(x-hw,y0),(x-hw,(y+y0)/2),(x-hw,y-3)],[(x-hw-4,y),(x+hw+4,y)],[(x+hw,y-3),(x+hw,(y+y0)/2),(x+hw,y0)]): sh.pen(P,w=2.5,jit=.5,taper=(.01,.02),wob=120); sh.pen(np.array(P)+R.normal(0,1.6,2),w=1.2,jit=.8,taper=(.02,.05),wob=90)
    for t in np.arange(y+14,y0+30,15):
        a_,b_=(x-hw+4,t),(x+hw-4,t-34); 
        if b_[1]<y+4: f=(t-(y+4))/34.; b_=(x-hw+4+(2*hw-8)*f,y+4)
        if a_[1]>y0-3: f=(a_[1]-(y0-3))/34.; a_=(x-hw+4+(2*hw-8)*f,y0-3)
        if b_[0]>a_[0]+4: sh.pen([a_,b_],w=1.3,jit=.5)
        if x+hw*.1<b_[0] and t%30<15: sh.pen([(x+4,t-24),(x+hw-5,t-4 if t-4<y0 else y0-3)],w=1.0,jit=.4)
    label(sh,(x+dx,y-36),f'{v:,}',82,INK,a,1.5)
sh.pen([(x0,y0),((x0+x1)/2,y0+2),(x1,y0)],w=2.7,jit=.6,taper=(.004,.01),wob=240); sh.pen([(x0,y0),(x0,(y0+y1)/2),(x0,y1-60)],w=1.8,jit=.6,taper=(.01,.05),wob=240)
for yr in (1980,1990,2000,2010,2020): sh.pen([(X(yr),y0),(X(yr),y0+22)],w=2.1,jit=.2); label(sh,(min(X(yr),x1-50),y0+96),str(yr),68,PEN,'m')
label(sh,((x0+x1)/2,y0+205),'hippos counted or estimated, by year',72,PEN,'m')
save(sh,'hippo-counts','Hippos counted in Kruger National Park','Columns: 2,510 in 1986, 3,100 in 2008, 7,270 in 2015 and about 3,986 at the end of 2017. Drought years 1982/83, 1991/92 and 2015/16 are shaded.')
