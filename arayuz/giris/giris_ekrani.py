from pathlib import Path

from PyQt5 import QtCore, QtWidgets, uic

from servisler.kimlik_servisi import giris_yap


class GirisEkrani(QtWidgets.QWidget):
    giris_basarili = QtCore.pyqtSignal(dict)

    def __init__(self):
        super().__init__()
        ui_yolu = Path(__file__).parent / "giris_ekrani.ui"
        uic.loadUi(str(ui_yolu), self)

        self.txtSifre.setEchoMode(QtWidgets.QLineEdit.Password)
        self.btnGiris.setAutoDefault(False)
        self.btnGiris.clicked.connect(self.giris_dene)
        self.txtSifre.returnPressed.connect(self.giris_dene)
        self.txtKullaniciAdi.returnPressed.connect(self.txtSifre.setFocus)
        self._mesaj("")

    def giris_dene(self):
        kullanici_adi = self.txtKullaniciAdi.text().strip()
        sifre = self.txtSifre.text()

        if not kullanici_adi or not sifre:
            self._mesaj("Kullanıcı adı ve şifre boş bırakılamaz.")
            return

        kullanici, hata = giris_yap(kullanici_adi, sifre)
        if hata:
            self._mesaj(hata)
            self.txtSifre.selectAll()
            self.txtSifre.setFocus()
            return

        self._mesaj("")
        self.txtSifre.clear()
        self.giris_basarili.emit(kullanici)

    def temizle(self):
        self.txtKullaniciAdi.clear()
        self.txtSifre.clear()
        self._mesaj("")
        self.txtKullaniciAdi.setFocus()

    def _mesaj(self, metin):
        self.lblHata.setText(metin)