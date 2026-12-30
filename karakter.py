# ANA KARAKTER: soru isareti sacli, atkili adam ve kendi akli olan golgesi. Degistirme.
import math
from motor import *
SAC={"?":[(0,-.06),(0,.26),(.07,.42),(.27,.57),(.36,.80),(.24,1.03),(-.02,1.12),(-.28,1.02),(-.38,.80)],
"!":[(0,-.06),(0,.10),(0,.26),(0,.42),(0,.58),(0,.74),(0,.90),(0,1.06),(0,1.22)],
"sark":[(0,-.06),(.02,.22),(.10,.40),(.26,.50),(.45,.47),(.60,.34),(.69,.15),(.72,-.05),(.70,-.22)],
"helezon":[(0,-.06),(0,.26),(.18,.42),(.38,.68),(.26,1.0),(-.10,1.04),(-.28,.80),(-.10,.60),(.10,.74)]}
SAC["dalga"]=[(.42,-.14),(.16,.10),(-.20,.17),(-.52,.06),(-.72,-.16)]   # yan karakter saci
def sacsekil(a,b="?",u=0):return [((1-u)*p[0]+u*q[0],(1-u)*p[1]+u*q[1]) for p,q in zip(SAC[a],SAC[b])]
def _yumusak(P,n=7):
    o=[];Q=[P[0]]+list(P)+[P[-1]]
    for i in range(1,len(Q)-2):
        a,b,c_,d=Q[i-1:i+3]
        for k in range(n):
            t=k/n;o.append(tuple(.5*(2*b[j]+(c_[j]-a[j])*t+(2*a[j]-5*b[j]+4*c_[j]-d[j])*t*t+(3*b[j]-a[j]-3*c_[j]+d[j])*t**3) for j in(0,1)))
    return o+[P[-1]]
def _serit(c,P,w,col):
    c.d.line([(x*S,y*S) for x,y in P],fill=col,width=int(w*S),joint="curve");r=w*S/2
    for x,y in P:c.d.ellipse([x*S-r,y*S-r,x*S+r,y*S+r],fill=col)
def kisi(c,x,y=ZEMIN,o=.8,kollar=((-24,-6),(24,6)),bacak=((-14,-4),(14,4)),mood="duz",look=0,kirp=False,sac=None,sal=0,t=0,otur=False,golge=False,atki=True,ruzgar=0):
    """Ana karakter. sac: sacsekil(...) ya da SAC adi; sal: sacin yana yatmasi; ruzgar: atkinin savrulmasi. dondurur: bas,omuz,eller"""
    K=getattr(c,'kalin',1)
    gc=getattr(c,'golge',(24,72,70) if c.gece else (214,200,172));ink=gc if golge else c.ink;hat=gc if golge else getattr(c,'hat',ink);w=(13*o+1)*K
    if sac is None:sac={"duz":"?","saskin":"!","uzgun":"sark","mutlu":"helezon"}[mood]
    if isinstance(sac,str):sac=SAC[sac]
    hip=(x,y-(96 if otur else 158)*o);om=(x,hip[1]-126*o);r=98*o;bas=(x+look*4*o,om[1]-r*.93)
    e=1 if look>=0 else -1
    for a,b in bacak:
        k=pt(hip,a,84*o);f=pt(k,b,72*o);c.egri(hip,k,f,w,ink)
        c.d.ellipse([(f[0]+e*16*o-32*o)*S,(f[1]-15*o)*S,(f[0]+e*16*o+32*o)*S,(f[1]+15*o)*S],fill=ink)
    c.line([hip,om],w,ink);el=[]
    for a,b in kollar:
        p=(x,om[1]+22*o);k=pt(p,a,72*o);h=pt(k,b,70*o);c.egri(p,k,h,w,ink);c.daire(*h,13*o,0,ink);el.append(h)
    top=bas[1]-r*.93
    if sac:_serit(c,_yumusak([(bas[0]+(u+sal*max(0,v)**1.3)*r,top-v*r) for u,v in sac]),(17*o+1)*K,hat)
    # kafa
    c.d.ellipse([(bas[0]-r*1.04)*S,(bas[1]-r*.95)*S,(bas[0]+r*1.04)*S,(bas[1]+r*.95)*S],fill=gc if golge else c.zem,outline=hat,width=int((12*o+1)*K*S))
    X,Y=bas;lx=X+look*r*.24
    if golge:
        for q in(-1,1):
            ex=lx+q*r*.32
            if kirp:c.egri((ex-r*.13,Y),(ex,Y+r*.13),(ex+r*.13,Y),(7*o+1)*K,c.zem)
            else:c.d.ellipse([(ex-r*.09)*S,(Y-r*.15)*S,(ex+r*.09)*S,(Y+r*.11)*S],fill=c.zem)
    else:
        for q in(-1,1):
            ex=lx+q*r*.33;ey=Y-r*.02;h=r*(.27 if mood=="saskin" else .21);b=r*.135
            if kirp:c.egri((ex-b*1.2,ey),(ex,ey+b),(ex+b*1.2,ey),(8*o+1)*K)
            else:
                c.d.ellipse([(ex-b)*S,(ey-h)*S,(ex+b)*S,(ey+h)*S],fill=ink);c.daire(ex+b*.3+look*2*o,ey+h*(.14 if mood=='duz' else -.3),r*.05,0,c.zem)
                if mood=="duz":   # yari kapali, kuskucu goz kapagi
                    c.d.rectangle([(ex-b*1.25)*S,(ey-h*1.1)*S,(ex+b*1.25)*S,(ey-h*.32)*S],fill=c.zem);c.line([(ex-b*1.3,ey-h*.3),(ex+b*1.3,ey-h*.3)],(7*o+1)*K)
            ka=q==e   # bakilan taraftaki kas kalkik
            d1,d2={"duz":((-9,-15) if ka else (2,0)),"mutlu":(-8,-4),"saskin":(-13,-9),"uzgun":(-15,3)}[mood]
            c.egri((ex-q*r*.15,ey-r*.36+d1*o),(ex+q*r*.02,ey-r*.42+(d1+d2)/2*o),(ex+q*r*.19,ey-r*.36+d2*o),(9*o+1)*K)
        nx=lx+look*r*.12;c.egri((nx-e*r*.02,Y+r*.08),(nx+e*r*.16,Y+r*.25),(nx-e*r*.03,Y+r*.27),(7*o+1)*K)
        m=Y+r*.53
        if mood=="mutlu":
            P=[(lx-r*.3+r*.6*i/12,m-r*.07+0*i) for i in range(13)]+[(lx+r*.3*math.cos(math.pi*i/12),m-r*.07+r*.27*math.sin(math.pi*i/12)) for i in range(13)]
            c.d.polygon([(a*S,b*S) for a,b in P],fill=ink);c.d.ellipse([(lx-r*.13)*S,(m+r*.08)*S,(lx+r*.13)*S,(m+r*.18)*S],fill=MERCAN)
        elif mood=="uzgun":c.egri((lx-r*.2,m+r*.08),(lx,m-r*.12),(lx+r*.2,m+r*.08),(8*o+1)*K)
        elif mood=="saskin":c.d.ellipse([(lx-r*.1)*S,(m-r*.08)*S,(lx+r*.1)*S,(m+r*.17)*S],fill=ink)
        else:c.egri((lx-e*r*.2,m+r*.03),(lx+e*r*.05,m+r*.05),(lx+e*r*.23,m-r*.07),(8*o+1)*K)
    if atki:
        sc=gc if golge else MERCAN;P=[]
        for i in range(19):
            u=i/18;yan=-e*(14+88*u**.8+ruzgar*70*u)*o;P.append((x+yan+math.sin(u*5-t*5)*9*u*o,om[1]+(8+(128-ruzgar*105)*u+math.sin(u*6-t*6)*ruzgar*12)*o))
        _serit(c,P,33*o,sc)
        if not golge:
            for i in(10,13):
                p,q=P[i-1],P[i+1];a=math.degrees(math.atan2(q[0]-p[0],q[1]-p[1]));c.line([pt(P[i],a+90,13*o),pt(P[i],a-90,13*o)],7*o,HARDAL)
        p,q=P[-2],P[-1];a=math.degrees(math.atan2(q[0]-p[0],q[1]-p[1]))
        for d in(-1,0,1):s_=pt(q,a+90,d*11*o);c.line([s_,pt(s_,a+d*9,32*o)],7*o,sc)
        c.line([(x-40*o,om[1]+3*o),(x+40*o,om[1]+3*o)],38*o,sc)
    return bas,om,el
