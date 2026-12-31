import sys,math,random
from motor import *
from karakter import *
GOLGE=(214,200,172)
def don(x,y,a,q):
    s,k=math.sin(math.radians(a)),math.cos(math.radians(a));return [(x+u*k-v*s,y+u*s+v*k) for u,v in q]
def kar(a,b,u):return tuple(int(a[i]+(b[i]-a[i])*u) for i in range(3))
def kolik(x,y,o,h,yon=1,otur=False):
    """omuzdan h noktasina uzanan kolun acilari"""
    p=(x,y-(200 if otur else 262)*o);dx,dy=h[0]-p[0],h[1]-p[1];a,b=72*o,70*o;L=max(6,min(a+b-.5,math.hypot(dx,dy)))
    w=math.degrees(math.atan2(dx,dy));c1=max(-1,min(1,(a*a+L*L-b*b)/(2*a*L)));c2=max(-1,min(1,(b*b+L*L-a*a)/(2*b*L)))
    return w+yon*math.degrees(math.acos(c1)),w-yon*math.degrees(math.acos(c2))
def yuru(t,h=10,g=20):
    w=g*math.sin(t*h);return ((-6-w,-4-w*.5-8*(w>0)),(6+w,4+w*.5-8*(w<0)))
def hediye(c,x,y,w=104,h=84,a=0,col=HARDAL,ser=MERCAN):
    """x,y: kutunun ortasi"""
    q=lambda P:don(x,y,a,P);k=KOYU
    c.poly(q([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]),col,8,k)
    c.poly(q([(-9,-h/2),(9,-h/2),(9,h/2),(-9,h/2)]),ser,0)
    c.poly(q([(-w/2-6,-h/2-8),(w/2+6,-h/2-8),(w/2+6,-h/2+14),(-w/2-6,-h/2+14)]),col,8,k)
    for e in(-1,1):
        p=q([(0,-h/2-10),(e*20,-h/2-50),(e*42,-h/2-26)]);c.poly(p,ser,6,k)
    p=q([(0,-h/2-12)])[0];c.daire(*p,9,0,k)
def gunes(c,x,y,t,r=44):
    for i in range(12):
        a=i*30+t*14;c.line([pt((x,y),a,r+15),pt((x,y),a,r+29+4*math.sin(t*4+i*2))],8,HARDAL)
    c.daire(x,y,r,0,HARDAL)
def golgelik(c,gx,gy,tx,ty):
    """gunesle arada duranin solundaki golge"""
    e=(ty-gy)/(tx-gx);y0=ty+e*(0-tx)
    if y0<ZEMIN:c.poly([(tx,ty),(0,y0),(0,ZEMIN),(tx,ZEMIN)],GOLGE,0)
    else:c.poly([(tx,ty),(tx-(ZEMIN-ty)/-e,ZEMIN),(tx,ZEMIN)],GOLGE,0)
def balon(c,x,y,s,u,uc,en):
    if u<.08:return
    e=en/2*u;h=44*u
    c.poly([(x-16+(uc[0]-x)*.25,y+h-10),(x+(uc[0]-x)*.6,y+h+(uc[1]-y-h)*u),(x+22+(uc[0]-x)*.25,y+h-10)],KREM,7,KOYU)
    c.d.rounded_rectangle([(x-e)*S,(y-h)*S,(x+e)*S,(y+h)*S],radius=int(34*u*S),fill=KREM,outline=KOYU,width=7*S)
    c.line([(x-12+(uc[0]-x)*.25,y+h-4),(x+18+(uc[0]-x)*.25,y+h-4)],9,KREM)
    c.yazi(x,y-2,s,38*u,KOYU,"s")
def koltuk(c,x):
    c.poly([(x-112,800),(x-62,800),(x-62,1010),(x-112,1010)],GRI,9)
    c.poly([(x-112,1004),(x+88,1004),(x+88,1056),(x-112,1056)],GRI,9)
    for d in(-92,68):c.line([(x+d,1060),(x+d,ZEMIN-4)],13)
def s1(c,t):
    c.zemin();Y=ZEMIN-12
    w=math.sin(t*6.2);bx=437+24*w;by=874-5*abs(w)
    zi=26*abs(math.sin(t*7))
    u=9*math.sin(t*20)
    kisi(c,800,Y-zi,.8,golge=True,look=-.8,kollar=((-88+u,-100+u),(-72-u,-104-u)),bacak=((-14,-4),(14,4)) if zi<9 else ((-34,14),(34,-14)),sac="helezon",sal=-.15,t=t,ruzgar=.3)
    kisi(c,270+10*w,Y,.8,atki=False,sac="dalga",mood="mutlu",look=.7,kollar=(kolik(270+10*w,Y,.8,(bx-46,by+30),1),kolik(270+10*w,Y,.8,(bx-54,by+6),1)),t=t)
    v=ease((t-.1)/.2)-ease((t-1.1)/.3)
    kisi(c,622+10*w,Y,.8,mood="saskin" if t<.9 else "duz",look=-.75+.22*math.sin(t*15)*(t>.9),sac=sacsekil("?","!",max(0,v)),kollar=(kolik(622+10*w,Y,.8,(bx+54,by+4),-1),kolik(622+10*w,Y,.8,(bx+48,by+30),-1)),t=t,ruzgar=.25)
    hediye(c,bx,by,a=4*w)
    for e in(-1,1):c.daire(bx+e*56,by+8,11,0,KOYU)
def s2(c,t):
    c.zemin();Y=ZEMIN-12
    c.poly([(640,960),(860,960),(860,984),(640,984)],GRI,9)
    for x in(664,836):c.line([(x,988),(x,ZEMIN-4)],12)
    band=ease((t-1.75)/.18)
    tik=max(0,math.sin((t-.2)*11))*(.2<t<1.55);sar_=6*math.sin(t*34)*(tik>.2)
    fx,fy=535,800
    v=ease((t-.75)/.12)-ease((t-1.35)/.25);m="saskin" if .75<t<1.4 else "mutlu" if t>1.75 else "duz"
    kisi(c,345,Y,.9,mood=m,look=.8,sac=sacsekil("?","!",max(0,v)) if t<1.7 else sacsekil("?","helezon",ease((t-1.75)/.3)),kollar=(kolik(345,Y,.9,(fx-50,fy+76),1),kolik(345,Y,.9,(fx-52,fy+20-26*tik),1)),t=t)
    P=lambda q:don(fx+sar_,fy,7+sar_*.6,q)
    c.poly(P([(-56,-108),(56,-108),(56,108),(-56,108)]),KOYU,14,KOYU)
    c.poly(P([(-44,-90),(44,-90),(44,82),(-44,82)]),GRI,0)
    p=P([(18,-52)])[0]
    for a,l in((20,60),(75,30),(-30,96),(-75,62),(-120,60),(160,38),(110,28)):
        e=pt(p,a,l*.55);c.line([p,e,pt(e,a+22,l*.45)],4,KOYU)
    for i,(t0,u0,v0,vx) in enumerate(((.45,56,-84,150),(.85,56,40,120),(1.2,10,108,60))):
        z=t-t0
        if z<0:x,y=P([(u0,v0)])[0];a=7
        else:
            x0,y0=P([(u0,v0)])[0];x=x0+vx*min(z,.62)*1.05;yer=944 if x>640 else ZEMIN-27;y=min(yer,y0-150*z+1500*z*z*.8);a=360*min(z,.5)
        if i==0:c.poly(don(x,y,a,[(-18,-14),(16,-18),(18,16),(-12,18)]),KOYU,7,HARDAL if z>0 else KOYU)
        elif i==1:c.poly(don(x,y,a,[(-8,-24),(8,-24),(8,24),(-8,24)]),MERCAN,7)
        elif z>0:c.poly(don(x,y,a,[(-30,-18),(30,-18),(30,18),(-30,18)]),GRI,7)
    if band>.05:
        for q in(((-68,-66),(68,-22)),((-68,58),(68,20))):
            a,b=P(q);b=(a[0]+(b[0]-a[0])*band,a[1]+(b[1]-a[1])*band);c.line([a,b],24,KOYU);c.line([a,b],15,HARDAL)
def terlik(c,x,y,a,ac,o=1,t=0,lastik=0):
    """u: burun yonu, v: taban yonu"""
    q=lambda P:don(x,y,a,[(u*o,v*o) for u,v in P])
    def tab(u,v):   # acilan taban
        if u<=4:return(u,v)
        r=math.radians(ac);return(4+(u-4)*math.cos(r)-(v-34)*math.sin(r),34+(u-4)*math.sin(r)+(v-34)*math.cos(r))
    if ac>6:
        for u,v,rr in((92,-8,13),(86,11,10),(76,24,8)):
            p=q([(u+3*math.sin(t*11+v),v)])[0];c.line([q([(40,v)])[0],p],rr*2*o,KOYU);c.line([q([(40,v)])[0],p],rr*2*o-12,KREM)
    s=q([tab(*p) for p in((-74,34),(4,34),(50,34),(96,30))]);c.line(s,24*o,KOYU);c.line(s,10*o,GRI)
    c.poly(q([(-30,20),(74,20),(84,2),(66,-26),(20,-52),(-22,-50)]),MERCAN,8)
    c.poly(q([(4,-34),(36,-28),(32,0),(0,-4)]),HARDAL,6)
    for u,v in((10,-38),(24,-34),(38,-22),(12,2),(26,4)):
        p,r=q([(u-3,v-6),(u+3,v+6)]);c.line([p,r],4)
    if lastik>.05:
        for u in(34,48):
            a1,b1=q([(u,-46*lastik),(u,48*lastik)]);c.line([a1,b1],9,HARDAL)
def s3(c,t):
    c.zemin();X=350;koltuk(c,X)
    cap=t>1.75
    ac=0 if cap else 14+24*abs(math.sin(t*7.5))
    v=ease((t-1.72)/.1)-ease((t-2.0)/.2);sil=10*math.sin(t*34)*(1.72<t<2.0)
    B=((94,102),(70,0))
    u=git(t,1.2,.35,0,1)
    fx,fy=X+178+sil,962
    el=(fx-52,fy-60) if t<1.72 else (fx-70,fy-96)
    yon=kolik(X,1091,.95,(X+62+58*u,905-22*u),1,True)
    kisi(c,X,1091,.95,otur=True,bacak=B,kollar=((26,60),yon),mood="duz" if t<1.75 else "mutlu",look=.75,sac=sacsekil("?","helezon",ease((t-1.8)/.3)),sal=.12*max(0,v),t=t*.6)
    terlik(c,fx+62,fy+10,-78,ac,1.5,t,1 if cap else 0)
    if .1<t<1.65:   # terlik konusuyor gibi
        for i in range(3):
            a=78+i*24;p=(fx+130,fy-110);c.line([pt(p,a+30,48+5*math.sin(t*15)),pt(p,a+30,72+7*math.sin(t*15))],7,HARDAL)
    if cap and t<2.05:
        for a in(60,100,140,180):r=(t-1.75)*170;c.line([pt((fx+72,fy-20),a,96+r),pt((fx+72,fy-20),a,116+r)],7,KOYU)
def s4(c,t):
    c.zemin();Y=ZEMIN-12
    x0,x1,y0=480,820,560
    c.poly([(x0,y0),(x1,y0),(x1,ZEMIN-16),(x0,ZEMIN-16)],KOYU,10,KOYU)
    c.line([(x0,716),(x1,716)],12,GRI)
    hediye(c,562,672,92,64,0,KREM,HARDAL);hediye(c,710,668,120,72,0,GRI,MERCAN)
    ac=git(t,.35,.4,0,1);k=t>1.0
    s_=6*math.sin(t*5)
    if ac>.05:
        zp=10*max(0,math.sin((t-.85)/.25*math.pi))*(.85<t<1.1)
        gx=650;gy=ZEMIN-32-zp;
        kisi(c,gx,gy,.56,golge=True,look=-.5+s_*.03,sac=sacsekil("helezon","!",ease((t-.85)/.12)-ease((t-1.4)/.3)),kollar=(kolik(gx,gy,.56,(gx-54,gy-108),-1),kolik(gx,gy,.56,(gx+54,gy-108),1)),kirp=t>1.6,sal=.1*math.sin(t*5),t=t)
        hediye(c,gx+s_*.6,gy-104,96,70,s_*.7)
        for e in(-1,1):c.daire(gx+e*50+s_*.6,gy-100,10,0,GOLGE)
    # kapaklar
    for e,a,b in((1,x0,(x0+x1)/2),(-1,x1,(x0+x1)/2)):
        w=(b-a)*math.cos(ac*math.radians(104));d=26*math.sin(ac*math.pi/2)
        c.poly([(a,y0),(a+w,y0-d*(ac>0)*.6),(a+w,ZEMIN-16+d*.3),(a,ZEMIN-16)],HARDAL,9,KOYU)
        c.daire(a+w*.82,850,8,0,KOYU)
    c.poly([(x0-16,y0-24),(x1+16,y0-24),(x1+16,y0),(x0-16,y0)],HARDAL,9,KOYU)
    for x in(x0+24,x1-24):c.line([(x,ZEMIN-14),(x,ZEMIN-3)],16)
    v=ease((t-.85)/.12)-ease((t-1.35)/.25)
    h=(430+16*(ac<.3),850) if t<.5 else (400-28*ac,852)
    hh=(368,842+6*math.sin(t*6)) # kalbinin ustunde
    L=git(t,1.25,.3,0,1);el=(h[0]+(334-h[0])*L,h[1]+(888-h[1])*L)
    kisi(c,320,Y,.86,mood="duz" if t<.85 else "saskin" if t<1.4 else "mutlu",look=.8,sac=sacsekil("?","!",max(0,v)) if t<1.4 else sacsekil("?","helezon",ease((t-1.4)/.35)),kollar=((-24,-6),kolik(320,Y,.86,el,1)),t=t)
def sakal(c,b,o,look,ag="duz"):
    x,y=b;L=x+look*98*o*.24;P=[(x-86,y+16),(x-52,y+46),(L-26,y+36),(L+4,y+32),(L+34,y+36),(x+64,y+44),(x+90,y+14),(x+78,y+92),(x+36,y+144),(x+4,y+160),(x-28,y+144),(x-70,y+90)]
    c.poly([(x+(p-x)*o,y+(q-y)*o) for p,q in P],GRI,8)
    if ag=="mutlu":c.egri((L-20*o,y+54*o),(L+3,y+80*o),(L+26*o,y+54*o),7,KOYU)
    else:c.line([(L-15*o,y+62*o),(L+19*o,y+60*o)],7,KOYU)
def s5(c,t):
    gx,gy=722,572
    ad=ease((t-2.05)/.6);X=600+262*ad;Y=ZEMIN-12;o=.88
    ac=ease((t-2.08)/.27)
    if X-10<gx-12:golgelik(c,gx,gy,X-10,690)
    gunes(c,gx,gy,t)
    c.zemin()
    ze=c.zem;c.zem=kar(GOLGE,KREM,ac)
    # kup
    def el(x,y,a,b,ic,w=9):c.d.ellipse([(x-a)*S,(y-b)*S,(x+a)*S,(y+b)*S],fill=ic,outline=KOYU,width=w*S)
    c.daire(168,985,30,9,MERCAN);el(265,985,128,122,MERCAN);c.egri((205,880),(172,985),(205,1090),6,KOYU);el(345,985,44,100,MERCAN);el(350,985,30,78,KOYU)
    D=425;dy=ZEMIN+62;w=16*math.sin(t*13)
    if t<1.05:K=((-150,-60),(26,60));lk=.3;m="duz"
    elif t<2.5:K=((-24,-20),(88+w,112+w*1.6));lk=.7;m="duz"
    else:K=((-34,-10),(38,62));lk=.45;m="mutlu"
    A=kisi(c,D,dy,.8,otur=True,atki=False,sac=[],bacak=((78,84),(70,88)),kollar=K,mood=m,look=lk,kirp=t<.35 or t>2.5)
    sakal(c,A[0],.8,lk,m)
    c.zem=ze
    yur=2.05<t<2.65;v=ease((t-1.35)/.12)
    # pelerin
    r=8*math.sin(t*4);om=(X,Y-284*o)
    c.poly([(om[0]-34,om[1]),(om[0]+34,om[1]),(om[0]+92+r+30*yur,Y-34),(om[0]+20+r,Y-20),(om[0]-46+r*.5,Y-34)],MERCAN,9)
    B=kisi(c,X,Y-(8*abs(math.sin(t*14)) if yur else 0),o,atki=False,sac=[],mood="duz" if t<1.35 else "saskin",look=-.7,bacak=yuru(t,14,16) if yur else ((-14,-4),(14,4)),kollar=((-30-10*v,-30-30*(t<1.35)-10*v),(30,-40)))
    x,y=B[0];y-=98*o*.80
    c.poly([(x-56,y+10),(x-64,y-52),(x-30,y-22),(x,y-62),(x+30,y-22),(x+64,y-52),(x+56,y+10)],HARDAL,8)
    b=git(t,.2,.25,0,1)-git(t,1.85,.2,0,1)
    balon(c,385,590,"Bir isteğin var mı?",b,(540,715),390)
def bank(c,x0,x1):
    for x in(x0+40,x1-40):c.line([(x,860),(x,ZEMIN-4)],13)
    for y in(880,940):c.poly([(x0,y-20),(x1,y-20),(x1,y+18),(x0,y+18)],GRI,8)
def bankon(c,x0,x1):
    c.poly([(x0-10,1012),(x1+10,1012),(x1+10,1036),(x0-10,1036)],GRI,8)
    for x in(x0+20,x1-20):c.line([(x,1042),(x,ZEMIN-4)],13)
OT=((82,4),(72,-2))
def s6(c,t):
    c.zemin();bank(c,215,640);bankon(c,215,640)
    p=abs(math.sin(t*8));k=ease((t-.9)/.25)
    kisi(c,300,1088,.82,golge=True,otur=True,look=.7,bacak=OT,mood="mutlu",kollar=((-105-12*math.sin(t*9),-152-22*math.sin(t*9)),(30,46)),sac="helezon",sal=.12*math.sin(t*9),t=t)
    el=(585,1002-52*p)
    kisi(c,480,1088,.86,otur=True,look=.75,bacak=OT,mood="mutlu" if t>.8 else "duz",kollar=((-30,20),kolik(480,1088,.86,el,1,True)),sac=sacsekil("?","helezon",ease((t-.8)/.3)),t=t)
    if p<.3:
        for a in(110,150):c.line([pt((606,1000),a,16),pt((606,1000),a,32)],6,HARDAL)
    X=git(t,-.3,1.0,960,800);yur=t<.62;Y=ZEMIN-12-(7*abs(math.sin(t*11)) if yur else 0)
    d=git(t,1.35,.4,0,1);by=Y-205*.86+20+(ZEMIN-46-(Y-205*.86+20))*d*d
    bx=X-62+10*d
    h=(bx+30,Y-190) if d<=0 else (X-46-20*math.sin(t*5)*0,Y-130)
    kisi(c,X,Y,.84,atki=False,sac="dalga",look=-.7,mood="saskin" if .8<t<1.45 else "mutlu" if t>=1.45 else "duz",bacak=yuru(t,11,18) if yur else ((-14,-4),(14,4)),kollar=(kolik(X,Y,.84,(bx-52,Y-140),-1),kolik(X,Y,.84,(bx+50,Y-140),1)) if d<.05 else ((-30,-10),(26,8)),t=t)
    hediye(c,bx,by,a=0)
def s7(c,t):
    gx,gy=835,640;Y=ZEMIN-12;o=.86
    q=ease((t-1.85)/.7);X=690-385*q
    ac=ease((t-2.0)/.35)
    if q<.62:golgelik(c,gx,gy,X-6,700)
    gunes(c,gx,gy,t);c.zemin();bank(c,215,690);bankon(c,215,690)
    hediye(c,800,ZEMIN-46)
    ot=t>2.55
    def ark():
        if ot:kisi(c,305,1088,.84,atki=False,sac="dalga",otur=True,look=.6,mood="mutlu",bacak=OT,kollar=((-24,14),(26,40)),kirp=t%1.7<.1,sal=0,t=t)
        else:
            yur=1.85<t;z=60*math.sin(max(0,min(1,(t-1.85)/.7))*math.pi)
            kisi(c,X,Y-z*.55,o,atki=False,sac="dalga",look=-.7,mood="saskin" if 1.0<t else "mutlu",bacak=yuru(t,13,20) if yur else ((-14,-4),(14,4)),kollar=((-24,-6),(24,6)),t=t)
    if t>1.85:ark()
    ze=c.zem;c.zem=kar(GOLGE,KREM,ac);w=15*math.sin(t*14)
    kisi(c,505,1088,o,otur=True,look=.7 if t<2 else .45,bacak=OT,mood="duz" if t<2.2 else "mutlu",kirp=t>2.65,sac=sacsekil("?","helezon",ease((t-2.25)/.35)),sal=.08*math.sin(t*3)*(t>2),kollar=((-24,14),(-60-w,-112-w*1.5)) if .75<t<2.05 else ((-24,14),(26,40)),t=t)
    c.zem=ze
    if t<=1.85:ark()
    b=git(t,.3,.25,0,1)-git(t,1.8,.2,0,1);balon(c,462,556,"Kay da güneş gelsin.",b,(392,705),440)
B=dict(dusunur="Diyojen",baslik="Hiç Gerek Yok",kanal="Gölge Etme",sahneler=[
 dict(sure=2.5,yazi="“Hediye mi? Hiç gerek yok!”",ciz=s1),
 dict(sure=2.7,yazi="Telefonunun ekranı paramparça. “İdare ediyor.”",ciz=s2),
 dict(sure=2.9,yazi="Terliğinin ağzı iyice açılmış. “Daha yeni bunlar.”",ciz=s3),
 dict(sure=3.0,yazi="Geçen yılki hediyen hâlâ kutusunda. “Kıyamadım.”",ciz=s4),
 dict(sure=3.9,yazi="Diyojen de koca İskender’den tek şey istemiş: Gölge etmesin.",ciz=s5),
 dict(sure=2.9,yazi="Onun da senden tek istediği, gelip yanında oturman.",ciz=s6),
 dict(sure=4.2,yazi="“Hiç gerek yok” diyen kim?",son="Ona gönder, sonra yanına uğra.",ciz=s7)],
 efekt=[(.25,"pop"),(1.0,"adim"),(1.9,"adim"),(3.4,"dik"),(3.8,"dik"),(4.15,"dik"),(4.35,"pop"),(5.6,"adim"),(6.1,"adim"),(6.95,"dik"),(8.55,"adim"),(8.95,"pop"),(11.35,"pop"),(13.25,"adim"),(13.6,"cin"),(15.2,"adim"),(15.6,"adim"),(16.75,"adim"),(18.1,"pop"),(19.75,"adim"),(20.2,"cin")])
if __name__=="__main__":
    if sys.argv[1]=="on":
        onizle(B,[(0,.05),(0,.5),(0,1.3),(0,2.1),(1,.4),(1,1.1),(1,1.6),(1,2.3)],"cikti/on1.png")
        onizle(B,[(2,.6),(2,1.5),(2,1.85),(2,2.4),(3,.25),(3,.9),(3,1.3),(3,2.4)],"cikti/on2.png")
        onizle(B,[(4,.6),(4,1.6),(4,2.4),(4,3.3),(5,.3),(5,1.1),(5,1.6),(5,2.4)],"cikti/on3.png")
        onizle(B,[(4,2.2),(4,2.3),(6,.4),(6,1.1),(6,1.8),(6,2.0),(6,2.2),(6,2.8)],"cikti/on4.png")
    else:uret(B,sys.argv[2])
