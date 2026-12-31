from veritabani.baglanti import VERITABANI

DENEMELER = VERITABANI["denemeler"]

def denemeleri_listele(ogrenci_id):
    return list(DENEMELER.find({"ogrenci_id": ogrenci_id}).sort("tarih", -1))

def deneme_ekle(ogrenci_id, ad, tur, tarih, netler, toplam_net):
    sonuc = DENEMELER.insert_one({
        "ogrenci_id": ogrenci_id, "ad": ad, "tur": tur,
        "tarih": tarih, "netler": netler, "net": toplam_net,
    })
    return sonuc.inserted_id

def deneme_sil(deneme_id):
    return DENEMELER.delete_one({"_id": deneme_id}).deleted_count

def ogrencinin_denemelerini_sil(ogrenci_id):
    return DENEMELER.delete_many({"ogrenci_id": ogrenci_id}).deleted_count