# SABIT TASARIM MOTORU - degistirme. Bolumler sadece sahne cizer.
import math,random,subprocess,glob,wave
import numpy as np
from PIL import Image,ImageDraw,ImageFont
W,H,F,S=1080,1920,30,2
BG=(14,59,58);KREM=(245,236,216);GECE=(30,86,84);KOYU=(18,44,44);MERCAN=(232,92,62);HARDAL=(244,184,66);GRI=(150,176,168)
CX,CY,R=540,850,450;ZEMIN=1110
def _f(n):
    g=glob.glob(f"/usr/share/fonts/**/{n}",recursive=True)
    return g[0] if g else glob.glob("/usr/share/fonts/**/DejaVuSerif-Bold.ttf",recursive=True)[0]
_c={}
def font(k,z):
    z=max(1,int(z*S))
    if (k,z) not in _c:
        f=ImageFont.truetype(_f({"b":"Lora-Variable.ttf","i":"Lora-Italic-Variable.ttf","s":"Poppins-Medium.ttf"}[k]),z)
        if k!="s":
            try:f.set_variation_by_axes([700 if k=="b" else 500])
            except Exception:pass
        _c[k,z]=f
    return _c[k,z]
def ease(u):u=max(0,min(1,u));return u*u*(3-2*u)
def git(t,t0,sure,a,b):return a+(b-a)*ease((t-t0)/sure)   # a'dan b'ye yumusak gecis
def pt(p,a,l):return(p[0]+math.sin(math.radians(a))*l,p[1]+math.cos(math.radians(a))*l)  # aci 0=asagi, 90=sag
class C:
    """Sahne tuvali. c.ink: cizgi rengi, c.zem: sahne zemini"""
    def __init__(s,gece,f):
        s.gece=gece;s.zem=GECE if gece else KREM;s.ink=KREM if gece else KOYU
        s.im=Image.new("RGB",(W*S,H*S),s.zem);s.d=ImageDraw.Draw(s.im);s.r=random.Random(f//6)
    def _j(s,p):return((p[0]+s.r.uniform(-.9,.9))*S,(p[1]+s.r.uniform(-.9,.9))*S)
    def line(s,pts,w=10,col=None):
        q=[s._j(p) for p in pts];col=col or s.ink;s.d.line(q,fill=col,width=int(w*S),joint="curve");r=w*S/2
        for x,y in(q[0],q[-1]):s.d.ellipse([x-r,y-r,x+r,y+r],fill=col)
    def egri(s,a,k,b,w=10,col=None):   # a-b arasi, k kontrol noktali yumusak egri
        P=[((1-u)**2*a[0]+2*u*(1-u)*k[0]+u*u*b[0],(1-u)**2*a[1]+2*u*(1-u)*k[1]+u*u*b[1]) for u in[i/14 for i in range(15)]]
        col=col or s.ink;r=w*S/2
        s.d.line([(x*S,y*S) for x,y in P],fill=col,width=int(w*S),joint="curve")
        for x,y in(P[0],P[-1]):s.d.ellipse([x*S-r,y*S-r,x*S+r,y*S+r],fill=col)
    def daire(s,x,y,r,w=10,ic=None,col=None):
        s.d.ellipse([(x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S],fill=ic,outline=(col or s.ink) if w else None,width=int(w*S))
    def poly(s,pts,ic,w=10,col=None):
        q=[(x*S,y*S) for x,y in pts];s.d.polygon(q,fill=ic)
        if w:s.d.line(q+q[:2],fill=col or s.ink,width=int(w*S),joint="curve")
    def yazi(s,x,y,t,z,col=None,k="b"):s.d.text((x*S,y*S),t,font=font(k,z),fill=col or s.ink,anchor="mm")
    def zemin(s):
        s.d.rectangle([0,ZEMIN*S,W*S,H*S],fill=(24,72,70) if s.gece else (232,216,184));s.line([(60,ZEMIN),(1020,ZEMIN)],8)
    def yuz(s,x,y,r,mood="duz",look=0,kirp=False):
        s.daire(x,y,r,10,s.zem)
        for e in(-1,1):
            ex=x+e*r*.34+look*r*.24;ey=y-r*.08
            if kirp:s.line([(ex-8,ey),(ex+8,ey)],6)
            else:s.daire(ex,ey,r*.1,0,s.ink)
        lx=x+look*r*.2;m=y+r*.42
        if mood=="mutlu":s.egri((lx-r*.3,m-5),(lx,m+r*.3),(lx+r*.3,m-5),7)
        elif mood=="uzgun":s.egri((lx-r*.28,m+8),(lx,m-r*.25),(lx+r*.28,m+8),7)
        elif mood=="saskin":s.daire(lx,m,r*.15,6)
        else:s.line([(lx-r*.22,m),(lx+r*.22,m)],7)
    def adam(s,x,y=ZEMIN,o=.8,kollar=((-22,-8),(22,8)),bacak=((-13,-5),(13,5)),mood="duz",look=0,kirp=False,atki=True,otur=False,dalga=0):
        """Cop adam. y: ayak hizasi. kollar/bacak: ((ust,alt),(ust,alt)) acilari. atki: ana karakterin mercan atkisi. dondurur: bas,omuz,eller"""
        hip=(x,y-(125 if otur else 212)*o);om=(x,hip[1]-185*o);bas=(x,om[1]-78*o)
        for a,b in bacak:k=pt(hip,a,115*o);s.egri(hip,k,pt(k,b,100*o),11*o+1)
        s.line([hip,om],11*o+1);el=[]
        for a,b in kollar:k=pt((x,om[1]+18*o),a,92*o);h=pt(k,b,88*o);s.egri((x,om[1]+18*o),k,h,11*o+1);el.append(h)
        s.yuz(bas[0],bas[1],70*o,mood,look,kirp)
        if atki:
            s.line([(x-30*o,om[1]-2),(x+30*o,om[1]-2)],24*o,MERCAN)
            s.egri((x-18*o,om[1]+4),(x-46*o,om[1]+50*o),(x-40*o+dalga,om[1]+98*o),20*o,MERCAN)
        return bas,om,el
def sar(t,k,z,en):
    o=[];l=""
    for w in t.split():
        if font(k,z).getlength((l+" "+w).strip())/S>en and l:o.append(l);l=w
        else:l=(l+" "+w).strip()
    return o+[l]
def kare(b,i,f):
    """b: bolum sozlugu; i: sahne no; f: sahnedeki kare"""
    sc=b["sahneler"][i];t=f/F;D=sc["sure"];im=Image.new("RGB",(W*S,H*S),BG);d=ImageDraw.Draw(im)
    def tx(y,s,k,z,col):d.text((CX*S,y*S),s,font=font(k,z),fill=col,anchor="mm")
    tx(228,b["dusunur"],"s",34,HARDAL)
    z=74
    while font("b",z).getlength(b["baslik"])/S>900:z-=2
    tx(305,b["baslik"],"b",z,KREM)
    c=C(sc.get("gece",False),f+i*997);sc["ciz"](c,t)
    u=1
    if i>0:u=min(u,ease(t/.3))
    if i<len(b["sahneler"])-1:u=min(u,ease((D-t)/.22))
    r=R*u
    d.ellipse([(CX-R-14)*S,(CY-R-14)*S,(CX+R+14)*S,(CY+R+14)*S],outline=HARDAL,width=4*S)
    if r>2:
        m=Image.new("L",im.size,0);ImageDraw.Draw(m).ellipse([(CX-r)*S,(CY-r)*S,(CX+r)*S,(CY+r)*S],fill=255);im.paste(c.im,(0,0),m)
    a=ease((t-.12)/.35) if i>0 else 1
    L=sar(sc["yazi"],"b" if sc.get("son") else "s",60 if sc.get("son") else 52,860)
    col=tuple(int(BG[k]+(KREM[k]-BG[k])*a) for k in range(3))
    for n,l in enumerate(L[:3]):d.text((CX*S,(1400+n*72+(1-a)*14)*S),l,font=font("b" if sc.get("son") else "s",60 if sc.get("son") else 52),fill=col,anchor="mm")
    if sc.get("son"):
        a=ease((t-1.1)/.4);tx(1400+len(L)*72+14,sc["son"],"s",40,tuple(int(BG[k]+(HARDAL[k]-BG[k])*a) for k in range(3)))
    if b.get("kanal"):tx(1605,b["kanal"],"s",28,GRI)
    return im.resize((W,H),Image.LANCZOS)
def onizle(b,anlar,yol="onizleme.png"):
    """anlar: [(sahne,saniye),...]"""
    n=len(anlar);k=min(n,4);o=Image.new("RGB",(k*432,-(-n//k)*768))
    for j,(i,t) in enumerate(anlar):o.paste(kare(b,i,int(t*F)).resize((432,768)),(j%k*432,j//k*768))
    o.save(yol)
def ses(b,yol="ses.wav"):
    """Sabit tema muzigi + b['efekt']=[(saniye,'pop'|'dik'|'adim'|'cin')]"""
    q=44100;D=sum(s["sure"] for s in b["sahneler"]);N=int(D*q);a=np.zeros(N+4*q)
    def ek(t,x,g):k=int(t*q);x=x[:len(a)-k];a[k:k+len(x)]+=x*g
    def nota(m,d,dec):
        t=np.arange(int(d*q))/q;f=440*2**((m-69)/12)
        return(np.sin(6.2832*f*t)+.3*np.sin(12.566*f*t)*np.exp(-t*4)+.12*np.sin(25.13*f*t)*np.exp(-t*12))*np.exp(-t*dec)*np.minimum(1,t*200)
    AK=[(45,[57,60,64,69]),(41,[57,60,65,69]),(48,[55,60,64,67]),(43,[55,59,62,67])];v=.36;n=0
    while n*v<D-1.6:
        bas,ak=AK[n//8%4]
        if n%8==0:ek(n*v,nota(bas,3,1.1),.2)
        if n%8 in(0,2,3,5,6):ek(n*v,nota(ak[[0,0,2,3,0,1,2,0][n%8]]+12,1.6,3),.12)
        n+=1
    ek(D-1.5,nota(45,3,1),.2);[ek(D-1.5+.05*k,nota(m+12,3,1.4),.09) for k,m in enumerate([57,60,64,69])]
    t=np.arange(int(.16*q))/q;rn=np.random.default_rng(2)
    E={"pop":np.sin(6.2832*(420*t+1800*t*t))*np.exp(-t*28)*.35,"dik":(np.sin(6.2832*1500*t)+rn.normal(size=len(t))*.4)*np.exp(-t*45)*.35,"adim":np.sin(6.2832*85*t)*np.exp(-t*35)*.6,"cin":nota(88,.9,5)*.2}
    for s,e in b.get("efekt",[]):ek(s,E[e],1)
    w=a.copy()
    for g,k in((.28,.09),(.2,.17),(.13,.29),(.08,.43)):n=int(k*q);w[n:]+=a[:-n]*g
    w=w[:N];w[-q//2:]*=np.linspace(1,0,q//2);w=np.tanh(w*1.2);w*=.8/abs(w).max()
    o=wave.open(yol,"wb");o.setnchannels(1);o.setsampwidth(2);o.setframerate(q);o.writeframes((w*32767).astype("<i2").tobytes());o.close()
def uret(b,cikti):
    p=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {F} -i - -c:v libx264 -crf 17 -preset veryfast -pix_fmt yuv420p _g.mp4".split(),stdin=subprocess.PIPE)
    for i,s in enumerate(b["sahneler"]):
        for f in range(round(s["sure"]*F)):p.stdin.write(kare(b,i,f).tobytes())
    p.stdin.close();assert p.wait()==0
    ses(b);subprocess.check_call(["ffmpeg","-y","-loglevel","error","-i","_g.mp4","-i","ses.wav","-c:v","copy","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",cikti])
