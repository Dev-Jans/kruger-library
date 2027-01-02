"""Repaint the older flat figures: shapes get light, texture and shadow; skies, soil and grass are painted; labels stay vector."""
import sys,re,os,io,base64,random,tempfile
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); os.chdir(HERE+'/flat')
import art2
from art2 import FILT,paper,skyb,grass,DRY,GRN
from lxml import etree
from PIL import Image
NS='http://www.w3.org/2000/svg'
OUT=os.environ.get('FIGOUT',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../assets/img/'))
# hippo-* are now field sketches (tools/figures/fieldsketch); do not repaint them
CHART=set('aloe-birds aloe-fruit bush-calendar fever-tea-oils hippo-counts hippo-origins mamba-family mamba-year mistletoe-decline naboom-dieoff rubber-hedge-sap succ-year sycomore-bats viscum-hosts'.split())
JOBS=[]
GR={} # name -> grass strips painted right after the ground
LAB=('#1c2b45','#1d2620','#2b2013','#1f3b57')
def svg(n,w,h,title,desc,body,defs=''): JOBS.append((n,w,h,title,desc,body,defs))
FOL={'fig-growth-forms':4.2,'cork-grub':3.6,'cork-toppled':3.2,'cork-roots':3.4,'inhabited-tree':4.4,'sycomore-sabie':2.3,'naboom-tree':3.6}
import colorsys,math
def foliage(s,nm):
    k0=FOL[nm]
    def f(m):
        a=dict(re.findall(r'([\w-]+)="([^"]*)"',m[0])); c=a.get('fill','')
        if not(c.startswith('#') and len(c)==7): return m[0]
        h,l,sa=colorsys.rgb_to_hls(*[v/255 for v in art2.rgb(c)]); rx,ry=float(a['rx']),float(a['ry'])
        if not .15<h<.45 or sa<.1 or rx<7 or ry<4 or rx>130: return m[0]
        cx,cy=float(a['cx']),float(a['cy']); r=random.Random(int(cx*31+cy*17)); dk=art2.mix(c,'#16210c',.55); hi=art2.mix(c,'#eef0a0',.4)
        n=int(rx*ry/k0**2*2.6)+8; L=[]
        for _ in range(n):
            t=r.uniform(0,6.283); R=math.sqrt(r.random())*1.12; x,y=math.cos(t)*R,math.sin(t)*R; L.append(((x*art2.LIGHT[0]+y*art2.LIGHT[1])*.8+r.uniform(-.3,.3),cx+x*rx,cy+y*ry))
        L.sort(); o=f'<ellipse cx="{cx}" cy="{cy}" rx="{rx*.86:.1f}" ry="{ry*.84:.1f}" fill="{art2.mix(c,dk,.6)}"/>'
        for v,x,y in L:
            t=(v+1)/2; q=art2.mix(dk,c,t*1.9) if t<.52 else art2.mix(c,hi,(t-.52)*2); z=k0*r.uniform(.7,1.3); o+=f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{z*1.25:.1f}" ry="{z*.62:.1f}" transform="rotate({r.uniform(0,180):.0f} {x:.1f} {y:.1f})" fill="{art2.jit(q,r,.07)}"/>'
        tr=f' transform="{a["transform"]}"' if 'transform' in a else ''
        return f'<g class="raw"{tr}>{o}</g>'
    return re.sub(r'<ellipse [^>]*?/>',f,s)
def islabel(e):
    t=etree.QName(e).localname
    if t=='text': return True
    if t=='circle' and e.get('r')=='22' and e.get('stroke') in('#fff','#ffffff'): return True
    if t=='path' and (e.get('fill') in (None,'none')) and (e.get('stroke') in LAB) and float(e.get('stroke-width') or 1)<=4.2: return True
    if t=='path' and (e.get('fill') in ('#1c2b45','#1d2620')) and not e.get('stroke'): return True
    if t=='line': return e.get('stroke') in LAB
    if t=='g' and any(etree.QName(x).localname=='text' for x in e.iter()): return True
    return False
JS='''([W,H,plate,leafy])=>{
 const S='http://www.w3.org/2000/svg',svg=document.querySelector('svg'),defs=svg.querySelector('defs'),art=document.getElementById('art');let k=0;
 const hsl=c=>{const m=c&&c.match(/\\d+(\\.\\d+)?/g);if(!m)return[0,0,0];let[r,g,b]=m.slice(0,3).map(v=>v/255);const M=Math.max(r,g,b),n=Math.min(r,g,b),d=M-n;let h=0;if(d)h=M==r?((g-b)/d)%6:M==g?(b-r)/d+2:(r-g)/d+4;return[(h*60+360)%360,M?d/M:0,M]};
 for(const e of [...art.querySelectorAll('path,ellipse,circle,rect,polygon')]){
  if(e.closest('clipPath,defs,pattern,mask,.raw'))continue;
  const cs=getComputedStyle(e);let op=1;for(let p=e;p&&p!==art;p=p.parentNode)op*=+getComputedStyle(p).opacity||1;
  const M=e.getCTM(),sc=Math.sqrt(Math.abs(M.a*M.d-M.b*M.c))||1,det=M.a*M.d-M.b*M.c;let b;try{b=e.getBBox()}catch(x){continue}
  const q=e.getBoundingClientRect(),hasF=cs.fill!='none',hasS=cs.stroke!='none',sw=(parseFloat(cs.strokeWidth)||0);
  if(hasF&&hasS&&sw*sc<4&&Math.min(q.width,q.height)>12)e.style.strokeOpacity=.38;
  if(e.getAttribute('filter')||det<0)continue;
  const grad=cs.fill.startsWith('url');
  if(op*(+cs.fillOpacity||0)<.68&&!(hasS&&!hasF&&op>.7))continue;
  const big=q.width>W*.88&&q.height>H*.06;
  const[hu,sa,va]=hsl(cs.fill);
  if(big){ if(!grad&&hasF&&hu>18&&hu<62&&sa>.15&&va>.3&&q.bottom>=H*.6&&!plate){for(const[f,o]of[['soilT',.72],['soilG',.38]]){const c=e.cloneNode();c.removeAttribute('stroke');c.setAttribute('fill','#000');c.setAttribute('filter',`url(#${f})`);c.setAttribute('opacity',o);c.setAttribute('class','raw');e.after(c)}} continue}
  if(hu>195&&hu<265&&va<.36&&hasF&&Math.min(q.width,q.height)>14)continue;
  if(e.tagName=='rect'){const rx=(+e.getAttribute('rx')||0)*sc;if(Math.min(q.width,q.height)>60||rx<Math.min(q.width,q.height)*.35)continue}
  if(hasF&&!grad&&va>.88&&sa<.22&&Math.min(q.width,q.height)>70)continue;
  if(grad&&q.width>W*.3&&/wat|sky|deep|night|pool/.test(cs.fill))continue;
  let m=hasF?Math.min(q.width,q.height):sw*sc*1.7; if(!hasF&&!hasS)continue; if(m<3.4)continue;
  if(hasF&&e.tagName=='path'){try{const L=e.getTotalLength()*sc;m=Math.min(m,2.6*(q.width*q.height)/Math.max(1,L)*1.15+2)}catch(x){}}
  const r=Math.max(.7,Math.min(15,m*.095))/sc, inv=M.inverse();
  const lx=Math.cos(232*Math.PI/180),ly=Math.sin(232*Math.PI/180),ux=inv.a*lx+inv.c*ly,uy=inv.b*lx+inv.d*ly,az=(Math.atan2(uy,ux)*180/Math.PI+360)%360;
  const c=hasF?cs.fill:cs.stroke,[h2,s2,v2]=hsl(c);const green=h2>62&&h2<170&&s2>.15,brown=(h2>12&&h2<=52&&s2>.15&&v2<.78)||(s2<=.2&&v2<.72);
  const id='z'+(k++),pad=(hasS?sw:0)+3/sc,f=document.createElementNS(S,'filter');
  for(const[a,v]of Object.entries({id,filterUnits:'userSpaceOnUse',x:b.x-pad,y:b.y-pad,width:b.width+2*pad,height:b.height+2*pad,'color-interpolation-filters':'sRGB'}))f.setAttribute(a,v);
  const soft=plate?1:.92, tex=m>20?(grad?.13:green?.1:brown?.3:.05):0;
  f.innerHTML=`<feGaussianBlur in="SourceAlpha" stdDeviation="${r}" result="b"/><feDiffuseLighting in="b" surfaceScale="${r*1.75*soft*sc/ sc}" diffuseConstant="1.27" lighting-color="#fff8ea" result="d"><feDistantLight azimuth="${az}" elevation="52"/></feDiffuseLighting><feComposite in="SourceGraphic" in2="d" operator="arithmetic" k1="${green?.76:.84}" k2="${green?.27:.18}" k3="0" k4="0" result="c"/>`+(tex?`<feTurbulence type="fractalNoise" baseFrequency="${green?.07:grad?.1:'.07 .03'}" numOctaves="4" seed="${k%40}" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  ${tex*2.2} 0 0 0 ${-tex*.85}" result="nn"/><feMerge result="c2"><feMergeNode in="c"/><feMergeNode in="nn"/></feMerge>`:'<feOffset in="c" result="c2"/>')+(m>14?`<feSpecularLighting in="b" surfaceScale="${r*1.5}" specularConstant="${green?.2:.13}" specularExponent="16" lighting-color="#fff" result="sp"><feDistantLight azimuth="${az}" elevation="48"/></feSpecularLighting><feComposite in="c2" in2="sp" operator="arithmetic" k2="1" k3="1" result="c3"/>`:'<feOffset in="c2" result="c3"/>')+'<feComposite in="c3" in2="SourceAlpha" operator="in"/>';
  defs.append(f);e.setAttribute('filter',`url(#${id})`);
 } return k }'''
def run(only=None):
    from playwright.sync_api import sync_playwright as PW
    with PW() as p:
        br=p.chromium.launch()
        for n,W,H,title,desc,body,defs in JOBS:
            nm=n[:-4]
            if only and nm not in only: continue
            root=etree.fromstring(f'<svg xmlns="{NS}" xmlns:xlink="http://www.w3.org/1999/xlink">{body}</svg>'.encode(),etree.XMLParser(huge_tree=True))
            K=list(root); art='';lab=''; bg=paper(W,H); plate=True; first=True; grassed=False; skip=False
            for i,e in enumerate(K):
                s=re.sub(r' xmlns(:\w+)?="[^"]+"','',etree.tostring(e,encoding='unicode')); t=etree.QName(e).localname
                full=t=='rect' and float(e.get('width') or 0)>=W and float(e.get('height') or 0)>=H*.98
                if first and full:
                    if 'sky' in (e.get('fill') or ''): bg=skyb(W,H,H*.72,hills=False,treeline=False,full=H,clouds=5,seed=len(nm)); plate=False
                    elif (art2.rgb(e.get('fill'))[2]<212 if (e.get('fill') or '').startswith('#') and len(e.get('fill'))==7 else False): bg=s+''.join(f'<rect width="{W}" height="{H}" filter="url(#{q})" opacity="{o}"/>' for q,o in (('soilT',.6),('soilG',.4))); plate=False
                    elif (e.get('fill') or '').startswith('url'): bg=s; plate=False
                    first=False; continue
                first=False
                if nm in CHART or islabel(e): lab+=s
                else:
                    art+=foliage(s,nm) if nm in FOL else s
                    if not grassed and nm in GR and i>=GR[nm].get('after',0):
                        pass
            extra=GR.get(nm,{})
            if nm in CHART: art=''
            a2=art
            if extra:
                # insert painted grass after the nth art element
                pos=extra['pos']; parts=re.split(r'(?=<!--@-->)',art)
            if nm=='hippo-origins': pass
            page=br.new_page(viewport={'width':W,'height':H},device_scale_factor=2)
            front=extra.get('front','')
            doc=f'<body style="margin:0"><svg xmlns="{NS}" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{FILT}{art2_defs}{defs}</defs>{bg}<g id="art" {"filter=\"url(#ds)\"" if plate else ""}>{art}</g><g class="raw">{front}</g></svg>'
            f=tempfile.NamedTemporaryFile('w',suffix='.html',delete=False); f.write(doc); f.close(); page.goto('file://'+f.name)
            k=page.evaluate(JS,[W,H,plate,0]) if art else 0
            png=page.screenshot(timeout=240000); page.close(); os.unlink(f.name)
            im=Image.open(io.BytesIO(png)).convert('RGB'); im=im.resize((1800,round(1800*H/W)),Image.LANCZOS) if nm not in CHART else im.resize((1000,round(1000*H/W)))
            o=io.BytesIO(); im.save(o,'WEBP',quality=84 if nm not in CHART else 60,method=6); d=base64.b64encode(o.getvalue()).decode()
            used=defs if 'url(#' in lab else ''
            s=f'<svg xmlns="{NS}" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d"><title id="t">{title}</title><desc id="d">{desc}</desc><defs>{art2_defs if "url(#" in lab else ""}{used}<clipPath id="frame"><rect width="{W}" height="{H}" rx="14"/></clipPath></defs><g clip-path="url(#frame)"><image width="{W}" height="{H}" href="data:image/webp;base64,{d}"/>{lab}</g></svg>'
            open(OUT+n,'w').write(s); print(nm,k,len(s)//1024,'KB',flush=True)
        br.close()
def load(f):
    s=open(f'{HERE}/flat/{f}.py').read()
    if f=='figs': s=s.replace('# ---------- 1 call','svg=__S\n# ---------- 1 call',1)
    else:
        L=s.split('\n'); i=max(k for k,l in enumerate(L[:8]) if 'exec(' in l); L.insert(i+1,'svg=__S'); s='\n'.join(L)
    if f=='bush_figs': s=s.replace('def tree(','def _old(',1).replace('def slope():','tree=__T\ndef slope():',1).replace("__name__=='__main__'","True")
    ns={'__S':svg,'__T':T,'__name__':'x','__file__':f}; exec(compile(s,f,'exec'),ns); return ns
def T(x,y,h,w,c,tr='#6b5844',lean=0,seed=1,bare=False): return '<g class="raw">'+art2.tree(x,y,h,w,c,tr,'round',seed,bare=bare,lean=lean,shadow=h<400,fine=.72 if h<300 else .5,dens=1.7 if h<300 else 2.8)+'</g>'
src=open(HERE+'/flat/figs.py').read(); _n={}; exec(src[:src.index('BODY=')],_n); art2_defs=_n['DEFS']
if __name__=='__main__':
    A=sys.argv[1].split(','); only=set(sys.argv[2].split(',')) if len(sys.argv)>2 else None
    for f in A: load(f)
    run(only)
