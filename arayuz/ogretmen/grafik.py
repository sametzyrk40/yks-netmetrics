import matplotlib
matplotlib.rcParams["font.size"] = 7
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from matplotlib.ticker import MaxNLocator


class Grafik(FigureCanvasQTAgg):
    def __init__(self):
        self.figure = Figure(figsize=(8, 3.5))
        self.eksenler = {
            "TYT": self.figure.add_subplot(1, 2, 1),
            "AYT": self.figure.add_subplot(1, 2, 2),
        }
        super().__init__(self.figure)

    def resizeEvent(self, olay):
        super().resizeEvent(olay)
        try:
            self.figure.tight_layout()
        except Exception:
            pass
        self.draw_idle()

    @staticmethod
    def _kisalt(yazi, n=16):
        return yazi if len(yazi) <= n else yazi[:n - 1] + "…"

    def _bos(self, eksen, yazi):
        eksen.text(0.5, 0.5, yazi, ha="center", va="center", transform=eksen.transAxes)
        eksen.set_xticks([])
        eksen.set_yticks([])

    def net_cizgisi(self, denemeler):
        for tur, eksen in self.eksenler.items():
            eksen.clear()
            seri = sorted((d for d in denemeler if d["tur"].upper() == tur),
                          key=lambda d: d["tarih"])
            if seri:
                x = list(range(len(seri)))
                eksen.plot(x, [d["net"] for d in seri], marker="o")
                eksen.set_xticks(x)
                eksen.set_xticklabels([d["tarih"][5:] for d in seri], rotation=30)
                eksen.set_ylabel("Net")
            else:
                self._bos(eksen, "Deneme yok")
            eksen.set_title(f"{tur} netleri")
        self.figure.tight_layout()
        self.draw()

    def konu_cubuklari(self, ozet):
        for tur, eksen in self.eksenler.items():
            eksen.clear()
            satirlar = [o for o in ozet if o["tur"].upper() == tur][:5]
            if satirlar:
                eksen.barh([self._kisalt(f"{o['ders']}: {o['konu']}") for o in satirlar],
                           [o["adet"] for o in satirlar], color="tab:red", height=0.5)
                eksen.invert_yaxis()
                eksen.xaxis.set_major_locator(MaxNLocator(integer=True))
                eksen.set_xlabel("Yanlış sayısı")
            else:
                self._bos(eksen, "Hata kaydı yok")
            eksen.set_title(f"{tur} - en çok yanlış")
        self.figure.tight_layout()
        self.draw()
