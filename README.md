# Final notları

ÇOMÜ Çanakkale Teknik Bilimler MYO, Öğr. Gör. Murat Sarı'nın üç dersi için final notları (her dersin 14 haftası tek dosyada) ve Gömülü Sistemler çalışma sayfası, 2026–2027 güz.

**Siteden oku:** https://eyupcalskanozturk-tr.github.io/final-notlari/

| Ders | Tarayıcıda oku | PDF |
|---|---|---|
| Veri Tabanı I | [Oku](https://eyupcalskanozturk-tr.github.io/final-notlari/notlar/veri-tabani-1.html) | [İndir](pdf/Veri-Tabani-I-Final-Notu.pdf) |
| Nesne Tabanlı Programlama I (Java) | [Oku](https://eyupcalskanozturk-tr.github.io/final-notlari/notlar/nesne-tabanli-programlama-1.html) | [İndir](pdf/NTP-I-Java-Final-Notu.pdf) |
| İnternet Programcılığı II (Laravel, JS, Vue) | [Oku](https://eyupcalskanozturk-tr.github.io/final-notlari/notlar/internet-programciligi-2.html) | [İndir](pdf/Internet-Programciligi-II-Final-Notu.pdf) |
| Gömülü Sistemler (Arduino, 12 deney) | [Çalış](https://eyupcalskanozturk-tr.github.io/final-notlari/notlar/gomulu-sistemler.html) | yok, etkileşimli sayfa |

## Notlar nasıl okunur?

- İlk sayfadaki konu haritasında yıldızlar finaldeki ağırlığı gösterir: ★★★ önce çalış, ★ göz gezdir.
- Mavi kutu tanım, sarı kutu bölüm özeti, kırmızı kutu tuzak soru, mor kutu ders notundaki düzeltmedir.
- Sınava az kaldıysa yalnız sarı kutuları oku. Son sayfa son tekrar listesidir.

Bir hata gördüysen [buradan bildir](https://github.com/eyupcalskanozturk-tr/final-notlari/issues/new).

## Güncelleme (depo sahibi için)

Ana notlar OneDrive'daki ders klasörlerinde durur. Değiştikten sonra:

```powershell
python yayinla.py
git add -A
git commit -m "Notlar güncellendi"
git push
```

Gömülü Sistemler sayfası için `python gomulu.py` çalıştırılır.

`yayinla.py` notları kopyalar, telefona uygun hâle getirir, PDF'leri yeniden üretir ve ana sayfadaki sayfa sayılarını yeniler.
