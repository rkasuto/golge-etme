import sys,math
from motor import *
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
def otur(c,x,kol=((22,62),(34,72)),**k):
    koltuk(c,x);return c.adam(x,ZEMIN+2,.92,kollar=kol,bacak=((80,2),(70,-3)),otur=True,**k)
def s1(c,t):
    c.zemin();takvim(c,690,640,"PAZAR")
    h=46*abs(math.sin(t*5.2));p=14*math.sin(t*10.4)
    c.adam(400,ZEMIN-h,.95,kollar=((-118-p,-172),(118+p,172)),bacak=((-16,-4),(16,4)) if h<8 else ((-34,18),(34,-18)),mood="mutlu",look=.3,dalga=-22*math.sin(t*10))
    for a in(200,225,135,160):
        q=pt((400,720-h),a,150);c.line([q,pt((400,720-h),a,178+8*math.sin(t*10))],8,HARDAL)
def s2(c,t):
    c.zemin();G=["PAZAR","PAZARTESİ","SALI","ÇARŞAMBA","PERŞEMBE","CUMA"]
    if t<.45:i,k=0,0
    elif t<.75:i,k=(0 if t<.6 else 1),(t-.45)/.3
    elif t<1.45:i,k=1,0
    else:
        n=(t-1.45)/.2;i=min(5,1+int(n));k=n-int(n) if i<5 else 0
    ad=G[i] if k<.5 else G[min(5,i+1)] if t>1.45 else "PAZARTESİ"
    takvim(c,690,640,ad,0 if k==0 else (k if k<.5 else 0) )
    u=git(t,1.0,.3,0,1)-git(t,1.8,.3,0,1)
    otur(c,400,((22,62),(34+40*u,72+80*u)),look=.9 if .5<t<1.5 else -.3,mood="saskin" if .6<t<1.1 else "duz",kirp=t>1.9,dalga=3*math.sin(t*3))
def s3(c,t):
    c.zemin();c.poly([(850,380),(1010,380),(1010,ZEMIN),(850,ZEMIN)],GRI,9)
    for a,b in(((850,640),(716,822)),((850,730),(706,872)),((850,820),(690,930))):c.line([a,b],4,GRI)
    for k in(.3,.62):c.line([(850-134*k,640+182*k),(850-144*k,730+142*k),(850-160*k,820+110*k)],4,GRI)
    gitar(c,650,1040,166,1.0)
    y=git(t,.5,.8,560,735);orumcek(c,560,400,y+8*math.sin(t*4),t,1 if t>1.2 else 0)
    x=git(t,0,.8,270,350);u=git(t,1.5,.3,0,1)
    c.adam(x,ZEMIN,.88,kollar=((-22,-8),(22+44*u,8+(130+14*math.sin(t*14))*u)),bacak=((-13-14*math.sin(t*12),-5),(13+14*math.sin(t*12),5)) if t<.8 else ((-13,-5),(13,5)),mood="saskin" if 1<t<1.6 else "duz" if t<1 else "mutlu",look=.8,dalga=4*math.sin(t*3))
def s4(c,t):
    c.zemin();c.line([(712,ZEMIN),(712,700)],10);c.line([(664,ZEMIN-4),(760,ZEMIN-4)],14);c.poly([(664,720),(690,630),(734,630),(760,720)],HARDAL,9)
    A=otur(c,430,((26,78),(44,86)),look=.45,mood="duz",kirp=t>.7)
    x,y=A[2][1];x-=6;y-=2
    d=git(t,.7,.5,0,10)
    c.poly([(x-62,y-44+d),(x,y-24+d),(x,y+26+d),(x-62,y+6+d)],KREM,8);c.poly([(x+62,y-44+d),(x,y-24+d),(x,y+26+d),(x+62,y+6+d)],KREM,8)
    c.yazi(x+32,y-10+d,"3",30,KOYU,"s")
    if t>.9:
        for i in range(3):
            q=((t-.9)*.55+i/3)%1
            if (t-.9)*.55+i/3>=1 or i==2 or q>i/3:c.yazi(500+90*q,680-150*q,"z",34+34*q,KOYU,"i")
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
    c.adam(330,ZEMIN,.9,kollar=((-22,-8),(60-90*k+20*(t>.65),95-40*k) if t<1.4 else (22,8)),mood="mutlu" if t>1.2 else "duz",look=.8,dalga=4*math.sin(t*3))
    tisort(c,sx,sy,.95,KREM)
def s6(c,t):
    c.zemin()
    A=c.adam(330,ZEMIN,.88,kollar=((-22,-8),(74+4*math.sin(t*3),100)),atki=False,look=.8,mood="duz")
    x,y=A[0];c.poly([(x-40,y+34),(x-14,y+24),(x+42,y+34),(x+30,y+84),(x+6,y+112),(x-24,y+82)],GRI,6);c.line([(x-2,y+40),(x+24,y+40)],6,KOYU)
    X=660;T=570;M=830;E=1090
    p=git(t,0,3.4,.1,.8)
    ust=[(X-116,T+14),(X+116,T+14),(X+106,T+110),(X+14,M),(X-14,M),(X-106,T+110)];alt=[(X-14,M),(X+14,M),(X+106,E-120),(X+116,E-14),(X-116,E-14),(X-106,E-120)]
    c.poly(ust,GECE,0);c.poly(alt,GECE,0)
    ys=T+50+150*p;w=110 if ys<T+110 else 14+92*(M-ys)/(M-T-110)
    c.poly([(X-w,ys),(X+w,ys)]+([(X+106,T+110)] if ys<T+110 else [])+[(X+14,M),(X-14,M)]+([(X-106,T+110)] if ys<T+110 else []),HARDAL,0)
    c.line([(X,M),(X,E-150)],8,HARDAL)
    hh=30+70*p;c.poly([(X-112,E-16),(X-104,E-16-hh*.5),(X-20,E-16-hh),(X+20,E-16-hh),(X+104,E-16-hh*.5),(X+112,E-16)],HARDAL,0)
    yy=E-14-hh*.85;c.adam(X,yy,.24,mood="saskin",look=.5,kollar=((-120-10*math.sin(t*9),-165),(120+10*math.sin(t*9),165)))
    c.poly(ust,None,9);c.poly(alt,None,9)
    for yy in(T,E):c.line([(X-138,yy),(X+138,yy)],24,GRI)
def s7(c,t):
    c.zemin();st=math.sin(t*13)
    koltuk(c,390);A=c.adam(390,ZEMIN+2,.92,kollar=((-10,40),(10,40)),bacak=((80,2),(70,-3)),otur=True,mood="mutlu",look=.5+.2*math.sin(t*4),kirp=t%1.8<.12,dalga=8*math.sin(t*6))
    gitar(c,430,935,116,.92)
    om=(390,A[1][1]+16);k=(352,900);h=(436,926+14*st);c.egri(om,k,h,11)
    f=pt((430,935),116,170);c.egri(om,(480,900),f,11)
    orumcek(c,740,400,690+26*math.sin(t*6.5),t,1)
    for i in range(3):
        q=(t*.55+i/3)%1;nota(c,560+70*i-30*math.sin(q*6),800-260*q,1,(MERCAN,HARDAL,GRI)[i])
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
    if sys.argv[1]=="on":onizle(B,[(0,.3),(0,.9),(1,.95),(1,2.4),(2,1.3),(2,2.2),(3,.4),(3,2),(4,.5),(4,1.8),(5,1.8),(6,2)],"on2.png")
    else:uret(B,sys.argv[2])
