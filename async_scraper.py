"""
Asenkron web scraping - Çok sayıda istek için en hızlı yöntem
"""
import asyncio
import aiohttp
from bs4 import BeautifulSoup
from datetime import datetime
from config import *
from utils import timer, logger
from data_exporter import DataExporter


class AsyncScraper:
    """Asenkron web scraper - Çoklu URL için en hızlı"""
    
    def __init__(self):
        self.exporter = DataExporter()
    
    async def fetch(self, session, url):
        """Tek bir URL'den veri çek"""
        try:
            async with session.get(url, timeout=aiohttp.ClientTimeout(total=TIMEOUT)) as response:
                return await response.text()
        except Exception as e:
            logger.error(f"Fetch hatası ({url}): {str(e)}")
            return None
    
    async def fetch_all(self, urls):
        """Birden fazla URL'den paralel veri çek"""
        async with aiohttp.ClientSession(headers=REQUEST_HEADERS) as session:
            tasks = [self.fetch(session, url) for url in urls]
            return await asyncio.gather(*tasks)
    
    @timer
    def scrape_gold_prices(self, urls=None):
        """Altın fiyatlarını asenkron olarak çek"""
        if urls is None:
            urls = [TARGET_URL]
        
        logger.info(f"{len(urls)} URL'den veri çekiliyor...")
        
        # Async event loop
        loop = asyncio.get_event_loop()
        html_contents = loop.run_until_complete(self.fetch_all(urls))
        
        # Parse et
        all_data = []
        for html in html_contents:
            if html:
                soup = BeautifulSoup(html, 'lxml')
                data = self._parse_gold_data(soup)
                all_data.extend(data)
        
        logger.info(f"Toplam {len(all_data)} veri çekildi")
        return all_data
    
    def _parse_gold_data(self, soup):
        """HTML'den veriyi parse et"""
        data = []
        
        try:
            # Alış ve Satış fiyatlarını çek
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
            
        except Exception as e:
            logger.error(f"Parse hatası: {str(e)}")
        
        return data
    
    def run(self, urls=None, export_format='xlsx'):
        """Scraping işlemini çalıştır"""
        try:
            data = self.scrape_gold_prices(urls)
            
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
    scraper = AsyncScraper()
    scraper.run(export_format='xlsx')
