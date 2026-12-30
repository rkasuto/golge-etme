import sys,math,random
from motor import *
from karakter import *
def kanepe(c,x0,x1):
    c.d.rounded_rectangle([x0*S,800*S,x1*S,1040*S],radius=44*S,fill=GRI,outline=KOYU,width=9*S)
    for x in(x0+34,x1-34):c.line([(x,1060),(x,ZEMIN-6)],14)
    c.d.rounded_rectangle([(x0+6)*S,1000*S,(x1-6)*S,1066*S],radius=20*S,fill=GRI,outline=KOYU,width=9*S)
    for a,b in((x0-36,x0+34),(x1-34,x1+36)):c.d.rounded_rectangle([a*S,900*S,b*S,1072*S],radius=32*S,fill=GRI,outline=KOYU,width=9*S)
def don(x,y,a,q):
    s,k=math.sin(math.radians(a)),math.cos(math.radians(a));return [(x+u*k-v*s,y+u*s+v*k) for u,v in q]
def yastik(c,x,y,a,col=HARDAL,o=1):
    P=don(x,y,a,[(-50*o,-44*o),(0,-35*o),(50*o,-44*o),(42*o,0),(50*o,44*o),(0,35*o),(-50*o,44*o),(-42*o,0)]);c.poly(P,col,9)
    p,q=don(x,y,a,[(-17*o,0),(17*o,0)]);c.line([p,q],6)
def corap(c,x,y,a,o=1):
    P=[(-17,-52),(17,-52),(17,6),(50,20),(54,42),(40,50),(-8,42),(-17,22)]
    c.poly(don(x,y,a,[(u*o,v*o) for u,v in P]),MERCAN,8);c.poly(don(x,y,a,[(-19*o,-56*o),(19*o,-56*o),(19*o,-34*o),(-19*o,-34*o)]),KREM,7)
def simit(c,x,y,r=30):
    c.daire(x,y,r+4,24,None,KOYU);c.daire(x,y,r,14,None,HARDAL)
def supurge(c,ust,alt):
    """ust: sapin tepesi, alt: firca ortasi"""
    c.line([ust,(alt[0],alt[1]-40)],11)
    x,y=alt;c.poly([(x-22,y-48),(x+22,y-48),(x+46,y),(x-46,y)],HARDAL,8)
    for d in(-18,0,18):c.line([(x+d*.7,y-28),(x+d*1.3,y-8)],4)
def pencere(c,x,y,o=1):
    k=82*o;c.poly([(x-k,y-k),(x+k,y-k),(x+k,y+k),(x-k,y+k)],GRI,10);c.daire(x+34*o,y-32*o,22*o,0,HARDAL)
    c.line([(x,y-k),(x,y+k)],7);c.line([(x-k,y),(x+k,y)],7)
def yuru(t,h=9,g=20):
    w=g*math.sin(t*h);return ((-6-w,-4-w*.5-8*(w>0)),(6+w,4+w*.5-8*(w<0)))
def zipla(t,h):return abs(math.sin(t*h))
def s1(c,t):
    c.zemin();kanepe(c,560,840)
    h=78*zipla(t,5.4);w=16*math.sin(t*10.8)
    kisi(c,705,994-h,.68,golge=True,look=-.4,kollar=((-98-w,-150),(98+w,150)),bacak=((-16,-4),(16,4)) if h<14 else ((-42,22),(42,-22)),sac="helezon",sal=.2*math.sin(t*10.8),t=t,ruzgar=.5)
    for n,(t0,x0,x1,col) in enumerate(((-.3,650,505,HARDAL),(.35,690,612,KREM),(1.0,660,425,MERCAN))):
        u=(t-t0)/.85
        if u>0:
            u=min(1,u);x=x0+(x1-x0)*u;y=860+(1062-860)*u-300*math.sin(u*math.pi)*(1-.25*u);yastik(c,x,y,-300*u*(1 if n%2 else -1),col,.86)
    v=ease((t-.05)/.2);j=10*math.sin(t*22)*(t<1.4)
    kisi(c,335,ZEMIN-12-18*max(0,math.sin((t-.1)/.35*math.pi))*(.1<t<.45),.86,kollar=((-70*v-24+j*.4,-150*v-6),(24+66*v+j*.4,6+146*v)),mood="saskin",look=.8,sac=sacsekil("?","!",v),t=t,ruzgar=.3)
def bardak(c,x,y,a=0):
    c.poly(don(x,y,a,[(-26,-32),(26,-32),(20,32),(-20,32)]),MERCAN,8);p=don(x,y,a,[(26,-18),(50,-8),(23,14)]);c.egri(p[0],p[1],p[2],8)
def s2(c,t):
    c.zemin()
    u=git(t,1.05,.3,0,1);v=ease((t-1.62)/.13)
    B=kisi(c,790,ZEMIN-12,.8,golge=True,look=-.8,kollar=((-24-100*u,-6-128*u),(24,6)),sac="?",t=t+1,sal=-.1*u)
    hx,hy=B[2][0]
    # tezgah
    c.poly([(440,942),(1000,942),(1000,ZEMIN),(440,ZEMIN)],KREM,9);c.line([(420,938),(1000,938)],20)
    for x in(620,810):c.line([(x,960),(x,ZEMIN)],7)
    for x in(590,650):c.line([(x,1010),(x,1048)],9)
    # lavabo
    c.poly([(575,890),(735,890),(720,936),(590,936)],GRI,9)
    c.line([(565,890),(745,890)],14)
    # tabaklar
    n=3+(t>1.0)
    for i in range(n):
        y=922-i*17;c.poly([(462,y-7),(562,y-7),(540,y+6),(484,y+6)],KREM,7)
    for i in range(4):c.daire(596+i*42,880-8*(i%2)-4*math.sin(t*5+i),17,6,KREM)
    if 1.05<t:
        q=max(0,(t-1.45)/.2);q=min(1,q)
        if u>.3:bardak(c,hx-4+(655-hx+4)*q,hy-30+(856-hy+30)*q,-14*q)
    if 1.6<t<1.95:
        for a in(-60,-25,25,60):r=(t-1.6)*150;c.daire(655+math.sin(math.radians(a))*(40+r),840-math.cos(math.radians(a))*(20+r),6,0,GRI)
    k=git(t,.75,.25,0,1);w=math.sin(t*16)*(t<.75)
    kol=((-24+58*(1-k)-10*k,-6+(110+14*w)*(1-k)),(52+20*k-(32*v),104-20*k+26*v))
    A=kisi(c,325,ZEMIN-12-16*max(0,math.sin((t-1.62)/.3*math.pi))*(1.62<t<1.92),.86,kollar=kol,mood="mutlu" if .7<t<1.62 else "saskin" if t<9 and t>=1.62 else "duz",look=.8,sac=sacsekil("?","!",v),t=t)
    if t<1.0:
        h=A[2][1];x=h[0]+24+(512-h[0]-24)*k;y=h[1]-18+(870-h[1]+18)*k
        c.daire(x,y,46,9,KREM);c.daire(x,y,26,5)
        if t<.75:c.daire(x-16+10*w,y+10*math.cos(t*16),16,6,HARDAL)
def sepet(c,x,arka=True):
    c.poly([(x-92,970),(x+92,970),(x+74,ZEMIN-4),(x-74,ZEMIN-4)],HARDAL,9)
    for k in range(3):
        y=1000+k*30;e=86-k*6;c.line([(x-e,y),(x+e,y)],4)
    for d in(-46,0,46):c.line([(x+d,976),(x+d*.85,ZEMIN-10)],4)
    c.line([(x-100,968),(x+100,968)],17)
def s3(c,t):
    c.zemin()
    p1=git(t,.7,.2,0,1)-git(t,.95,.12,0,1);p2=git(t,1.45,.2,0,1)-git(t,1.7,.12,0,1);p=p1+p2
    G=kisi(c,765,ZEMIN-12,.82,golge=True,look=-.8,kollar=((-60-50*p,-100-50*p),(24,6)),sac="?" if t<1.9 else "helezon",sal=.18*p,t=t+1)
    H=G[2][0]
    v=ease((t-1.25)/.15);v2=ease((t-2.0)/.12);m=git(t,0,.25,0,1)*(1-v)
    A=kisi(c,330,ZEMIN-12,.86,kollar=((-24-70*m,-6-140*m+20*m*math.sin(t*12)),(24+54*m+20*v,6+140*m+60*v)),mood="mutlu" if t<1.25 else "saskin" if t<2.35 else "duz",look=.6,sac=sacsekil("helezon","!",v),t=t)
    # birinci corap sepete
    u=(t-.95)/.4
    if 0<u<1:corap(c,H[0]-(H[0]-545)*u,H[1]-30+230*u-170*math.sin(u*math.pi),-200*u,.9)
    sepet(c,545)
    # ikinci corap saca
    u=min(1,(t-1.7)/.35);ty=A[0][1]-175
    if p2>.3 and u<=0:corap(c,H[0],H[1]+34,0,.9)
    if p1>.3 and t<.95:corap(c,H[0],H[1]+34,0,.9)
    if u>0:corap(c,H[0]+(A[0][0]+4-H[0])*u,H[1]+(ty-H[1])*u-90*math.sin(u*math.pi),-340*u+(8*math.sin(t*9) if u>=1 else 0)-20*u,.9)
def s4(c,t):
    c.zemin()
    X=485+t*60;g=X-205
    r=random.Random(3)
    for i in range(26):
        x=r.uniform(225,470);y=ZEMIN+r.uniform(-7,-3)
        if x<g+45:c.daire(x,y,r.uniform(6,10),0,HARDAL)
    for i in range(4):
        q=(t*1.5+i/4)%1;c.daire(g+66+10*math.sin(i*4),850+(ZEMIN-860)*q*q,6,0,HARDAL)
    a=22*abs(math.sin(t*7))
    B=kisi(c,g,ZEMIN-12,.84,golge=True,look=.7,kollar=((-24,-6),(56,128+a)),bacak=yuru(t+.4),sac="helezon",t=t+1)
    simit(c,B[2][1][0]+8,B[2][1][1]-14)
    w=math.sin(t*9);fx=X+165+26*w;b=git(t,1.95,.3,0,1)
    A=kisi(c,X,ZEMIN-12,.84,kollar=((34,70+4*w),(56,82+6*w)),bacak=yuru(t) if t<2.6 else ((-14,-4),(14,4)),look=.8-1.6*b,mood="duz",sac=sacsekil("?","!",ease((t-2.1)/.15)),t=t)
    h=A[2][1];supurge(c,(h[0]-26,h[1]-90),(fx,ZEMIN-6))
    for i in range(3):c.daire(fx+58+i*20,ZEMIN-14-8*abs(math.sin(t*9+i)),9-i,5,None,GRI)
YA=(120,1090);YB=(900,735)
def yer(u):return YA[0]+(YB[0]-YA[0])*u,YA[1]+(YB[1]-YA[1])*u
def kaya(c,x,y,a,r=78):
    P=[(x+math.cos(a+k*math.pi/5)*r*(1 if k%2 else .92),y+math.sin(a+k*math.pi/5)*r*(1 if k%2 else .92)) for k in range(10)]
    c.poly(P,GRI,9)
    for k in(.4,2.5,4.4):
        q=(x+math.cos(a+k)*r*.45,y+math.sin(a+k)*r*.45);g=(q[0]+13*math.cos(a+k*2),q[1]+13*math.sin(a+k*2));c.line([q,g],5,KOYU);c.line([g,(g[0]+12*math.cos(a+k*2+1),g[1]+12*math.sin(a+k*2+1))],5,KOYU)
def sakal(c,b,o,look):
    x,y=b;L=x+look*98*o*.24;P=[(x-86,y+16),(x-52,y+46),(L-26,y+36),(L+4,y+32),(L+34,y+36),(x+64,y+44),(x+90,y+14),(x+78,y+92),(x+36,y+144),(x+4,y+160),(x-28,y+144),(x-70,y+90)]
    c.poly([(x+(p-x)*o,y+(q-y)*o) for p,q in P],GRI,7)
def bacakik(hip,ayak,o,e,yon=1):
    """iki parcali bacak: ayagi hedefe koyan acilar"""
    dx=ayak[0]-e*16*o-hip[0];dy=ayak[1]-hip[1];a,b=84*o,72*o;L=max(abs(a-b)+1,min(a+b-.5,math.hypot(dx,dy)))
    y=math.degrees(math.atan2(dx,dy));p=math.degrees(math.acos((a*a+L*L-b*b)/(2*a*L)));q=math.degrees(math.acos((b*b+L*L-a*a)/(2*b*L)))
    return y+yon*p,y-yon*q
def s5(c,t):
    r=random.Random(9)
    for i in range(28):c.daire(r.uniform(110,970),r.uniform(420,720),3+1.5*math.sin(t*2+i),0,KREM)
    c.daire(330,560,44,0,HARDAL);c.daire(312,547,38,0,c.zem)
    c.poly([(0,1145),YA,YB,(1080,735),(1080,1300),(0,1300)],(24,72,70),0);c.line([(0,1145),YA,YB,(1080,735)],9)
    r=78;n=(-.414,-.910)   # yamac dikmesi
    u=git(t,-.35,2.1,.34,.80)          # adam yamacta
    iniş=git(t,3.05,1.6,0,.34);ua=u-iniş
    kx=u+.185
    if t<1.75:
        gx,gy=yer(kx);kp=(gx+n[0]*(r+3),gy+n[1]*(r+3));a=kx*9
    else:
        q=min(1,(t-1.75)/.62);x0,y0=yer(.985);x1,y1=yer(.40)
        s=(x0+n[0]*(r+3),y0+n[1]*(r+3));e=(x1+n[0]*(r+3),y1+n[1]*(r+3))
        if q<1:kp=(s[0]+(e[0]-s[0])*q,s[1]+(e[1]-s[1])*q-300*math.sin(q*math.pi))
        else:
            z=min(1,(t-2.37)/.7);z=1-(1-z)**2;gx,gy=yer(.40-.20*z);kp=(gx+n[0]*(r+3),gy+n[1]*(r+3)-26*abs(math.sin(z*7))*(1-z))
        a=9-9*q-6*max(0,min(1,(t-2.37)/.7))
    x,y=yer(ua);iter_=t<1.6
    don_=t>2.0;m="duz" if t<1.75 else "saskin" if t<2.65 else "mutlu"
    lk=.8 if t<2.0 else -.8
    kol=((66,96),(72,92)) if t<1.75 else ((-100,-150),(100,150)) if t<2.65 else ((-24-10*math.sin(t*7),-10),(24+10*math.sin(t*7),10))
    e=1 if lk>0 else -1;o=.62;yur=t<1.6 or t>3.05
    cok=18+62*(ease((t-1.72)/.2)-ease((t-2.35)/.3))   # kaya ustunden gecerken egilir
    hip=(x,y-158*o+cok);bac=[]
    for ph in(0,math.pi):
        f=t*7*e+ph;s_=30*math.cos(f) if yur else 30*math.cos(ph)
        if not yur:f=0
        up=14*max(0,math.sin(f))*yur
        bac.append(bacakik(hip,(x+s_,y-(s_*(YA[1]-YB[1])/(YB[0]-YA[0]))-12-up),o,e,e))
    A=kisi(c,x,y+cok,o,kollar=kol,bacak=bac,atki=False,sac=[],mood=m,look=lk)
    sakal(c,A[0],.62,lk)
    # agiz sakalin ustunde
    bx,by=A[0];lx=bx+lk*98*.62*.24
    if m=="mutlu":c.egri((lx-15,by+34),(lx,by+50),(lx+15,by+34),7,KOYU)
    elif m=="saskin":c.daire(lx,by+40,8,0,KOYU)
    else:c.line([(lx-12,by+38),(lx+12,by+38)],7,KOYU)
    kaya(c,*kp,a,r)
def cay(c,x,y,t):
    c.line([(x-32,y+36),(x+32,y+36)],9)
    c.poly([(x-20,y-34),(x+20,y-34),(x+12,y),(x+20,y+30),(x-20,y+30),(x-12,y)],MERCAN,7)
    for i in range(2):
        q=(t*.6+i*.5)%1;c.egri((x-8+16*i,y-50-40*q),(x+8+16*i,y-66-40*q),(x-8+16*i,y-82-40*q),5*(1-q)+1,GRI)
def s6(c,t):
    c.zemin();pencere(c,712,566,.78);kanepe(c,250,800)
    k=git(t,.9,.9,0,1)
    yastik(c,752,952,8,HARDAL,.8)
    kisi(c,590-14*k,1088,.85,golge=True,otur=True,bacak=((82,4),(72,-2)),look=-.5*k,kirp=t>1.2,sac=sacsekil("?","sark",k),kollar=((-20,20),(20,-20)),t=t*.4)
    y=16*(git(t,.7,.4,0,1)-git(t,1.7,.4,0,1))
    A=kisi(c,345,1091,.95,otur=True,bacak=((82,4),(72,-2)),mood="mutlu",look=.25,kirp=t>.8,kollar=((-34,40),(50,100+y*1.4)),sac=sacsekil("?","helezon",ease(t/.6)),sal=.08*math.sin(t*3),t=t*.5)
    h=A[2][1];cay(c,h[0]+6,h[1]-34,t)
def s7(c,t):
    c.zemin();kanepe(c,225,450)
    v=ease((t-1.5)/.4)
    A=kisi(c,325,1091,.95,otur=True,bacak=((82,4),(72,-2)),mood="mutlu",look=.7,kirp=t<.5 or t%1.9<.1,kollar=((-34,40),(50,100)),sac="helezon",sal=.1*math.sin(t*4),t=t*.6)
    h=A[2][1];cay(c,h[0]+6,h[1]-34,t)
    X=755+20*math.sin(t*2.2);w=math.sin(t*10);fx=X-125+24*w
    B=kisi(c,X,ZEMIN-12-10*abs(math.sin(t*5)),.86,golge=True,look=-.6,kollar=((-60,-84-6*w),(-36,-74-5*w)),bacak=yuru(t,10,14),sac="helezon",sal=.15*w,t=t,ruzgar=.35)
    q=B[2][0];supurge(c,(q[0]+26,q[1]-92),(fx,ZEMIN-6))
    for i in range(4):c.daire(fx-56-i*17,ZEMIN-14-9*abs(math.sin(t*10+i)),7,0,HARDAL)
B=dict(dusunur="Camus",baslik="Daha Yeni Topladım!",kanal="Gölge Etme",sahneler=[
 dict(sure=2.4,yazi="“Daha yeni topladım!”",ciz=s1),
 dict(sure=2.6,yazi="Son tabağı da yıkıyor. Hop, bir bardak daha.",ciz=s2),
 dict(sure=2.8,yazi="Çamaşır bitti derken bir çorap daha çıkıyor.",ciz=s3),
 dict(sure=3.0,yazi="O süpürüyor, gölgesi arkasında simit yiyor.",ciz=s4),
 dict(sure=4.0,gece=True,yazi="Camus’ye göre Sisifos, kayası hep geri yuvarlansa da mutlu.",ciz=s5),
 dict(sure=3.0,yazi="Ev yarım saat toplu kalsın, keyfine diyecek yok.",ciz=s6),
 dict(sure=3.6,yazi="Sizin evi toplayan kim?",son="Ona gönder, bugün sen topla.",ciz=s7)],
 efekt=[(.1,"adim"),(.6,"adim"),(1.2,"adim"),(1.8,"adim"),(3.4,"dik"),(4.05,"pop"),(6.35,"pop"),(7.05,"pop"),(9.9,"dik"),(12.55,"pop"),(13.2,"adim"),(13.6,"adim"),(15.5,"cin"),(18.9,"cin"),(20.1,"cin")])
if __name__=="__main__":
    if sys.argv[1]=="on":
        onizle(B,[(0,.05),(0,.6),(0,1.6),(1,.4),(1,1.3),(1,2.0),(2,.4),(2,1.15)],"cikti/on1.png")
        onizle(B,[(2,1.85),(2,2.3),(3,.4),(3,2.4),(4,.5),(4,1.5),(4,2.0),(4,2.5)],"cikti/on2.png")
        onizle(B,[(4,3.4),(5,.5),(5,2.2),(6,.7),(6,2.4)],"cikti/on3.png")
    else:uret(B,sys.argv[2])
