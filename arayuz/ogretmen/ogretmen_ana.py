from PyQt5 import QtWidgets
from arayuz.ogretmen.ogretmen_paneli import OgretmenPaneli
from arayuz.ogretmen.ogrenci_detay_sayfasi import OgrenciDetaySayfasi
from arayuz.ogretmen.hata_sayfasi import HataSayfasi


class OgretmenAna(QtWidgets.QStackedWidget):
    def __init__(self):
        super().__init__()
        self.liste = OgretmenPaneli()
        self.detay = OgrenciDetaySayfasi()
        self.hata = HataSayfasi()
        self.addWidget(self.liste)   # 0
        self.addWidget(self.detay)   # 1
        self.addWidget(self.hata)    # 2

        self.liste.ogrenci_secildi.connect(self.detay_ac)
        self.detay.geri_istendi.connect(self.listeye_don)
        self.detay.hata_istendi.connect(self.hata_ac)
        self.hata.geri_istendi.connect(lambda: self.setCurrentIndex(1))

    def detay_ac(self, ogrenci_id):
        self.detay.yukle(ogrenci_id)
        self.setCurrentIndex(1)

    def listeye_don(self):
        self.liste.yenile()
        self.setCurrentIndex(0)

    def hata_ac(self, ogrenci_id, alan, ad_soyad):
        self.hata.yukle(ogrenci_id, alan, ad_soyad)
        self.setCurrentIndex(2)