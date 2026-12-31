from pathlib import Path
from PyQt5 import QtCore, QtWidgets, uic
from yardimci.dersler import dersler_getir
from arayuz.ogretmen.grafik import Grafik
from servisler.hata_servisi import hata_olustur, konu_ozeti, konu_onerileri, konu_kayitlarini_sil



class HataSayfasi(QtWidgets.QWidget):
    geri_istendi = QtCore.pyqtSignal()

    def __init__(self):
        super().__init__()
        uic.loadUi(str(Path(__file__).parent / "hata_sayfasi.ui"), self)
        self.ogrenci_id = None
        self.alan = None
        self.tabloKonular.setColumnCount(4)
        self.tabloKonular.setHorizontalHeaderLabels(["Tür", "Ders", "Konu", "Yanlış"])

        self.tamamlayici = QtWidgets.QCompleter([], self)
        self.tamamlayici.setCaseSensitivity(QtCore.Qt.CaseInsensitive)
        self.tamamlayici.setFilterMode(QtCore.Qt.MatchContains)
        self.txtKonu.setCompleter(self.tamamlayici)

        self.cmbTur.currentTextChanged.connect(self.dersleri_doldur)
        self.cmbDers.currentTextChanged.connect(self.onerileri_guncelle)
        self.btnKaydet.clicked.connect(self.kaydet)
        self.btnGeri.clicked.connect(self.geri_istendi.emit)
        self.grafik = Grafik()
        yerlesim = QtWidgets.QHBoxLayout(self.kapGrafik)
        yerlesim.addWidget(self.tabloKonular, 1)
        yerlesim.addWidget(self.grafik, 2)
        ana = QtWidgets.QVBoxLayout(self)
        ana.addWidget(self.lblBaslik)
        ana.addWidget(self.cmbTur.parentWidget())
        ana.addWidget(self.lblHata)
        ana.addWidget(self.kapGrafik.parentWidget(), 1)
        ana.addWidget(self.btnKaydet.parentWidget())
        self.lblBaslik.setAlignment(QtCore.Qt.AlignCenter)
        self.lblHata.setStyleSheet("")
        self.lblHata.setText("")
        self.tabloKonular.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.tabloKonular.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)
        self.btnKonuSil.clicked.connect(self.konu_sil)

    def yukle(self, ogrenci_id, alan, ad_soyad):
        self.ogrenci_id = ogrenci_id
        self.alan = alan
        self.lblBaslik.setText(f"{ad_soyad} - Hata Analizi")
        self.dersleri_doldur()
        self.formu_temizle()
        self.konulari_yukle()

    def dersleri_doldur(self):
        self.cmbDers.clear()
        if self.alan is None:
            return
        self.cmbDers.addItems(list(dersler_getir(self.cmbTur.currentText(), self.alan)))

    def onerileri_guncelle(self):
        oneriler = konu_onerileri(self.cmbTur.currentText(), self.cmbDers.currentText())
        self.tamamlayici.setModel(QtCore.QStringListModel(oneriler, self.tamamlayici))

    def formu_temizle(self):
        self.txtKonu.clear()
        self.spnAdet.setValue(1)
        self.lblHata.setText("")

    def mesaj_goster(self, metin, hata=True):
        self.lblHata.setStyleSheet("color: #c0392b;" if hata else "color: #2e7d32;")
        self.lblHata.setText(metin)

    def kaydet(self):
        hata_id, hata = hata_olustur(
            self.ogrenci_id,
            self.cmbTur.currentText(),
            self.cmbDers.currentText(),
            self.txtKonu.text(),
            self.spnAdet.value(),
        )
        if hata:
            self.mesaj_goster(hata)
            return
        self.formu_temizle()
        self.onerileri_guncelle()
        self.konulari_yukle()
        self.mesaj_goster("Kaydedildi ✓", hata=False)

    def konulari_yukle(self):
        ozet = konu_ozeti(self.ogrenci_id)
        self.tabloKonular.setRowCount(0)
        for k in ozet:
            satir = self.tabloKonular.rowCount()
            self.tabloKonular.insertRow(satir)
            for kolon, anahtar in enumerate(["tur", "ders", "konu", "adet"]):
                self.tabloKonular.setItem(
                    satir, kolon, QtWidgets.QTableWidgetItem(str(k[anahtar]))
                )
        self.grafik.konu_cubuklari(ozet)

    def konu_sil(self):
        satir = self.tabloKonular.currentRow()
        if satir < 0:
            QtWidgets.QMessageBox.information(self, "Bilgi", "Önce bir konu seçin.")
            return
        tur, ders, konu = (self.tabloKonular.item(satir, k).text() for k in range(3))
        cevap = QtWidgets.QMessageBox.question(
            self, "Onay", f"{ders} - {konu} konusundaki tüm hata kayıtları silinsin mi?",
            QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No,
            QtWidgets.QMessageBox.No,
        )
        if cevap != QtWidgets.QMessageBox.Yes:
            return
        basarili, hata = konu_kayitlarini_sil(self.ogrenci_id, tur, ders, konu)
        if not basarili:
            QtWidgets.QMessageBox.warning(self, "Hata", hata)
            return
        self.onerileri_guncelle()
        self.konulari_yukle()