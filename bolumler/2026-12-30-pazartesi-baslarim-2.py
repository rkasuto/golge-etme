import sys,math,random
from motor import *
from karakter import *
def koltuk(c,x,h=0):
    y=-h
    c.poly([(x-112,800+y),(x-62,800+y),(x-62,1010+y),(x-112,1010+y)],GRI,9)
    c.poly([(x-112,1004+y),(x+88,1004+y),(x+88,1056+y),(x-112,1056+y)],GRI,9)
    for d in(-92,68):c.line([(x+d,1060+y),(x+d,ZEMIN-4+y)],13)
def nota(c,x,y,o=1,col=HARDAL):
    c.daire(x,y,11*o,0,col);c.line([(x+9*o,y),(x+9*o,y-44*o)],6*o,col);c.egri((x+9*o,y-44*o),(x+16*o,y-32*o),(x+27*o,y-28*o),6*o,col)
def takvim(c,x,y,ad,kiv=0):
    c.poly([(x-118,y-90),(x+118,y-90),(x+118,y+100),(x-118,y+100)],KREM,9)
    if kiv<.5:c.yazi(x,y+28,ad,34 if len(ad)>7 else 46,KOYU,"s")
    if 0<kiv<1:
        h=130*abs(math.cos(kiv*math.pi));c.poly([(x-112,y-34),(x+112,y-34),(x+112,y-34+h),(x-112,y-34+h)],GRI,6)
    c.poly([(x-118,y-90),(x+118,y-90),(x+118,y-36),(x-118,y-36)],MERCAN,9)
    for d in(-60,60):c.line([(x+d,y-106),(x+d,y-76)],9)
def gitar(c,x,y,a,o=1):
    """x,y govde merkezi, a sap yonu"""
    g=pt((x,y),a,66*o);n=pt((x,y),a,236*o);u=pt((x,y),a,276*o)
    c.line([g,n],24*o,KOYU);c.line([n,u],36*o,KOYU)
    c.daire(x,y,64*o,9,HARDAL);c.daire(*g,46*o,9,HARDAL);m=pt((x,y),a,30*o);c.daire(*m,38*o,0,HARDAL)
    c.daire(*m,20*o,0,KOYU);b=pt((x,y),a,-26*o);c.line([pt(b,a+90,18*o),pt(b,a-90,18*o)],8*o,KOYU);c.line([b,n],3,KREM)
def orumcek(c,x,y0,y,t,mutlu=0):
    c.line([(x,y0),(x,y-24)],4,GRI)
    for e in(-1,1):
        for k in range(3):
            w=6*math.sin(t*9+k)*mutlu;c.egri((x+e*16,y-6+k*9),(x+e*40,y-30+k*15+w),(x+e*48,y+4+k*15+w),6)
    c.daire(x,y,25,0,KOYU)
    for e in(-1,1):c.daire(x+e*9,y-3,7,0,KREM);c.daire(x+e*9,y-2,3,0,KOYU)
    if mutlu:c.egri((x-8,y+9),(x,y+17),(x+8,y+9),4,KREM)
def otur(c,x,kol=((26,60),(34,76)),**k):
    koltuk(c,x);return kisi(c,x,1091,.95,kollar=kol,bacak=((82,4),(72,-2)),otur=True,**k)
def zz(c,x,y,t):
    for i in range(3):
        q=(t*.5+i/3)%1;c.yazi(x+56*q,y-96*q,"z",28+26*q,(170,156,130),"i")
def s1(c,t):
    c.zemin();takvim(c,690,610,"PAZAR")
    kisi(c,670,ZEMIN+62,.85,golge=True,otur=True,kirp=True,sac="sark",look=.6,bacak=((78,84),(70,88)),kollar=((14,30),(20,40)),t=t*.3);zz(c,768,850,t)
    h=46*abs(math.sin(t*5.2))
    kisi(c,375,ZEMIN-12-h,.88,mood="mutlu",look=.35,kollar=((-106-9*math.sin(t*10),-148),(106+9*math.sin(t*10),148)),bacak=((-16,-4),(16,4)) if h<9 else ((-34,14),(34,-14)),sal=.18*math.sin(t*10),t=t,ruzgar=.35)
def s2(c,t):
    c.zemin();G=["PAZAR","PAZARTESİ","SALI","ÇARŞAMBA","PERŞEMBE","CUMA"]
    n=0 if t<.45 else (t-.45)/.3 if t<.75 else 1 if t<1.4 else min(5,1+(t-1.4)/.2)
    i=int(n);k=n-i;takvim(c,775,725,G[i],k if 0<k<.5 else 0)
    hiz=(.45<t<.75) or (1.4<t<2.2);u=git(t,.1,.3,0,1)
    kisi(c,560,ZEMIN-8,.85,golge=True,look=.7,kollar=((-24,-6),(24+73*u+(9*math.sin(t*31) if hiz else 0),6+122*u)),sac="?" if t<1.4 else "helezon",sal=.12*math.sin(t*9)*hiz,t=t)
    v=ease((t-.6)/.15)-ease((t-1.25)/.25)
    otur(c,320,look=.8 if .5<t<1.5 else .1,mood="saskin" if .62<t<1.25 else "duz",sac=sacsekil("?","!",v) if t<1.5 else sacsekil("?","sark",ease((t-1.8)/.4)),kirp=t>1.8,t=t*.6)
def s3(c,t):
    c.zemin();c.poly([(850,380),(1010,380),(1010,ZEMIN),(850,ZEMIN)],GRI,9)
    for a,b in(((850,640),(716,822)),((850,730),(706,872)),((850,820),(690,930))):c.line([a,b],4,GRI)
    for k in(.3,.62):c.line([(850-134*k,640+182*k),(850-144*k,730+142*k),(850-160*k,820+110*k)],4,GRI)
    gitar(c,655,1040,166,1.0)
    y=git(t,.5,.7,540,770);orumcek(c,570,400,y+8*math.sin(t*4),t,1 if t>1.5 else 0)
    x=git(t,0,.7,260,335);yu=14*math.sin(t*12) if t<.7 else 0
    v=ease((t-.95)/.15)-ease((t-1.55)/.3);u=git(t,1.6,.3,0,1)
    kisi(c,x,ZEMIN-12-(26*math.sin((t-.95)/.3*math.pi) if .95<t<1.25 else 0),.88,kollar=((-24-60*v,-6-120*v),(24+44*u,6+(128+15*math.sin(t*14))*u)),bacak=((-14-yu,-4),(14+yu,4)),mood="saskin" if .95<t<1.6 else "duz" if t<.95 else "mutlu",sac=sacsekil("?","!",max(0,v)),look=.8,t=t,ruzgar=.4*max(0,v))
def s4(c,t):
    c.zemin();c.line([(735,ZEMIN),(735,700)],10);c.line([(687,ZEMIN-4),(783,ZEMIN-4)],14);c.poly([(687,720),(713,630),(757,630),(783,720)],HARDAL,9)
    d=git(t,.75,.5,0,1)
    A=otur(c,400,((30,84),(46,92)),look=.45,mood="duz",kirp=t>.75,sac=sacsekil("?","sark",d),t=t*.5)
    x,y=A[2][1];x+=30;d*=9
    c.poly([(x-60,y-44+d),(x,y-24+d),(x,y+26+d),(x-60,y+6+d)],KREM,8);c.poly([(x+60,y-44+d),(x,y-24+d),(x,y+26+d),(x+60,y+6+d)],KREM,8);c.yazi(x+31,y-10+d,"3",30,KOYU,"s")
    if t>1:
        for i in range(3):
            q=((t-1)*.55+i/3)%1;c.yazi(515+80*q,700-130*q,"z",30+34*q,KOYU,"i")
def tisort(c,x,y,o,col):
    q=[(-26,0),(-70,26),(-54,64),(-36,54),(-36,120),(36,120),(36,54),(54,64),(70,26),(26,0),(0,14)]
    c.poly([(x+a*o,y+b*o) for a,b in q],col,8)
def s5(c,t):
    c.zemin()
    c.poly([(520,1062),(840,1040),(840,1084),(520,1096)],GRI,9);c.line([(800,1050),(830,770)],14);c.line([(690,760),(842,760)],16);c.poly([(796,690),(850,690),(850,752),(796,752)],KOYU,6)
    tisort(c,790,768,1.0,HARDAL)
    for d in(0,46):c.poly([(706+d*.5-24,768),(706+d*.5+4,768),(700+d*.6+6,920),(700+d*.6-22,920)],GRI,7)
    u=ease((t-.65)/.55);sx=410+(700-410)*u;sy=830+(770-830)*u-150*math.sin(u*math.pi)
    k=git(t,.1,.45,0,1)-git(t,.65,.2,0,1)
    kisi(c,325,ZEMIN-12,.88,kollar=((-24,-6),(62-84*k+20*(t>.65),98-36*k) if t<1.4 else (44,150)),mood="mutlu" if t>1.25 else "duz",look=.8,sal=-.25*k,t=t)
    tisort(c,sx,sy,.95,KREM)
def s6(c,t):
    c.zemin()
    A=kisi(c,325,ZEMIN-12,.9,kollar=((-24,-6),(74+4*math.sin(t*3),100)),atki=False,look=.6,sac=[],kirp=t%2.1<.12)
    x,y=A[0];L=x+13
    c.poly([(x-78,y+14),(x-46,y+40),(L-26,y+34),(L+4,y+30),(L+34,y+34),(x+64,y+38),(x+84,y+12),(x+74,y+92),(x+34,y+150),(x+6,y+168),(x-24,y+148),(x-66,y+90)],GRI,8);c.egri((L-18,y+58),(L+2,y+64),(L+22,y+54),7,KOYU)
    X=660;T=570;M=830;E=1090
    p=git(t,0,3.4,.1,.8)
    ust=[(X-116,T+14),(X+116,T+14),(X+106,T+110),(X+14,M),(X-14,M),(X-106,T+110)];alt=[(X-14,M),(X+14,M),(X+106,E-120),(X+116,E-14),(X-116,E-14),(X-106,E-120)]
    c.poly(ust,GECE,0);c.poly(alt,GECE,0)
    ys=T+50+150*p;w=110 if ys<T+110 else 14+92*(M-ys)/(M-T-110)
    c.poly([(X-w,ys),(X+w,ys)]+([(X+106,T+110)] if ys<T+110 else [])+[(X+14,M),(X-14,M)]+([(X-106,T+110)] if ys<T+110 else []),HARDAL,0)
    c.line([(X,M),(X,E-190)],8,HARDAL)
    hh=30+70*p;c.poly([(X-112,E-16),(X-104,E-16-hh*.5),(X-20,E-16-hh),(X+20,E-16-hh),(X+104,E-16-hh*.5),(X+112,E-16)],HARDAL,0)
    yy=E-20-hh*.8;kisi(c,X,yy,.2,mood="saskin",look=.4,kollar=((-100-14*math.sin(t*9),-150),(100+14*math.sin(t*9),150)),t=t)
    c.poly(ust,None,9);c.poly(alt,None,9)
    for yy in(T,E):c.line([(X-138,yy),(X+138,yy)],24,GRI)
def s7(c,t):
    c.zemin();st=math.sin(t*13)
    kisi(c,735,ZEMIN-8-26*abs(math.sin(t*6.5)),.8,golge=True,look=-.3+.3*math.sin(t*6.5),kollar=((-75+30*math.sin(t*6.5),-140),(75+30*math.sin(t*6.5),140)),bacak=((-22+16*math.sin(t*6.5),-2),(22+16*math.sin(t*6.5),2)),sac="helezon",sal=.3*math.sin(t*6.5),t=t,ruzgar=.4)
    A=otur(c,370,(),mood="mutlu",look=.5+.15*math.sin(t*4),kirp=t%1.8<.12,sal=.15*math.sin(t*6.5),t=t)
    gitar(c,415,950,112,.9)
    om=(370,A[1][1]+26);h=(420,942+14*st);c.egri(om,(330,930),h,13);c.daire(*h,12,0,KOYU)
    f=pt((415,950),112,168);c.egri(om,(470,950),f,13);c.daire(*f,12,0,KOYU)
    orumcek(c,600,400,600+24*math.sin(t*6.5),t,1)
    for i in range(3):
        q=(t*.55+i/3)%1;nota(c,560+90*i-20*math.sin(q*6),770-230*q,1,(MERCAN,HARDAL,GRI)[i])
B=dict(dusunur="Seneca",baslik="Pazartesi Başlarım",kanal="Gölge Etme",sahneler=[
 dict(sure=2.3,yazi="“Pazartesi başlıyorum!”",ciz=s1),
 dict(sure=2.8,yazi="Pazartesi geldi, geçti.",ciz=s2),
 dict(sure=2.8,yazi="Gitarı üç yıldır örümcek çalıyor.",ciz=s3),
 dict(sure=2.6,yazi="Kitap hâlâ üçüncü sayfada.",ciz=s4),
 dict(sure=2.4,yazi="Koşu bandı desen, askılık olmuş.",ciz=s5),
 dict(sure=3.4,gece=True,yazi="Seneca’ya göre yarını beklerken bugünü kaçırıyoruz.",ciz=s6),
 dict(sure=3.8,yazi="Hep “pazartesi” diyen kim?",son="Ona gönder, bugün başlasın.",ciz=s7)],
 efekt=[(.3,"adim"),(.9,"adim"),(1.5,"adim"),(2.8,"dik"),(3.8,"pop"),(4.0,"pop"),(4.2,"pop"),(4.4,"pop"),(6.0,"pop"),(8.7,"adim"),(11.6,"pop"),(13.2,"cin"),(16.5,"cin"),(17.3,"cin"),(18.1,"cin"),(18.7,"cin")])
if __name__=="__main__":
    if sys.argv[1]=="on":onizle(B,[(0,.3),(0,.9),(1,.95),(1,1.7),(1,2.4),(2,1.3),(2,2.2),(3,.4),(3,2),(4,.5),(4,1.8),(5,1.8),(6,2)],"cikti/on.png")
    else:uret(B,sys.argv[2])
