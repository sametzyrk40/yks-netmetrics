from collections import Counter
from datetime import date
from veritabani.hata_islemleri import hata_ekle, hatalari_listele, hata_konulari, konu_hatalarini_sil

def konu_kayitlarini_sil(ogrenci_id, tur, ders, konu):
    if konu_hatalarini_sil(ogrenci_id, tur, ders, konu) == 0:
        return False, "Kayıt bulunamadı."
    return True, None

def hata_olustur(ogrenci_id, tur, ders, konu, adet):
    konu = konu.strip()
    if not konu:
        return None, "Konu boş olamaz."
    if adet < 1:
        return None, "Adet en az 1 olmalı."
    hata_id = hata_ekle(ogrenci_id, tur, ders, konu, adet, date.today().isoformat())
    return hata_id, None

def konu_ozeti(ogrenci_id):
    sayac = Counter()
    for h in hatalari_listele(ogrenci_id):
        sayac[(h.get("tur", "-"), h["ders"], h["konu"])] += h["adet"]
    return [{"tur": t, "ders": d, "konu": k, "adet": a}
            for (t, d, k), a in sayac.most_common()]

def konu_onerileri(tur, ders):
    return sorted(hata_konulari(tur, ders))