from veritabani.baglanti import VERITABANI

OGRENCILER = VERITABANI["ogrenciler"]

def ogrenci_ekle(ad_soyad, okul_no, sinif, alan, kullanici_id):
    sonuc = OGRENCILER.insert_one({
        "ad_soyad": ad_soyad,
        "okul_no": okul_no,
        "sinif": sinif,
        "alan": alan,
        "kullanici_id": kullanici_id
    })
    return sonuc.inserted_id

def ogrenci_bul(ogrenci_id):
    return OGRENCILER.find_one({"_id": ogrenci_id})

def ogrenci_bul_kullanici(kullanici_id):
    return OGRENCILER.find_one({"kullanici_id": kullanici_id})

def ogrenci_bul_okul_no(okul_no):
    return OGRENCILER.find_one({"okul_no": okul_no})

def ogrenci_listele():
    return list(OGRENCILER.find({}))

def ogrenci_guncelle(ogrenci_id, ad_soyad, okul_no, sinif, alan):
    sonuc = OGRENCILER.update_one(
        {"_id": ogrenci_id},
        {"$set": {
            "ad_soyad": ad_soyad,
            "okul_no": okul_no,
            "sinif": sinif,
            "alan": alan,

        }},

    )
    return sonuc.modified_count


def ogrenci_sil(ogrenci_id):
    sonuc = OGRENCILER.delete_one({"_id": ogrenci_id})
    return sonuc.deleted_count











