from pathlib import Path
from PyQt5 import QtCore, QtWidgets, uic
from bson import ObjectId
from veritabani.ogrenci_islemleri import ogrenci_bul
from arayuz.ogretmen.deneme_ekle_dialog import DenemeEkleDialog
from arayuz.ogretmen.grafik import Grafik
from servisler.deneme_servisi import deneme_listesi, deneme_ozeti, deneme_kaldir

ALAN_ADLARI = {"sayisal": "Sayısal", "ea": "Eşit Ağırlık", "sozel": "Sözel"}


class OgrenciDetaySayfasi(QtWidgets.QWidget):
    geri_istendi = QtCore.pyqtSignal()
    hata_istendi = QtCore.pyqtSignal(object, str, str)

    def __init__(self):
        super().__init__()
        uic.loadUi(str(Path(__file__).parent / "ogrenci_detay_sayfasi.ui"), self)
        self.ogrenci_id = None
        self.alan = None
        self.ad_soyad = ""
        self.tabloDenemeler.setColumnCount(4)
        self.tabloDenemeler.setHorizontalHeaderLabels(["Ad", "Tür", "Tarih", "Net"])
        self.btnGeri.clicked.connect(self.geri_istendi.emit)
        self.btnDenemeEkle.clicked.connect(self.deneme_ekle)
        self.btnHataEkle.clicked.connect(self.hata_sayfasini_ac)
        self.grafik = Grafik()
        yerlesim = QtWidgets.QHBoxLayout(self.kapGrafik)
        yerlesim.addWidget(self.tabloDenemeler, 1)
        yerlesim.addWidget(self.grafik, 2)
        self.tabloDenemeler.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.tabloDenemeler.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)
        self.btnDenemeSil.clicked.connect(self.deneme_sil)

    def yukle(self, ogrenci_id):
        self.ogrenci_id = ObjectId(ogrenci_id)
        ogrenci = ogrenci_bul(self.ogrenci_id)
        if ogrenci is None:
            return
        self.alan = ogrenci["alan"]
        self.ad_soyad = ogrenci["ad_soyad"]
        self.lblAd.setText(ogrenci["ad_soyad"])
        self.lblBilgi.setText(
            f"No: {ogrenci['okul_no']}   Sınıf: {ogrenci['sinif']}   "
            f"Alan: {ALAN_ADLARI.get(ogrenci['alan'], ogrenci['alan'])}"
        )
        self.denemeleri_yukle()

    def deneme_ekle(self):
        dialog = DenemeEkleDialog(self.ogrenci_id, self.alan, self)
        if dialog.exec_() == QtWidgets.QDialog.Accepted:
            self.denemeleri_yukle()
            QtWidgets.QMessageBox.information(self, "Bilgi", "Deneme kaydedildi.")

    def denemeleri_yukle(self):
        self.tabloDenemeler.setRowCount(0)
        denemeler = deneme_listesi(self.ogrenci_id)
        for d in denemeler:
            satir = self.tabloDenemeler.rowCount()
            self.tabloDenemeler.insertRow(satir)
            for kolon, anahtar in enumerate(["ad", "tur", "tarih", "net"]):
                hucre = QtWidgets.QTableWidgetItem(str(d[anahtar]))
                if kolon == 0:
                    hucre.setData(QtCore.Qt.UserRole, d["id"])
                self.tabloDenemeler.setItem(satir, kolon, hucre)

        o = deneme_ozeti(self.ogrenci_id)
        self.lblOzet.setText(
            f"Deneme: {o['sayi']}   Ortalama net: {o['ortalama']}   En yüksek: {o['en_yuksek']}"
        )
        self.grafik.net_cizgisi(denemeler)

    def hata_sayfasini_ac(self):
        self.hata_istendi.emit(self.ogrenci_id, self.alan, self.ad_soyad)

    def deneme_sil(self):
        satir = self.tabloDenemeler.currentRow()
        if satir < 0:
            QtWidgets.QMessageBox.information(self, "Bilgi", "Önce bir deneme seçin.")
            return
        hucre = self.tabloDenemeler.item(satir, 0)
        cevap = QtWidgets.QMessageBox.question(
            self, "Onay", f"{hucre.text()} denemesi silinsin mi?",
            QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No,
            QtWidgets.QMessageBox.No,
        )
        if cevap != QtWidgets.QMessageBox.Yes:
            return
        basarili, hata = deneme_kaldir(hucre.data(QtCore.Qt.UserRole))
        if not basarili:
            QtWidgets.QMessageBox.warning(self, "Hata", hata)
            return
        self.denemeleri_yukle()