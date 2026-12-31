from veritabani.kullanici_islemleri import kullanici_bul
from yardimci.guvenlik import sifre_dogrula


def giris_yap(kullanici_adi, sifre):
    kullanici = kullanici_bul(kullanici_adi)
    if kullanici is None:
        return None, "Kullanıcı adı veya şifre yanlış."
    if not sifre_dogrula(sifre, kullanici["sifre_hash"]):
        return None, "Kullanıcı adı veya şifre yanlış."
    return kullanici, None

