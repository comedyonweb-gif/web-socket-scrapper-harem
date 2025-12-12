"""
WebSocket ile Haremaltin.com'dan gerçek zamanlı veri çekme
EN HIZLI YÖNTEM - Doğrudan WebSocket bağlantısı
"""
import socketio
import time
import json
from datetime import datetime
from utils import logger
from data_exporter import DataExporter
import os

class WebSocketScraper:
    """WebSocket ile gerçek zamanlı altın fiyatları"""
    
    def __init__(self):
        self.sio = socketio.Client(logger=False, engineio_logger=False)
        self.current_data = {}
        self.exporter = DataExporter()
        self.connected = False
        
        # Event handlers
        self.setup_handlers()
    
    def setup_handlers(self):
        """WebSocket event handler'larını ayarla"""
        
        @self.sio.on('connect')
        def on_connect():
            self.connected = True
            logger.info("✓ WebSocket bağlantısı kuruldu!")
            logger.info(f"Session ID: {self.sio.sid}")
            
            # Altın verisi için subscribe ol
            self.sio.emit('subscribe', {'channel': 'gold_prices'})
            self.sio.emit('join', {'room': 'ALTIN'})
        
        @self.sio.on('disconnect')
        def on_disconnect():
            self.connected = False
            logger.warning("WebSocket baglantisi kesildi")
        
        @self.sio.on('price_changed')
        def on_price_changed(data):
            """Fiyat değişimi - ANA EVENT"""
            try:
                if 'data' in data and 'ALTIN' in data['data']:
                    altin_data = data['data']['ALTIN']
                    self.process_gold_price(altin_data)
            except Exception as e:
                logger.error(f"Price changed parse hatası: {str(e)}")
    
    def process_gold_price(self, altin_data):
        """Altın fiyat verisini işle"""
        try:
            self.current_data = {
                'tarih': altin_data.get('tarih'),
                'urun': 'HAS ALTIN',
                'alis': altin_data.get('alis'),
                'satis': altin_data.get('satis'),
                'degisim': f"{altin_data.get('dir', {}).get('alis_dir', '')}",
                'dusuk': altin_data.get('dusuk'),
                'yuksek': altin_data.get('yuksek'),
                'kapanis': altin_data.get('kapanis'),
                'son_guncelleme': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            
            # JSON'a kaydet
            output_file = 'output/latest_price.json'
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(self.current_data, f, ensure_ascii=False, indent=2)
            
            logger.info(f"Alis: {self.current_data['alis']}, Satis: {self.current_data['satis']}")
            
        except Exception as e:
            logger.error(f"Veri işleme hatası: {str(e)}")
    
    def process_price_data(self, data):
        """Gelen veriyi işle"""
        try:
            self.current_data = {
                'tarih': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'raw_data': data
            }
            
            # Veriyi kaydet
            output_file = 'output/latest_price.json'
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(self.current_data, f, ensure_ascii=False, indent=2)
            
            logger.info(f"✓ Veri kaydedildi: {output_file}")
            
        except Exception as e:
            logger.error(f"Veri işleme hatası: {str(e)}")
    
    def connect(self):
        """WebSocket'e bağlan"""
        try:
            ws_url = 'wss://socketweb.haremaltin.com'
            
            logger.info(f"🔌 WebSocket'e bağlanılıyor: {ws_url}")
            
            self.sio.connect(
                ws_url,
                transports=['websocket'],
                wait_timeout=10
            )
            
            return True
            
        except Exception as e:
            logger.error(f"Bağlantı hatası: {str(e)}")
            return False
    
    def listen(self, duration=60):
        """Belirtilen süre boyunca dinle"""
        if not self.connected:
            if not self.connect():
                return
        
        logger.info(f"👂 {duration} saniye boyunca dinleniyor...")
        logger.info("Gelen tüm mesajlar loglanacak...")
        logger.info("Çıkmak için Ctrl+C")
        
        try:
            time.sleep(duration)
        except KeyboardInterrupt:
            logger.info("\n⏸️ Dinleme durduruldu")
        finally:
            self.disconnect()
    
    def disconnect(self):
        """Bağlantıyı kes"""
        if self.connected:
            self.sio.disconnect()
            logger.info("🔌 WebSocket bağlantısı kapatıldı")


def test_websocket():
    """WebSocket bağlantısını test et"""
    
    os.makedirs('output', exist_ok=True)
    
    scraper = WebSocketScraper()
    
    # 120 saniye dinle (tüm event'leri görmek için)
    scraper.listen(duration=120)
    
    print("\n" + "="*60)
    print("📊 SONUÇ")
    print("="*60)
    
    if scraper.current_data:
        print("✓ Veri alındı!")
        print(json.dumps(scraper.current_data, indent=2, ensure_ascii=False))
    else:
        print("✗ Veri alınamadı")
        print("\nWebSocket farklı event isimleri kullanıyor olabilir.")
        print("Yukarıdaki logları kontrol edin.")


if __name__ == "__main__":
    test_websocket()
