"""Örnek veri: 1 öğretmen, 3 öğrenci, birkaç deneme ve hata kaydı ekler.

Çalıştırma:  python ornek_veri.py
Öğretmen girişi : ogretmen1 / 1234
Öğrenci girişi  : okul no / 1234  (örn. 1001 / 1234)
"""
from veritabani.indexler import indeksleri_olustur
from veritabani.kullanici_islemleri import kullanici_ekle, kullanici_bul
from yardimci.guvenlik import sifre_hashle
from servisler.ogrenci_servisi import ogrenci_hesabi_olustur
from servisler.deneme_servisi import deneme_olustur
from servisler.hata_servisi import hata_olustur
from yardimci.dersler import dersler_getir

SIFRE = "1234"

OGRENCILER = [
    ("Ayşe Yılmaz", "1001", "12-A", "sayisal"),
    ("Mehmet Kaya", "1002", "12-B", "ea"),
    ("Elif Demir", "1003", "11-A", "sozel"),
]

HATALAR = [
    ("TYT", "Matematik", "Problemler", 4),
    ("TYT", "Türkçe", "Paragraf", 3),
    ("TYT", "Fizik", "Kuvvet ve Hareket", 2),
    ("AYT", "Matematik", "Türev", 5),
]


def netler_uret(tur, alan, oran):
    sonuc = {}
    for ders, soru in dersler_getir(tur, alan).items():
        sonuc[ders] = str(round(soru * oran))
    return sonuc


def main():
    indeksleri_olustur()

    if kullanici_bul("ogretmen1") is None:
        kullanici_ekle("Öğretmen", "ogretmen1", sifre_hashle(SIFRE), "ogretmen")
        print("Öğretmen eklendi: ogretmen1 /", SIFRE)
    else:
        print("ogretmen1 zaten var, atlandı.")

    for ad, no, sinif, alan in OGRENCILER:
        ogrenci_id, hata = ogrenci_hesabi_olustur(ad, no, sinif, alan, SIFRE)
        if hata:
            print(f"{ad}: {hata} (atlandı)")
            continue
        print(f"Öğrenci eklendi: {ad} ({no})")
        for i, (tarih, oran) in enumerate([("2026-11-10", 0.45), ("2026-11-24", 0.55), ("2026-12-08", 0.65)], 1):
            deneme_olustur(ogrenci_id, f"TYT Deneme {i}", "TYT", tarih,
                           netler_uret("TYT", alan, oran), alan)
        deneme_olustur(ogrenci_id, "AYT Deneme 1", "AYT", "2026-12-15",
                       netler_uret("AYT", alan, 0.5), alan)
        if alan == "sayisal":
            for tur, ders, konu, adet in HATALAR:
                hata_olustur(ogrenci_id, tur, ders, konu, adet)

    print("Bitti.")


if __name__ == "__main__":
    main()
