from veritabani.baglanti import VERITABANI

KULLANICILAR = VERITABANI["kullanicilar"]

def kullanici_ekle (ad_soyad, kullanici_adi, sifre_hash, rol):
    sonuc = KULLANICILAR.insert_one({
        "ad_soyad": ad_soyad,
        "kullanici_adi": kullanici_adi,
        "sifre_hash": sifre_hash,
        "rol": rol,
    })
    return sonuc.inserted_id

def kullanici_bul(kullanici_adi):
     return KULLANICILAR.find_one({"kullanici_adi": kullanici_adi})

def kullanici_sil(kullanici_id):
    sonuc = KULLANICILAR.delete_one({"_id": kullanici_id})
    return sonuc.deleted_count

def kullanici_guncelle_adi(kullanici_id, yeni_adi):
    sonuc = KULLANICILAR.update_one(
        {"_id": kullanici_id},
        {"$set": {"kullanici_adi": yeni_adi}},
    )
    return sonuc.modified_count
