"""
Yardımcı fonksiyonlar ve araçlar
"""
import os
import time
from datetime import datetime
from functools import wraps
import logging

# Logging ayarları
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('scraper.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


def timer(func):
    """Fonksiyon çalışma süresini ölçer"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        logger.info(f"{func.__name__} çalışma süresi: {end_time - start_time:.2f} saniye")
        return result
    return wrapper


def retry(max_attempts=3, delay=1):
    """Hata durumunda fonksiyonu tekrar dener"""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            attempts = 0
            while attempts < max_attempts:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    attempts += 1
                    if attempts >= max_attempts:
                        logger.error(f"{func.__name__} başarısız oldu: {str(e)}")
                        raise
                    logger.warning(f"{func.__name__} hata aldı, tekrar deneniyor ({attempts}/{max_attempts})")
                    time.sleep(delay)
            return None
        return wrapper
    return decorator


def ensure_dir(directory):
    """Klasörün var olduğundan emin olur, yoksa oluşturur"""
    if not os.path.exists(directory):
        os.makedirs(directory)
        logger.info(f"Klasör oluşturuldu: {directory}")


def get_timestamp():
    """Zaman damgası döndürür"""
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def format_price(price):
    """Fiyat formatını düzenler"""
    if isinstance(price, str):
        # Türkçe binlik ayracı (.) ve ondalık ayracı (,) için
        price = price.replace('.', '').replace(',', '.')
        try:
            return float(price)
        except ValueError:
            return None
    return price


def clean_text(text):
    """Metni temizler"""
    if text:
        return text.strip().replace('\n', ' ').replace('\r', '')
    return ''
