import sys
import traceback
from PyQt5 import QtWidgets
from arayuz.giris.giris_ekrani import GirisEkrani
from arayuz.ogretmen.ogretmen_ana import OgretmenAna
from arayuz.ogrenci.ogrenci_ana import OgrenciAna
from veritabani.ogrenci_islemleri import ogrenci_bul_kullanici
from veritabani.baglanti import baglanti_kontrol
from veritabani.indexler import indeksleri_olustur

acik_pencereler = []


def hata_yakala(tur, deger, iz):
    traceback.print_exception(tur, deger, iz)
    QtWidgets.QMessageBox.critical(
        None, "Beklenmeyen Hata",
        "İşlem yapılamadı. Veritabanı çalışıyor mu kontrol edin.\n\n" + str(deger)
    )


def giris_sonrasi(kullanici):
    if kullanici.get("rol") == "ogretmen":
        panel = OgretmenAna()
    else:
        ogrenci = ogrenci_bul_kullanici(kullanici["_id"])
        if ogrenci is None:
            QtWidgets.QMessageBox.warning(None, "Hata", "Öğrenci kaydı bulunamadı.")
            return
        panel = OgrenciAna(ogrenci["_id"])
    panel.show()
    acik_pencereler.append(panel)


if __name__ == "__main__":
    uygulama = QtWidgets.QApplication(sys.argv)
    sys.excepthook = hata_yakala
    if not baglanti_kontrol():
        QtWidgets.QMessageBox.critical(
            None, "Veritabanı Hatası",
            "MongoDB'ye bağlanılamadı.\nmongod.exe çalışıyor mu kontrol edin."
        )
        sys.exit(1)
    try:
        indeksleri_olustur()
    except Exception as hata:
        print("İndeks oluşturulamadı:", hata)
    giris = GirisEkrani()
    giris.giris_basarili.connect(lambda kullanici: (giris.hide(), giris_sonrasi(kullanici)))
    giris.show()
    acik_pencereler.append(giris)
    sys.exit(uygulama.exec_())