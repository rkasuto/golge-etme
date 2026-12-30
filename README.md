# Gölge Etme

Büyük sorular, çöp adamlar. Instagram felsefe kanalının yayın reposu.

- `videolar/<tarih-konu>/video.mp4` ve `aciklama.txt` main dalına gelince Reels olarak paylaşılır.
- Her çalışmada en fazla bir video paylaşılır; sonuçlar `durum.json` dosyasındadır.
- `durum.json` içinde kaydı olan video tekrar denenmez. Hatalı bir videoyu yeniden denemek için kaydını sil ve Actions > Instagram > Run workflow > `yayinla` seç.
- Anahtar yalnızca `IG_TOKEN` adlı Actions secret'ında durur. Repo herkese açık: anahtarı hiçbir dosyaya yazma.
