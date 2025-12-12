"""
Hızlı test scripti - Sayfanın HTML yapısını görmek için
"""
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import time
import os
import glob

def test_page():
    """Sayfayı aç ve HTML yapısını kaydet"""
    
    # Chrome options
    chrome_options = Options()
    chrome_options.add_argument('--disable-gpu')
    chrome_options.add_argument('--no-sandbox')
    
    # Driver path düzelt
    driver_path = ChromeDriverManager().install()
    if os.path.isdir(driver_path):
        driver_path = os.path.join(driver_path, 'chromedriver.exe')
    elif not driver_path.endswith('chromedriver.exe'):
        exe_path = glob.glob(os.path.join(os.path.dirname(driver_path), '**/chromedriver.exe'), recursive=True)
        if exe_path:
            driver_path = exe_path[0]
    
    print(f"ChromeDriver: {driver_path}")
    
    service = Service(driver_path)
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    try:
        url = "https://www.haremaltin.com/grafik?tip=altin&birim=ALTIN"
        print(f"\nSayfa açılıyor: {url}")
        driver.get(url)
        
        # Sayfanın yüklenmesini bekle
        time.sleep(5)
        
        # HTML al
        html = driver.page_source
        soup = BeautifulSoup(html, 'lxml')
        
        # HTML'i dosyaya kaydet
        with open('output/page_source.html', 'w', encoding='utf-8') as f:
            f.write(html)
        print("✓ HTML kaydedildi: output/page_source.html")
        
        # ID'leri ara
        print("\n=== ID Arama Sonuçları ===")
        
        price_alis = soup.find(id='priceAlis')
        if price_alis:
            print(f"✓ priceAlis bulundu: {price_alis.text.strip()}")
            print(f"  HTML: {price_alis}")
        else:
            print("✗ priceAlis bulunamadı")
        
        price_satis = soup.find(id='priceSatis')
        if price_satis:
            print(f"✓ priceSatis bulundu: {price_satis.text.strip()}")
            print(f"  HTML: {price_satis}")
        else:
            print("✗ priceSatis bulunamadı")
        
        # Tüm id'leri listele
        print("\n=== Sayfadaki Tüm ID'ler ===")
        all_ids = soup.find_all(id=True)
        for element in all_ids[:20]:  # İlk 20 ID
            print(f"  - id=\"{element.get('id')}\" ({element.name})")
        
        if len(all_ids) > 20:
            print(f"  ... ve {len(all_ids) - 20} ID daha")
        
        # Fiyat içeren elementleri ara
        print("\n=== 'price' veya 'fiyat' İçeren Elementler ===")
        price_elements = soup.find_all(class_=lambda x: x and ('price' in x.lower() or 'fiyat' in x.lower()))
        for elem in price_elements[:10]:
            print(f"  - class=\"{elem.get('class')}\" : {elem.text.strip()[:50]}")
        
        # Screenshot al
        driver.save_screenshot('output/screenshot.png')
        print("\n✓ Screenshot kaydedildi: output/screenshot.png")
        
    finally:
        driver.quit()

if __name__ == "__main__":
    if not os.path.exists('output'):
        os.makedirs('output')
    test_page()
