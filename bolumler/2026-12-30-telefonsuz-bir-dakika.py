import sys,math
from motor import *
def koltuk(c,x,h=0):
    y=-h
    c.poly([(x-112,800+y),(x-62,800+y),(x-62,1010+y),(x-112,1010+y)],GRI,9)
    c.poly([(x-112,1004+y),(x+88,1004+y),(x+88,1056+y),(x-112,1056+y)],GRI,9)
    for d in(-92,68):c.line([(x+d,1060+y),(x+d,ZEMIN-4+y)],13)
def nota(c,x,y,o=1,col=HARDAL):
    c.daire(x,y,11*o,0,col);c.line([(x+9*o,y),(x+9*o,y-44*o)],6*o,col);c.egri((x+9*o,y-44*o),(x+16*o,y-32*o),(x+27*o,y-28*o),6*o,col)
def telefon(c,x,y,mod="acik",o=1):
    c.poly([(x-32*o,y-54*o),(x+32*o,y-54*o),(x+32*o,y+54*o),(x-32*o,y+54*o)],KOYU,6)
    c.poly([(x-23*o,y-42*o),(x+23*o,y-42*o),(x+23*o,y+40*o),(x-23*o,y+40*o)],HARDAL if mod=="acik" else KOYU,0)
    if mod=="acik":
        for d in(-20,0,20):c.line([(x-11*o,y+d*o),(x+11*o,y+d*o)],5*o,KOYU)
    elif mod=="bos":
        c.poly([(x-17*o,y-11*o),(x+15*o,y-11*o),(x+15*o,y+11*o),(x-17*o,y+11*o)],KOYU,4,KREM);c.line([(x+20*o,y-3*o),(x+20*o,y+3*o)],4*o,KREM);c.line([(x-10*o,y-3*o),(x-10*o,y+3*o)],6*o,MERCAN)
def kus(c,x,y,t,bak=-1,agiz=0):
    y-=abs(math.sin(t*5))*5
    c.poly([(x-bak*30,y-22),(x-bak*78,y-40),(x-bak*70,y-14)],HARDAL,6)
    c.d.ellipse([(x-42)*S,(y-54)*S,(x+42)*S,(y)*S],fill=HARDAL,outline=KOYU,width=7*S)
    c.daire(x+bak*30,y-58,25,7,HARDAL)
    a=7 if agiz else 0
    c.poly([(x+bak*52,y-66-a),(x+bak*78,y-58-a),(x+bak*52,y-54)],MERCAN,4);c.poly([(x+bak*52,y-58),(x+bak*76,y-54+a),(x+bak*52,y-48)],MERCAN,4)
    c.daire(x+bak*34,y-64,5,0,KOYU)
    for d in(-10,12):c.line([(x+d,y),(x+d,y+12)],5)
def oda(c,t,mod="acik",tel=True,zil=True,kusx=None,agiz=0,telx=720):
    c.zemin()
    c.poly([(580,520),(810,520),(810,748),(580,748)],KREM,9);c.daire(640,578,28,0,HARDAL)
    c.line([(695,520),(695,748)],6)
    if kusx is not None:kus(c,kusx,736,t,-1,agiz)
    c.line([(562,750),(828,750)],15)
    c.line([(630,962),(810,962)],15)
    for x in(652,788):c.line([(x,966),(x,ZEMIN-4)],10)
    if tel:
        z=zil and (t%.9<.5);telefon(c,telx+(4*math.sin(t*70) if z else 0),896,mod)
        if z:
            for e in(-1,1):
                for k in(0,1):c.egri((telx+e*(50+20*k),872-8*k),(telx+e*(62+22*k),896),(telx+e*(50+20*k),920+8*k),6,MERCAN)
def kisi(c,x,h=0,kol=((22,62),(34,72)),**k):
    koltuk(c,x,h);return c.adam(x,ZEMIN+2-h,.92,kollar=kol,bacak=((80,2),(70,-3)),otur=True,**k)
def sayac(c,t,s):c.yazi(400,590,s,92,KOYU)
def s1(c,t):
    oda(c,t);L=.9 if .55<t%1.3 else -.2
    kisi(c,400,kol=((22,62),(34,72+10*math.sin(t*16))),look=L,mood="duz" if t<1.3 else "uzgun",dalga=4*math.sin(t*3))
    sayac(c,t,f"0:0{min(3,1+int(t/.85))}")
def s2(c,t):
    oda(c,t);u=git(t,.3,1.5,0,1);v=2*math.sin(t*22)*u
    kisi(c,400,kol=((22,62),(34+54*u,72+22*u+v)),look=.9,mood="duz" if u<.6 else "saskin",dalga=4*math.sin(t*3));sayac(c,t,"0:04")
def s3(c,t):
    n=max(0,(t-.95)/.5);k=min(3,int(n));f=n-int(n) if n<3 else 0
    dx=44*(k+ease(f));h=34*math.sin(f*math.pi);x=390+dx
    oda(c,t);r=git(t,1.9,.5,0,1)
    kisi(c,x,h,kol=((22,62),(40+48*r,70+24*r)),look=.9,mood="duz" if t<.9 else "mutlu",atki=False)
    u=git(t,.1,.55,0,1);y=918-h
    c.line([(x-112,y),(x-112+146*u,y)],24,MERCAN)
    if u>.95:c.egri((x+20,y+4),(x+48,y+30),(x+36,y+70+6*math.sin(t*9)),18,MERCAN);c.daire(x+20,y,15,0,MERCAN)
def tac(c,b,eg=0):
    x,y=b;q=[(-46,-46),(-54,-104),(-24,-78),(0,-116),(24,-78),(54,-104),(46,-46)];s,k=math.sin(eg),math.cos(eg)
    c.poly([(x+u*k-v*s,y+u*s+v*k) for u,v in q],HARDAL,7)
def saray(c,t):
    c.zemin()
    for x in(215,865):
        c.poly([(x-30,560),(x+30,560),(x+30,ZEMIN),(x-30,ZEMIN)],GECE,8);c.line([(x-44,560),(x+44,560)],14)
    c.poly([(268,700),(312,650),(400,630),(488,650),(488,700),(488,1008),(268,1008)],(24,72,70),9)
    c.poly([(268,1004),(500,1004),(500,1060),(268,1060)],MERCAN,9)
    for x in(290,478):c.line([(x,1062),(x,ZEMIN-4)],13)
def kral(c,t,kol=((22,62),(34,72)),eg=0,**k):
    A=c.adam(380,ZEMIN+2,.92,kollar=kol,bacak=((80,2),(70,-3)),otur=True,atki=False,**k);tac(c,A[0],eg);return A
def soytari(c,x,t,h=0,top=True,**k):
    A=c.adam(x,ZEMIN-h,.72,kollar=((-60,-150),(60,150)) if top else ((-22,-8),(22,8)),atki=False,**k)
    bx,by=A[0]
    for e in(-1,1):
        c.egri((bx+e*6,by-44),(bx+e*30,by-104),(bx+e*66,by-66+5*math.sin(t*8)),22,HARDAL if e>0 else GRI);c.daire(bx+e*68,by-58+5*math.sin(t*8),9,0,KREM)
    if top:
        for i in range(3):
            q=(t*.95+i/3)%1;c.daire(x-94+188*q,by+10-4*q*(1-q)*205,17,0,(MERCAN,HARDAL,KREM)[i])
def s4(c,t):
    saray(c,t);kral(c,t,look=.8,mood="mutlu");soytari(c,680,t,mood="mutlu",look=-.5)
def s5(c,t):
    u=git(t,.25,1.1,0,1);saray(c,t)
    if u<1:soytari(c,680+330*u,t,14*abs(math.sin(t*11)) if t>.25 else 0,False,look=.8)
    d=git(t,1.3,.5,0,1);kral(c,t,((22,62),(34,72+(12*math.sin(t*15) if d>.5 else 0))),.22*d,look=.8-1.6*git(t,1.3,.4,0,1)+1.4*git(t,2.1,.4,0,1),mood="duz" if d<.6 else "uzgun")
def s6(c,t):
    saray(c,t);u=git(t,1.1,.5,0,1);L=.8*math.sin(t*4.5)*(1-u)+.6*u
    A=kral(c,t,((22,62),(34+26*u,72+58*u)),.22*(1-u),look=L,mood="uzgun" if u<.7 else "mutlu")
    if u>.25:
        x,y=A[2][1];
        for a in range(-60,61,30):
            p=(x+18,y-30);c.line([pt(p,a+90,74),pt(p,a+90,74+20+6*math.sin(t*6))],7,HARDAL)
        telefon(c,x+16,y-30,o=.72)
def s7(c,t):
    b=git(t,.95,.55,0,1);kx=930-225*b
    oda(c,t,"bos" if t<.9 or t>99 else "kapali",zil=False,kusx=kx if b>.02 else None,agiz=t>1.7 and t%.5<.28)
    kisi(c,400,look=.9,mood="uzgun" if t<1.5 else "mutlu",dalga=4*math.sin(t*3))
    if t>1.7:
        for i in(0,1):
            q=((t-1.7)*.8+i*.5)%1;nota(c,600-50*q-i*20,655-120*q,.9,MERCAN)
def s8(c,t):
    u=git(t,.35,.55,0,1);v=git(t,1.1,.45,0,1)
    oda(c,t,"kapali",tel=v<.02,zil=False,kusx=705,agiz=0)
    x=400+100*u-60*v;h=26*math.sin(u*math.pi)
    A=kisi(c,x,h,kol=((22,62),(34+54*u+14*v,72+22*u+38*v)),look=.9,mood="mutlu" if t<1.9 else "saskin",dalga=4*math.sin(t*3))
    if v>=.02:telefon(c,A[2][1][0]+14,A[2][1][1]-34,"bos" if t>1.7 and t%.8<.55 else "kapali",.86)
B=dict(dusunur="Pascal",baslik="Telefonsuz Bir Dakika",kanal="Gölge Etme",sahneler=[
 dict(sure=2.5,yazi="Bir dakika telefona bakma.",ciz=s1),
 dict(sure=2.4,yazi="Dört saniye sonra elin telefona gidiyor.",ciz=s2),
 dict(sure=3.0,yazi="Kendini koltuğa bağlasan da fark etmiyor.",ciz=s3),
 dict(sure=2.6,gece=True,yazi="Bir kral düşün, diyor Pascal. Her şeyi var.",ciz=s4),
 dict(sure=3.0,gece=True,yazi="Ama eğlence bitince canı sıkılıyor.",ciz=s5),
 dict(sure=3.2,gece=True,yazi="Bir odada sakince oturmak, kral için bile zor.",ciz=s6),
 dict(sure=3.0,yazi="Sonra şarjın bitiyor. Meğer camda kuş varmış.",ciz=s7),
 dict(sure=3.4,yazi="Telefonsuz duramayan kim?",son="Ona gönder.",ciz=s8)],
 efekt=[(.1,"cin"),(.9,"dik"),(1.8,"dik"),(3.2,"adim"),(5.1,"pop"),(6.3,"adim"),(6.8,"adim"),(7.3,"adim"),(8.6,"pop"),(9.4,"pop"),(11.2,"adim"),(11.6,"adim"),(14.9,"cin"),(17.5,"dik"),(18.4,"cin"),(20.3,"adim"),(21.4,"dik")])
if __name__=="__main__":
    if sys.argv[1]=="on":onizle(B,[(0,1.1),(1,2),(2,.8),(2,2.7),(3,1.2),(4,.8),(4,2.4),(5,2),(6,.6),(6,2.3),(7,.9),(7,2.6)],"on1.png")
    else:uret(B,sys.argv[2])
