from yardimci.dersler import dersler_getir
from bson import ObjectId
from veritabani.deneme_islemleri import denemeleri_listele, deneme_ekle, deneme_sil

def deneme_kaldir(deneme_id):
    if deneme_sil(ObjectId(deneme_id)) == 0:
        return False, "Deneme bulunamadı."
    return True, None


def deneme_olustur(ogrenci_id, ad, tur, tarih, netler, alan):
    tur = tur.upper()
    if not ad:
        return None, "Deneme adı boş olamaz."
    sorular = dersler_getir(tur, alan)
    sonuc = {}
    for ders, metin in netler.items():
        try:
            net = float(metin.replace(",", ".") or 0)
        except ValueError:
            return None, f"{ders} neti sayı olmalı."
        if net < 0 or net > sorular[ders]:
            return None, f"{ders} neti 0-{sorular[ders]} arasında olmalı."
        sonuc[ders] = net
    return deneme_ekle(ogrenci_id, ad, tur, tarih, sonuc, sum(sonuc.values())), None

def deneme_listesi(ogrenci_id):
    return [{"id": str(d["_id"]), "ad": d["ad"], "tur": d["tur"].upper(), "tarih": d["tarih"], "net": d["net"]}
            for d in denemeleri_listele(ogrenci_id)]

def deneme_ozeti(ogrenci_id):
    netler = [d["net"] for d in deneme_listesi(ogrenci_id)]
    if not netler:
        return {"sayi": 0, "ortalama": 0, "en_yuksek": 0}
    return {
        "sayi": len(netler),
        "ortalama": round(sum(netler) / len(netler), 2),
        "en_yuksek": max(netler),
    }