"""Gölge Etme: yayınlanan videoların Instagram istatistiklerini metrikler.json dosyasına yazar.

  python metrikler.py

Yalnızca okur, hiçbir şey paylaşmaz. Hangi videolara bakılacağını durum.json'dan alır.
Her çalışmada güne bir kayıt eklenir; aynı gün yeniden çalışırsa o günün kaydı yenilenir.
"""
import json, pathlib, sys
from datetime import datetime, timezone
from yayinla import API, Hata, hesap, istek, oku, simdi, temizle

DOSYA = pathlib.Path("metrikler.json")
# Instagram'daki ad -> dosyadaki ad
METRIK = {"views": "goruntulenme", "reach": "goruntuleyen", "likes": "begeni", "comments": "yorum",
          "saved": "kaydetme", "shares": "paylasim", "total_interactions": "etkilesim",
          "ig_reels_avg_watch_time": "ort_izleme_sn", "reels_skip_rate": "atlama_orani"}


def istatistik(medya):
    """(sayılar, hatalar). Toplu istek reddedilirse metrikler tek tek denenir, okunabilenler alınır."""
    def al(adlar):
        s = {}
        for x in istek(f"{API}/{medya}/insights?metric={','.join(adlar)}").get("data", []):
            v = x["values"][0]["value"] if x.get("values") else x.get("total_value", {}).get("value")
            if x["name"] == "ig_reels_avg_watch_time" and v is not None:
                v = round(v / 1000, 1)  # Instagram milisaniye verir
            s[METRIK[x["name"]]] = v
        return s
    try:
        return al(METRIK), {}
    except (Hata, OSError):
        sayilar, hatalar = {}, {}
    for ad in METRIK:
        try:
            sayilar.update(al([ad]))
        except (Hata, OSError) as e:
            hatalar[METRIK[ad]] = temizle(str(e))
    return sayilar, hatalar


def ekle(liste, kayit):
    return [k for k in liste if k["tarih"] != kayit["tarih"]] + [kayit]


def calistir():
    m = json.loads(DOSYA.read_text("utf-8")) if DOSYA.exists() else {"hesap": [], "videolar": {}}
    an = datetime.now(timezone.utc)
    gun = an.date().isoformat()
    hatalar = {}
    try:
        h = hesap()
        b = istek(f"{API}/{h['id']}?fields=followers_count,media_count")
        m["hesap"] = ekle(m["hesap"], {"tarih": gun, "takipci": b.get("followers_count"), "gonderi": b.get("media_count")})
    except (Hata, OSError) as e:
        hatalar["hesap"] = temizle(str(e))
    p = pathlib.Path("silme.json")  # Instagram'dan silinenler artık okunamaz
    silinen = {ad for ad, k in json.loads(p.read_text("utf-8")).items() if k.get("sonuc") == "silindi"} if p.exists() else set()
    for ad, k in oku()["videolar"].items():
        if k.get("sonuc") != "yayinlandi" or not k.get("medya") or ad in silinen:
            continue
        s, ht = istatistik(k["medya"])
        if ht:  # izin yoksa beğeni ve yorum gönderinin kendisinden okunur
            try:
                b = istek(f"{API}/{k['medya']}?fields=like_count,comments_count")
                for alan, kaynak in (("begeni", "like_count"), ("yorum", "comments_count")):
                    if alan not in s and kaynak in b:
                        s[alan] = b[kaynak]
                        ht.pop(alan, None)
            except (Hata, OSError) as e:
                ht["gonderi"] = temizle(str(e))
        if ht:
            hatalar[ad] = ht
        if s:
            v = m["videolar"].setdefault(ad, {"adres": k.get("adres"), "yayin": k["zaman"], "gunler": []})
            saat = round((an - datetime.fromisoformat(k["zaman"])).total_seconds() / 3600)
            v["gunler"] = ekle(v["gunler"], {"tarih": gun, "yayindan_sonra_saat": saat, **s})
    m["guncelleme"] = simdi()
    m["hatalar"] = hatalar
    DOSYA.write_text(json.dumps(m, ensure_ascii=False, indent=2) + "\n", "utf-8")
    print(json.dumps(m, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    sys.exit(calistir())
