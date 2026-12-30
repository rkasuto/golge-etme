import sys,math,random
from motor import *
from karakter import *
from karakter import _serit,_yumusak
def gok(c,t,mx=540):
    r=random.Random(7)
    for i in range(26):c.daire(r.uniform(110,970),r.uniform(420,660),3+1.5*math.sin(t*2+i),0,KREM)
    my=520+((mx-540)/300)**2*60
    c.daire(mx,my,46,0,HARDAL);c.daire(mx-20,my-13,40,0,c.zem);c.zemin()
def saman(c,x):
    p=[(x+118*math.cos(a),ZEMIN-4-150*math.sin(a)) for a in[math.pi*i/16 for i in range(17)]]
    c.poly(p,HARDAL,8)
    for dx,dy,e in((-62,-34,14),(-30,-84,-12),(8,-40,10),(40,-92,12),(66,-36,-14),(-4,-122,8)):c.line([(x+dx,ZEMIN+dy),(x+dx+e,ZEMIN+dy-26)],6,KOYU)
def esekbas(c,x,y,look=0,kul=0,goz="acik",agiz=0,sark=0):
    """x,y: kafa merkezi. sark: 0 dik kulak, 1 dusuk kulak"""
    for e in(-1,1):
        a=e*(158-88*sark)+kul*e;k0=(x+e*30,y-48)
        k1=pt(k0,a,62);k2=pt(k1,a-e*14*(1-sark)-e*30*sark,62)
        c.egri(k0,k1,k2,42);c.egri(k0,k1,k2,24,GRI)
    _serit(c,_yumusak([(x+u*52,y-62-v*58) for u,v in (SAC['?'] if sark<.5 else SAC['sark'])]),13,KOYU if not c.gece else KREM)
    c.daire(x,y,70,9,GRI)
    mx=x+look*34;my=y+48
    c.d.ellipse([(mx-56)*S,(my-36)*S,(mx+56)*S,(my+40)*S],fill=KREM,outline=c.ink if not c.gece else KOYU,width=8*S)
    for e in(-1,1):
        c.daire(mx+e*20,my-10,6,0,KOYU);ex=x+look*24+e*26;ey=y-18
        if goz=="kapali":c.egri((ex-12,ey),(ex,ey+11),(ex+12,ey),7,KOYU)
        else:c.daire(ex,ey,10,0,KOYU)
    if agiz:c.daire(mx,my+16,4+7*agiz,0,KOYU)
    else:c.line([(mx-14,my+17),(mx+14,my+17)],6,KOYU)
def esek(c,x,look=0,kul=0,cok=0,goz="acik",adim=0):
    """Onden gorunen esek; atkisi ana karakterin atkisi"""
    by=950+78*cok
    c.egri((x+80,by-20),(x+128,by+10-40*math.sin(adim)),(x+116,by+64),10);c.line([(x+116,by+64),(x+118,by+80)],20)
    for e in(-1,1):
        up=max(0,math.sin(adim+(0 if e>0 else math.pi)))*16
        c.egri((x+e*46,by+50),(x+e*(50+70*cok),by+90),(x+e*(48+80*cok),ZEMIN-8-up),30)
        c.egri((x+e*46,by+50),(x+e*(50+70*cok),by+90),(x+e*(48+80*cok),ZEMIN-8-up),14,GRI)
    c.d.ellipse([(x-92)*S,(by-80)*S,(x+92)*S,(by+80)*S],fill=GRI,outline=c.ink,width=9*S)
    hy=by-118+44*cok
    c.egri((x-58,hy+88),(x,hy+122),(x+58,hy+88),26,MERCAN);c.egri((x+36,hy+100),(x+62,hy+130),(x+52,hy+172-20*cok),22,MERCAN)
    esekbas(c,x+look*16,hy,look,kul,goz,0,cok)
def e1(c,t):
    gok(c,t,400);saman(c,300);saman(c,780)
    L=git(t,.35,.35,0,-1)+git(t,1.35,.45,0,2);esek(c,540,L,5*math.sin(t*5))
def e2(c,t):
    gok(c,t,git(t,0,2.8,400,700));saman(c,300);saman(c,780)
    dx=git(t,.1,.55,0,-62)+git(t,.75,.75,0,124)+git(t,1.7,.6,0,-62)
    L=git(t,.0,.2,0,-1)+git(t,.65,.3,0,2)+git(t,1.6,.3,0,-1);esek(c,540+dx,L,6*math.sin(t*7),adim=t*13 if t<2.3 else 0)
def e3(c,t):
    gok(c,t,720);saman(c,300);saman(c,780);k=git(t,.35,.7,0,1)
    esek(c,540,0,3*math.sin(t*3)*(1-k),k,"kapali" if t>1.1 else "acik")
    if 1.2<t:
        for n,dx in enumerate((-150,150)):
            u=git(t,1.25+n*.3,.25,0,1)
            if u>.1:c.yazi(540+dx*.75,800-n*36-8*math.sin(t*4+n),"gurr",44*u,HARDAL,"i")
def balon(c,x,y,t,u,uc,en):
    """konusma balonu; uc: kuyrugun ucu"""
    if u<.08:return
    e=en/2*u;h=44*u
    c.poly([(x-16+(uc[0]-x)*.25,y+h-10),(x+(uc[0]-x)*.6,y+h+(uc[1]-y-h)*u),(x+22+(uc[0]-x)*.25,y+h-10)],KREM,7)
    c.d.rounded_rectangle([(x-e)*S,(y-h)*S,(x+e)*S,(y+h)*S],radius=int(34*u*S),fill=KREM,outline=KOYU,width=7*S)
    c.line([(x-12+(uc[0]-x)*.25,y+h-4),(x+18+(uc[0]-x)*.25,y+h-4)],9,KREM)
    c.yazi(x,y-2,t,40*u,KOYU,"s")
def dukkan(c,x,ad,kapak=0):
    c.poly([(x-92,800),(x+92,800),(x+92,ZEMIN),(x-92,ZEMIN)],KREM,9)
    c.poly([(x-92,985),(x+92,985),(x+92,ZEMIN),(x-92,ZEMIN)],GRI,8)
    c.line([(x-104,985),(x+104,985)],14)
    c.egri((x-34,962),(x,880),(x+34,962),8);c.line([(x-46,964),(x+46,964)],9);c.daire(x,914,8,0,KOYU)   # kapakli tabak
    if kapak>0:
        yb=812+(ZEMIN-812)*kapak
        c.poly([(x-92,800),(x+92,800),(x+92,yb),(x-92,yb)],GRI,9)
        y=838
        while y<yb-8:c.line([(x-80,y),(x+80,y)],4);y+=30
        if kapak>.97:c.poly([(x-76,918),(x+76,918),(x+76,980),(x-76,980)],KREM,7);c.yazi(x,947,"KAPALI",34,KOYU,"s")
    w=208/6
    for i in range(6):
        a=x-104+i*w;c.poly([(a,770),(a+w,770),(a+w,822),(a+w/2,838),(a,822)],HARDAL if i%2 else KREM,6)
    c.poly([(x-86,706),(x+86,706),(x+86,768),(x-86,768)],KOYU,6);c.yazi(x,735,ad,40,KREM,"s")
def sokak(c,t,gx,gy,kap=0,ma="duz",mb="duz",la=0,lb=0,kA=((-24,-6),(24,6)),kB=((-24,-6),(24,6)),kirp=False,zip=0,sA=None):
    c.daire(gx,gy,46,0,HARDAL);c.zemin();dukkan(c,270,"DÖNER",kap);dukkan(c,810,"PİDE",kap);k=kirp or t%2.4<.1
    kisi(c,618,ZEMIN-10-zip,.66,golge=True,kollar=kB,mood=mb,look=lb,kirp=k,t=t+1)
    kisi(c,462,ZEMIN-10-zip,.66,kollar=kA,mood=ma,look=la,kirp=k,sac=sA,t=t)
def omuz(u):return ((-24-18*u,-6-134*u),(24+18*u,6+134*u))
def g1(c,t):
    a=git(t,.15,.25,0,1);b=git(t,1.05,.25,0,1)
    sokak(c,t,540,480,la=.7,lb=-.7,ma="mutlu" if t<1.2 else "duz",sA="?",kA=omuz(a*(t<1)),kB=omuz(b))
    balon(c,388,590,"Ne yiyelim?",a,(452,690),262);balon(c,688,590,"Fark etmez.",b,(612,690),262)
def g2(c,t):
    a=git(t,.25,.25,0,1);b=git(t,1.05,.25,0,1)
    sokak(c,t,git(t,0,2.6,500,770),git(t,0,2.6,475,640),la=.7,lb=-.7,kA=omuz(a),kB=omuz(b))
    balon(c,388,590,"Sen seç.",a,(452,690),210);balon(c,690,590,"Yok, sen seç.",b,(612,690),310)
def g3(c,t):
    k=ease((t-.35)/.4);sh=t>.7;v=ease((t-.68)/.12)-ease((t-1.5)/.4)
    sokak(c,t,820,670,k,ma="saskin" if .7<t<1.6 else "uzgun" if sh else "duz",mb="saskin" if sh else "duz",la=git(t,.7,.2,.5,-.8)+git(t,1.3,.3,0,1.4),lb=git(t,.7,.2,-.5,.8)+git(t,1.3,.3,0,-1.4),
      sA=sacsekil("?","!",v) if t<1.5 else sacsekil("sark","!",max(0,v)),kA=omuz(git(t,.6,.25,0,1)),kB=omuz(git(t,.6,.25,0,1)),zip=22*max(0,math.sin((t-.72)/.3*math.pi)) if .72<t<1.02 else 0)
def simit(c,x,y,yon):
    """yarim simit"""
    P=[(x+yon*math.sin(a)*40,y-math.cos(a)*36) for a in[math.pi*i/12 for i in range(13)]]
    for w,col in((36,KOYU),(22,HARDAL)):
        c.d.line([(a*S,b*S) for a,b in P],fill=col,width=w*S,joint="curve")
        for a,b in(P[0],P[-1]):c.d.ellipse([(a-w/2)*S,(b-w/2)*S,(a+w/2)*S,(b+w/2)*S],fill=col)
    for i in(2,4,6,8,10):c.daire(P[i][0]+(3 if i%4 else -3),P[i][1],3,0,KREM)
def masa(c,t,la,lb,ma,mb,es=None,sol=1,gol=None,sA=None):
    c.daire(540,470,36,0,HARDAL);c.zemin();k=t%2.5<.1
    if gol:gol()
    kisi(c,275,ZEMIN-12,.8,kollar=((-24,-6),(30,40)),mood=ma,look=la,kirp=k,sac=sA,t=t)
    kisi(c,805,ZEMIN-12,.8,golge=True,kollar=((-30,-40),(24,6)),mood=mb,look=lb,kirp=k,t=t+1)
    if es:es();c.zemin()
    c.poly([(395,962),(685,962),(685,ZEMIN),(395,ZEMIN)],KREM,9)
    for x in(440,507,573,640):c.line([(x,1000),(x,1072)],5,GRI)
    c.line([(379,958),(701,958)],18)
    if sol:simit(c,478,902,-1)
    simit(c,602,902,1)
def s7(c,t):
    a=git(t,.35,.25,0,1);b=git(t,1.2,.25,0,1);L=git(t,.1,.3,.3,.9);u=git(t,1.5,.5,0,1)
    masa(c,t,L,-L,"duz","duz")
    balon(c,400,570,"Sen seç.",a,(338,690),210);balon(c,672,570,"Yok, sen seç.",b,(772,640),310)
def s8(c,t):
    u=git(t,.35,.4,0,1)-git(t,1.35,.25,0,.62)+git(t,1.75,.3,0,.62);al=t<1.55
    y=1090-300*u;cig=t>2.0
    def es():esekbas(c,540,y,git(t,.8,.2,0,-1)+git(t,1.65,.2,0,1),6*math.sin(t*6),"kapali" if cig else "acik",abs(math.sin(t*9)) if cig else 0)
    m="saskin" if t>.6 else "duz"
    masa(c,t,.9,-.9,m,m,es,al)
    if cig:
        for i in range(4):
            q=(t*1.6+i*.25)%1;c.daire(540+(-1)**i*(44+34*q),y+66+70*q,5,0,HARDAL)
B=dict(dusunur="Buridan’a atfedilir",baslik="Fark Etmez",kanal="Gölge Etme",sahneler=[
 dict(sure=2.6,yazi="Acıktın ama karar veremiyorsun.",ciz=g1),
 dict(sure=2.6,yazi="Gölgen de seçmiyor, vakit geçiyor.",ciz=g2),
 dict(sure=2.4,yazi="Sonunda dükkânlar kapanıyor.",ciz=g3),
 dict(sure=2.8,gece=True,yazi="Buridan’ın meşhur eşeği de böyle.",ciz=e1),
 dict(sure=2.8,gece=True,yazi="İki saman yığını var ama seçemiyor.",ciz=e2),
 dict(sure=2.7,gece=True,yazi="Seçmeyince de aç kalıyor.",ciz=e3),
 dict(sure=2.8,yazi="Eve dönünce tek simidi gölgenle bölüşüyorsun.",ciz=s7),
 dict(sure=3.6,yazi="Hep “fark etmez” diyen kim?",son="Ona gönder.",ciz=s8)],
 efekt=[(.2,"pop"),(1.1,"pop"),(2.9,"pop"),(3.7,"pop"),(5.9,"dik"),(5.95,"adim"),(8.0,"pop"),(9.1,"pop"),(10.8,"adim"),(11.6,"adim"),(14.0,"adim"),(16.5,"pop"),(17.4,"pop"),(19.4,"pop"),(20.4,"dik"),(20.9,"cin")])
if __name__=="__main__":
    if sys.argv[1]=="on":onizle(B,[(0,.8),(0,1.8),(1,1.9),(2,1.2),(2,2.1),(3,.8),(4,2.5),(5,2.2),(6,2.3),(7,1.1),(7,1.6),(7,2.8)],"cikti/on.png")
    else:uret(B,sys.argv[2])
