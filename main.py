"""
Ana script - Tüm scraper'ları buradan çalıştır
"""
import argparse
import sys
from selenium_scraper import SeleniumScraper
from requests_scraper import RequestsScraper
from async_scraper import AsyncScraper
from utils import logger
from config import DATA_FORMAT


def main():
    """Ana fonksiyon"""
    parser = argparse.ArgumentParser(description='Altın Fiyatları Web Scraper')
    
    parser.add_argument(
        '--method',
        choices=['selenium', 'requests', 'async'],
        default='selenium',
        help='Kullanılacak scraping yöntemi (varsayılan: selenium)'
    )
    
    parser.add_argument(
        '--format',
        choices=['csv', 'xlsx', 'json'],
        default=DATA_FORMAT,
        help=f'Çıktı formatı (varsayılan: {DATA_FORMAT})'
    )
    
    parser.add_argument(
        '--headless',
        action='store_true',
        help='Selenium için headless mod (tarayıcı gösterilmez)'
    )
    
    args = parser.parse_args()
    
    logger.info("=" * 60)
    logger.info("ALTIN FİYATLARI WEB SCRAPER")
    logger.info("=" * 60)
    logger.info(f"Yöntem: {args.method}")
    logger.info(f"Çıktı formatı: {args.format}")
    
    try:
        if args.method == 'selenium':
            logger.info("Selenium scraper başlatılıyor...")
            scraper = SeleniumScraper(headless=args.headless)
            filepath = scraper.run(export_format=args.format)
        
        elif args.method == 'requests':
            logger.info("Requests scraper başlatılıyor...")
            scraper = RequestsScraper()
            filepath = scraper.run(export_format=args.format)
        
        elif args.method == 'async':
            logger.info("Async scraper başlatılıyor...")
            scraper = AsyncScraper()
            filepath = scraper.run(export_format=args.format)
        
        if filepath:
            logger.info("=" * 60)
            logger.info(f"✓ BAŞARILI! Veri kaydedildi: {filepath}")
            logger.info("=" * 60)
            return 0
        else:
            logger.error("Veri çekilemedi!")
            return 1
    
    except Exception as e:
        logger.error(f"Hata oluştu: {str(e)}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
