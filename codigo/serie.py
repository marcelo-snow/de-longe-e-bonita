import sys,subprocess,os,math,numpy as np,cv2,wave
src=open('strip3.py').read()
src=src[:src.index("stories={")]
src=src.replace("np.random.default_rng(seed);q,t=res","np.random.default_rng(seed+V*1000);q,t=res").replace("cy+140","cy+R*.85")
src=src.replace("    if kind=='sad':pen([(x-m*13","    if kind=='raise':\n        if m<0:pen(curve((x-26,y+4),(x-2,y-23),(x+24,y-3)),sd,5,amp=.5)\n        else:pen([(x-20,y+9),(x+26,y+4)],sd,5,amp=.5)\n        return\n    if kind=='sad':pen([(x-m*13",1)
V=0
src=src.replace("f.save('h.ttf')",'')
exec(src)
VW,VH=1080,1920;PH=1500;OX,OY=40,100
FPS=30
r=np.random.default_rng(5)
g=cv2.GaussianBlur((r.random((VH,VW))*255).astype('float32'),(0,0),1.0);GR=((g-g.mean())*.16)
def fresh():
    global im,d
    im=Image.new('RGB',(VW*S,VH*S),PAPER);d=ImageDraw.Draw(im)
base={}
def scene(e1,e2,v,f=None,_c={}):
    global V,im,d,ox,oy
    k=(e1,e2,v,f)
    if k in _c:return _c[k]
    V=v
    if v not in base:
        fresh();ox,oy=OX,OY
        for i,(x,y) in enumerate([(70,1010),(150,1300),(905,1080),(925,1330),(55,520),(945,540),(120,1420),(860,1430)]):
            pen([(x-8,y),(x+8,y)],300+i,3,amp=.4);pen([(x,y-8),(x,y+8)],320+i,3,amp=.4)
        earth(500,1190,245)
        pen([(0,0),(P,0),(P,PH),(0,PH)],401,8,True,1.8)
        base[v]=im
    if len(_c)>14:_c.clear()
    im=base[v].copy();d=ImageDraw.Draw(im)
    if f:face(f)
    ox,oy=OX,OY+300
    ship(235,575,0,0,128,345,10,1);alien1(e1);saucer(235,580,195,48,11,1)
    ship(765,575,0,0,165,225,14,2);alien2(e2);saucer(765,580,205,44,15,2)
    _c[k]=im;return im
def frame(e1,e2,f,b,v,_c={}):
    """b=(cx,cy,rx,ry,tip,lines,size,side,nwords,scale)"""
    global im,d,ox,oy,V
    k=(e1,e2,f,v,str(b))
    if k in _c:return _c[k]
    s=scene(e1,e2,v,f)
    if b:
        cx,cy,rx,ry,tip,lines,size,side,n,sc=b
        im=s.copy();d=ImageDraw.Draw(im);ox,oy=OX,OY;V=v
        cx2=tip[0]+(cx-tip[0])*sc;cy2=tip[1]+(cy-tip[1])*sc
        balloon(cx2,cy2,rx*sc,ry*sc,tip,side)
        ft=ImageFont.truetype('h.ttf',size*S);lh=size*1.1;c=0
        for i,l in enumerate(lines):
            x=(ox+cx)*S-d.textlength(l,font=ft)/2;ws=l.split();m=max(0,min(len(ws),n-c));c+=len(ws)
            if m:d.text((x,(oy+cy-10+(i-(len(lines)-1)/2)*lh)*S),' '.join(ws[:m]),font=ft,fill=INK,anchor='lm')
        s=im
    a=cv2.resize(np.array(s),(VW,VH),interpolation=cv2.INTER_AREA)
    a=np.clip(a+GR[...,None],0,255).astype('uint8')
    if len(_c)>40:_c.clear()
    _c[k]=a;return a
def flip(A,B,p):
    p=p*p*(3-2*p);f=int(VW-(VW*1.0)*p*1.0);w=min(VW-f,int(f*1.0),int(VW*.42))
    o=B.copy()
    if f>0:o[:,:f]=A[:,:f]
    sh=np.ones(VW,'float32')
    x=np.arange(VW)
    sh=np.where(x>=f,1-.32*np.exp(-(x-f)/50.),sh)          # shadow on the next page
    if w>0:
        sh=np.where(x<f-w,1-.25*np.exp(-(f-w-x)/35.),sh)   # shadow of the curl
        t=(x[f-w:f]-(f-w))/max(1,w)
        col=np.array(PAPER,'float32')*(0.97-.16*t**3-.05*(1-t)**4)[:,None]
        o[:,f-w:f]=np.clip(col[None]+GR[:,f-w:f,None],0,255)
        sh[f-w:f]=1
        cv2.line(o,(f-w,0),(f-w,VH),(120,117,110),2,cv2.LINE_AA)
    return (o*sh[None,:,None]).astype('uint8')

def balloon(cx,cy,rx,ry,tip,side):
    a,b=(95,85) if side==0 else (90+side*22,90+side*6)
    q=[]
    for t in np.linspace(max(a,b),min(a,b)+360,140):
        c,s=math.cos(math.radians(t)),math.sin(math.radians(t))
        q.append((cx+rx*math.copysign(abs(c)**.8,c),cy+ry*math.copysign(abs(s)**.8,s)))
    pen(q+[tip],200,5,True,1.6,fill=(255,255,255))
def face(f):
    global S,ox,oy
    look,lid,m=f;k=1.48;S0=S;S=S0*k;ox=(OX+500)/k-500;oy=(OY+1190)/k-800
    for q in(-1,1):eye(500+q*42,742,30,33,look,lid,600+q*3)
    bx=(462,812,538,844) if m=='closed' else (456,806,549,858)
    d.ellipse([(ox+bx[0])*S,(oy+bx[1])*S,(ox+bx[2])*S,(oy+bx[3])*S],fill=PAPER)
    if m=='closed':pen([(476,828),(524,828)],611,4,amp=.6)
    if m=='flat':pen(curve((474,834),(502,818),(530,834))+curve((530,834),(502,860),(474,834)),612,4,True,.6,fill=INK)
    if m=='smile':pen(curve((464,824),(505,838),(542,812))+curve((542,812),(520,872),(464,824)),612,4,True,.6,fill=INK)
    S=S0
E1=(.75,.8);E2=(-.75,.8);A1=(1,0);A2=(-1,.05);AR=(-1,-.05);D1=(.6,1);D2=(-.6,1)
f2=(E2,.25,None,'flat',1)
ST={
'natal':dict(a=[(E1,0,None,'talk',1),(E1,0,None,'smile',1),(A1,0,'sad','o',1.12)],b=[f2,(AR,0,'raise','flat',1),(A2,.46,None,'talkflat',1)],
 t=["Hoje eles celebram|o amor ao próximo.",None,"E amanhã?"]),
'vida-inteligente':dict(a=[(E1,0,None,'talk',1),(E1,0,'up','o',1),(A1,0,'sad','flat',1.12)],b=[f2,(E2,0,None,'crook',1),(A2,.46,None,'talkflat',1)],
 t=["Eles gastam milhões|procurando|vida inteligente.",None,"Eu também|procuraria|em outro lugar."]),
'tempo':dict(a=[(E1,0,'sad','talkflat',1),((.3,1),.38,'sad','sad',1),(A1,0,'up','o',1.15)],b=[f2,(E2,0,'mad','flat',1),(A2,0,'mad','talkflat',1)],
 t=["Eles vivem só|uns 80 anos.",None,"Então por que|vivem esperando|a sexta-feira?"]),
'dono':dict(a=[(E1,0,None,'talkflat',1),((.95,.95),0,'sad','flat',1.08),(A1,0,'up','o',1.18)],b=[f2,(E2,.5,None,'sad',1),(A2,.46,None,'talkflat',1)],
 t=["Eles dividiram|o planeta e brigam|pelos pedaços.",None,"E no fim,|é a terra que|fica com eles."]),
'como-ela-e-bonita':dict(a=[(E1,0,None,'talk',1),(E1,.3,None,'smile',1),(E1,.2,'sad','sad',1.05)],b=[f2,(E2,.2,None,'smile',1),(E2,0,'sad','talkflat',1)],
 t=["Como ela|é bonita...",None,"Por que eles|não dão valor?"]),
'terra-responde':dict(m='smile',a=[(E1,0,'sad','talkflat',1.05),(E1,0,'sad','flat',1.05),(D1,0,'up','o',1.15)],b=[f2,(E2,0,'mad','talkflat',1),(D2,0,'up','o',1.08)],
 t=["Terra, os humanos|estão acabando|com você!","E você não vai|fazer nada?","Calma.|Os dinossauros também|se achavam os donos."]),
'terra-marte':dict(m='smile',a=[(E1,0,'up','talkflat',1.08),(E1,0,'sad','sad',1.05),(D1,0,'up','o',1.15)],b=[f2,(E2,0,'sad','talkflat',1),(D2,0,'up','o',1)],
 t=["Terra, eles|querem se mudar|para Marte!","Você não vai|sentir falta?","Eu ajudo|com as malas."]),
'terra-dia-da-terra':dict(m='flat',a=[(E1,0,None,'talk',1),(E1,0,'up','smile',1),(D1,0,'sad','flat',1.1)],b=[f2,(E2,0,'up','talk',1),(D2,.3,'sad','sad',1)],
 t=["Terra, eles|fizeram um dia|só para você!","Não ficou|emocionada?","E os outros 364?"]),
'terra-janeiro':dict(m='flat',a=[(E1,0,'up','talk',1.08),(E1,0,'up','smile',1.05),(D1,0,'sad','flat',1.12)],b=[f2,(E2,0,'up','talkflat',1),(D2,.25,None,'crook',1)],
 t=["Terra, eles|prometeram mudar|em janeiro!","Não é uma|boa notícia?","De que ano?"]),
'invasores':dict(a=[(E1,0,None,'talkflat',1),(A1,0,'up','o',1.1),(E1,0,'sad','flat',1.12)],b=[f2,(AR,0,'raise','flat',1),(A2,.25,None,'talkflat',1)],
 t=["Eles trancam|as portas com medo|de invasores.",None,"Mas a gente|nunca desceu."]),
'bolso':dict(a=[(E1,0,'up','talk',1.05),(E1,0,None,'smile',1),(A1,0,'sad','flat',1.12)],b=[f2,(E2,0,'raise','crook',1),(A2,.46,None,'talkflat',1)],
 t=["Eles carregam|o mundo inteiro|no bolso.",None,"E não sabem|o nome do vizinho."]),
'terra-descansar':dict(m='smile',a=[(E1,0,'sad','talkflat',1.05),(E1,0,'up','flat',1.05),(D1,0,'up','o',1.18)],b=[f2,(E2,0,'raise','talkflat',1),(D2,0,'up','flat',1.08)],
 t=["Terra, eles|trabalham a vida|toda para descansar!","E eles|conseguem?","Conseguem.|Em paz."]),
'papel':dict(a=[(E1,0,None,'talk',1),(E1,0,'up','o',1.05),(A1,0,'sad','flat',1.14)],b=[f2,(E2,.25,None,'crook',1),(A2,.46,None,'talkflat',1)],
 t=["Eles inventaram|um papel e deram|valor a ele.",None,"Agora o papel|diz quanto|eles valem."]),
'terra-existem':dict(m='flat',a=[(E1,0,'up','talk',1.05),(E1,0,'up','smile',1.05),(D1,0,'sad','flat',1.15)],b=[f2,(E2,0,'raise','talkflat',1),(D2,0,'up','o',1.08)],
 t=["Terra, eles|querem saber|por que existem!","E o que você|responde?","Eu me pergunto|a mesma coisa."]),
'silencio':dict(a=[(E1,0,None,'talkflat',1),((.3,1),0,'up','flat',1.05),(A1,0,'sad','sad',1.12)],b=[f2,((0,.9),.35,None,'flat',1),(A2,.25,'sad','talkflat',1)],
 t=["Eles nunca ficam|em silêncio.",None,"Têm medo|de se ouvir."]),
'terra-fim':dict(m='smile',a=[(E1,0,'sad','talkflat',1.08),(E1,0,'sad','flat',1.05),(D1,0,'up','o',1.18)],b=[f2,(E2,0,'raise','talkflat',1),(D2,0,'up','o',1.08)],
 t=["Terra, eles|têm medo do fim|do mundo!","Vai demorar?","O meu, vai.|O deles, nem tanto."]),
'livres':dict(a=[(E1,0,'up','talk',1.05),(E1,0,None,'smile',1),(A1,0,'up','o',1.15)],b=[f2,(AR,0,'raise','flat',1),(A2,.4,None,'talkflat',1)],
 t=["Eles juram|que são livres.",None,"E o despertador|é de quem?"]),
'terra-compras':dict(m='flat',a=[(E1,0,'up','talk',1.05),(E1,0,'up','smile',1.05),(D1,0,'sad','sad',1.12)],b=[f2,(E2,0,'raise','talkflat',1),(D2,.3,'sad','flat',1)],
 t=["Terra, eles|compram para|ser felizes!","E funciona?","Até jogarem|a felicidade|em mim."]),
'momentos':dict(a=[(E1,0,'up','talk',1.05),(E1,.2,None,'smile',1),(A1,0,'sad','flat',1.12)],b=[f2,(E2,0,'raise','crook',1),(A2,.46,None,'talkflat',1)],
 t=["Eles filmam|cada momento.",None,"Para lembrar do|que não viveram."]),
'terra-flores':dict(m='flat',a=[(E1,0,None,'talkflat',1.05),(E1,0,'sad','flat',1.05),(D1,0,'sad','o',1.18)],b=[f2,(E2,0,'raise','talkflat',1),(D2,.2,'sad','flat',1.05)],
 t=["Terra, eles vivem|como se não|fossem morrer!","E ninguém avisa?","Eu aviso.|Eles mandam flores."]),
'racional':dict(a=[(E1,0,None,'talk',1),(E1,0,'up','flat',1.05),(A1,0,'up','o',1.12)],b=[f2,(AR,.2,'raise','crook',1),(A2,.46,None,'talkflat',1)],
 t=["Eles se chamam|de animal racional.",None,"O nome|foi ideia deles."]),
'volta-no-sol':dict(a=[(E1,0,'up','talk',1.08),(E1,0,None,'smile',1.05),(A1,0,'sad','flat',1.14)],b=[f2,(E2,.35,None,'flat',1),(A2,.46,None,'talkflat',1)],
 t=["Eles comemoram|mais uma volta|ao redor do Sol!",None,"E continuam|no mesmo lugar."])}
NAME=sys.argv[1];Z=ST[NAME];EARTH='m' in Z
FL=.5;TIP=[((300,560),1,400),((745,590),-1,640),((498,930),0,500)]
def mk(txt,who):
    L=txt.split('|');sz=92 if len(L)==3 else 100 if len(L)==2 else 122
    ft=ImageFont.truetype('h.ttf',sz);w=max(ft.getlength(l) for l in L)
    assert len(L)<=3 and w<=800,f'texto não cabe no balão ({len(L)} linhas, {w:.0f} px; máximo 3 linhas e 800 px): {txt}'
    rx=min(472,w/2+88);ry=len(L)*sz*.55+58;tip,side,cx=TIP[who]
    cx=min(max(cx,rx+20),980-rx);return (cx,262,rx,ry,tip,L,sz,side)
WHO=[0,1 if Z['t'][1] else None,2 if EARTH else 1]
BB=[mk(t,w) if t else None for t,w in zip(Z['t'],WHO)]
NW=[len(t.replace('|',' ').split()) if t else 0 for t in Z['t']]
T0=[-1,.2,.35];GAP=[.14,.14,.32 if NW[2]<4 else .17];N0=[sum(len(l.split()) for l in BB[0][5][:-1]),0,0]
TE=[max(.9,(NW[0]-N0[0])*GAP[0]+.5),.33+NW[1]*GAP[1],.48+NW[2]*GAP[2]]
RE=TE[2]+.45
D=[max(2.3,.95+NW[0]*.22)+FL,(2.35 if NW[1] else 1.95)+FL,RE+1.6+FL];LG=3.0
BEG=[0,D[0],D[0]+D[1],sum(D)];TOT=sum(D)+LG
IDLE={'talk':'smile','talkflat':'flat'}
idle=lambda e:(e[0],e[1],e[2],IDLE.get(e[3],e[3]),e[4])
def bl(e,t,*ts):return (e[0],.86)+tuple(e[2:]) if any(x<=t<x+.1 for x in ts) else e
def page(i,t):
    a,b=Z['a'],Z['b'];op=int(t*FPS/4)%2==0;w=WHO[i];talk=(T0[i]+.1)<=t<TE[i] and op
    f=None
    if i==0:A=a[0] if talk else idle(a[0]);B=idle(b[0]);A=bl(A,t,1.9);B=bl(B,t,1.2)
    elif i==1:
        A=idle(a[0]) if t<.3 else a[1]
        B=idle(b[0]) if t<.45 else b[1]
        if w is not None:B=b[1] if talk else idle(b[1])
        A=bl(A,t,.25,1.5);B=bl(B,t,.42,1.75) if w is None else bl(B,t,1.6)
        if EARTH and t>=.55:f=((0,-.8),.86 if t<.68 else .3,'closed')
    else:
        A=a[1] if t<RE else a[2];B=(b[2] if talk else idle(b[2])) if not EARTH else (idle(b[1]) if t<RE else b[2])
        A=bl(A,t,RE-.05,RE+1.2);B=bl(B,t,RE+.8) if not EARTH else bl(B,t,RE-.05,RE+.9)
        if EARTH:
            f=((0,.05),.4,(Z['m'] if talk or t>=TE[2] else 'closed')) if t>=.3 else ((0,-.8),.3,'closed')
            if RE+.6<=t<RE+.7:f=(f[0],.86,f[2])
    bb=BB[i]
    if bb and t>=T0[i]:
        n=min(NW[i],N0[i]+max(0,int((t-(T0[i] if i else 0)-(.13 if i else -.0))/GAP[i]+(1 if i and t>T0[i]+.13 else 0))))
        bb=bb+(n,1 if i==0 else [.45,.85,1.04,1][min(3,int((t-T0[i])*FPS+1e-6))])
    else:bb=None
    return A,B,f,bb
LGc={}
def logo(v):
    if v not in LGc:
        l=cv2.cvtColor(cv2.imread(f'lg{v}.png',-1),cv2.COLOR_BGRA2RGBA);l=cv2.resize(l,(1020,round(1020*1580/2200)),interpolation=cv2.INTER_AREA).astype('float32')
        o=np.full((VH,VW,3),PAPER,'float32');y,x=520,30;h,w=l.shape[:2];al=l[...,3:]/255
        o[y:y+h,x:x+w]=o[y:y+h,x:x+w]*(1-al)+l[...,:3]*al
        LGc[v]=np.clip(o+GR[...,None],0,255).astype('uint8')
    return LGc[v]
def at(T):
    i=max(j for j in range(4) if T>=BEG[j]-1e-6);t=T-BEG[i];v=int(T*6+1e-6)%3
    if i==3:return logo(v)
    A=frame(*page(i,t),v)
    if t>D[i]-FL:A=flip(A,logo(v) if i==2 else frame(*page(i+1,0),v),(t-D[i]+FL)/FL)
    return A
def sound(fn):
    R=48000;n=int(TOT*R);t=np.arange(n)/R;x=np.zeros(n);rg=np.random.default_rng(2)
    cut=BEG[2]+.2;env=np.clip(t/.05,0,1)*np.clip((cut-t)/.15,0,1)+np.clip((t-BEG[3]+.2)/.4,0,1)
    for f,a in((110,.05),(164.8,.035),(220.6,.03),(329.2,.014)):x+=a*env*np.sin(2*np.pi*f*t+.6*np.sin(2*np.pi*.23*t+f))
    def blip(t0,f,du,am):
        m=int(du*R);u=np.arange(m)/R;fr=f*(1+.18*np.sin(2*np.pi*u/du*rg.uniform(.6,1.3)+rg.uniform(0,3)))
        ph=2*np.pi*np.cumsum(fr)/R;y=np.sin(ph)+.35*np.sin(2*ph)+.18*np.sin(3*ph);y*=np.sin(np.pi*u/du)**.6*(1+.4*np.sin(2*np.pi*28*u))
        k=int(t0*R);x[k:k+m]+=am*y
    for i in range(3):
        if WHO[i] is None:continue
        lo,hi,st,am=[(430,700,.137,.12),(165,250,.15,.2),(95,150,.19,.3)][WHO[i]]
        u=max(.03,T0[i]+.12)
        while u<TE[i]:blip(BEG[i]+u,rg.uniform(lo,hi),st*.85,am);u+=st
    for c in BEG[1:]:
        m=int(.52*R);k=int((c-FL)*R);w=rg.normal(0,1,m);w=w-np.convolve(w,np.ones(9)/9,'same')*.6
        w=np.convolve(w,np.ones(5)/5,'same');u=np.linspace(0,1,m);x[k:k+m]+=.30*w*(np.sin(np.pi*u)**2*.6+np.exp(-((u-.88)/.05)**2))
    def tone(t0,fs,dec):
        k=int(t0*R);u=np.arange(n-k)/R
        for f,a in fs:x[k:]+=a*np.sin(2*np.pi*f*u)*np.exp(-u/dec)*np.clip(u/.008,0,1)
    tone(BEG[2]+RE,((65.4,.3),(130.8,.18),(155.6,.12),(196,.08)),.8)
    for j,f in enumerate((440,554.4,659.3)):tone(BEG[3]+.1+j*.16,((f,.1),(2*f,.03)),.9)
    x*=np.clip((TOT-t)/.5,0,1);x=np.tanh(x*1.3);x*=.8/abs(x).max()
    with wave.open(fn,'wb') as w:
        w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((x*32767).astype('<i2').tobytes())
if len(sys.argv)>2:
    fr=[at(x) for x in(0,BEG[1]-.7,BEG[2]-.7,BEG[2]+TE[2]-.05,BEG[3]-.7,TOT-.1)]
    cv2.imwrite(f't_{NAME}.png',cv2.cvtColor(cv2.resize(np.hstack(fr),(1620,480),interpolation=cv2.INTER_AREA),cv2.COLOR_RGB2BGR));print(NAME,round(TOT,2))
else:
    sound(f'a_{NAME}.wav');n=round(TOT*FPS)
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{VW}x{VH}','-r','30','-i','-','-i',f'a_{NAME}.wav','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','18','-preset','veryfast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',f'tmp_{NAME}.mp4'],stdin=subprocess.PIPE)
    for i in range(n):p.stdin.write(at(i/FPS).tobytes())
    p.stdin.close()
    if p.wait()==0:os.rename(f'tmp_{NAME}.mp4',f'video-{NAME}.mp4')
