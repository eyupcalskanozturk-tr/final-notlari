"""Gömülü Sistemler çalışma sayfasını OneDrive'daki ana dosyadan siteye kopyalar.

Kullanım:  python gomulu.py
Kişisel ifadeleri genel hâle getirir, "Tüm notlar" bağlantısını ekler.
Ana dosyada bir ifade değişirse betik hata verip durur, sayfa yarım çıkmaz.
"""
import pathlib
import re

KOK = pathlib.Path(__file__).resolve().parent
KAYNAK = pathlib.Path(r"C:\Users\eyupc\OneDrive\Desktop\Okul\Gömülü Sistemler\Gomulu_Final_Calisma.html")

DEGISIM = [
    ("PWM sorusu da bu deneyin notunda var.", "PWM konusu da bu deneyde geçiyor."),
    ("Kenarda “Serial kısmını çöz” notun var. Eşiği", "Serial kısmı önemli. Eşiği"),
    ("attach’in anlamını bil, notunda işaretli: servo", "attach’in anlamını bil: servo"),
    ("Föyde 0 yazıp A0 yapman bu yüzden sorun çıkarmaz.", "Föyde 0 yazması bu yüzden sorun çıkarmaz."),
    ("Notunda “tanım olarak sorulur” yazıyor. Önce tanımı ezberle.", "Tanım olarak sorulabilir. Önce tanımı ezberle."),
    ("Notunda ilk iki satır işaretli. Kütüphane adını", "Derste ilk iki satır vurgulandı. Kütüphane adını"),
    ("Hoca bu satıra bakacak: < >", "Bu satırda şunlara dikkat et: < >"),
    ("Föylerin kenarına aldığın notlar. Derste üzerinde durulan yerler bunlar.", "Derste üzerinde durulan yerler."),
    ("Notun: “hoca buna bakacak”. #include", "Bu iki satırı ezbere bil: #include"),
    ("Notun: “tanım olarak sorulur”. Sıcaklık", "Tanımını bil. Sıcaklık"),
    ("Notun: “anlamını bil”. Servo", "Anlamını bil. Servo"),
    ("Notun: “Serial kısmını çöz”. Seri", "Seri"),
    ("gelebilecek türden sorular olarak ben yazdım.", "alıştırma için hazırlanmış sorular."),
    ("<header><div class=\"in\"><b>Gömülü sistemler çalışma</b>",
     "<header><div class=\"in\"><a href=\"../\" style=\"color:#fff;flex-basis:100%\">← Tüm notlar</a><b>Gömülü sistemler çalışma</b>"),
]

metin = KAYNAK.read_text(encoding="utf-8")
for eski, yeni in DEGISIM:
    if metin.count(eski) != 1:
        raise SystemExit(f"Bulunamadı ya da birden fazla: {eski}")
    metin = metin.replace(eski, yeni)
kalan = re.findall(r".{20}\b(?:[Nn]otun(?:da)?\b|aldığın).{20}", metin)
if kalan:
    raise SystemExit(f"Kişisel ifade kaldı: {kalan}")
(KOK / "notlar" / "gomulu-sistemler.html").write_text(metin, encoding="utf-8", newline="\n")
print("notlar/gomulu-sistemler.html yazıldı")
