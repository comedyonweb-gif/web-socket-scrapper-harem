"""
Hızlı Kullanım - Direkt altın fiyatlarını çek ve göster
"""
from selenium_scraper import SeleniumScraper

# Scraper'ı çalıştır
scraper = SeleniumScraper(headless=True)  # headless=False tarayıcıyı gösterir
result = scraper.run(export_format='xlsx')

if result:
    print("\n" + "="*60)
    print("✓ VERİ BAŞARIYLA ÇEKİLDİ!")
    print(f"Dosya: {result}")
    print("="*60)
