# 🚀 Hızlı Altın Fiyatları Web Scraper

https://www.haremaltin.com/grafik?tip=altin&birim=ALTIN adresinden altın fiyat verilerini **en hızlı** şekilde çeken Python projesi.

## ✨ Özellikler

- 🎯 **3 Farklı Scraping Yöntemi**
  - **Selenium**: Dinamik içerik için (JavaScript render)
  - **Requests**: Statik içerik için (en hızlı)
  - **Async**: Çoklu URL için paralel işlem

- 📊 **Çoklu Çıktı Formatları**
  - Excel (.xlsx)
  - CSV (.csv)
  - JSON (.json)

- ⚡ **Performans Özellikleri**
  - Async/await ile paralel veri çekme
  - Otomatik tekrar deneme (retry)
  - Zaman ölçümü (timing)
  - Hata yönetimi ve loglama

## 📋 Gereksinimler

- Python 3.8 veya üzeri
- Chrome tarayıcı (Selenium için)

## 🔧 Kurulum

### 1. Projeyi Klonlayın

```bash
git clone <repo-url>
cd VERİ-CEKME
```

### 2. Virtual Environment Oluşturun (Önerilen)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Paketleri Yükleyin

```bash
pip install -r requirements.txt
```

## 🚀 Kullanım

### Temel Kullanım

```bash
# Selenium ile (varsayılan)
python main.py

# Requests ile (en hızlı - statik içerik için)
python main.py --method requests

# Async ile (çoklu URL için)
python main.py --method async
```

### Gelişmiş Kullanım

```bash
# Headless modda çalıştır (tarayıcı gösterilmez)
python main.py --method selenium --headless

# Farklı format seç
python main.py --method selenium --format csv
python main.py --method requests --format json

# Tüm seçenekler
python main.py --method selenium --format xlsx --headless
```

### Doğrudan Script Çalıştırma

```bash
# Selenium scraper
python selenium_scraper.py

# Requests scraper
python requests_scraper.py

# Async scraper
python async_scraper.py
```

## 📁 Proje Yapısı

```
VERİ-CEKME/
├── .github/
│   └── copilot-instructions.md    # GitHub Copilot ayarları
├── main.py                        # Ana çalıştırma scripti
├── selenium_scraper.py            # Selenium ile scraping
├── requests_scraper.py            # Requests ile scraping
├── async_scraper.py               # Async scraping
├── config.py                      # Konfigürasyon ayarları
├── utils.py                       # Yardımcı fonksiyonlar
├── data_exporter.py               # Veri dışa aktarma
├── requirements.txt               # Python paketleri
├── .gitignore                     # Git ignore dosyası
├── output/                        # Çıktı dosyaları (otomatik oluşur)
└── README.md                      # Bu dosya
```

## ⚙️ Konfigürasyon

[config.py](config.py) dosyasından ayarları değiştirebilirsiniz:

```python
# Hedef URL
TARGET_URL = "https://www.haremaltin.com/grafik?tip=altin&birim=ALTIN"

# Scraping Ayarları
HEADLESS_MODE = True        # Tarayıcı gösterilsin mi?
TIMEOUT = 10                # İstek timeout (saniye)
RETRY_COUNT = 3             # Hata durumunda tekrar sayısı

# Veri Kayıt
OUTPUT_DIR = "output"       # Çıktı klasörü
DATA_FORMAT = "xlsx"        # Varsayılan format
```

## 🎯 Hangi Yöntemi Kullanmalı?

### Selenium (`--method selenium`)
✅ **Ne zaman kullanılır:**
- Sayfa JavaScript ile dinamik içerik yüklüyorsa
- AJAX istekleri varsa
- Sayfada etkileşim gerekiyorsa (tıklama, scroll vb.)

❌ **Dezavantajları:**
- Daha yavaş (tarayıcı açar)
- Daha fazla kaynak kullanır

### Requests (`--method requests`)
✅ **Ne zaman kullanılır:**
- Statik HTML içerik varsa
- API endpoint'leri varsa
- Hız kritikse

✅ **Avantajları:**
- En hızlı yöntem
- Az kaynak kullanır

### Async (`--method async`)
✅ **Ne zaman kullanılır:**
- Çok sayıda URL var
- Paralel veri çekme gerekiyor

## 📊 Çıktı Formatları

Veriler `output/` klasörüne kaydedilir:

```bash
output/
├── altin_fiyat_20231212_143022.xlsx
├── altin_fiyat_20231212_143045.csv
└── altin_fiyat_20231212_143100.json
```

## 🔍 Hata Ayıklama

### Log Dosyası
Tüm işlemler `scraper.log` dosyasına kaydedilir:

```bash
# Log dosyasını görüntüle
type scraper.log       # Windows
cat scraper.log        # Linux/Mac
```

### Test Modu
Selenium'u görsel olarak test etmek için:

```bash
python selenium_scraper.py
# veya
python main.py --method selenium
# (headless olmadan varsayılan olarak tarayıcı görünür)
```

## 🛠️ Geliştirme

### Site Yapısını Analiz Etme

1. Sayfayı ziyaret edin
2. F12 ile Developer Tools açın
3. HTML yapısını inceleyin
4. İlgili scraper'daki `_parse_gold_data()` fonksiyonunu güncelleyin

### Örnek Parse Kodu

```python
def _parse_gold_data(self, soup):
    data = []
    
    # Tablo bulma
    table = soup.find('table', class_='price-table')
    
    # Satırları işleme
    for row in table.find_all('tr')[1:]:
        cols = row.find_all('td')
        data.append({
            'Ürün': cols[0].text.strip(),
            'Fiyat': cols[1].text.strip(),
            'Değişim': cols[2].text.strip()
        })
    
    return data
```

## 📈 Performans İpuçları

1. **Statik içerik için**: `requests` kullanın (en hızlı)
2. **Dinamik içerik için**: `selenium --headless` kullanın
3. **Çoklu URL için**: `async` kullanın
4. **Network gecikmesi için**: `TIMEOUT` değerini artırın
5. **Kararsız bağlantı için**: `RETRY_COUNT` değerini artırın

## 🤝 Katkıda Bulunma

1. Fork yapın
2. Feature branch oluşturun (`git checkout -b feature/amazing`)
3. Commit yapın (`git commit -m 'Add amazing feature'`)
4. Push edin (`git push origin feature/amazing`)
5. Pull Request açın

## 📝 Lisans

Bu proje MIT lisansı altındadır.

## ⚠️ Uyarı

Web scraping yaparken:
- Site kullanım şartlarına uyun
- Robots.txt dosyasını kontrol edin
- Aşırı istek yapmayın (rate limiting)
- Yasal sorumluluk size aittir

## 🆘 Sorun Giderme

### Chrome Driver Hatası
```bash
# WebDriver Manager otomatik indirir, ama sorun olursa:
pip install --upgrade webdriver-manager
```

### Import Hatası
```bash
# Tüm paketleri tekrar yükleyin
pip install -r requirements.txt --force-reinstall
```

### Veri Bulunamadı
- Site yapısı değişmiş olabilir
- `_parse_gold_data()` fonksiyonunu güncelleyin
- Developer Tools ile HTML yapısını kontrol edin

## 📞 İletişim

Sorularınız için issue açabilirsiniz.

---

⭐ **Projeyi beğendiyseniz yıldız vermeyi unutmayın!**
