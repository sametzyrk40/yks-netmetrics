from veritabani.baglanti import VERITABANI

HATALAR = VERITABANI["hatalar"]

def hatalari_listele(ogrenci_id):
    return list(HATALAR.find({"ogrenci_id": ogrenci_id}).sort("tarih", -1))


def hata_ekle(ogrenci_id, tur, ders, konu, adet, tarih):
    sonuc = HATALAR.insert_one({
        "ogrenci_id": ogrenci_id, "tur": tur, "ders": ders,
        "konu": konu, "adet": adet, "tarih": tarih,
    })
    return sonuc.inserted_id

def hata_konulari(tur, ders):
    return HATALAR.distinct("konu", {"tur": tur, "ders": ders})

def konu_hatalarini_sil(ogrenci_id, tur, ders, konu):
    sonuc = HATALAR.delete_many({
        "ogrenci_id": ogrenci_id, "tur": tur, "ders": ders, "konu": konu,
    })
    return sonuc.deleted_count

def ogrencinin_hatalarini_sil(ogrenci_id):
    return HATALAR.delete_many({"ogrenci_id": ogrenci_id}).deleted_count