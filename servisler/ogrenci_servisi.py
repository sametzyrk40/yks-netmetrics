from veritabani.kullanici_islemleri import kullanici_ekle, kullanici_sil
from veritabani.ogrenci_islemleri import ogrenci_ekle
from yardimci.guvenlik import sifre_hashle
from veritabani.ogrenci_islemleri import ogrenci_listele
from veritabani.ogrenci_islemleri import ogrenci_bul
from veritabani.ogrenci_islemleri import ogrenci_bul_okul_no
from veritabani.ogrenci_islemleri import ogrenci_guncelle
from veritabani.kullanici_islemleri import kullanici_guncelle_adi
from veritabani.ogrenci_islemleri import ogrenci_sil
from bson import ObjectId
from collections import Counter
from veritabani.deneme_islemleri import ogrencinin_denemelerini_sil
from veritabani.hata_islemleri import ogrencinin_hatalarini_sil
from veritabani.kullanici_islemleri import kullanici_bul


def ogrenci_hesabi_olustur(ad_soyad, okul_no, sinif, alan, sifre):
    if not ad_soyad or not okul_no or not alan or not sifre:
        return None, "Ad soyad, okul no, alan, sifre boş olamaz."

    if ogrenci_bul_okul_no(okul_no) is not None or kullanici_bul(okul_no) is not None:
        return None, "Bu okul no ile bir kayıt zaten var."

    kullanici_id = kullanici_ekle(ad_soyad, okul_no, sifre_hashle(sifre), "ogrenci")
    try:
        ogrenci_id = ogrenci_ekle(ad_soyad, okul_no, sinif, alan, kullanici_id)
    except Exception:
        kullanici_sil(kullanici_id)
        raise
    return ogrenci_id, None


def ogrenci_listesi(ad_arama=None, sinif=None):
    sonuc = []
    for ogrenci in ogrenci_listele():
        ad_soyad = ogrenci.get("ad_soyad", "")
        ogrenci_sinifi = ogrenci.get("sinif", "")

        if ad_arama and ad_arama.lower() not in ad_soyad.lower():
            continue
        if sinif and ogrenci_sinifi != sinif:
            continue

        sonuc.append({
            "id": str(ogrenci["_id"]),
            "ad_soyad": ad_soyad,
            "okul_no": ogrenci.get("okul_no", ""),
            "sinif": ogrenci_sinifi,
            "alan": ogrenci.get("alan", ""),
        })
    return sonuc

def ogrenci_guncelle_hesabi(ogrenci_id, ad_soyad, okul_no, sinif, alan):
    ogrenci_id = ObjectId(ogrenci_id)
    ogrenci = ogrenci_bul(ogrenci_id)
    if ogrenci is None:
        return False, "Öğrenci bulunamadı."

    baska = ogrenci_bul_okul_no(okul_no)
    if baska is not None and baska["_id"] != ogrenci_id:
        return False, "Bu okul no ile bir öğrenci zaten kayıtlı."

    ogrenci_guncelle(ogrenci_id, ad_soyad, okul_no, sinif, alan)

    if okul_no != ogrenci["okul_no"]:
        kullanici_guncelle_adi(ogrenci["kullanici_id"], okul_no)

    return True, None

def ogrenci_sil_hesabi(ogrenci_id):
    ogrenci_id = ObjectId(str(ogrenci_id))
    ogrenci = ogrenci_bul(ogrenci_id)
    if ogrenci is None:
        return False, "Öğrenci bulunamadı."

    ogrenci_sil(ogrenci_id)
    kullanici_sil(ogrenci["kullanici_id"])
    ogrencinin_denemelerini_sil(ogrenci_id)
    ogrencinin_hatalarini_sil(ogrenci_id)
    return True, None

def ogrenci_ozeti():
    ogrenciler = ogrenci_listele()
    return {
        "toplam": len(ogrenciler),
        "siniflar": dict(Counter(o.get("sinif", "-") for o in ogrenciler)),
        "alanlar": dict(Counter(o.get("alan", "-") for o in ogrenciler)),
    }