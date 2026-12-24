import numpy as np,cv2
s=open('strip3.py').read();s=s[:s.index("stories={")].replace("cy+140","cy+R*.85")
s=s.replace('ww=w*(1+noise','ww=w*WF*(1+noise')
WF=1
exec(s)
from PIL import Image,ImageDraw
K=2
def new(w,h):
    global im,d
    im=Image.new('RGB',(w*K,h*K),PAPER);d=ImageDraw.Draw(im)
def at(x,y,sc,cx,cy):   # local point (cx,cy) lands on canvas point (x,y)
    global S,ox,oy
    S=K*sc;ox=x/sc-cx;oy=y/sc-cy
def arc(cx,cy,rx,ry,a,b):return ell(cx,cy,rx,ry,a,b,60)
G={'L':(.60,[[(0,0),(.02,1),(.60,.98)]]),
'N':(.72,[[(0,1),(.02,0),(.70,1),(.72,0)]]),
'G':(.80,[arc(.42,.5,.42,.51,-48,-345)[:0]+[(.42+.42*math.cos(math.radians(a)),.5+.51*math.sin(math.radians(a))) for a in np.linspace(-45,-352,60)]+[(.80,.54),(.46,.54)]]),
'E':(.60,[[(.60,.01),(0,0),(.02,1),(.61,.98)],[(.02,.49),(.50,.47)]]),
'D':(.72,[[(.0,0),(.02,1)],[(-.04,0)]+curve((.2,0),(.72,.02),(.72,.5))+curve((.72,.5),(.72,.98),(.2,1))+[(-.02,1)]]),
'B':(.62,[[(0,0),(.02,1)],[(-.03,0)]+curve((.2,0),(.56,.0),(.56,.24))+curve((.56,.24),(.56,.47),(.2,.47))+[(.03,.47)],[(.2,.47)]+curve((.25,.47),(.64,.48),(.64,.74))+curve((.64,.74),(.64,1),(.2,1))+[(0,1)]]),
'O':(.80,[[(.40+.40*math.cos(math.radians(a)),.5+.51*math.sin(math.radians(a))) for a in np.linspace(-80,285,80)]]),
'I':(.24,[[(.12,0),(.13,1)]]),
'T':(.70,[[(0,.01),(.70,0)],[(.35,0),(.36,1)]]),
'A':(.76,[[(0,1),(.37,0),(.76,1)],[(.14,.66),(.62,.65)]]),
'É':(.60,[[(.60,.01),(0,0),(.02,1),(.61,.98)],[(.02,.49),(.50,.47)],[(.24,-.17),(.46,-.36)]])}
def word(txt,xc,y,h,w,gap,seed,eR=None):
    adv=[2*eR if c=='*' else h*.42 if c==' ' else G[c][0]*h for c in txt]
    x=xc-(sum(adv)+gap*(len(txt)-1))/2
    r=np.random.default_rng(seed);at(0,0,1,0,0);pos=None
    for i,(c,a) in enumerate(zip(txt,adv)):
        if c=='*':pos=(x+eR,y+h/2)
        elif c!=' ':
            dy=r.uniform(-.02,.02)*h
            for j,p in enumerate(G[c][1]):pen([(x+px*h,y+dy+py*h) for px,py in p],seed+i*10+j,w,amp=w*.07)
        x+=a+gap
    return pos
def save(name,grain=True):
    a=np.array(im);h,w=a.shape[:2]
    if grain:
        o=cv2.resize(a,(w//K,h//K),interpolation=cv2.INTER_AREA).astype('float32')
        g=cv2.GaussianBlur((np.random.default_rng(5).random(o.shape[:2])*255).astype('float32'),(0,0),1);o+=((g-g.mean())*.16)[...,None]
        Image.fromarray(o.clip(0,255).astype('uint8')).save(name)
    else:
        m=np.zeros((h+2,w+2),'uint8');b=a.copy();cv2.floodFill(b,m,(0,0),(255,0,0),(8,)*3,(8,)*3,cv2.FLOODFILL_FIXED_RANGE)
        solid=(m[1:-1,1:-1]==0).astype('uint8')*255
        k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(61,61));al=cv2.dilate(solid,k);
        al=cv2.morphologyEx(cv2.copyMakeBorder(al,99,99,99,99,cv2.BORDER_CONSTANT),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(61,61)))[99:-99,99:-99]
        o=cv2.resize(np.dstack([a,al]),(w//K,h//K),interpolation=cv2.INTER_AREA);Image.fromarray(o).save(name)

new(2560,1440)
r=np.random.default_rng(8)
at(0,0,1,0,0)
n=0
while n<46:
    x,y=r.uniform(60,2500),r.uniform(60,1380)
    if 470<x<2090 and 480<y<960:continue
    a=r.uniform(7,13);pen([(x-a,y),(x+a,y)],2000+n,3.4,amp=.4);pen([(x,y-a),(x,y+a)],3000+n,3.4,amp=.4);n+=1
e=word('DE L*NGE É BONITA',1280,734,104,15,20,500,60)
at(e[0],e[1],60/235,500,800);WF=2.2;earth(500,800,235);WF=1;at(0,0,1,0,0);pen(ell(e[0],e[1],60,60,-80,285),1,9)
WF=1.35
at(800,640,.42,235,470);ship(235,575,0,0,128,345,10,1);alien1(((.75,.8),0,None,'smile',1));saucer(235,580,195,48,11,1)
at(1640,640,.42,765,500);ship(765,575,0,0,165,225,14,2);alien2(((-.85,.7),0,'mad','flat',1));saucer(765,580,205,44,15,2)
d.text((1280*K,890*K),"Dois aliens olhando para a gente. E tentando entender.",font=ImageFont.truetype('h.ttf',42*K),fill=INK,anchor='mm')
save('capa-canal-de-longe-e-bonita.png')
a=Image.open('capa-canal-de-longe-e-bonita.png');ImageDraw.Draw(a).rectangle([507,508,2053,931],outline=(255,0,0),width=3);a.resize((1600,900)).save('c.png')
