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
# logo
new(2200,1580)
e=word('L*NGE',1100,700,420,44,62,500,235)
word('DE',1100,360,215,30,44,600)
word('É BONITA',1100,1275,200,30,50,700)
at(e[0],e[1],1,500,800);earth(500,800,235);pen(ell(500,800,233,233,-80,285),1,17)
at(460,330,1.2,235,430);ship(235,575,0,0,128,345,10,1);alien1(((.75,.8),0,None,'smile',1));saucer(235,580,195,48,11,1)
at(1730,370,1.2,765,470);ship(765,575,0,0,165,225,14,2);alien2(((-.85,.7),0,'mad','flat',1));saucer(765,580,205,44,15,2)
save('logo-de-longe-e-bonita.png');save('logo-de-longe-e-bonita-transparente.png',False)
# avatar
new(1000,1000)
WF=1.75
at(318,345,1.6,235,415);alien1(((.7,.85),0,None,'smile',1))
at(672,392,1.5,765,462);alien2(((-.75,.8),.25,None,'flat',1))
at(500,800,1.35,0,0);earth(0,0,250)
save('avatar-de-longe-e-bonita.png')
# preview
A=Image.open('logo-de-longe-e-bonita.png').resize((1100,790));B=Image.open('logo-de-longe-e-bonita-transparente.png').resize((1100,790));C=Image.open('avatar-de-longe-e-bonita.png')
P_=Image.new('RGB',(1900,1600),(40,44,70));P_.paste(A,(10,5));P_.paste(B,(10,800),B)
q=Image.new('L',(1000,1000),0);ImageDraw.Draw(q).ellipse([0,0,999,999],fill=255)
for z,y in((740,10),(120,800)):P_.paste(C.resize((z,z)),(1140,y),q.resize((z,z)))
P_.save('c.png')
