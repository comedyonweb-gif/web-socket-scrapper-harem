"""
Requests + BeautifulSoup ile web scraping
Statik içerik için en hızlı yöntem
"""
import requests
from bs4 import BeautifulSoup
import json
from datetime import datetime
from config import *
from utils import timer, retry, logger
from data_exporter import DataExporter


class RequestsScraper:
    """Requests tabanlı web scraper - En hızlı yöntem"""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update(REQUEST_HEADERS)
        self.exporter = DataExporter()
    
    @timer
    @retry(max_attempts=RETRY_COUNT)
    def scrape_gold_prices(self):
        """Altın fiyatlarını çek"""
        logger.info(f"Sayfa çekiliyor: {TARGET_URL}")
        
        response = self.session.get(TARGET_URL, timeout=TIMEOUT)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'lxml')
        
        # Veriyi parse et
        data = self._parse_gold_data(soup, response.text)
        
        logger.info(f"{len(data)} adet veri çekildi")
        return data
    
    def _parse_gold_data(self, soup, html_content):
        """HTML'den altın fiyat verilerini parse et"""
        data = []
        
        try:
            # Ana hedef: id="priceAlis" ve id="priceSatis"
            price_alis_element = soup.find('span', id='priceAlis')
            price_alis = price_alis_element.text.strip() if price_alis_element else 'N/A'
            
            price_satis_element = soup.find('span', id='priceSatis')
            price_satis = price_satis_element.text.strip() if price_satis_element else 'N/A'
            
            price_degisim_element = soup.find('span', id='priceDegisim')
            price_degisim = price_degisim_element.text.strip() if price_degisim_element else 'N/A'
            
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
                logger.warning("priceAlis veya priceSatis elementleri bulunamadı!")
        
        except Exception as e:
            logger.error(f"Parse hatası: {str(e)}")
        
        return data
    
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


if __name__ == "__main__":
    scraper = RequestsScraper()
    scraper.run(export_format='xlsx')
