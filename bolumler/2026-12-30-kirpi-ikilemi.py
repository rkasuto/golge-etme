import sys,math,random
from motor import *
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
def s1(c,t):gok(c,t);kirpi(c,310,1,"uzgun",1,t);kirpi(c,770,-1,"uzgun",1,t+.4)
def s2(c,t):
    d=git(t,.3,1.9,230,172);gok(c,t);kirpi(c,540-d,1,"uzgun",.3,t,ZEMIN-abs(6*math.sin(t*9))*(t<2.2));kirpi(c,540+d,-1,"uzgun",.3,t+.2,ZEMIN-abs(6*math.sin(t*9+1))*(t<2.2))
def s3(c,t):
    gok(c,t);k=.55
    if t<k:d=git(t,0,k,172,128);h=0
    else:d=git(t,k,.45,128,255);h=70*max(0,math.sin(min(1,(t-k)/.45)*math.pi))
    kirpi(c,540-d,1,"aci",0,t,ZEMIN-h);kirpi(c,540+d,-1,"aci",0,t,ZEMIN-h)
    if k-.05<t<k+.6:
        for a in range(0,360,45):c.line([pt((540,900),a,38+90*(t-k)),pt((540,900),a,82+130*(t-k))],10,HARDAL)
        c.yazi(540,690,"Ay!",92)
def s4(c,t):
    gok(c,t);d=git(t,2.0,1.5,262,200);m="huzur" if t>3.4 else "uzgun";z=1 if t<2 else 0
    kirpi(c,540-d,1,m,z,t);kirpi(c,540+d,-1,m,z,t+.4)
def bank(c):
    c.line([(230,1008),(850,1008)],22);c.line([(230,890),(850,890)],16)
    for x in(270,810):c.line([(x,880),(x,ZEMIN)],12)
def oturan(c,x,**k):return c.adam(x,ZEMIN-45,1.0,otur=True,**k)
def ikili(c,t,xa,xb,ma,mb,la,lb,kolA=((-22,10),(24,-10)),bagla=0):
    c.daire(330,600,48,0,HARDAL);c.zemin();bank(c)
    B1=((38,-6),(62,2))
    k=t%2.6<.1
    A=c.adam(xa,ZEMIN+2,.92,kollar=kolA,bacak=((80,2),(70,-3)),mood=ma,look=la,kirp=k,otur=True,atki=not bagla)
    B=c.adam(xb,ZEMIN+2,.92,kollar=((-24,10),(22,-10)),bacak=((-80,-2),(-70,3)),mood=mb,look=lb,kirp=k,otur=True,atki=False)
    if bagla:
        ya=A[1][1];u=ease(bagla);c.line([(xa-28,ya),(xa+28,ya)],23,MERCAN)
        ex=xa+20+(xb-xa-20)*u;c.egri((xa+22,ya+3),((xa+ex)/2,ya+75*u),(ex,ya+3),20,MERCAN)
        if u>.97:c.line([(xb-28,ya),(xb+28,ya)],23,MERCAN)
def s5(c,t):
    a=git(t,.5,.8,330,500);b=git(t,1.35,.5,650,770)
    ikili(c,t,a,b,"mutlu","duz" if t<1.2 else "saskin",.8,-.6 if t<1.7 else .7)
def s6(c,t):
    a=git(t,.2,.8,500,370);ikili(c,t,a,710,"duz" if t<1.2 else "mutlu","duz" if t<2.1 else "mutlu",.7,git(t,1,.5,.7,-.7),bagla=max(.01,min(1,(t-1.2)/.9)))
def s7(c,t):ikili(c,t,370,710,"mutlu","mutlu",.7,-.7,bagla=1)
B=dict(dusunur="Schopenhauer",baslik="Kirpi İkilemi",kanal="Gölge Etme",sahneler=[
 dict(sure=2.8,gece=True,yazi="Soğuk bir gece. İki kirpi donuyor.",ciz=s1),
 dict(sure=2.8,gece=True,yazi="Isınmak için birbirlerine sokuluyorlar.",ciz=s2),
 dict(sure=2.4,gece=True,yazi="Ama dikenleri batıyor.",ciz=s3),
 dict(sure=4.6,gece=True,yazi="Uzaklaşınca üşüyorlar. Sonunda doğru mesafeyi buluyorlar.",ciz=s4),
 dict(sure=3.0,yazi="Schopenhauer’e göre insanlar da böyle.",ciz=s5),
 dict(sure=3.6,yazi="Yakın olmak, biraz yer bırakmayı bilmektir.",ciz=s6),
 dict(sure=3.4,yazi="Senin kirpin kim?",son="Ona gönder.",ciz=s7)],
 efekt=[(6.1,"dik"),(6.15,"pop"),(11.4,"cin"),(13.2,"adim"),(14.0,"pop"),(17.6,"cin"),(20.4,"cin")])
if __name__=="__main__":
    if sys.argv[1]=="on":onizle(B,[(0,1),(1,2.4),(2,.7),(3,4),(4,.4),(4,2),(5,2.6),(6,2)])
    else:uret(B,sys.argv[2])
