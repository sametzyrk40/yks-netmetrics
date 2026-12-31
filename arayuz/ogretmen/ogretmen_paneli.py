from pathlib import Path
from PyQt5 import QtWidgets, uic, QtCore
from veritabani.ogrenci_islemleri import ogrenci_bul
from bson import ObjectId
from servisler.ogrenci_servisi import ogrenci_listesi, ogrenci_sil_hesabi, ogrenci_hesabi_olustur, ogrenci_guncelle_hesabi, ogrenci_ozeti
from arayuz.ogretmen.ogrenci_ekle_dialog import OgrenciEkleDialog, ALAN_ADLARI

KOLONLAR = ["Ad Soyad", "Okul No", "Sınıf", "Alan"]
ALANLAR = ["ad_soyad", "okul_no", "sinif", "alan"]


class OgretmenPaneli(QtWidgets.QWidget):
    ogrenci_secildi = QtCore.pyqtSignal(str)
    def __init__(self):
        super().__init__()
        uic.loadUi(str(Path(__file__).parent / "ogretmen_paneli.ui"), self)

        self.tabloOgrenciler.cellDoubleClicked.connect(self.satir_ac)
        self.tabloOgrenciler.setColumnCount(len(KOLONLAR))
        self.tabloOgrenciler.setHorizontalHeaderLabels(KOLONLAR)
        self.tabloOgrenciler.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)
        self.tabloOgrenciler.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.tabloOgrenciler.horizontalHeader().setSectionResizeMode(
            QtWidgets.QHeaderView.Stretch
        )

        self.btnYenile.clicked.connect(self.yenile)
        self.btnOgrenciEkle.clicked.connect(self.ogrenci_ekle)
        self.btnSil.clicked.connect(self.ogrenci_sil)
        self.btnDuzenle.clicked.connect(self.ogrenci_duzenle)
        self.siniflari_doldur()
        self.txtArama.textChanged.connect(self.yenile)
        self.cmbSinif.currentIndexChanged.connect(self.yenile)
        self.siniflari_doldur()
        self.yenile()

    def yenile(self):
        ad_arama = self.txtArama.text().strip() or None
        sinif = self.cmbSinif.currentData()
        ogrenciler = ogrenci_listesi(ad_arama=ad_arama, sinif=sinif)

        self.tabloOgrenciler.clearContents()
        self.tabloOgrenciler.setRowCount(0)

        for satir, ogrenci in enumerate(ogrenciler):
            self.tabloOgrenciler.insertRow(satir)
            for kolon, alan in enumerate(ALANLAR):
                hucre = QtWidgets.QTableWidgetItem(str(ogrenci[alan]))
                if kolon == 0:
                    hucre.setData(QtCore.Qt.UserRole, ogrenci["id"])
                self.tabloOgrenciler.setItem(satir, kolon, hucre)

        self.lblBaslik.setText(f"Öğrenciler ({len(ogrenciler)})")
        o = ogrenci_ozeti()
        siniflar = ", ".join(f"{s}: {n}" for s, n in sorted(o["siniflar"].items()))
        alanlar = ", ".join(f"{ALAN_ADLARI.get(a, a)}: {n}" for a, n in o["alanlar"].items())
        self.lblOzet.setText(
            f"Toplam: {o['toplam']}   |   Sınıflar: {siniflar}   |   Alanlar: {alanlar}"
        )

    def ogrenci_ekle(self):
        dialog = OgrenciEkleDialog(self)
        if dialog.exec_() == QtWidgets.QDialog.Accepted:
            self.siniflari_doldur()
            self.yenile()


    def ogrenci_sil(self):
        satir = self.tabloOgrenciler.currentRow()
        if satir < 0:
            QtWidgets.QMessageBox.information(self, "Bilgi", "Önce bir öğrenci seçin.")
            return

        ogrenci_id = self.tabloOgrenciler.item(satir, 0).data(QtCore.Qt.UserRole)
        ad = self.tabloOgrenciler.item(satir, 0).text()

        cevap = QtWidgets.QMessageBox.question(
            self,
            "Onay",
            f"{ad} silinsin mi?",
            QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No,
            QtWidgets.QMessageBox.No,
        )
        if cevap != QtWidgets.QMessageBox.Yes:
            return

        basarili, hata = ogrenci_sil_hesabi(ogrenci_id)
        if not basarili:
            QtWidgets.QMessageBox.warning(self, "Hata", hata)
            return
        self.siniflari_doldur()
        self.yenile()

    def ogrenci_duzenle(self):
        satir = self.tabloOgrenciler.currentRow()
        if satir < 0:
            QtWidgets.QMessageBox.information(self, "Bilgi", "Önce bir öğrenci seçin.")
            return
        ogrenci_id = self.tabloOgrenciler.item(satir, 0).data(QtCore.Qt.UserRole)
        ogrenci = ogrenci_bul(ObjectId(ogrenci_id))
        if ogrenci is None:
            QtWidgets.QMessageBox.warning(self, "Hata", "Öğrenci bulunamadı.")
            return

        dialog = OgrenciEkleDialog(self, duzenleme=ogrenci)
        if dialog.exec_() == QtWidgets.QDialog.Accepted:
            self.siniflari_doldur()
            self.yenile()

    def satir_ac(self, satir, kolon):
        ogrenci_id = self.tabloOgrenciler.item(satir, 0).data(QtCore.Qt.UserRole)
        self.ogrenci_secildi.emit(ogrenci_id)

    def siniflari_doldur(self):
        secili = self.cmbSinif.currentData()
        self.cmbSinif.blockSignals(True)
        self.cmbSinif.clear()
        self.cmbSinif.addItem("Tüm sınıflar", None)
        for sinif in sorted({o["sinif"] for o in ogrenci_listesi() if o["sinif"]}):
            self.cmbSinif.addItem(sinif, sinif)
        self.cmbSinif.setCurrentIndex(max(self.cmbSinif.findData(secili), 0))
        self.cmbSinif.blockSignals(False)
