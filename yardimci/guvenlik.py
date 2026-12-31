from veritabani.baglanti import VERITABANI
import hashlib
import hmac
import os

def sifre_hashle(sifre):
    tuz = os.urandom(16)
    hash_degeri = hashlib.pbkdf2_hmac("sha256", sifre.encode("utf-8"), tuz, 200_000)
    return tuz.hex() + ":" + hash_degeri.hex()


def sifre_dogrula(sifre, kayitli):
        tuz_hex, hash_hex = kayitli.split(":")
        yeni = hashlib.pbkdf2_hmac("sha256", sifre.encode("utf-8"), bytes.fromhex(tuz_hex), 200_000)
        return hmac.compare_digest(yeni.hex(), hash_hex)
