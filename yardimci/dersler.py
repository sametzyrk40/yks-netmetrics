TYT = {
    "Türkçe": 40, "Tarih": 5, "Coğrafya": 5, "Felsefe": 5, "Din": 5,
    "Matematik": 40, "Fizik": 7, "Kimya": 7, "Biyoloji": 6,
}
AYT = {
    "sayisal": {"Matematik": 40, "Fizik": 14, "Kimya": 13, "Biyoloji": 13},
    "ea": {"Matematik": 40, "Edebiyat": 24, "Tarih-1": 10, "Coğrafya-1": 6},
    "sozel": {"Edebiyat": 24, "Tarih-1": 10, "Coğrafya-1": 6,
              "Tarih-2": 11, "Coğrafya-2": 11, "Felsefe": 12, "Din": 6},
}

def dersler_getir(tur, alan):
    return TYT if tur.upper() == "TYT" else AYT[alan]