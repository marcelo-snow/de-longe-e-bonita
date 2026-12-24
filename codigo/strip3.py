import json,math,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S=2;P=1000;M=60;G=36
W=M*2+P*3+G*2;H=M*2+P
PAPER=(250,247,238);INK=(28,28,34)
im=Image.new('RGB',(W*S,H*S),PAPER);d=ImageDraw.Draw(im)
ox=0;oy=M
def res(p,closed=False,step=2.0):
    p=[tuple(map(float,a)) for a in p]
    if closed:p=p+[p[0]]
    p=np.array(p);L=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]
    n=max(2,int(L[-1]/step));t=np.linspace(0,L[-1],n)
    return np.c_[np.interp(t,L,p[:,0]),np.interp(t,L,p[:,1])],t
def noise(t,r,wl,amp):
    k=np.arange(0,t[-1]+3*wl,wl);v=r.normal(0,amp,len(k))
    x=np.interp(t,k,v);n=max(1,int(wl/2/2));
    return np.convolve(np.pad(x,(n,n),'edge'),np.ones(2*n+1)/(2*n+1),'valid')
def pen(p,seed,w=5,closed=False,amp=1.8,fill=None):
    r=np.random.default_rng(seed);q,t=res(p,closed)
    nz=np.c_[noise(t,r,45,amp),noise(t,r,45,amp)]
    if closed: nz=nz-(t/t[-1])[:,None]*(nz[-1]-nz[0])
    q=q+nz
    if fill:d.polygon([((ox+x)*S,(oy+y)*S) for x,y in q],fill=fill)
    ww=w*(1+noise(t,r,60,.17))
    if not closed:
        e=np.minimum(1,np.minimum(t,t[-1]-t)/10+.55);ww=ww*e
    for (x,y),a in zip(q,ww):
        a=a*S/2;X=(ox+x)*S;Y=(oy+y)*S;d.ellipse([X-a,Y-a,X+a,Y+a],fill=INK)
def ell(cx,cy,rx,ry,a0=0,a1=360,n=90):
    return [(cx+rx*math.cos(math.radians(a)),cy+ry*math.sin(math.radians(a))) for a in np.linspace(a0,a1,n)]
def curve(a,b,c,n=30):
    return [((1-t)**2*a[0]+2*t*(1-t)*b[0]+t*t*c[0],(1-t)**2*a[1]+2*t*(1-t)*b[1]+t*t*c[1]) for t in np.linspace(0,1,n)]
land=json.load(open('land.json'))
def earth(cx,cy,R):
    pen(ell(cx,cy,R,R,-80,285),1,6,fill=PAPER)
    l0,f0=math.radians(-52),math.radians(2)
    mask=Image.new('L',(2*R,2*R),0);md=ImageDraw.Draw(mask)
    for i,poly in enumerate(land):
        pts=[];runs=[];run=[]
        for lo,la in poly:
            l=math.radians(lo)-l0;a=math.radians(la)
            c=math.sin(f0)*math.sin(a)+math.cos(f0)*math.cos(a)*math.cos(l)
            x=math.cos(a)*math.sin(l);y=math.cos(f0)*math.sin(a)-math.sin(f0)*math.cos(a)*math.cos(l)
            if c>0.02: run.append((cx+R*x,cy-R*y));pts.append((R+R*x,R-R*y))
            else:
                n=math.hypot(x,y) or 1;pts.append((R+R*x/n,R-R*y/n))
                if run:runs.append(run);run=[]
        if run:runs.append(run)
        big=[q for q in runs if len(q)>3 and res(q)[1][-1]>60 and min(p[1] for p in q)<cy+140]
        if big: md.polygon(pts,fill=255)
        for j,q in enumerate(big): pen(q,100+i*7+j,3.6,amp=1)
    m=np.array(mask)
    k=0
    for s in range(-2*R,2*R,13):
        seg=[]
        for x in range(0,2*R):
            y=x*-0.9+s+R*1.9
            ok=0<=y<2*R and m[int(y),x] and math.hypot(x-R,y-R)<R-4
            if ok:seg.append((cx-R+x,cy-R+y))
            if (not ok or x==2*R-1) and seg:
                if len(seg)>7:pen(seg,900+k,2,amp=.8)
                k+=1;seg=[]
def eye(x,y,rx,ry,look,lid,s):
    pen(ell(x,y,rx,ry),s,3.6,True,.7,fill=(255,255,255))
    px,py=x+look[0]*rx*.48,y+look[1]*ry*.5;r=min(rx,ry)*.43
    d.ellipse([(ox+px-r)*S,(oy+py-r)*S,(ox+px+r)*S,(oy+py+r)*S],fill=INK)
    if lid:
        yy=y-ry+2*ry*lid
        d.polygon([((ox+a)*S,(oy+b)*S) for a,b in ell(x,y,rx+1,ry+1) if b<=yy],fill=PAPER)
        pen([p for p in ell(x,y,rx,ry,180,360) if p[1]<=yy],s+1,3.4,amp=.6)
        h=rx*math.sqrt(max(0,1-((yy-y)/ry)**2));pen([(x-h-3,yy),(x+h+3,yy)],s+2,4.5,amp=.6)
def ship(cx,cy,rx,ry,dw,dh,s,kind):
    # glass dome is drawn first, alien after, saucer last
    pen(ell(cx,cy,dw,dh,180,360),s,4.5,fill=PAPER)
def saucer(cx,cy,rx,ry,s,kind):
    if kind==1:
        for k in(-1,1):
            pen([(cx+k*80,cy+ry-8),(cx+k*105,cy+ry+38)],s+5+k,4.5);pen(ell(cx+k*108,cy+ry+46,11,9),s+8+k,4,True,.6,fill=PAPER)
    else:
        pen([(cx-55,cy+ry-8),(cx-38,cy+ry+30),(cx+38,cy+ry+30),(cx+55,cy+ry-8)],s+5,4.5)
    pen(ell(cx,cy,rx,ry),s+1,5.5,True,2,fill=PAPER)
    pen(ell(cx,cy-8,rx*.72,ry*.45,8,172),s+2,3.2)
    for i,k in enumerate((-.55,0,.55)):
        pen(ell(cx+k*rx,cy+ry*(.62-.28*abs(k)),9,7),s+20+i,3.2,True,.5)
def antenna(x,y,dx,s):
    pen(curve((x,y),(x+dx*.2,y-25),(x+dx,y-38)),s,3.6,amp=.8)
    X,Y=x+dx,y-42;d.ellipse([(ox+X-7)*S,(oy+Y-7)*S,(ox+X+7)*S,(oy+Y+7)*S],fill=INK)
def brow(x,y,kind,m,sd):  # m=-1 left eye, 1 right eye
    if kind=='up':pen(curve((x-14,y),(x,y-14),(x+14,y)),sd,4.2,amp=.5)
    if kind=='sad':pen([(x-m*13,y-9),(x+m*14,y+3)],sd,4.4,amp=.5)
    if kind=='mad':pen([(x-m*16,y+8),(x+m*17,y-3)],sd,5,amp=.5)
def mouth(x,y,w,kind,sd):
    if kind=='talk':pen(curve((x-w,y-6),(x,y+1),(x+w,y-6))+curve((x+w,y-6),(x,y+w*1.5),(x-w,y-6)),sd,4,True,.6,fill=INK)
    if kind=='talkflat':pen(curve((x-w,y),(x,y-10),(x+w,y))+curve((x+w,y),(x,y+14),(x-w,y)),sd,4,True,.5,fill=INK)
    if kind=='smile':pen(curve((x-w,y-3),(x,y+22),(x+w,y-3)),sd,4.2,amp=.6)
    if kind=='sad':pen(curve((x-w,y+9),(x,y-11),(x+w,y+9)),sd,4.2,amp=.6)
    if kind=='o':pen(ell(x,y+8,8,10),sd,4,True,.5)
    if kind=='flat':pen([(x-w,y),(x+w,y)],sd,4.2,amp=.7)
    if kind=='crook':pen(curve((x-w,y+5),(x+w*.5,y+9),(x+w+6,y-10)),sd,4.4,amp=.5)
def alien1(e):
    look,lid,br,mo,big=e;cx,cy=235,415
    pen([(cx-14,cy+95),(cx-34,cy+170)],40,4.5);pen([(cx+14,cy+95),(cx+34,cy+170)],41,4.5)
    antenna(cx-14,cy-112,-22,42);antenna(cx+14,cy-112,22,43)
    pen(ell(cx,cy,56,116),44,5,True,1.6,fill=PAPER)
    for m in(-1,1):
        eye(cx+6+m*23,cy-8,18*big,24*big,look,lid,50+m*3)
        if br:brow(cx+6+m*24,cy-46,br,m,63+m)
    mouth(cx+7,cy+54,22,mo,60)
def alien2(e):
    look,lid,br,mo,big=e;cx,cy=765,462
    pen([(cx-14,cy+45),(cx-30,cy+110)],70,4.5);pen([(cx+14,cy+45),(cx+30,cy+110)],71,4.5)
    antenna(cx-45,cy-46,-22,72);antenna(cx+45,cy-46,22,73)
    pen(ell(cx,cy,122,54),74,5,True,1.6,fill=PAPER)
    for m in(-1,1):
        eye(cx-8+m*36,cy-3,24,20,look,lid,80+m*3)
        if br:brow(cx-8+m*36,cy-30,br,m,92+m)
    mouth(cx-6,cy+31,22,mo,90)
def bubble(cx,cy,rx,ry,tip,lines,size,s,side):
    a=90+side*22;b=90+side*6
    q=ell(cx,cy,rx,ry,max(a,b),min(a,b)+360,120)
    pen(q+[tip],s,4.8,True,1.6,fill=(255,255,255))
    ft=ImageFont.truetype('h.ttf',size*S);lh=size*1.08
    for i,l in enumerate(lines):
        d.text(((ox+cx)*S,(oy+cy-10+(i-(len(lines)-1)/2)*lh)*S),l,font=ft,fill=INK,anchor='mm')
E1=(.75,.8);E2=(-.75,.8);A1=(1,0);A2=(-1,.05)
stories={
'tirinha-vida-inteligente':dict(
 a=[(E1,0,None,'talk',1),(E1,0,'up','o',1),(A1,0,'sad','flat',1.12)],
 b=[(E2,.25,None,'flat',1),(E2,0,None,'crook',1),(A2,.46,None,'talkflat',1)],
 t1=(500,122,435,98,["Eles gastam bilhões","procurando vida inteligente."],60),
 t3=(590,125,375,95,["Eu também procuraria","em outro lugar."],66)),
'tirinha-tempo':dict(
 a=[(E1,0,'sad','talkflat',1),((.3,1),.38,'sad','sad',1),(A1,0,'up','o',1.15)],
 b=[(E2,.25,None,'flat',1),(E2,0,'mad','flat',1),(A2,0,'mad','talkflat',1)],
 t1=(430,122,330,95,["Eles vivem só","uns 80 anos."],72),
 t3=(570,122,400,96,["Então por que vivem","esperando a sexta-feira?"],62)),
'tirinha-dono':dict(
 a=[(E1,0,None,'talkflat',1),((.95,.95),0,'sad','flat',1.08),(A1,0,'up','o',1.18)],
 b=[(E2,.25,None,'flat',1),(E2,.5,None,'sad',1),(A2,.46,None,'talkflat',1)],
 t1=(500,122,420,97,["Eles dividiram o planeta","e brigam pelos pedaços."],64),
 t3=(580,122,385,95,["E no fim, é a terra","que fica com eles."],68))}
for name,T in stories.items():
  im=Image.new('RGB',(W*S,H*S),PAPER);d=ImageDraw.Draw(im)
  for q in(1,2,3):
      ox=M+(q-1)*(P+G)
      for i,(x,y) in enumerate([(70,700),(170,880),(885,745),(930,905),(500,330),(60,330),(945,330),(290,770),(500,470)]):
          pen([(x-7,y),(x+7,y)],300+i,3,amp=.4);pen([(x,y-7),(x,y+7)],320+i,3,amp=.4)
      earth(500,800,165)
      ship(235,575,0,0,128,345,10,1);alien1(T['a'][q-1]);saucer(235,580,195,48,11,1)
      ship(765,575,0,0,165,225,14,2);alien2(T['b'][q-1]);saucer(765,580,205,44,15,2)
      if q==1:c=T['t1'];bubble(c[0],c[1]+4,c[2]+8,c[3]+10,(300,268),*c[4:],200,1)
      if q==3:c=T['t3'];bubble(c[0],c[1]+4,c[2]+8,c[3]+10,(745,300),*c[4:],210,-1)
      pen([(0,0),(P,0),(P,P),(0,P)],400+q,8,True,1.8)
  a=np.array(im).astype(float);r=np.random.default_rng(5)
  g=np.array(Image.fromarray((r.random((H*S,W*S))*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.6))).astype(float)
  a+=((g-g.mean())*.22)[...,None]
  Image.fromarray(a.clip(0,255).astype('uint8')).resize((W,H),Image.LANCZOS).save(name+'.png')
