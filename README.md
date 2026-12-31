# YKS NetMetrics

YKS (TYT/AYT) deneme netlerini ve konu bazlı hataları takip eden masaüstü uygulaması.
Görsel Programlama dersi dönem projesi — Python, PyQt5, Qt Designer, MongoDB.

## Özellikler
- Öğretmen ve öğrenci girişi (şifreler PBKDF2 ile hash'li saklanır)
- Öğrenci ekleme, düzenleme, silme, arama ve sınıfa göre filtreleme
- TYT/AYT deneme ekleme ve silme (ders başına soru sayısı doğrulaması)
- Konu bazlı hata kaydı, konu otomatik tamamlama
- Deneme net grafiği ve en çok yanlış yapılan konular grafiği (TYT ve AYT ayrı)
- Öğretmen panelinde sınıf ve alan özeti
- Öğrenci kendi denemelerini ve hatalarını girebilir

## Kurulum
1. Python 3.13 ve MongoDB Community Server kurulu olmalı.
2. Bağımlılıklar:
   ```
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. MongoDB'yi başlat (pencere açık kalmalı):
   ```
   mongod --dbpath C:\data\db
   ```
4. (İsteğe bağlı) Örnek veri yükle:
   ```
   python ornek_veri.py
   ```
5. Uygulamayı çalıştır:
   ```
   python main.py
   ```

## Giriş bilgileri (ornek_veri.py sonrası)
| Rol | Kullanıcı adı | Şifre |
|---|---|---|
| Öğretmen | ogretmen1 | 1234 |
| Öğrenci | 1001 / 1002 / 1003 (okul no) | 1234 |

Veritabanı: `yks_vol2` (yerel MongoDB, `localhost:27017`).

## Klasör yapısı
- `arayuz/` PyQt ekranları (`.ui` dosyaları Qt Designer ile hazırlandı)
- `servisler/` iş kuralları ve doğrulama
- `veritabani/` MongoDB erişimi
- `yardimci/` şifre hash'leme, ders/soru sayıları
