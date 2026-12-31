# 救出！ガジノの夜 — Kurtuluş! Gazino Gecesi

90'lar Japon animesi tarzında, tarayıcıda oynanan bir parodi oyunu: İbrahim abi, gazino kulisinde alıkonulan Yıldız'ı kurtarmaya gidiyor.

**Oynamak için:** `index.html` dosyasını tarayıcıda aç. Tek dosya, internet gerektirmez. Telefonda yatay çevirip dokunarak oynanır.

## Bölümler

1. **Hikaye** – Japonca seslendirme, Japonca + Türkçe altyazılı anime sahneleri
2. **Gazino'ya koşu (ステージ 1)** – Yağmurlu neon sokakta zıpla; pezevenklerin, çöp kutularının ve bariyerlerin üstünden atla, mikrofon topla. Uçan rakı şişeleri gelirken **zıplama!**
3. **Kapıyı tekmele** – Süre bitmeden hızlı hızlı dokun (連打！)
4. **Kulis dövüşü (ステージ 2)** – Adam yaklaşınca o tarafa dokun. 💢 iri kabadayılar iki yumrukta düşer, ダッシュ! yapanlar aniden hızlanır.
5. **Final** – 終

## Zorluklar

| | Japonca | Can |
|---|---|---|
| Kolay | 簡単 かんたん | 4 |
| Orta | 普通 ふつう | 3 |
| Zor | 難しい むずかしい | 2 |
| Çok Zor | 超難しい ちょうむずかしい | 1 |

## Kontroller

| | Dokunmatik | Klavye |
|---|---|---|
| Zıpla / kapıyı tekmele | Ekrana dokun | Boşluk / ↑ |
| Sola / sağa yumruk | Ekranın sol / sağ yarısı | ← / → |
| Müzik aç-kapa | ♫ düğmesi (sağ üst) | M |
| Efekt aç-kapa | 🔊 düğmesi (sağ üst) | S |
| Tam ekran | ⛶ düğmesi (sağ üst) | F |

### Tam ekran

- **Android / bilgisayar:** sağ üstteki tam ekran düğmesi adres çubuğunu gizler; Android'de ekran yataya kilitlenir.
- **iPhone:** Safari tam ekranı desteklemediği için oyunu GitHub Pages adresinden açıp **Paylaş → Ana Ekrana Ekle** yap. Ana ekrandaki simgeden açınca adres çubuğu olmadan açılır.

## Klasör yapısı

```
index.html            oynanabilir oyun (tüm görsel ve sesler gömülü)
src/game.html         oyunun kaynak kodu (__ASSETS__ yer tutuculu şablon)
build.py              src + assets → index.html
assets/img/           çizgi roman kareleri, arka planlar, karakter kafaları
assets/audio/         seslendirmeler, müzik ve ortam döngüleri, jingle'lar
tools/make_loops.py   Suno / Stable Audio çıktılarından kesintisiz döngü üretir
tools/cut_heads.py    karakter kafalarını görselden keser (OpenCV GrabCut)
```

## Yeniden derleme

```bash
pip install pillow
python3 build.py
```

## Yayınlama (GitHub Pages)

Repo **Settings → Pages → Branch: `main` / root** seçilirse oyun `https://<kullanıcı-adı>.github.io/kurtulus-gazino-gecesi/` adresinden oynanabilir.

## Notlar

- Görseller Gemini, müzikler Suno, ortam sesleri ve jingle'lar Stable Audio, seslendirmeler Gemini ile üretildi; oyun kodu ve ses efektleri Claude ile yazıldı.
- Bu bir parodi / hayran çalışmasıdır; gerçek kişilerle ilgili olaylar tamamen kurgudur.
