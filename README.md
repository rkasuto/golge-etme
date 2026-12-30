# Gölge Etme

Büyük sorular, çöp adamlar. Instagram felsefe kanalının yayın reposu.

- `videolar/<tarih-konu>/video.mp4` ve `aciklama.txt` main dalına gelince Reels olarak paylaşılır.
- Sonuçlar `durum.json` dosyasındadır.
- `konular.json`: konu sırası. `durum`: bekliyor, hazirlaniyor, gonderildi, elendi. Sırayı değiştirmek için satırların yerini değiştir.
- `durum.json` içinde kaydı olan video tekrar denenmez. Hatalı bir videoyu yeniden denemek için kaydını sil ve Actions > Instagram > Run workflow > `yayinla` seç.
- `metrikler.json`: hesabın ve videoların günlük istatistikleri. `metrikler.py` her gün 09.17'de (İstanbul) kendiliğinden yazar; elle: Actions > Metrikler > Run workflow.
- Anahtar yalnızca `IG_TOKEN` adlı Actions secret'ında durur. Repo herkese açık: anahtarı hiçbir dosyaya yazma.

## Tasarım

- `motor.py`: sabit tasarım (renkler, yazı tipleri, daire sahne, müzik, geçişler). Değiştirme.
- `sirada/`: yayınlanmaya hazır videolar. Günü gelen klasör `videolar/` altına taşınınca paylaşılır.
- `karakter.py`: ana karakter `kisi(...)`: soru işareti saç, atkı ve kendi aklı olan gölgesi (`golge=True`). Değiştirme.
- `bolumler/`: her videonun sahne kodu. Örnek: `PYTHONPATH=. python3 bolumler/2026-12-30-kirpi-ikilemi.py uret cikti/video.mp4`
