from pathlib import Path

from PyQt5 import QtWidgets, uic

from servisler.ogrenci_servisi import ogrenci_hesabi_olustur, ogrenci_guncelle_hesabi

ALAN_KODLARI = {
    "Sayısal": "sayisal",
    "Eşit Ağırlık": "ea",
    "Sözel": "sozel",
}

ALAN_ADLARI = {v: k for k, v in ALAN_KODLARI.items()}


class OgrenciEkleDialog(QtWidgets.QDialog):
    def __init__(self, parent=None, duzenleme=None):
        super().__init__(parent)
        uic.loadUi(str(Path(__file__).parent / "ogrenci_ekle_dialog.ui"), self)
        self.lblHata.setText("")
        self.duzenleme = duzenleme
        self.btnKaydet.clicked.connect(self.kaydet)
        self.btnVazgec.clicked.connect(self.reject)

        if duzenleme is not None:
            self.setWindowTitle("Öğrenci Düzenle")
            self.txtAdSoyad.setText(duzenleme["ad_soyad"])
            self.txtOkulNo.setText(duzenleme["okul_no"])
            self.txtSinif.setText(duzenleme["sinif"])
            self.cmbAlan.setCurrentText(ALAN_ADLARI[duzenleme["alan"]])
            self.txtSifre.hide()

    def kaydet(self):
        ad_soyad = self.txtAdSoyad.text().strip()
        okul_no = self.txtOkulNo.text().strip()
        sinif = self.txtSinif.text().strip()
        alan = ALAN_KODLARI[self.cmbAlan.currentText()]

        if self.duzenleme is not None:
            basarili, hata = ogrenci_guncelle_hesabi(
                self.duzenleme["_id"], ad_soyad, okul_no, sinif, alan
            )
            if not basarili:
                self.lblHata.setText(hata)
                return
            self.accept()
            return

        sifre = self.txtSifre.text()
        ogrenci_id, hata = ogrenci_hesabi_olustur(ad_soyad, okul_no, sinif, alan, sifre)
        if hata:
            self.lblHata.setText(hata)
            return
        self.accept()