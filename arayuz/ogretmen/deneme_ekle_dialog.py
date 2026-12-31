from pathlib import Path
from PyQt5 import QtCore, QtWidgets, uic
from servisler.deneme_servisi import deneme_olustur
from yardimci.dersler import dersler_getir

class DenemeEkleDialog(QtWidgets.QDialog):
    def __init__(self, ogrenci_id, alan, parent=None):
        super().__init__(parent)
        uic.loadUi(str(Path(__file__).parent / "deneme_ekle_dialog.ui"), self)
        self.ogrenci_id = ogrenci_id
        self.alan = alan
        self.lblHata.setText("")
        self.dteTarih.setDate(QtCore.QDate.currentDate())
        self.form = QtWidgets.QFormLayout(self.kapDersler)
        self.netler = {}
        self.cmbTur.currentTextChanged.connect(self.dersleri_goster)
        self.btnKaydet.clicked.connect(self.kaydet)
        self.btnVazgec.clicked.connect(self.reject)
        self.dersleri_goster()

    def dersleri_goster(self):
        while self.form.rowCount():
            self.form.removeRow(0)
        self.netler = {}
        for ders, soru in dersler_getir(self.cmbTur.currentText(), self.alan).items():
            kutu = QtWidgets.QLineEdit()
            kutu.setPlaceholderText(f"0-{soru}")
            self.form.addRow(f"{ders} ({soru}):", kutu)
            self.netler[ders] = kutu

    def kaydet(self):
        ad = self.txtAd.text().strip()
        tur = self.cmbTur.currentText()
        tarih = self.dteTarih.date().toString("yyyy-MM-dd")
        netler = {ders: kutu.text() for ders, kutu in self.netler.items()}
        deneme_id, hata = deneme_olustur(self.ogrenci_id, ad, tur, tarih, netler, self.alan)
        if hata:
            self.lblHata.setText(hata)
            return
        self.accept()