"""
Haremaltin.com'un veri kaynağını tespit et
Network isteklerini ve JavaScript kodlarını analiz et
"""
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities
import time
import json
import os
import glob

def analyze_network():
    """Network isteklerini yakala ve analiz et"""
    
    # Performance logging aktif et
    caps = DesiredCapabilities.CHROME
    caps['goog:loggingPrefs'] = {'performance': 'ALL'}
    
    chrome_options = Options()
    chrome_options.set_capability('goog:loggingPrefs', {'performance': 'ALL'})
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
    
    service = Service(driver_path)
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    try:
        url = "https://www.haremaltin.com/grafik?tip=altin&birim=ALTIN"
        print(f"\n🔍 Sayfa analiz ediliyor: {url}\n")
        driver.get(url)
        
        # Sayfanın yüklenmesini bekle
        time.sleep(5)
        
        # Network loglarını al
        logs = driver.get_log('performance')
        
        print("="*80)
        print("📡 NETWORK İSTEKLERİ ANALİZİ")
        print("="*80)
        
        api_requests = []
        websocket_connections = []
        
        for entry in logs:
            try:
                log = json.loads(entry['message'])['message']
                
                # Network response'ları filtrele
                if log['method'] == 'Network.responseReceived':
                    response = log['params']['response']
                    url_received = response['url']
                    
                    # API isteklerini yakala
                    if any(keyword in url_received.lower() for keyword in ['api', 'data', 'price', 'json', 'fiyat']):
                        api_requests.append({
                            'url': url_received,
                            'status': response['status'],
                            'type': response.get('mimeType', 'unknown')
                        })
                
                # WebSocket bağlantılarını yakala
                elif log['method'] == 'Network.webSocketCreated':
                    ws_url = log['params']['url']
                    websocket_connections.append(ws_url)
                    
            except Exception as e:
                pass
        
        # API isteklerini göster
        if api_requests:
            print("\n✅ BULUNAN API İSTEKLERİ:")
            print("-" * 80)
            for idx, req in enumerate(api_requests, 1):
                print(f"{idx}. URL: {req['url']}")
                print(f"   Status: {req['status']}")
                print(f"   Type: {req['type']}")
                print()
        else:
            print("\n❌ API isteği bulunamadı")
        
        # WebSocket bağlantılarını göster
        if websocket_connections:
            print("\n✅ WEBSOCKET BAĞLANTILARI:")
            print("-" * 80)
            for idx, ws in enumerate(websocket_connections, 1):
                print(f"{idx}. {ws}")
        else:
            print("\n❌ WebSocket bağlantısı bulunamadı")
        
        # JavaScript dosyalarını analiz et
        print("\n" + "="*80)
        print("📜 JAVASCRIPT DOSYALARI ANALİZİ")
        print("="*80)
        
        scripts = driver.find_elements('tag name', 'script')
        js_files = []
        
        for script in scripts:
            src = script.get_attribute('src')
            if src and ('chart' in src.lower() or 'price' in src.lower() or 'data' in src.lower()):
                js_files.append(src)
        
        if js_files:
            print("\n📦 İlgili JavaScript dosyaları:")
            for js in js_files:
                print(f"  - {js}")
        
        # Sayfa kaynağından veri çekme yöntemini bul
        page_source = driver.page_source
        
        print("\n" + "="*80)
        print("🔎 VERİ ÇEKME YÖNTEMİ ANALİZİ")
        print("="*80)
        
        methods = []
        if 'websocket' in page_source.lower() or 'socket.io' in page_source.lower():
            methods.append("WebSocket ile gerçek zamanlı veri")
        if 'setInterval' in page_source:
            methods.append("Periyodik JavaScript güncellemesi")
        if 'fetch(' in page_source or 'axios' in page_source:
            methods.append("AJAX/Fetch API ile veri çekme")
        if 'XMLHttpRequest' in page_source:
            methods.append("XMLHttpRequest ile veri çekme")
        
        if methods:
            print("\n✅ Tespit edilen yöntemler:")
            for m in methods:
                print(f"  • {m}")
        
        # Inline script'lerdeki veri kaynaklarını ara
        print("\n" + "="*80)
        print("💾 SAYFA İÇİ VERİ KAYNAKLARI")
        print("="*80)
        
        inline_scripts = driver.find_elements('tag name', 'script')
        for script in inline_scripts:
            content = script.get_attribute('innerHTML')
            if content and ('price' in content.lower() or 'fiyat' in content.lower()):
                if 'var' in content or 'let' in content or 'const' in content:
                    # Değişken tanımlamalarını bul
                    lines = content.split('\n')
                    for line in lines[:20]:  # İlk 20 satır
                        if any(keyword in line.lower() for keyword in ['price', 'fiyat', 'api', 'data', 'url']):
                            print(f"  {line.strip()[:100]}")
        
        # Sonuç özeti
        print("\n" + "="*80)
        print("📊 SONUÇ ÖZETİ")
        print("="*80)
        
        print(f"\n✓ API İstekleri: {len(api_requests)} adet")
        print(f"✓ WebSocket Bağlantıları: {len(websocket_connections)} adet")
        print(f"✓ İlgili JS Dosyaları: {len(js_files)} adet")
        
        if api_requests:
            print("\n🎯 EN MUHTEMEL VERİ KAYNAĞI:")
            print(api_requests[0]['url'])
        
    finally:
        driver.quit()

if __name__ == "__main__":
    analyze_network()
