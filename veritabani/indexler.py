from veritabani.baglanti import VERITABANI


def indeksleri_olustur():
    VERITABANI["kullanicilar"].create_index("kullanici_adi", unique=True)
    VERITABANI["ogrenciler"].create_index("okul_no", unique=True)