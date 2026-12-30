"""Gölge Etme: videolar/<ad>/ klasöründeki yeni videoyu Instagram'da Reels olarak yayınlar.

  python yayinla.py kontrol   anahtarı ve hesabı dener, hiçbir şey paylaşmaz
  python yayinla.py yayinla   durum.json'da kaydı olmayan videoları sırayla paylaşır
  python yayinla.py otomatik  yeni video varsa yayinla, yoksa kontrol

Her klasörde video.mp4 ve aciklama.txt bulunur. Anahtar yalnızca IG_TOKEN ortam değişkeninden okunur.
"""
import json, os, pathlib, subprocess, sys, time, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timezone

API = os.environ.get("IG_API", "https://graph.facebook.com/v27.0")
YUKLE = os.environ.get("IG_YUKLE", "https://rupload.facebook.com/ig-api-upload/v27.0")
TOKEN = os.environ.get("IG_TOKEN", "").strip()
BEKLE = float(os.environ.get("IG_BEKLE", "10"))
DURUM = pathlib.Path("durum.json")


class Hata(Exception):
    pass


def temizle(metin):
    return metin.replace(TOKEN, "***") if TOKEN else metin


def istek(url, veri=None, basliklar=None, ham=None, sure=60):
    b = {"Authorization": f"Bearer {TOKEN}", **(basliklar or {})}
    govde = ham if ham is not None else (urllib.parse.urlencode(veri).encode() if veri is not None else None)
    r = urllib.request.Request(url, data=govde, headers=b, method="POST" if govde is not None else "GET")
    try:
        with urllib.request.urlopen(r, timeout=sure) as c:
            return json.loads(c.read())
    except urllib.error.HTTPError as e:
        metin = e.read().decode("utf-8", "replace")
        try:
            h = json.loads(metin).get("error", {})
            metin = f"{h.get('message')} (kod {h.get('code')}/{h.get('error_subcode')}) {h.get('error_user_msg') or ''}".strip()
        except Exception:
            metin = metin[:300]
        raise Hata(temizle(f"HTTP {e.code}: {metin}")) from None


def hesap():
    """Anahtarın eriştiği Instagram hesabı: IG_USER_ID değişkeni ya da anahtarın izin kapsamı."""
    if not TOKEN:
        raise Hata("IG_TOKEN bulunamadı. GitHub'da Settings > Secrets and variables > Actions altında olmalı.")
    adaylar = [os.environ["IG_USER_ID"].strip()] if os.environ.get("IG_USER_ID", "").strip() else []
    notlar = []
    if not adaylar:
        def dene(yol):
            try:
                return istek(f"{API}/{yol}")
            except (Hata, OSError) as e:
                notlar.append(f"{yol.split('?')[0]}: {e}")
                return {}
        def ekle(liste):
            adaylar.extend(x["id"] for x in liste.get("data", []) if x.get("id") and x["id"] not in adaylar)
        ekle(dene("me/assigned_instagram_accounts?fields=id,username"))
        if not adaylar:
            isletme = dene("me?fields=client_business_id").get("client_business_id")
            for kenar in ("instagram_accounts", "owned_instagram_accounts", "instagram_business_accounts"):
                if isletme and not adaylar:
                    ekle(dene(f"{isletme}/{kenar}?fields=id,username"))
        if not adaylar:
            for s in dene("me/accounts?fields=instagram_business_account").get("data", []):
                if s.get("instagram_business_account"):
                    adaylar.append(s["instagram_business_account"]["id"])
    if not adaylar:
        raise Hata("Hesap kimliği bulunamadı, IG_USER_ID değişkeni gerekiyor. " + " | ".join(notlar))
    bulunan = []
    for a in adaylar:
        h = istek(f"{API}/{a}?fields=id,username")
        if h.get("username"):
            bulunan.append(h)
    if len(bulunan) != 1:
        raise Hata("Tek bir hesap bekleniyordu, bulunan: " + (", ".join(x["username"] for x in bulunan) or "yok"))
    return bulunan[0]


def oku():
    return json.loads(DURUM.read_text("utf-8")) if DURUM.exists() else {"kontrol": None, "videolar": {}}


def yaz(d):
    DURUM.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", "utf-8")


def simdi():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def kaydet(mesaj):
    """Durumu repoya işler. Paylaşımdan önce de çağrılır ki aynı video iki kez paylaşılmasın."""
    if os.environ.get("GITHUB_ACTIONS") != "true":
        return
    def g(*a):
        subprocess.run(["git", *a], check=True)
    g("add", "durum.json")
    if subprocess.run(["git", "diff", "--cached", "--quiet"]).returncode == 0:
        return
    g("-c", "user.name=golge-etme-bot", "-c", "user.email=golge-etme-bot@users.noreply.github.com", "commit", "-m", mesaj)
    g("pull", "--rebase", "origin", "main")
    g("push", "origin", "HEAD:main")


def kontrol():
    d = oku()
    try:
        h = hesap()
        d["kontrol"] = {"sonuc": "tamam", "hesap": h["username"], "zaman": simdi()}
    except (Hata, OSError) as e:
        d["kontrol"] = {"sonuc": "hata", "mesaj": temizle(str(e)), "zaman": simdi()}
    yaz(d)
    kaydet("Bağlantı kontrolü")
    print(d["kontrol"])
    return d["kontrol"]["sonuc"] == "tamam"


def yeniler(d):
    return [p for p in sorted(pathlib.Path("videolar").iterdir())
            if (p / "video.mp4").is_file() and (p / "aciklama.txt").is_file() and p.name not in d["videolar"]]


def yayinla():
    if not yeniler(oku()):
        print("Yeni video yok.")
        return True
    tamam = True
    for _ in range(5):  # arka arkaya gelen videolar için üst sınır
        yeni = yeniler(oku())
        if not yeni:
            break
        tamam = paylas(yeni[0]) and tamam
    return tamam


def paylas(p):
    d = oku()
    k = d["videolar"][p.name] = {"sonuc": "basladi", "zaman": simdi()}
    yaz(d)
    kaydet(f"{p.name}: paylaşım başladı")
    try:
        h = hesap()
        aciklama = (p / "aciklama.txt").read_text("utf-8").strip()
        if len(aciklama) > 2200:
            raise Hata("Açıklama 2200 karakterden uzun.")
        video = (p / "video.mp4").read_bytes()
        kutu = istek(f"{API}/{h['id']}/media", {"media_type": "REELS", "upload_type": "resumable",
                                               "caption": aciklama, "share_to_feed": "true"})["id"]
        istek(f"{YUKLE}/{kutu}", ham=video, sure=300, basliklar={
            "Authorization": f"OAuth {TOKEN}", "offset": "0", "file_size": str(len(video)),
            "Content-Type": "application/octet-stream"})
        for _ in range(60):
            s = istek(f"{API}/{kutu}?fields=status_code,status")
            if s.get("status_code") == "FINISHED":
                break
            if s.get("status_code") in ("ERROR", "EXPIRED"):
                raise Hata(f"Instagram videoyu işleyemedi: {s.get('status')}")
            time.sleep(BEKLE)
        else:
            raise Hata("Instagram videoyu 10 dakikada işleyemedi.")
        try:
            m = istek(f"{API}/{h['id']}/media_publish", {"creation_id": kutu}, sure=120)["id"]
        except OSError as e:  # yanıt gelmedi: paylaşılmış olabilir, tekrar denenmez
            k.update(sonuc="belirsiz", mesaj=temizle(f"Yanıt alınamadı, hesaba bak: {e}"))
        else:
            k.update(sonuc="yayinlandi", hesap=h["username"], medya=m)
            try:
                k["adres"] = istek(f"{API}/{m}?fields=permalink").get("permalink")
            except (Hata, OSError):
                pass
    except (Hata, OSError, KeyError) as e:
        k.update(sonuc="hata", mesaj=temizle(str(e)))
    k["zaman"] = simdi()
    yaz(d)
    kaydet(f"{p.name}: {k['sonuc']}")
    print(p.name, k)
    return k["sonuc"] == "yayinlandi"


if __name__ == "__main__":
    komut = sys.argv[1] if len(sys.argv) == 2 else ""
    if komut == "otomatik":
        komut = "yayinla" if yeniler(oku()) else "kontrol"
    if komut not in ("kontrol", "yayinla"):
        sys.exit(__doc__)
    sys.exit(0 if {"kontrol": kontrol, "yayinla": yayinla}[komut]() else 1)
