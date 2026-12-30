import sys,math,random
from motor import *
from karakter import *
def kirpi(c,x,yon,mood="uzgun",titre=0,t=0,y=ZEMIN):
    x+=titre*3*math.sin(t*45);n=13;p=[];n2=6*math.sin(t*2.4)*(1-titre)
    for i in range(n*2+1):
        a=math.pi*(i/(n*2))*.86+.0;r=(150 if i%2 else 112)+n2*.4
        p.append((x-yon*math.cos(a)*r*1.02,y-22-math.sin(a)*r))
    for fx in(-55,50):c.line([(x+fx,y-25),(x+fx,y-5)],14)
    c.poly(p+[(x+yon*95,y-22)],MERCAN if yon>0 else HARDAL,8)
    c.poly([(x+yon*52,y-112),(x+yon*100,y-104),(x+yon*168,y-52),(x+yon*150,y-26),(x+yon*50,y-20)],c.zem,8)
    c.daire(x+yon*170,y-50,11,0,c.ink)
    e=(x+yon*100,y-72)
    if mood=="huzur":c.egri((e[0]-11,e[1]),(e[0],e[1]+13),(e[0]+11,e[1]),6)
    elif mood=="aci":c.line([(e[0]-10*yon,e[1]-10),(e[0]+7*yon,e[1])],6);c.line([(e[0]+7*yon,e[1]),(e[0]-10*yon,e[1]+9)],6)
    else:c.daire(e[0],e[1],8,0,c.ink)
    m=(x+yon*122,y-38)
    if mood=="huzur":c.egri((m[0]-14,m[1]-2),(m[0],m[1]+8),(m[0]+16,m[1]-6),5)
def gok(c,t,kar=1):
    c.daire(760,590,52,0,HARDAL);c.daire(738,576,46,0,c.zem)
    r=random.Random(4)
    for i in range(34):
        x=r.uniform(100,980);y=(r.uniform(400,1110)+t*r.uniform(50,85)*kar)
        y=400+(y-400)%700
        if kar:c.daire(x+10*math.sin(t+i),y,r.uniform(3,6),0,KREM)
        elif y<820:c.daire(x,y,3+1.5*math.sin(t*2+i),0,KREM)
    c.zemin()
def k1(c,t):gok(c,t);d=git(t,.8,1.6,240,190);kirpi(c,540-d,1,"uzgun",1 if t<.8 else .3,t);kirpi(c,540+d,-1,"uzgun",1 if t<.8 else .3,t+.4)
def k2(c,t):
    gok(c,t);k=.9
    if t<k:d=git(t,.1,k-.1,190,128);h=0
    else:d=git(t,k,.45,128,262);h=70*max(0,math.sin(min(1,(t-k)/.45)*math.pi))
    m="aci" if k-.05<t<1.9 else "uzgun";z=1 if t>1.9 else 0
    kirpi(c,540-d,1,m,z,t,ZEMIN-h);kirpi(c,540+d,-1,m,z,t,ZEMIN-h)
    if k-.05<t<k+.6:
        for a in range(0,360,45):c.line([pt((540,900),a,38+90*(t-k)),pt((540,900),a,82+130*(t-k))],10,HARDAL)
        c.yazi(540,690,"Ay!",92)
def k3(c,t):
    gok(c,t);d=git(t,.2,1.3,262,200);m="huzur" if t>1.4 else "uzgun";kirpi(c,540-d,1,m,0,t);kirpi(c,540+d,-1,m,0,t+.4)
def bank(c):
    c.line([(215,1012),(865,1012)],22);c.line([(215,900),(865,900)],16)
    for x in(255,825):c.line([(x,890),(x,ZEMIN)],12)
BA=((80,2),(70,-3));BB=((-80,-2),(-70,3))
def park(c,t,xa,xb,ma,mb,la,lb,arka=None,bagla=0,egA=0,**k):
    c.daire(540,500,44,0,HARDAL);c.zemin()
    if arka:arka()
    bank(c);g=t%2.6<.1
    kA=k.get("kA",((-26,-4),(30,62)));sA=k.get("sA")
    B=kisi(c,xb,1088,.86,kollar=((-30,-62),(26,4)),bacak=BB if lb<=0 or k.get("sabit") else BA,mood=mb,look=lb,kirp=g,otur=True,atki=False,sac="dalga")
    A=kisi(c,xa,1088,.86,kollar=kA,bacak=BA,mood=ma,look=la,kirp=g,otur=True,atki=not bagla,sac=sA,t=t,ruzgar=k.get("ruz",0))
    if bagla:
        ya=A[1][1]+3;u=ease(bagla);c.line([(xa-32,ya),(xa+32,ya)],32,MERCAN);ex=xa+20+(xb-xa-20)*u
        c.egri((xa+24,ya+3),((xa+ex)/2,ya+90*u),(ex,ya+3),27,MERCAN)
        for q in(.4,.5,.6):
            if u>.9:
                px=(1-q)**2*(xa+24)+2*q*(1-q)*(xa+ex)/2+q*q*ex;py=ya+3+2*q*(1-q)*(90*u-3);c.line([(px,py-10),(px,py+10)],6,HARDAL)
        if u>.97:c.line([(xb-32,ya),(xb+32,ya)],32,MERCAN)
def s1(c,t):
    a=git(t,.1,.45,300,390)+git(t,.95,.45,0,80);park(c,t,a,650,"mutlu","mutlu" if t<1.3 else "duz",.8,-.7)
def s2(c,t):
    u=git(t,.15,.7,0,1)+git(t,1.2,.4,0,.5);xb=650+72*u;xa=xb-180+34*min(1,u)
    park(c,t,xa,xb,"mutlu","duz" if t<.7 else "saskin",.9,-.5 if t<.9 else .8,sabit=1,kA=((-26,-4),(30+44*min(1,u),62+20*min(1,u))))
    if t>.8:
        for i in(0,1):
            q=(t*1.3+i*.5)%1;c.daire(xb+100+10*q,770+70*q-i*26,7,0,GRI)
def s3(c,t):
    d=git(t,.2,.8,0,1);v=ease((t-.9)/.4)
    park(c,t,570-275*d,740+50*d,"duz" if t<.9 else "uzgun","duz",git(t,.9,.4,-.5,.7),.6,sabit=1,sA=sacsekil("?","sark",v),ruz=.5*d)
    for i in range(3):
        q=(t*.6+i/3)%1;c.egri((390+230*q,720+70*i),(430+230*q,700+70*i),(470+230*q,720+70*i),5,GRI)
def s7(c,t):
    a=git(t,.1,.7,295,370);b=git(t,.1,.7,790,710);park(c,t,a,b,"duz" if t<.9 else "mutlu","duz" if t<1.7 else "mutlu",.7,git(t,.6,.4,.6,-.7),sabit=1,bagla=max(.01,min(1,(t-.9)/.8)),sA=sacsekil("sark","helezon",ease((t-.6)/.5)))
def s8(c,t):
    park(c,t,370,710,"mutlu","mutlu",.7,-.7,arka=lambda:golgeler(c,t),bagla=1)
def golgeler(c,t):
    # golgeleri kirpi
    u=git(t,.3,.6,0,1)
    if u>.02:
        im=c.im.copy();q=C(False,1);q.im=im;q.d=ImageDraw.Draw(im)
        for x,y in((370,1),(710,-1)):buyuk(q,x,y,t)
        c.im.paste(Image.blend(c.im,im,u),(0,0))
def buyuk(c,x,yon,t):
    g=(214,200,172);n=13;p=[];Y=900
    for i in range(n*2+1):
        a=math.pi*(i/(n*2))*.98;r=(196 if i%2 else 152)+4*math.sin(t*3);p.append((x-yon*math.cos(a)*r,Y-math.sin(a)*r*1.35))
    c.poly(p,g,8,g)
B=dict(dusunur="Schopenhauer",baslik="Biraz Yer Aç",kanal="Gölge Etme",sahneler=[
 dict(sure=2.3,yazi="Onun hep yanında olmak istiyorsun.",ciz=s1),
 dict(sure=2.5,yazi="Ama çok yaklaşınca bunalıyor.",ciz=s2),
 dict(sure=2.5,yazi="Uzaklaşınca da özlüyorsun.",ciz=s3),
 dict(sure=2.6,gece=True,yazi="Schopenhauer bunu üşüyen kirpilere benzetiyor.",ciz=k1),
 dict(sure=3.0,gece=True,yazi="Sokulsalar dikenler batıyor, ayrılsalar üşüyorlar.",ciz=k2),
 dict(sure=2.6,gece=True,yazi="Sonunda doğru mesafeyi buluyorlar.",ciz=k3),
 dict(sure=2.9,yazi="Yakın olmak, biraz da yer açmakmış.",ciz=s7),
 dict(sure=3.4,yazi="Senin kirpin kim?",son="Ona gönder.",ciz=s8)],
 efekt=[(.3,"adim"),(1.1,"adim"),(2.6,"adim"),(3.7,"adim"),(5.1,"adim"),(10.8,"dik"),(10.85,"pop"),(14.3,"cin"),(17.0,"cin"),(19.0,"pop")])
if __name__=="__main__":
    if sys.argv[1]=="on":onizle(B,[(0,.3),(0,1.8),(1,2),(2,1.9),(3,2),(4,1.1),(4,2.5),(5,2),(6,.8),(6,2.4),(7,.4),(7,2.5)],"cikti/on.png")
    else:uret(B,sys.argv[2])
