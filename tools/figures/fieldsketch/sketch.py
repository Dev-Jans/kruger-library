"""Field-sketch engine: graphite strokes that follow the form, then watercolour, on sketchbook paper."""
import numpy as np, cv2, os
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
def photo(n): return cv2.imread(HERE+'photos/'+n+'.webp')
from numba import njit
from skimage.morphology import skeletonize
from PIL import Image, ImageDraw, ImageFont
def gb(a,s): return cv2.GaussianBlur(a.astype(np.float32),(0,0),s)
def sst(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def fbm(H,W,base,oct=4,seed=0,ax=1.,ay=1.):
    r=np.random.default_rng(seed); o=np.zeros((H,W),np.float32); a=1;t=0
    for k in range(oct):
        s=base/2**k; h=max(2,int(H/s/ay)+3); w=max(2,int(W/s/ax)+3)
        o+=a*cv2.resize(r.random((h,w)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); t+=a; a*=.55
    o/=t; return (o-o.mean())/(o.std()+1e-6)
@njit(cache=True)
def _seg(G,T,x0,y0,w0,p0,x1,y1,w1,p1,hard):
    H,W=G.shape; L=((x1-x0)**2+(y1-y0)**2)**.5+1e-6; m=max(w0,w1)+1.2
    for j in range(max(0,int(min(y0,y1)-m)),min(H,int(max(y0,y1)+m)+2)):
        for i in range(max(0,int(min(x0,x1)-m)),min(W,int(max(x0,x1)+m)+2)):
            t=((i-x0)*(x1-x0)+(j-y0)*(y1-y0))/(L*L)
            if t<0 or t>=1: continue
            d=abs((i-x0)*(y1-y0)-(j-y0)*(x1-x0))/L; w=w0+(w1-w0)*t
            if d>w+.7: continue
            p=p0+(p1-p0)*t; pr=1-max(0.,(d-w*.35)/(w*.65+.7)); 
            g=(p*1.05+.10-T[j,i]*.62*hard)*1.75; g=0. if g<0 else (1. if g>1 else g)
            G[j,i]=1-(1-G[j,i])*(1-g*pr*.85)
@njit(cache=True)
def _path(G,T,P,hard):
    for k in range(len(P)-1): _seg(G,T,P[k,0],P[k,1],P[k,2],P[k,3],P[k+1,0],P[k+1,1],P[k+1,2],P[k+1,3],hard)
@njit(cache=True)
def _hatch(G,T,tone,DX,DY,ID,Z,seeds,rnd,Lmin,Lmax,w,pmax,hard,cov,cell,gain,lo):
    H,W=tone.shape; n=0; buf=np.zeros((400,4),np.float32); st=2.5
    for s in range(len(seeds)):
        x0,y0=seeds[s]; i,j=int(x0),int(y0)
        if i<2 or j<2 or i>=W-2 or j>=H-2 or ID[j,i]<0: continue
        need=tone[j,i]-cov[j//cell,i//cell]
        if need<lo: continue
        Lh=(Lmin+(Lmax-Lmin)*rnd[s,0])*.5; M=int(Lh/st); c=200; a=c; b=c; buf[c,0]=x0; buf[c,1]=y0; bend=(rnd[s,1]-.5)*.012; ang=(rnd[s,2]-.5)*.22
        for sg in (-1.,1.):
            x,y=x0,y0; px,py=DX[j,i],DY[j,i]; ii,jj=i,j
            for k in range(1,M):
                dx,dy=DX[jj,ii],DY[jj,ii]
                if dx*px+dy*py<0: dx,dy=-dx,-dy
                px,py=dx,dy; th=ang+bend*k*sg; cx=dx-dy*th; cy=dy+dx*th
                x+=sg*cx*st; y+=sg*cy*st; i2,j2=int(x),int(y)
                if i2<2 or j2<2 or i2>=W-2 or j2>=H-2: break
                if ID[j2,i2]<0 or abs(Z[j2,i2]-Z[jj,ii])>.05 or tone[j2,i2]<cov[j2//cell,i2//cell]+lo*.4: break
                ii,jj=i2,j2
                if sg<0: a-=1; buf[a,0]=x; buf[a,1]=y
                else: b+=1; buf[b,0]=x; buf[b,1]=y
        m=b-a+1
        if m<4: continue
        P=buf[a:b+1]; pr=min(pmax,.16+need*1.0)*(.75+.5*rnd[s,3])
        for k in range(m):
            u=k/(m-1.); e=min(1.,min(u/.18,(1-u)/.38)); P[k,2]=w*(.65+.35*e)*(.8+.4*rnd[s,3]); P[k,3]=pr*(.25+.75*e)
        _path(G,T,P,hard)
        for k in range(m):
            q,r=int(P[k,1])//cell,int(P[k,0])//cell; cov[q,r]+=gain*P[k,3]*P[k,2]*st/(cell*cell)
        n+=1
    return n
class Page:
    def __init__(s,W,H,seed=3):
        s.W,s.H=W,H; s.r=np.random.default_rng(seed)
        r=s.r; n=gb(r.random((H,W)),.9); n2=gb(r.random((H,W)),2.0); t=(n-n.mean())/n.std()*.6+(n2-n2.mean())/n2.std()*.55
        s.T=np.clip(.5+.23*t,0,1).astype(np.float32)        # paper tooth
        s.G=np.zeros((H,W),np.float32); s.ink=np.zeros((H,W),np.float32); s.D=np.zeros((H,W,3),np.float32)   # graphite; optical density of washes
        s.blot=fbm(H,W,420,5,11); s.fine=fbm(H,W,60,4,12)
    def stroke(s,pts,w=1.3,p=.7,taper=(.15,.3),jit=.5,hard=1.,G=None,wob=18):
        pts=np.asarray(pts,np.float32)
        if len(pts)<2: return
        d=np.r_[0,np.cumsum(np.hypot(*np.diff(pts,axis=0).T))]; L=d[-1]
        if L<3: return
        n=max(4,int(L/3)); u=np.linspace(0,L,n); q=np.stack([np.interp(u,d,pts[:,0]),np.interp(u,d,pts[:,1])],1)
        k=max(2,int(L/wob)+2); nz=lambda: np.interp(u,np.linspace(0,L,k),s.r.normal(0,1,k))
        q[:,0]+=jit*nz(); q[:,1]+=jit*nz(); t=u/L; e=np.minimum(1,np.minimum(t/max(taper[0],1e-3),(1-t)/max(taper[1],1e-3)))
        pv=1+.22*nz(); P=np.column_stack([q,w*(.55+.45*e)*(1+.12*nz()),np.clip(p*(.2+.8*e)*pv,0,1.15)]).astype(np.float32)
        _path(s.G if G is None else G,s.T,P,hard)
    def wash(s,mask,col,strength,edge=.5,gran=.35,blot=.25,soft=2.,wobble=5):
        """mask 0..1; col = RGB colour of the wash at full strength on white paper."""
        H,W=s.H,s.W; j,i=np.mgrid[0:H,0:W].astype(np.float32)
        m=cv2.remap(mask.astype(np.float32),i+wobble*s.fine*.6,j+wobble*np.roll(s.fine,77,1)*.6,cv2.INTER_LINEAR)
        m=gb(m,soft); rim=np.clip(m-gb(m,9),0,1)*(m>.02); d=m*(1+blot*s.blot*.30+blot*.25*s.fine)+edge*rim*1.5
        d*=1+gran*(s.T-.5)*2.0
        a=-np.log(np.clip(np.array(col,np.float32)/255,.02,1)); s.D+=(np.clip(d,0,3)*strength)[...,None]*a
    def compose(s,paper=(246,239,224)):
        r=s.r; H,W=s.H,s.W; base=np.array(paper,np.float32)*(1+.004*s.blot[...,None]*np.array([.6,.9,1.5])+.022*(.5-s.T[...,None]))
        fib=np.zeros((H,W),np.float32)
        for _ in range(int(W*H/9000)):
            x,y=r.random()*W,r.random()*H; a=r.random()*6.3; l=6+r.random()*16; cv2.line(fib,(int(x),int(y)),(int(x+l*np.cos(a)),int(y+l*np.sin(a))),float(r.random()*.5+.3),1,cv2.LINE_AA)
        base*=1-.03*fib[...,None]; yy,xx=np.mgrid[-1:1:H*1j,-1:1:W*1j]; base*=(1-.045*np.clip((xx**4+yy**4),0,1))[...,None]
        c=base*np.exp(-s.D); g=np.array([52,49,50],np.float32); a=np.clip(s.G,0,1)[...,None]*.93; c=c*(1-a)+(g*.75+c*.25*.5)*a
        a=np.clip(s.ink,0,1)[...,None]; c=c*(1-a)+np.array([58,50,46])*a
        return np.clip(c,0,255).astype(np.uint8)
    def text(s,xy,t,size,font='caveat.ttf',p=.82,rot=0,anchor='la'):
        f=ImageFont.truetype(HERE+font,size); im=Image.new('L',(s.W,s.H),0); ImageDraw.Draw(im).text(xy,t,font=f,fill=255,anchor=anchor)
        if rot: im=im.rotate(rot,center=xy,resample=Image.BICUBIC)
        a=np.array(im).astype(np.float32)/255; s.ink=np.maximum(s.ink,a*p*(1-.45*np.clip((s.T-.5)*2,0,1)))
def trace(edge,minlen=14):
    """thin a boolean edge map and follow it into ordered paths"""
    sk=skeletonize(edge); ys,xs=np.nonzero(sk); S=set(zip(ys.tolist(),xs.tolist())); N=[(-1,0),(1,0),(0,-1),(0,1),(-1,-1),(-1,1),(1,-1),(1,1)]
    nb=lambda p:[(p[0]+a,p[1]+b) for a,b in N if (p[0]+a,p[1]+b) in S]
    ends=[p for p in S if len(nb(p))==1]; out=[]
    def walk(p):
        path=[p]; S.discard(p); d=None
        while True:
            n=nb(path[-1])
            if not n: break
            if len(path)>6: d=np.subtract(path[-1],path[-6]); n.sort(key=lambda q:-np.dot(np.subtract(q,path[-1]),d)/(np.hypot(*np.subtract(q,path[-1]))))
            path.append(n[0]); S.discard(n[0])
        return path
    for p in ends:
        if p in S: out.append(walk(p))
    while S: out.append(walk(next(iter(S))))
    R=[]
    for p in out:
        if len(p)<minlen: continue
        a=np.array(p,np.float32)[:,::-1]; k=min(9,len(a)//3*2+1); pad=k//2; b=np.pad(a,((pad,pad),(0,0)),'edge'); R.append(np.stack([np.convolve(b[:,c],np.ones(k)/k,'valid') for c in (0,1)],1))
    return R

def etf(g,s,M):
    """direction along the skin creases and edges, from the smoothed structure tensor"""
    gx=cv2.Sobel(g,cv2.CV_32F,1,0,ksize=3); gy=cv2.Sobel(g,cv2.CV_32F,0,1,ksize=3)
    a,b,c=gb(gx*gx*M,s),gb(gx*gy*M,s),gb(gy*gy*M,s); th=.5*np.arctan2(2*b,a-c)+np.pi/2; co=np.sqrt((a-c)**2+4*b*b)/(a+c+1e-6); return np.cos(th),np.sin(th),co
def lines(g,tx,ty,sc,tau=.985,phi=90,L=10):
    """flow-guided difference of Gaussians: clean drawn lines"""
    H,W=g.shape; d=gb(g,sc)-tau*gb(g,sc*1.6); j,i=np.mgrid[0:H,0:W].astype(np.float32); acc=d.copy(); w=1.
    for sg in (-1,1):
        x,y=i.copy(),j.copy(); px,py=tx*sg,ty*sg
        for k in range(1,L):
            ux=cv2.remap(tx,x,y,1); uy=cv2.remap(ty,x,y,1); f=np.where(ux*px+uy*py<0,-1,1); px,py=ux*f,uy*f; x+=px*1.2; y+=py*1.2
            q=np.exp(-(k/(L*.55))**2); acc+=q*cv2.remap(d,x,y,1,borderMode=cv2.BORDER_REPLICATE)
            if sg>0: w+=2*q
    return acc/w
