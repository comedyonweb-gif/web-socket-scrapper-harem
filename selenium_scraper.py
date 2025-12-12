"""
Selenium ile web scraping - Dinamik içerik için
En hızlı yöntemlerden biri çünkü JavaScript render edilmiş içeriği çekebilir
"""
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import time
import os
import glob
from datetime import datetime
from config import *
from utils import timer, retry, logger
from data_exporter import DataExporter


class SeleniumScraper:
    """Selenium tabanlı web scraper"""
    
    def __init__(self, headless=HEADLESS_MODE):
        self.headless = headless
        self.driver = None
        self.exporter = DataExporter()
    
    def setup_driver(self):
        """Chrome driver'ı yapılandır"""
        chrome_options = Options()
        
        if self.headless:
            chrome_options.add_argument('--headless=new')
        
        # Performans iyileştirmeleri
        chrome_options.add_argument('--disable-gpu')
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-blink-features=AutomationControlled')
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        
        # User agent
        chrome_options.add_argument(f'user-agent={REQUEST_HEADERS["User-Agent"]}')
        
        # Driver oluştur - ChromeDriverManager ile doğru binary path al
        from webdriver_manager.chrome import ChromeDriverManager
        import os
        
        driver_path = ChromeDriverManager().install()
        # webdriver-manager bazen klasör döndürür, chromedriver.exe dosyasını bul
        if os.path.isdir(driver_path):
            driver_path = os.path.join(driver_path, 'chromedriver.exe')
        elif not driver_path.endswith('chromedriver.exe'):
            # Klasör içindeki chromedriver.exe'yi bul
            import glob
            exe_path = glob.glob(os.path.join(os.path.dirname(driver_path), '**/chromedriver.exe'), recursive=True)
            if exe_path:
                driver_path = exe_path[0]
        
        logger.info(f"ChromeDriver path: {driver_path}")
        service = Service(driver_path)
        self.driver = webdriver.Chrome(service=service, options=chrome_options)
        
        # Timeout ayarları
        self.driver.implicitly_wait(IMPLICIT_WAIT)
        self.driver.set_page_load_timeout(PAGE_LOAD_TIMEOUT)
        
        logger.info("Chrome driver başlatıldı")
    
    @timer
    @retry(max_attempts=RETRY_COUNT)
    def scrape_gold_prices(self):
        """Altın fiyatlarını çek"""
        if not self.driver:
            self.setup_driver()
        
        logger.info(f"Sayfa açılıyor: {TARGET_URL}")
        self.driver.get(TARGET_URL)
        
        # Sayfanın yüklenmesini bekle
        time.sleep(3)  # Grafik ve verilerin yüklenmesi için
        
        # Sayfa kaynağını al
        page_source = self.driver.page_source
        soup = BeautifulSoup(page_source, 'lxml')
        
        # Veriyi çek (site yapısına göre güncellenecek)
        data = self._parse_gold_data(soup)
        
        logger.info(f"{len(data)} adet veri çekildi")
        return data
    
    def _parse_gold_data(self, soup):
        """HTML'den altın fiyat verilerini parse et"""
        data = []
        
        try:
            # Alış fiyatı (id="priceAlis")
            price_alis_element = soup.find('span', id='priceAlis')
            price_alis = price_alis_element.text.strip() if price_alis_element else 'N/A'
            
            # Satış fiyatı (id="priceSatis")
            price_satis_element = soup.find('span', id='priceSatis')
            price_satis = price_satis_element.text.strip() if price_satis_element else 'N/A'
            
            # Değişim (id="priceDegisim")
            price_degisim_element = soup.find('span', id='priceDegisim')
            price_degisim = price_degisim_element.text.strip() if price_degisim_element else 'N/A'
            
            # Ürün adı (id="chartCurrencyName")
            currency_name_element = soup.find(id='chartCurrencyName')
            currency_name = currency_name_element.text.strip() if currency_name_element else 'Altın'
            
            if price_alis != 'N/A' or price_satis != 'N/A':
                data.append({
                    'Tarih': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                    'Ürün': currency_name,
                    'Alış Fiyatı': price_alis,
                    'Satış Fiyatı': price_satis,
                    'Değişim': price_degisim,
                })
                logger.info(f"{currency_name} - Alış: {price_alis}, Satış: {price_satis}, Değişim: {price_degisim}")
            else:
                logger.warning("Fiyat elementleri bulunamadı!")
            
        except Exception as e:
            logger.error(f"Veri parse hatası: {str(e)}")
        
        return data
    
    def save_screenshot(self, filename='screenshot.png'):
        """Sayfa ekran görüntüsü al"""
        if self.driver:
            filepath = os.path.join(OUTPUT_DIR, filename)
            self.driver.save_screenshot(filepath)
            logger.info(f"Ekran görüntüsü kaydedildi: {filepath}")
    
    def close(self):
        """Driver'ı kapat"""
        if self.driver:
            self.driver.quit()
            logger.info("Chrome driver kapatıldı")
    
    def run(self, export_format='xlsx'):
        """Scraping işlemini çalıştır ve veriyi kaydet"""
        try:
            data = self.scrape_gold_prices()
            
            if data:
                filepath = self.exporter.export(data, format_type=export_format)
                logger.info(f"Toplam {len(data)} veri {export_format} formatında kaydedildi")
                return filepath
            else:
                logger.warning("Veri bulunamadı!")
                return None
                
        except Exception as e:
            logger.error(f"Scraping hatası: {str(e)}")
            raise
        finally:
            self.close()


if __name__ == "__main__":
    scraper = SeleniumScraper(headless=False)  # Test için headless=False
    scraper.run(export_format='xlsx')
