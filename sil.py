"""Tek seferlik: asagidaki dort gonderiyi Instagram'dan siler. Baska hicbir gonderiye dokunmaz.
Her gonderi icin once hesap ve adres dogrulanir. Hata olursa durur, tekrar denemez. Sonuc: silme.json"""
import json, pathlib, sys, urllib.error, urllib.request
from yayinla import API, TOKEN, Hata, hesap, istek, oku, simdi, temizle

SILINECEK = {
    "2026-12-30-kirpi-ikilemi": "18296426977288465",
    "2026-12-30-buridanin-esegi": "18123452555605051",
    "2026-12-30-pazartesi-baslarim": "18008551566106674",
    "2026-12-30-telefonsuz-bir-dakika": "18122831414082926",
}
DOSYA = pathlib.Path("silme.json")


def sil(medya):
    r = urllib.request.Request(f"{API}/{medya}", headers={"Authorization": f"Bearer {TOKEN}"}, method="DELETE")
    try:
        with urllib.request.urlopen(r, timeout=60) as c:
            return json.loads(c.read())
    except urllib.error.HTTPError as e:
        raise Hata(temizle(f"HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:400]}")) from None


def calistir():
    s = json.loads(DOSYA.read_text("utf-8")) if DOSYA.exists() else {}
    kayit = oku()["videolar"]
    try:
        h = hesap()
        if h["username"] != "gol.geetme":
            raise Hata(f"Beklenmeyen hesap: {h['username']}")
        for ad, medya in SILINECEK.items():
            if s.get(ad, {}).get("sonuc") == "silindi":
                continue
            s[ad] = {"sonuc": "denendi", "medya": medya, "zaman": simdi()}
            try:
                b = istek(f"{API}/{medya}?fields=permalink,username")
                if b.get("username") != "gol.geetme" or kayit[ad]["medya"] != medya or b.get("permalink") != kayit[ad]["adres"]:
                    raise Hata("Gönderi kayıtla eşleşmedi, silinmedi.")
                y = sil(medya)
                if y.get("success") is not True:
                    raise Hata(temizle(f"Beklenmeyen yanıt: {y}"))
                s[ad]["sonuc"] = "silindi"
            except (Hata, OSError, KeyError) as e:
                s[ad].update(sonuc="hata", mesaj=temizle(str(e)))
                break
    except (Hata, OSError) as e:
        s["genel"] = {"sonuc": "hata", "mesaj": temizle(str(e)), "zaman": simdi()}
    DOSYA.write_text(json.dumps(s, ensure_ascii=False, indent=2) + "\n", "utf-8")
    print(json.dumps(s, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    calistir()
