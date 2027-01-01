import sys,math,random
from motor import *
from karakter import *
from karakter import _serit
def don(p,m,a):   # p noktasini m cevresinde a derece dondur
    a=math.radians(a);x,y=p[0]-m[0],p[1]-m[1];return(m[0]+x*math.cos(a)-y*math.sin(a),m[1]+x*math.sin(a)+y*math.cos(a))
def kol(x,y,o,hedef,yon=1,otur=False):
    """eli hedefe goturen (ust,alt) kol acilari"""
    p=(x,y-((96 if otur else 158)+126-22)*o);a,b=72*o,70*o
    dx,dy=hedef[0]-p[0],hedef[1]-p[1];d=max(abs(a-b)+1,min(a+b-1,math.hypot(dx,dy)));A=math.degrees(math.atan2(dx,dy))
    u=yon*math.degrees(math.acos((a*a+d*d-b*b)/(2*a*d)));v=yon*math.degrees(math.acos((b*b+d*d-a*a)/(2*b*d)));return(A-u,A+v)
def ara(a,b,u):return tuple(p+(q-p)*u for p,q in zip(a,b))
LULE=[(-.95,-.25),(-1.12,.18),(-.98,.62),(-.62,.95),(-.18,1.12),(.28,1.1),(.7,.88),(1.02,.55),(1.12,.12),(.95,-.28)]
def lule(c,bx,by,r,col,n=10,t=0):   # gur kivircik sac (kafanin arkasinda)
    for i,(u,v) in enumerate(LULE[:n]):c.daire(bx+u*r,by-v*r-2*math.sin(t*6+i),r*.44,0,col)
def gozluk(c,b,r,look,col=None,w=7):
    lx=b[0]+look*r*.24;y=b[1]-r*.02
    for q in(-1,1):c.daire(lx+q*r*.33,y,r*.29,w,None,col or MERCAN)
    c.line([(lx-r*.05,y-3),(lx+r*.05,y-3)],w,col or MERCAN)
def dost(c,x,y=ZEMIN-12,o=.8,look=0,t=0,**k):
    """Eski arkadas: uc tel sac, gozluk"""
    A=kisi(c,x,y,o,look=look,atki=False,sac=[],t=t,**k);b=A[0];r=98*o
    for i,d in enumerate((-16,0,16)):
        s=(b[0]+d*o*.8,b[1]-r*.93);e=math.sin(t*5+i)*8;c.egri(s,(s[0]+d*.5,s[1]-24*o),(s[0]+d*1.3+e,s[1]-44*o),6)
    gozluk(c,b,r,look);return A
def agac(c,x,o=1,t=0):
    c.line([(x,ZEMIN),(x,ZEMIN-190*o)],20*o,GRI);s=5*math.sin(t*1.6)
    for dx,dy,r in((-50,-215,62),(50,-220,60),(0,-285,72)):c.daire(x+dx*o+s,ZEMIN+dy*o,r*o,0,GRI)
def s1(c,t):
    c.daire(540,500,46,0,HARDAL);agac(c,165,1.25,t);agac(c,925,1.1,t+1);c.zemin()
    u=git(t,-.35,1.15,0,1);k=t<.72;d=t*17;h=(18*abs(math.sin(d)) if k else 30*abs(math.sin((t-.72)*7.5))*max(0,1-(t-.72)/1.5))
    z=8*math.sin(t*15);bA=((-18+34*math.sin(d),-26+18*math.sin(d)),(18-34*math.sin(d),-10-18*math.sin(d))) if k else ((-14,-4),(14,4))
    bB=((-18+34*math.cos(d),10+18*math.cos(d)),(18-34*math.cos(d),26-18*math.cos(d))) if k else ((-14,-4),(14,4))
    dost(c,860-178*u,ZEMIN-12-h,.88,look=-.8,t=t,mood="mutlu",kollar=((-82+z,-112+z),(70+z,120)),bacak=bB)
    kisi(c,222+176*u,ZEMIN-12-h,.88,look=.8,t=t,mood="mutlu",sac=sacsekil("?","helezon",git(t,.5,.4,0,1)),sal=-.2*(1-git(t,.5,.3,0,1)),kollar=((-70-z,-120),(82-z,112-z)),bacak=bA,ruzgar=.9-.6*git(t,.6,.5,0,1))
def s2(c,t):
    agac(c,165,1.25,t);c.zemin()
    v=ease((t-.95)/.15)-ease((t-1.7)/.3);m="mutlu" if t<.9 else "saskin" if t<1.8 else "duz"
    A=kisi(c,345,ZEMIN-12,.84,look=.7,mood=m,sac=sacsekil("?","!",max(0,v)),t=t,kollar=((-24,-6),(24,6)) if t<1.75 else ((-24,-6),(50,165)))
    u=git(t,.9,.4,0,1);w=7*math.sin(t*14)*u   # kel kafasini sivazlar
    dost(c,735,ZEMIN-12,.84,look=-.6,t=t,mood="mutlu",kollar=((-24,-6),ara((24,6),(96,196+w),u)),kirp=t%1.9<.1)
    b=(566,596);g=git(t,.02,.25,.3,1)
    for i,(x,y) in enumerate(((412,690),(440,662))):c.daire(x,y,9+5*i,6,KREM)
    c.daire(*b,112*g,8,(232,216,184))
    if g>.9:
        r=50;n=max(0,min(10,10-int((t-.75)/.085))) if t>.75 else 10;cy=b[1]+20
        lule(c,b[0],cy,r,c.ink,n,t)
        for i in range(10-n):   # dokulen luleler
            x=b[0]+LULE[9-i][0]*r;q=t-.75-.085*(i+1);y=cy-LULE[9-i][1]*r+420*q*q
            if q>=0 and math.hypot(x-b[0],y-b[1])<88:c.daire(x,y,r*.4*max(.2,1-q),0,c.ink)
        c.daire(b[0],cy,r,8,KREM)
        for q in(-1,1):c.daire(b[0]+q*17,cy-2,6,0,c.ink)
        c.egri((b[0]-16,cy+20),(b[0],cy+36),(b[0]+16,cy+20),6)
        if t>1.7:gozluk(c,(b[0],cy-60*(1-git(t,1.7,.25,0,1))),r,0,w=6)
def sandalye(c,x,e):
    """e: 1 saga bakan"""
    c.line([(x-e*66,1010),(x-e*78,815)],13,GRI);c.line([(x-e*66,1010),(x+e*56,1010)],22,GRI)
    for d in(-60,48):c.line([(x+e*d,1016),(x+e*(d+(-6 if d<0 else 6)),ZEMIN-4)],12,GRI)
def cay(c,x,y=938,dol=1):
    c.poly([(x-15,y-50),(x+15,y-50),(x+10,y-26),(x+16,y-4),(x-16,y-4),(x-10,y-26)],MERCAN if dol else KREM,6);c.line([(x-24,y+1),(x+24,y+1)],7)
def patates(c,x,n,y=938):
    for i in range(n):
        a=(-40+80*i/max(1,6));s=(x+(-34+68*i/6),y-8);c.line([s,pt(s,180-a*.6,44+8*(i%2))],13,KOYU);c.line([s,pt(s,180-a*.6,44+8*(i%2))],8,HARDAL)
    c.poly([(x-56,y-16),(x+56,y-16),(x+36,y+4),(x-36,y+4)],KREM,7)
def cafe(c):
    c.line([(140,505),(940,505)],6,GRI)
    for i in range(9):
        x=180+i*90;c.poly([(x-26,508),(x+26,508),(x,552)],(MERCAN,HARDAL,GRI)[i%3],0)
    c.zemin()
def masa(c):
    c.line([(540,955),(540,ZEMIN-8)],16);c.line([(486,ZEMIN-6),(594,ZEMIN-6)],14);c.line([(425,950),(655,950)],18)
BA=((82,4),(70,-2));BB=((-82,-4),(-70,2))
def s3(c,t):
    cafe(c);sandalye(c,325,1);sandalye(c,755,-1)
    u=git(t,.25,.5,0,1);r=git(t,1.0,.25,0,1);w=10*math.sin((t-1)*16)*r*(t<2.0)
    # golge mercekle arkadasi inceler
    gx=540+14*math.sin(t*2.2)
    sek=(390+80*u,930-62*u)
    dost(c,755,1091,.9,look=-.55-.3*r,t=t,otur=True,bacak=BB,kollar=((-30-32*r,-60-95*r+w),(20,-20)),mood="duz" if t>.9 else "mutlu")
    lx,ly=git(t,.9,.7,612,664)+10*math.sin(t*3),786+12*math.sin(t*4)
    kisi(c,gx,ZEMIN-12,.8,golge=True,look=.9,sac="?",sal=.1*math.sin(t*3),t=t,kollar=((-24,-6),kol(gx,ZEMIN-12,.8,(lx-34,ly+78),1)),kirp=t%2<.1)
    A=kisi(c,325,1091,.9,look=.7,t=t*.7,otur=True,bacak=BA,mood="mutlu" if t<1.1 else "duz",sac="?",kollar=((24,50),kol(325,1091,.9,sek,1,True)),kirp=t%2.3<.1)
    c.line([(lx-14,ly+32),(lx-36,ly+84)],13,KOYU);c.daire(lx,ly,36,8,None,KOYU)
    c.egri((lx-20,ly-6),(lx-15,ly-19),(lx-2,ly-22),5,KREM)
    masa(c);cay(c,625);cay(c,545)
    x,y=A[2][1];c.poly([(x-4,y-32),(x+28,y-32),(x+28,y),(x-4,y)],KREM,7);c.daire(x,y+2,12,0,KOYU)
def yildiz(c,t,mx=760,my=560):
    r=random.Random(11)
    for i in range(24):c.daire(r.uniform(110,970),r.uniform(420,760),3+1.5*math.sin(t*2+i),0,KREM)
    c.daire(mx,my,42,0,HARDAL);c.daire(mx-19,my-12,37,0,c.zem)
YENI=lambda i:HARDAL
def gemi(c,x,y,o=1,yeni=(),a=0,t=0,bos=()):
    """x,y: guverte ortasi; 3 sira x 4 tahta. yeni: degismis tahtalar"""
    m=(x,y);P=lambda u,v:don((x+u*o,y+v*o),m,a)
    c.line([P(0,0),P(0,-330)],15*o,KREM)
    s=14*math.sin(t*2.4)
    yel=[P(-150,-292),P(150,-292),P(138+s,-200),P(150,-96),P(0,-84+s*.5),P(-150,-96),P(-138+s,-200)];c.poly(yel,KREM,8*o,KOYU)
    for k in(-90,0,90):c.line([P(k,-284),P(k+s*.6,-196),P(k,-98)],5*o,GRI)
    c.line([P(-166,-296),P(166,-296)],14*o,GRI)
    F=[P(0,-330)[0:2]];b=P(0,-326);_serit(c,[(b[0]+6*i*o,b[1]+7*math.sin(i*.55-t*7)*i/14) for i in range(15)],20*o,MERCAN)
    # bas ve kic kivrimi
    c.egri(P(-232,10),P(-292,-30),P(-262,-96),22*o,GRI);c.egri(P(232,10),P(288,-20),P(276,-70),22*o,GRI)
    G=[(-250,250),(-226,226),(-188,188),(-128,128)]
    for j in range(3):
        for k in range(4):
            n=j*4+k
            l0,r0=G[j];l1,r1=G[j+1];f=lambda l,r,q:l+(r-l)*q/4
            q=[P(f(l0,r0,k),44*j),P(f(l0,r0,k+1),44*j),P(f(l1,r1,k+1),44*j+44),P(f(l1,r1,k),44*j+44)]
            if n in bos:c.poly(q,KOYU,7*o,KOYU)
            else:
                c.poly(q,HARDAL if n in yeni else GRI,7*o,KOYU)
                w0=P(f(l0,r0,k)+(r0-l0)/4*.3,44*j+22);w1=P(f(l0,r0,k)+(r0-l0)/4*.66,44*j+22)
                if n not in yeni:c.line([w0,w1],4*o,KOYU)
def tahta_yeri(x,y,o,n):
    j,k=n//4,n%4;h=(238,207,158)[j];return(x-h*o+(k+.5)*h*o/2,y+(44*j+22)*o)
def dalga(c,y,t,f,col,g=10):
    P=[(x,y+g*math.sin(x/52+t*2.6+f)) for x in range(60,1030,20)];c.d.polygon([(a*S,b*S) for a,b in P+[(1030,1330),(60,1330)]],fill=col);c.line(P,7,KREM if f==0 else GRI)
def k1(c,t):
    yildiz(c,t);x=git(t,-1.4,5.6,330,690)
    dalga(c,985,t,1.7,(24,72,70));gemi(c,x,900+9*math.sin(t*2.6),.92,a=3.2*math.sin(t*2.1),t=t);dalga(c,1012,t,0,(24,72,70))
def iskele(c,x):
    for d in(-120,120):c.line([(x+d,1040),(x+d*1.25,ZEMIN)],15,GRI)
def usta(c,x,t,o=.6,look=.7,vur=0,**k):
    A=kisi(c,x,ZEMIN-10,o,atki=False,sac=[],look=look,t=t,**k);b=A[0];r=98*o;L=b[0]+look*r*.2
    c.poly([(b[0]-r*.72,b[1]+r*.3),(L-r*.22,b[1]+r*.36),(L+r*.22,b[1]+r*.36),(b[0]+r*.78,b[1]+r*.28),(b[0]+r*.5,b[1]+r*1.05),(L,b[1]+r*1.5),(b[0]-r*.45,b[1]+r*1.05)],GRI,6)
    c.egri((L-r*.16,b[1]+r*.62),(L,b[1]+r*.74),(L+r*.16,b[1]+r*.62),6,KOYU);return A
SIRA=[1,6,8,3,10,4,7,0,9,2,5,11]
def k2(c,t):
    yildiz(c,t,800,570);c.zemin();X,Y,O=622,905,.9;iskele(c,X)
    b=.2;d=.19;yeni=[n for i,n in enumerate(SIRA) if t>b+i*d+.16];bos=[n for i,n in enumerate(SIRA) if b+i*d<t<=b+i*d+.16]
    gemi(c,X,Y,O,yeni,0,t,bos)
    for i,n in enumerate(SIRA):
        q=t-b-i*d
        if 0<q<.9:
            x,y=tahta_yeri(X,Y,O,n);x+=(-1)**i*120*q;y=min(ZEMIN-10,y-150*q+900*q*q);e=pt((x,y),70+300*q*(-1)**i,38)
            if y<ZEMIN-12:c.line([(2*x-e[0],2*y-e[1]),e],24,KOYU);c.line([(2*x-e[0],2*y-e[1]),e],13,GRI)
    v=abs(math.sin(t*math.pi/.38));h=(88+14*v,92+30*v)
    A=usta(c,258,t,.74,kollar=((-24,-6),h),mood="duz")
    p=A[2][1];g=pt(p,112+52*v,58);c.line([p,g],11,GRI);ax=112+52*v+90;c.line([pt(g,ax,24),pt(g,ax,-24)],26,KREM)
def balon(c,x,y,s,u,uc,en):
    if u<.08:return
    e=en/2*u;h=42*u
    c.poly([(x-16,y+h-10),(x+(uc[0]-x)*.8,y+h+(uc[1]-y-h)*u),(x+22,y+h-10)],KREM,7,KOYU)
    c.d.rounded_rectangle([(x-e)*S,(y-h)*S,(x+e)*S,(y+h)*S],radius=int(34*u*S),fill=KREM,outline=KOYU,width=7*S)
    c.line([(x-10,y+h-4),(x+16,y+h-4)],9,KREM);c.yazi(x,y-2,s,42*u,KOYU,"s")
def k3(c,t):
    yildiz(c,t,540,470);c.zemin();iskele(c,540);gemi(c,540,930,.82,range(12),0,t)
    z=14*math.sin(t*13)
    a=git(t,.2,.22,0,1);b=git(t,.95,.22,0,1);A_=t<.95 or 1.75<t<2.3
    usta(c,255,t,.72,.8,mood="duz",kollar=((-24,-6),(70+(z if A_ else 0),135+(z if A_ else 0))))
    usta(c,825,t+1,.72,-.8,mood="saskin" if t<.95 else "duz",kollar=((-70-(0 if A_ else z),-135-(0 if A_ else z)),(24,6)))
    balon(c,300,645,"Aynı!",a*(1+.12*max(0,math.sin((t-1.75)*9))*(1.75<t<2.1)),(272,735),172)
    balon(c,780,645,"Değil!",b*(1+.12*max(0,math.sin((t-2.3)*9))*(2.3<t<2.65)),(810,735),182)
def s7(c,t):
    cafe(c);sandalye(c,325,1);sandalye(c,755,-1)
    g=t>1.45;L=git(t,1.5,.3,0,1)
    gx=540;kisi(c,gx,ZEMIN-12-26*abs(math.sin(t*9))*L,.8,golge=True,look=.8-.8*L,sac=sacsekil("?","helezon",L),t=t,ruzgar=.3*L,kollar=((-24-90*L,-6-140*L+14*math.sin(t*18)*L),(24+90*L,6+140*L-14*math.sin(t*18)*L)),kirp=L>.5)
    # el: bekle -> tabaga -> agza
    u=git(t,.25,.5,0,1);w=git(t,.95,.45,0,1);dx=755-30*(u-w)
    bas=(dx,1091-.9*(96+126)-98*.9*.93);ag=(bas[0]-30,bas[1]+56);tab=(598,896);bek=(690,930)
    h=ara(bek,tab,u) if w<=0 else ara(tab,(ag[0]-22,ag[1]+22),w)
    A=dost(c,dx,1091,.9,look=(.7 if t<1.0 else git(t,1.45,.3,.1,-.6)),t=t,otur=True,bacak=BB,mood="duz" if t<1.45 else "mutlu",kollar=((20,-20),kol(dx,1091,.9,h,-1,True)))
    v=ease((t-.8)/.12)-ease((t-1.45)/.25)
    ry=-22*max(0,math.sin((t-.8)/.3*math.pi)) if .8<t<1.1 else 0
    kisi(c,325,1091+ry,.9,look=.7,t=t,otur=True,bacak=BA,mood="saskin" if .8<t<1.5 else "duz" if t<.8 else "mutlu",sac=sacsekil("?","!",max(0,v)) if t<1.5 else sacsekil("?","helezon",L),sal=.12*math.sin(t*10)*L,
      kollar=(ara((-30,20),(-80,-150),max(0,v)),ara((30,62),(62,150),max(0,v))))
    masa(c);cay(c,638);patates(c,548,7 if t<.9 else 6)
    hx,hy=A[2][1]
    if .8<t<1.75:
        k=40*(1-.55*git(t,1.4,.35,0,1));p=(hx-6,hy+12);e=pt(p,205 if t<.95 else 160,k+10);c.line([p,e],13,KOYU);c.line([p,e],8,HARDAL)
    c.daire(hx,hy,12,0,KOYU)
def s8(c,t):
    c.daire(540,500,46,0,HARDAL);c.zemin()
    sw=.1*math.sin(t*5);T=.78;q=t/T;n=int(q);f=q-n;sag=n%2==0
    ax,bx=226+6*math.sin(t*4),850
    x=(ax+45)+(bx-ax-90)*(f if sag else 1-f);y=1060-4*470*f*(1-f)
    c.daire(x,y,24,7,KREM);c.daire(x,y,8,0,MERCAN)
    def cocuk(x,e,vur):   # golgeler hala cocuk
        b=-e*34+e*96*vur
        return dict(look=e*.9,bacak=((-16,-4),(b if e>0 else 16,b*.8 if e>0 else 4)) if e>0 else ((b,b*.8),(16,4)),kollar=((-70-20*vur,-130),(70+20*vur,130)))
    va=max(0,1-f*3) if sag else max(0,(f-.75)*4);vb=max(0,1-f*3) if not sag else max(0,(f-.75)*4)
    kisi(c,ax,ZEMIN-4-14*va,.46,golge=True,sac="?",t=t,ruzgar=.5,kirp=True,**cocuk(ax,1,va))
    by=ZEMIN-4-14*vb;lule(c,bx,by-.46*(158+126+91),98*.46,(214,200,172),10,t)
    kisi(c,bx,by,.46,golge=True,atki=False,sac=[],t=t,kirp=True,**cocuk(bx,-1,vb))
    z=5*math.sin(t*5)
    dost(c,626+z,ZEMIN-12,.84,look=-.5,t=t,mood="mutlu",kollar=((-100,-82),(30,8)),kirp=t%1.7<.12)
    kisi(c,454+z,ZEMIN-12,.84,look=.5,t=t,mood="mutlu",sac=sacsekil("?","helezon",git(t,.1,.4,0,1)),sal=sw,kollar=((-30,-8),(100,82)),kirp=t%2.1<.12)
B=dict(dusunur="Plutarkhos",baslik="Hiç Değişmemişsin!",kanal="Gölge Etme",sahneler=[
 dict(sure=2.3,yazi="“Aa, hiç değişmemişsin!”",ciz=s1),
 dict(sure=2.7,yazi="Oysa saç gitmiş, gözlük gelmiş.",ciz=s2),
 dict(sure=3.0,yazi="İşi de şehri de değişmiş. Çayı bile şekersiz içiyor.",ciz=s3),
 dict(sure=2.8,gece=True,yazi="Atinalılar Theseus’un gemisini yıllarca saklamış.",ciz=k1),
 dict(sure=2.9,gece=True,yazi="Çürüyen her tahtanın yerine yenisini koymuşlar.",ciz=k2),
 dict(sure=2.8,gece=True,yazi="Filozoflar da tartışmış: Bu hâlâ aynı gemi mi?",ciz=k3),
 dict(sure=3.0,yazi="Derken yine patatesini çalıyor. Evet, bu hâlâ o.",ciz=s7),
 dict(sure=3.6,yazi="Hangi arkadaşını özledin?",son="Ona gönder, bu hafta buluşun.",ciz=s8)],
 efekt=[(.15,"adim"),(.4,"adim"),(.75,"pop"),(3.1,"dik"),(3.3,"dik"),(3.5,"dik"),(4.0,"pop"),(5.9,"pop"),(8.1,"adim")]+[(11.05+.38*i,"dik") for i in range(6)]+[(14.0,"pop"),(14.75,"pop"),(17.4,"pop"),(18.0,"cin"),(19.5,"adim"),(20.3,"adim"),(21.05,"adim"),(21.85,"adim")])
if __name__=="__main__":
    if sys.argv[1]=="on":onizle(B,[(0,0),(0,.4),(0,1.6),(1,.6),(1,1.3),(1,2.4),(2,.6),(2,2)],"cikti/on.png");onizle(B,[(3,1),(4,.5),(4,1.8),(5,1.5),(6,.8),(6,1.3),(6,2.3),(7,1.6)],"cikti/on2.png")
    else:uret(B,sys.argv[2])
