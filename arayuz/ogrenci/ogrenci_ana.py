from PyQt5 import QtWidgets
from arayuz.ogretmen.ogrenci_detay_sayfasi import OgrenciDetaySayfasi
from arayuz.ogretmen.hata_sayfasi import HataSayfasi


class OgrenciAna(QtWidgets.QStackedWidget):
    def __init__(self, ogrenci_id):
        super().__init__()
        self.detay = OgrenciDetaySayfasi()
        self.hata = HataSayfasi()
        self.addWidget(self.detay)   # 0
        self.addWidget(self.hata)    # 1

        self.detay.btnGeri.hide()    # öğrenci için liste yok
        self.detay.hata_istendi.connect(self.hata_ac)
        self.hata.geri_istendi.connect(lambda: self.setCurrentIndex(0))
        self.detay.yukle(ogrenci_id)

    def hata_ac(self, ogrenci_id, alan, ad_soyad):
        self.hata.yukle(ogrenci_id, alan, ad_soyad)
        self.setCurrentIndex(1)