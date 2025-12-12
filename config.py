"""
Proje konfigürasyon ayarları
"""

# Hedef URL
TARGET_URL = "https://www.haremaltin.com/grafik?tip=altin&birim=ALTIN"

# Scraping Ayarları
HEADLESS_MODE = True  # Tarayıcıyı gösterme/gizleme
TIMEOUT = 10  # Sayfa yükleme timeout (saniye)
RETRY_COUNT = 3  # Hata durumunda tekrar deneme sayısı

# Veri Kayıt Ayarları
OUTPUT_DIR = "output"
DATA_FORMAT = "xlsx"  # csv, json, xlsx

# Selenium Ayarları
IMPLICIT_WAIT = 5  # Saniye
PAGE_LOAD_TIMEOUT = 15  # Saniye

# Request Ayarları
REQUEST_HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
    'Accept-Language': 'tr-TR,tr;q=0.9,en-US;q=0.8,en;q=0.7',
    'Accept-Encoding': 'gzip, deflate, br',
    'Connection': 'keep-alive',
}

# Async Ayarları
MAX_CONCURRENT_REQUESTS = 10
