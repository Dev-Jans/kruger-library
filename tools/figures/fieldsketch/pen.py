"""Fine-liner and light wash: real pen strokes traced from a photograph, evenly spaced hatching, pencil notes."""
from sketch import *; from sketch import _path
cl=lambda a:np.clip(a,0,1)
@njit(cache=True)
def _even(G,T,tone,DX,DY,seeds,rnd,t0,smin,smax,Lmax,w,wob):
    H,W=tone.shape; occ=np.zeros((H,W),np.int32); st=3.; buf=np.zeros((600,4),np.float32); M=int(Lmax/st/2)
    for s in range(len(seeds)):
        x0,y0=seeds[s]; i,j=int(x0),int(y0)
        if i<3 or j<3 or i>=W-3 or j>=H-3: continue
        thr=t0+(rnd[s,3]-.5)*.10
        if tone[j,i]<thr or occ[j,i]!=0: continue
        lim=int(M*(.35+.65*rnd[s,0])); a=b=300; buf[300,0]=x0; buf[300,1]=y0; bend=(rnd[s,1]-.5)*.018; ang=(rnd[s,2]-.5)*.14
        for sg in (-1.,1.):
            x,y=x0,y0; px,py=DX[j,i],DY[j,i]; ii,jj=i,j
            for k in range(1,min(lim,290)):
                dx,dy=DX[jj,ii],DY[jj,ii]
                if dx*px+dy*py<0: dx,dy=-dx,-dy
                dx=.35*dx+.65*px; dy=.35*dy+.65*py; n=(dx*dx+dy*dy)**.5+1e-6; dx/=n; dy/=n; px,py=dx,dy
                th=ang+bend*k*sg; x+=sg*(dx-dy*th)*st; y+=sg*(dy+dx*th)*st; i2,j2=int(x),int(y)
                if i2<3 or j2<3 or i2>=W-3 or j2>=H-3: break
                if tone[j2,i2]<thr-.05 or occ[j2,i2]!=0: break
                ii,jj=i2,j2
                if sg<0: a-=1; buf[a,0]=x; buf[a,1]=y
                else: b+=1; buf[b,0]=x; buf[b,1]=y
        m=b-a+1
        if m<5: continue
        P=buf[a:b+1].copy(); ph=rnd[s,1]*6.
        for k in range(m):
            u=k/(m-1.); e=min(1.,min(u/.08,(1-u)/.30)); q=tone[int(P[k,1]),int(P[k,0])]; P[k,2]=w*(.55+.45*e)*(.75+.5*q)*(.85+.3*rnd[s,2]); P[k,3]=.62+.38*e; o=wob*np.sin(ph+k*.11); P[k,0]+=o; P[k,1]+=o*.6
        _path(G,T,P,.16)
        for k in range(m):
            q=tone[int(buf[a+k,1]),int(buf[a+k,0])]; r=smax+(smin-smax)*min(1.,max(0.,(q-t0)/.5)); r*=.85; R=int(r)+1; cx,cy=int(buf[a+k,0]),int(buf[a+k,1])
            for v in range(max(0,cy-R),min(H,cy+R+1)):
                for u_ in range(max(0,cx-R),min(W,cx+R+1)):
                    if (u_-cx)**2+(v-cy)**2<r*r: occ[v,u_]=s+1
class Sheet(Page):
    def __init__(s,W,H,seed=3):
        super().__init__(W,H,seed); s.P=np.zeros((H,W),np.float32)   # ink
    def pen(s,pts,w=2.,p=.95,taper=(.06,.22),jit=.5,wob=40): s.stroke(pts,w=w,p=p,taper=taper,jit=jit,hard=.16,G=s.P,wob=wob)
    def pencil(s,pts,w=1.3,p=.5,jit=.5,taper=(.03,.06),wob=60): s.stroke(pts,w=w,p=p,taper=taper,jit=jit,hard=1.,wob=wob)
    def note(s,xy,t,size,p=.62,anchor='la',font='caveat.ttf'):
        f=ImageFont.truetype(HERE+font,size); im=Image.new('L',(s.W,s.H),0); ImageDraw.Draw(im).text(xy,t,font=f,fill=255,anchor=anchor); a=np.array(im).astype(np.float32)/255
        s.G=1-(1-s.G)*(1-a*p*cl(1.35-s.T*.75))
    def finish(s,paper=(247,240,224)):
        c=super().compose(paper).astype(np.float32); a=cl(s.P)[...,None]*.95; return np.clip(c*(1-a)+np.array([30,28,31],np.float32)*a,0,255).astype(np.uint8)
def spline(P,n=6):
    P=np.array(P,float); N=len(P); o=[]
    for i in range(N):
        p0,p1,p2,p3=P[i-1],P[i],P[(i+1)%N],P[(i+2)%N]
        # sharp corners stay sharp, gentle ones are rounded
        for t in np.linspace(0,1,n,endpoint=False): o.append(.5*(2*p1+(p2-p0)*.8*t+(-3*p1+3*p2-1.6*(p2-p0)*.5*2+(-.8)*(p3-p1)+(p2-p0)*0+3*p1-3*p1+3*(p2-p1)*0+0*p0)*t*t*0+0*p3) if 0 else _h(p0,p1,p2,p3,t))
    return np.array(o)
def _h(p0,p1,p2,p3,t,k=.42):
    m1=(p2-p0)*k; m2=(p3-p1)*k; L=np.hypot(*(p2-p1))+1e-6
    for m in (m1,m2): 
        q=np.hypot(*m)
        if q>L: m*=L/q
    return (2*t**3-3*t*t+1)*p1+(t**3-2*t*t+t)*m1+(-2*t**3+3*t*t)*p2+(t**3-t*t)*m2
def place(sh,img,poly,scale,ox,oy,flip=False,prior=82,hide=(),fade=None,S=1.,hatch=(.34,.52,.68),lmin=13,gain=1.,drop=(),calm=(),mask=None,clear=True,ink=1.,out=True,specks=True,fine=1.):
    """draw the animal inside poly (source pixels) at page position ox,oy"""
    H0,W0=img.shape[:2]; m=np.zeros((H0,W0),np.uint8); cv2.fillPoly(m,[np.round(spline(poly)).astype(np.int32)],255,cv2.LINE_AA) if poly is not None else None
    if mask is not None: m=mask.copy()
    g=img.astype(np.float32); lab=cv2.cvtColor(img,cv2.COLOR_BGR2LAB).astype(np.float32); Lm=cv2.medianBlur(lab[...,0].astype(np.uint8),31).astype(np.float32); th=cv2.morphologyEx(lab[...,0],cv2.MORPH_TOPHAT,cv2.getStructuringElement(2,(17,17)))
    sp=((th>16)&(Lm<135))|((th>10)&(lab[...,2]-gb(lab[...,2],12)>7)); sp=cv2.dilate(sp.astype(np.uint8),np.ones((7,7))); img=cv2.inpaint(img,sp,4,cv2.INPAINT_TELEA) if specks else img
    hd=np.zeros((H0,W0),np.uint8)
    for P in hide: cv2.fillPoly(hd,[np.array(P,np.int32)],255)
    if flip: img,m,hd=img[:,::-1],m[:,::-1],hd[:,::-1]
    r=lambda a:cv2.resize(a,None,fx=scale,fy=scale,interpolation=cv2.INTER_AREA if scale<1 else cv2.INTER_CUBIC)
    im,mm,hh=r(np.ascontiguousarray(img)),r(np.ascontiguousarray(m)),r(np.ascontiguousarray(hd)); mm=(gb(mm,2.2*S)>127).astype(np.float32); h,w=mm.shape
    pad=lambda a:cv2.copyMakeBorder(a,40,40,40,40,cv2.BORDER_CONSTANT,value=0); im,M,hh=pad(im),pad(mm),pad(hh).astype(np.float32)/255; h,w=M.shape; ox-=40; oy-=40
    mb=lambda a,s:gb(a*M,s)/(gb(M,s)+1e-3); gi=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; lg=np.log(np.where(M>0,gi,mb(gi,6))+.07)
    ok=M*(1-cv2.dilate(hh,np.ones((5,5)))); nb=lambda a,s:gb(a*ok,s)/(gb(ok,s)+1e-3); hs=gb(hh,6); c1=cl(gb(ok,22)*6); fill=nb(lg,22)*c1+(gb(lg*ok,80)/(gb(ok,80)+1e-4))*(1-c1); lg=lg*(1-hs)+fill*hs          # reflections on the glass are taken out
    f=np.ones_like(M) if fade is None else np.ascontiguousarray(pad(r(fade[:,::-1] if flip else fade)),np.float32)
    # values
    b1,b2,b3=mb(lg,60),mb(lg,18),mb(lg,5); lo,hi=np.percentile(b2[M>0],[4,96]); tone=1-(b2-lo)/(hi-lo); tone=.80*tone+.9*np.clip(b2-b3,-.3,.5); tone=cl(tone)
    Y=np.arange(h)[:,None]*np.ones((1,w)); top=np.where(M>0,Y,1e9).min(0); bot=np.where(M>0,Y,-1).max(0); vp=cl((Y-top)/(np.maximum(bot-top,1))); edge=cv2.distanceTransform((M>0).astype(np.uint8),cv2.DIST_L2,5)
    tone=cl(tone*(.50+.52*vp**1.15)-.16*np.exp(-(edge/(11*S))**2)*(vp>.5))
    for (cx,cy,rr,am) in calm:
        cx=(W0-cx if flip else cx)*scale+40; cy=cy*scale+40; tone*=1-am*np.exp(-((xs0:=np.arange(w)[None]-cx)**2+(Y-cy)**2)/(rr*scale)**2)
    tone=(tone*M*f).astype(np.float32)
    # direction: skin creases plus a steady prior, so strokes wrap the body
    gx=cv2.Sobel(b3,cv2.CV_32F,1,0,ksize=3); gy=cv2.Sobel(b3,cv2.CV_32F,0,1,ksize=3); s_=22*S; a,b,c=gb(gx*gx*M,s_),gb(gx*gy*M,s_),gb(gy*gy*M,s_); tr=np.percentile((a+c)[M>0],60)*.9; an=np.radians(-prior if not flip else prior-180); nx,ny=-np.sin(an),np.cos(an); a+=tr*nx*nx; b+=tr*nx*ny; c+=tr*ny*ny
    th_=.5*np.arctan2(2*b,a-c)+np.pi/2; dx,dy=np.cos(th_),np.sin(th_)
    o=np.zeros((h,w),np.float32); tt=pad_crop(sh.T,ox,oy,w,h); R=sh.r; ys,xs=np.nonzero(M>0)
    def hatch_layer(rot,t0,smin,smax,L,wd):
        cc,ss=np.cos(rot),np.sin(rot); idx=R.integers(0,len(ys),len(ys)//14); sd=np.column_stack([xs[idx],ys[idx]]).astype(np.float32); f3=lambda q:np.ascontiguousarray(q,np.float32)
        _even(o,f3(tt),f3(gb(tone,2.2)),f3(dx*cc-dy*ss),f3(dx*ss+dy*cc),sd,R.random((len(sd),4)).astype(np.float32),t0,smin*S,smax*S,L*S,wd*S**.5,.5)
    hatch_layer(0,hatch[0],5.2,9.5,150,1.05); hatch_layer(.95,hatch[1],5.5,9,90,1.0); hatch_layer(-.62,hatch[2],5,8,60,1.0)
    # lines of the skin: found in the photograph, thinned, then redrawn one by one with the pen
    d2=etf(b3*0+mb(lg,1.6),4*S,M); V=(lg-b2); V/=V[M>0].std(); keep=[]
    for sc,tau,zt,wd,ml in ((2.6*S,.985,.95/fine,1.9,26),(1.25*S,.985,1.35/fine,1.05,lmin)):
        l=lines(cl((V+3)/6),d2[0].astype(np.float32),d2[1].astype(np.float32),sc,tau,L=9); z=(mb(l,24)-l); z/=z[M>0].std(); e=(z>zt/gain)&(cv2.erode(M,np.ones((7,7)))>0)&(hh<.3)&(f>.35)
        for P in trace(e,int(ml*S)):
            c0=P[len(P)//2].astype(int); q=z[c0[1],c0[0]]; n=len(P)
            # break long traced lines now and then, as a hand would
            i=0
            while i<n-6:
                L=int(R.uniform(45,190)*S); q_=P[i:i+L]
                if len(q_)>=ml*S*.7:
                    sh.stroke(q_+R.normal(0,.35,2),w=wd*S**.5*min(1.5,.55+.24*q),p=.98,taper=(.10,.35),jit=.45,hard=.16,G=o,wob=22) if 0 else _pen(o,tt,q_,wd*S**.5*min(1.5,.55+.24*q),R)
                i+=int(L*R.uniform(.9,1.08))
    # outline: several loose passes, heavier underneath, broken on the lit back
    cs,_=cv2.findContours((gb(M,2.2)>.5).astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); ny_=cv2.Sobel(gb(M,5),cv2.CV_32F,0,1,ksize=3)
    for C in cs:
        P=C[:,0].astype(np.float32); n=len(P)
        if n<90: continue
        k=13; Q=np.vstack([P[-k:],P,P[:k+80]]); Q=np.stack([np.convolve(Q[:,t],np.ones(k)/k,'same') for t in (0,1)],1)[k:-k]; nyv=ny_/ (np.abs(ny_).max()+1e-6)
        for rep in range(3):
            i=int(R.integers(0,80))
            while i<n:
                L=int(R.uniform(110,420)*S); q=Q[i:i+L]
                if len(q)<12 or not out: break
                c0=np.clip(q[len(q)//2].astype(int),0,[w-1,h-1]); up=nyv[c0[1],c0[0]]; ff=f[c0[1],c0[0]]
                if ff>.3 and not (rep==0 and up>.3 and R.random()<.0) and not (rep>0 and R.random()<(.35,.62)[rep-1]):
                    _pen(o,tt,q+R.normal(0,(0,1.7,2.8)[rep]*S**.5,2),(2.1,1.3,1.0)[rep]*S**.5*(1.15-.35*up),R,jit=.8+.7*rep,tp=(.05,.14))
                i+=int(L*R.uniform(.86,1.0))
    if clear:
        k_=np.ascontiguousarray(1-cl(gb(M*f,1.2)*1.1),np.float32); z_=np.zeros_like(sh.P); paste(z_,1-k_,ox,oy); sh.P*=1-z_; sh.D*=(1-z_)[...,None]; sh.G*=1-z_
    paste(sh.P,o*ink,ox,oy); return dict(M=M,tone=tone,f=f,ox=ox,oy=oy,hh=hh,scale=scale,W0=W0,flip=flip)
def _pen(G,T,pts,w,R,jit=.45,tp=(.10,.32)):
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(pts,axis=0).T))]; L=d[-1]
    if L<5: return
    n=max(4,int(L/2.5)); u=np.linspace(0,L,n); q=np.stack([np.interp(u,d,pts[:,0]),np.interp(u,d,pts[:,1])],1); k=max(2,int(L/34)+2); nz=lambda:np.interp(u,np.linspace(0,L,k),R.normal(0,1,k)); q[:,0]+=jit*nz(); q[:,1]+=jit*nz()
    t=u/L; e=np.minimum(1,np.minimum(t/tp[0],(1-t)/tp[1])); _path(G,T,np.column_stack([q,w*(.45+.55*e)*(1+.15*nz()),.66+.34*e]).astype(np.float32),.16)
def pad_crop(a,ox,oy,w,h):
    H,W=a.shape; j=np.clip(np.arange(oy,oy+h),0,H-1); i=np.clip(np.arange(ox,ox+w),0,W-1); return np.ascontiguousarray(a[np.ix_(j,i)],np.float32)
def paste(dst,a,ox,oy):
    H,W=dst.shape; h,w=a.shape; y0,x0=max(0,oy),max(0,ox); y1,x1=min(H,oy+h),min(W,ox+w); d=dst[y0:y1,x0:x1]; d[:]=1-(1-d)*(1-a[y0-oy:y1-oy,x0-ox:x1-ox])
def onpage(sh,a,o): z=np.zeros((sh.H,sh.W),np.float32); paste(z,np.ascontiguousarray(a,np.float32),o['ox'],o['oy']); return z

def xy(o,P): P=np.array(P,float); x=(o['W0']-P[:,0]) if o['flip'] else P[:,0]; return np.column_stack([x*o['scale']+40+o['ox'],P[:,1]*o['scale']+40+o['oy']])
def hand(sh,o,P,w=1.6,jit=.35,p=.95,tp=(.08,.25)):
    """a line drawn by hand in source coordinates, smoothed"""
    P=xy(o,P); N=len(P); q=[]
    for i in range(N-1): q+=[_h(P[max(0,i-1)],P[i],P[i+1],P[min(N-1,i+2)],t) for t in np.linspace(0,1,8,endpoint=False)]
    q.append(P[-1]); sh.stroke(np.array(q),w=w,p=p,taper=tp,jit=jit,hard=.16,G=sh.P,wob=50)
def dark(sh,o,c,r,n=26,el=1.,ang=0.,w=1.5):
    """a small dark filled with short scribbled strokes"""
    (cx,cy),=xy(o,[c]); r=r*o['scale']
    for i in range(n):
        t=sh.r.uniform(0,6.3); q=r*(sh.r.random()**.5)*.92; L=max(2.5,(r*r-q*q)**.5*.9); c_,s_=np.cos(ang),np.sin(ang); px,py=q*np.cos(t),q*np.sin(t)*el; a=sh.r.uniform(0,3.2); d=np.array([np.cos(a),np.sin(a)*el])*L*.6
        C=np.array([cx+px*c_-py*s_,cy+px*s_+py*c_]); sh.stroke([C-d,C,C+d],w=w*1.25,p=1.,taper=(.02,.05),jit=.2,hard=.05,G=sh.P)
def glint(sh,o,c,r):
    (cx,cy),=xy(o,[c]); yy,xx=np.mgrid[0:sh.H,0:sh.W]; sh.P*=1-np.exp(-(((xx-cx)**2+(yy-cy)**2)/(r*r))**2)

# ---------------------------------------------------------------- figures for the site
INK,PEN,RED,BLUE,BROWN,GREEN='#26242a','#5d5750','#9a3f26','#1f5a72','#7a5a22','#3f6a3c'
def start(W,H,seed=7):
    sh=Sheet(W,H,seed); sh.labels=[]; sh.yy,sh.xx=np.mgrid[0:H,0:W].astype(np.float32); sh.st=fbm(H,W,520,4,31,ax=2.6,ay=.55); return sh
def label(sh,xy,t,size=64,col=PEN,anchor='l',w=.9,halo=False): sh.labels.append((xy[0],xy[1],t,size,col,anchor,w,halo))
def num(sh,x,y,n,col=INK,r=34):
    a=np.linspace(-1.2,5.6,26); R=sh.r
    for k in (0,2.6): sh.pen(np.column_stack([x+r*np.cos(a+k)+R.normal(0,1),y+r*np.sin(a+k)]),w=1.9,jit=1.1)
    label(sh,(x,y+21),str(n),66,col,'m',1.4)
def blob(sh,cx,cy,rx,ry,n=2.): return np.exp(-(((sh.xx-cx)/rx)**2+((sh.yy-cy)/ry)**2)**n)
def wsh(sh,m,c,s,e=.6,wo=7,b=.45): sh.wash(np.ascontiguousarray(m,np.float32),c,s,edge=e,blot=b,soft=1.5,gran=.6,wobble=wo)
def skin(sh,o,k=1.,f0=None,cols=((218,198,188),(188,170,170),(156,138,142))):
    M=onpage(sh,o['M']*o['f'],o); t=gb(onpage(sh,gb(o['tone'],6),o),8); f=sh.fine
    wsh(sh,gb(M,2)*sst(.10,.20,t+.05*f),cols[0],.62*k); wsh(sh,gb(M,2)*sst(.34,.44,t+.05*f),cols[1],.55*k); wsh(sh,gb(M,1.5)*sst(.58,.68,t+.04*f),cols[2],.45*k); return M
def colour_line(sh,P,w,col,p=.8,hard=.9,jit=.8,taper=(.06,.1)):
    """a stroke of coloured pencil"""
    z=np.zeros((sh.H,sh.W),np.float32); sh.stroke(P,w=w,p=p,taper=taper,jit=jit,hard=hard,G=z,wob=60); sh.stroke(np.asarray(P)+sh.r.normal(0,1,2),w=w*.6,p=p*.7,taper=taper,jit=jit*1.4,hard=hard,G=z,wob=50); sh.D+=z[...,None]*-np.log(np.clip(np.array(col,np.float32)/255,.03,1))*1.1
def tuft(sh,x,y,n,h,wash=(184,178,128),spread=.30,w=1.5,lean=0.,G=None):
    """grass: curved blades, each with a little wash"""
    R=sh.r; Ls=[]
    for _ in range(n):
        u=R.normal(0,1); a=u*spread+lean; l=h*R.uniform(.55,1.15)*np.exp(-.12*u*u); bx=x+u*h*.10; t=np.linspace(0,1,12); dr=np.sign(a+1e-3)*R.uniform(.05,.45)
        px=bx+np.sin(a)*l*t+dr*l*t**2.6; py=y+R.normal(0,3)-np.cos(a)*l*t*(1-.28*abs(dr)*t**2); P=np.column_stack([px,py]); sh.pen(P,w=w,p=R.uniform(.6,.95),taper=(.01,.85),jit=.3,wob=70); Ls.append(P)
    if wash:
        m=np.zeros((sh.H,sh.W),np.float32)
        for P in Ls[::2]: cv2.polylines(m,[P.astype(np.int32)],False,1.,6,cv2.LINE_AA)
        sh.wash(gb(m,1.5),wash,.6,edge=.3,blot=.4,soft=1.5,wobble=4)
def ripple(sh,x0,x1,y,n=1,w=1.5,amp=3.,gap=.0):
    R=sh.r
    for i in range(n):
        x=x0+R.uniform(0,30)
        while x<x1: L=min(R.uniform(90,330),x1-x+20); t=np.linspace(0,1,14); sh.pen(np.column_stack([x+L*t,y+i*9+amp*np.sin((x+L*t)/23.+i)+R.normal(0,.8)]),w=w*(1-.25*i),jit=.5); x+=L*R.uniform(.95,1.05+gap)
_hb={}
def text_path(t,size,x,y,anchor):
    import uharfbuzz as hb; from fontTools.ttLib import TTFont; from fontTools.pens.svgPathPen import SVGPathPen; from fontTools.pens.transformPen import TransformPen
    if not _hb: f=open(HERE+'caveat.ttf','rb').read(); _hb.update(face=hb.Face(f),tt=TTFont(HERE+'caveat.ttf'))
    font=hb.Font(_hb['face']); b=hb.Buffer(); b.add_str(t); b.guess_segment_properties(); hb.shape(font,b); k=size/_hb['face'].upem; W=sum(p.x_advance for p in b.glyph_positions)*k
    x-= {'l':0,'m':W/2,'r':W}[anchor]; gs=_hb['tt'].getGlyphSet(); order=_hb['tt'].getGlyphOrder(); out=[]; cx=0
    for i,p in zip(b.glyph_infos,b.glyph_positions):
        pen=SVGPathPen(gs,ntos=lambda v:('%.1f'%v).rstrip('0').rstrip('.')); gs[order[i.codepoint]].draw(TransformPen(pen,(k,0,0,-k,x+(cx+p.x_offset)*k,y-p.y_offset*k))); out.append(pen.getCommands()); cx+=p.x_advance
    return ''.join(out),W
def save(sh,name,title,desc,outdir=None,q=80,px=1900,credit=''):
    import base64,io,os; outdir=outdir or os.environ.get('FIGOUT') or HERE+'out'; os.makedirs(outdir,exist_ok=True); im=Image.fromarray(sh.finish()); k=1000/sh.W; H=round(sh.H*k)
    a=im.resize((px,round(sh.H*px/sh.W)),Image.LANCZOS); bio=io.BytesIO(); a.save(bio,'WEBP',quality=q,method=6); g=[]
    for x,y,t,size,col,an,w,halo in sh.labels:
        d,_=text_path(t,size*k,x*k,y*k,an); g.append(f'<path d="{d}" fill="{col}" stroke="{col}" stroke-width="{w*.28:.2f}"/>')
    esc=lambda s:s.replace('&','&amp;').replace('<','&lt;')
    open(f'{outdir}/{name}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 {H}" width="1000" height="{H}" role="img" aria-labelledby="t d"><title id="t">{esc(title)}</title><desc id="d">{esc(desc)}</desc><metadata>{esc(credit)}</metadata><defs><clipPath id="frame"><rect width="1000" height="{H}" rx="14"/></clipPath></defs><g clip-path="url(#frame)"><image width="1000" height="{H}" href="data:image/webp;base64,{base64.b64encode(bio.getvalue()).decode()}"/>'+''.join(g)+'</g></svg>')
    print(name,H,os.path.getsize(f'{outdir}/{name}.svg')//1024,'KB')

def erase(sh,m): sh.P*=1-m; sh.D*=(1-m)[...,None]; sh.G*=1-m
def dabs(sh,P,w,col,step=34,p=.9):
    P=np.asarray(P,float); d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
    for s in np.arange(0,d[-1],step): x,y=np.interp(s,d,P[:,0]),np.interp(s,d,P[:,1]); x2,y2=np.interp(s+step*.38,d,P[:,0]),np.interp(s+step*.38,d,P[:,1]); colour_line(sh,[(x,y),(x2,y2)],w,col,p,taper=(.01,.01),jit=.3) if 0 else sh.stroke([(x,y),((x+x2)/2,(y+y2)/2),(x2,y2)],w=w,p=p,taper=(.02,.05),jit=.3)
def bez(a,b,c,d,n=60): t=np.linspace(0,1,n)[:,None]; a,b,c,d=map(np.array,(a,b,c,d)); return (1-t)**3*a+3*t*(1-t)**2*b+3*t*t*(1-t)*c+t**3*d
