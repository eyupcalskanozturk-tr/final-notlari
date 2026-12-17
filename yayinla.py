"""Final notlarını OneDrive'daki ana dosyalardan alıp bu siteye kopyalar.

Kullanım:  python yayinla.py
Sonra:     git add -A && git commit -m "Notlar güncellendi" && git push

Ne yapar:
  1. Üç dersin ana HTML notunu notlar/ klasörüne kopyalar.
  2. Kişisel ifadeleri ("senin notunda" gibi) arkadaşlar için genel hâle getirir.
  3. Telefonda rahat okunsun diye küçük bir ekran stili ve üst çubuk ekler.
  4. Her notun PDF'ini Edge ile yeniden üretir (pdf/ klasörü).
  5. index.html'deki sayfa sayısı, dosya boyutu ve güncelleme tarihini yeniler.
"""
import datetime
import pathlib
import re
import shutil
import subprocess
import tempfile

from pypdf import PdfReader

KOK = pathlib.Path(__file__).resolve().parent
KAYNAK = pathlib.Path(r"C:\Users\eyupc\OneDrive\Desktop\Okul\MuratHoca")
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

DERSLER = [
    ("veri-tabani-1", KAYNAK / "VeriTabani" / "VT1_Final_Ana_Not.html", "Veri-Tabani-I-Final-Notu.pdf"),
    ("nesne-tabanli-programlama-1", KAYNAK / "NTP" / "NTP1_Final_Ana_Not.html", "NTP-I-Java-Final-Notu.pdf"),
    ("internet-programciligi-2", KAYNAK / "InternetProg" / "IP2_Final_Ana_Not.html", "Internet-Programciligi-II-Final-Notu.pdf"),
]

# Kişisel ifadeler -> herkes için (sıra önemli: özelden genele)
# Yeni metin eskisinden uzun olmasın: uzarsa PDF'te sayfa taşması olur.
DEGISIM = [
    (r"✎ Notundaki düzeltme", "✎ Ders notundaki düzeltme"),
    (r"Kendi notunda yanlış/eksik", "Ders notunda yanlış/eksik"),
    (r"senin haftalık notların", "haftalık ders notları"),
    (r"senin (\d+–\d+)\. hafta notların ve", r"\1. hafta ders notları ve"),
    (r"Final 1–4 notların", "Final 1–4 notları"),
    (r"hafta notların, İP Final 3 notun ve vize çalışma sayfan", "hafta ders notları, İP Final 3 notu ve vize sayfası"),
    (r"senin notlarında", "ders notlarında"),
    (r"senin notundan", "ders notundan"),
    (r"senin notunda", "ders notunda"),
    (r"Notundaki", "Nottaki"),
    (r"Notunda “", "Notta “"),
    (r"(?<![Dd]ers )notundaki", "nottaki"),
    (r"(?<![Dd]ers )notunda “", "notta “"),
]

EK_STIL = """
/* --- web yayını eki (yayinla.py) --- */
.ust-cubuk { display: none; }
@media screen {
  .ust-cubuk { display: flex; gap: 8px; justify-content: space-between; align-items: center; position: sticky; top: 0; z-index: 5;
    background: rgba(255,255,255,.95); backdrop-filter: blur(6px); border-bottom: 1px solid #d5d9e0;
    margin: -10px -14px 16px; padding: 9px 14px; font-size: 10pt; }
  .ust-cubuk a { font-weight: 600; color: #1f4e8c; }
  .ust-cubuk a.pdf { background: #1f4e8c; color: #fff; border-radius: 6px; padding: 4px 11px; }
  .kapak { min-height: 0; }
  svg { max-width: 100%; height: auto; }
}
@media screen and (max-width: 720px) {
  body { font-size: 15px; padding: 10px 10px 40px; }
  h1 { font-size: 25px; } h2 { font-size: 19px; }
  .iki, .lejant { grid-template-columns: 1fr !important; }
  table { display: block; overflow-x: auto; }
  .ust-cubuk { margin: -10px -10px 14px; }
}
"""


def html_hazirla(slug, kaynak, pdf_adi):
    metin = kaynak.read_text(encoding="utf-8")
    for eski, yeni in DEGISIM:
        metin = re.sub(eski, yeni, metin)
    metin = metin.replace("</style>", EK_STIL + "</style>", 1)
    cubuk = (f'<nav class="ust-cubuk"><a href="../">← Tüm notlar</a>'
             f'<a class="pdf" href="../pdf/{pdf_adi}" download>PDF indir</a></nav>')
    metin = metin.replace("<body>", "<body>\n" + cubuk, 1)
    hedef = KOK / "notlar" / f"{slug}.html"
    hedef.write_text(metin, encoding="utf-8")
    return hedef


def pdf_uret(html_yolu, pdf_yolu, profil):
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--user-data-dir={profil}", f"--print-to-pdf={pdf_yolu}", html_yolu.as_uri()],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def main():
    index = KOK / "index.html"
    sayfa = index.read_text(encoding="utf-8") if index.exists() else ""
    profil = tempfile.mkdtemp(prefix="edge-yayin-")
    try:
        for slug, kaynak, pdf_adi in DERSLER:
            html = html_hazirla(slug, kaynak, pdf_adi)
            pdf = KOK / "pdf" / pdf_adi
            pdf_uret(html, pdf, profil)
            adet = len(PdfReader(pdf).pages)
            mb = f"{pdf.stat().st_size / 1_048_576:.1f}".replace(".", ",") + " MB"
            print(f"{slug:30} {adet:3} sayfa  {mb}")
            sayfa = re.sub(rf'(data-sayfa="{slug}">)[^<]*', rf"\g<1>{adet}", sayfa)
            sayfa = re.sub(rf'(data-boyut="{slug}">)[^<]*', rf"\g<1>{mb}", sayfa)
    finally:
        shutil.rmtree(profil, ignore_errors=True)
    if sayfa:
        bugun = datetime.date.today()
        aylar = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz",
                 "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
        tarih = f"{bugun.day} {aylar[bugun.month - 1]} {bugun.year}"
        sayfa = re.sub(r'(<time data-guncel[^>]*>)[^<]*', rf"\g<1>{tarih}", sayfa)
        index.write_text(sayfa, encoding="utf-8")
        print("index.html güncellendi:", tarih)


if __name__ == "__main__":
    main()
