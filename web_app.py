"""
Flask Web API - Altın fiyatlarını web sitesinde göstermek için
WebSocket ile GERÇEK ZAMANLI veri
"""
from flask import Flask, jsonify, render_template
from flask_cors import CORS
import socketio as socketio_client
from datetime import datetime
import json
import os
import threading
from utils import logger

app = Flask(__name__)
CORS(app)  # CORS izni (farklı domain'lerden erişim için)

# Global veri değişkeni
current_data = {
    'tarih': None,
    'urun': 'Altın',
    'alis': None,
    'satis': None,
    'degisim': None,
    'son_guncelleme': None
}

# WebSocket client
sio = socketio_client.Client(logger=False, engineio_logger=False)
connected = False

def setup_websocket():
    """WebSocket event handler'larını ayarla"""
    
    @sio.on('connect')
    def on_connect():
        global connected
        connected = True
        logger.info("WebSocket baglantisi kuruldu!")
    
    @sio.on('disconnect')
    def on_disconnect():
        global connected
        connected = False
        logger.warning("WebSocket baglantisi kesildi")
        # Yeniden bağlan
        threading.Timer(5.0, connect_websocket).start()
    
    @sio.on('price_changed')
    def on_price_changed(data):
        """Fiyat değişimi - GERÇEK ZAMANLI"""
        global current_data
        try:
            if 'data' in data and 'ALTIN' in data['data']:
                altin_data = data['data']['ALTIN']
                
                current_data = {
                    'tarih': altin_data.get('tarih'),
                    'urun': 'HAS ALTIN',
                    'alis': altin_data.get('alis'),
                    'satis': altin_data.get('satis'),
                    'degisim': altin_data.get('dir', {}).get('alis_dir', ''),
                    'dusuk': altin_data.get('dusuk'),
                    'yuksek': altin_data.get('yuksek'),
                    'son_guncelleme': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                }
                
                # JSON dosyasına kaydet
                with open('output/latest_price.json', 'w', encoding='utf-8') as f:
                    json.dump(current_data, f, ensure_ascii=False, indent=2)
                
                logger.info(f"GERCEK ZAMANLI: Alis={current_data['alis']}, Satis={current_data['satis']}")
        except Exception as e:
            logger.error(f"Veri işleme hatası: {str(e)}")

def connect_websocket():
    """WebSocket'e bağlan"""
    global connected
    try:
        if not connected:
            ws_url = 'wss://socketweb.haremaltin.com'
            logger.info(f"WebSocket'e baglaniliyor: {ws_url}")
            sio.connect(ws_url, transports=['websocket'], wait_timeout=10)
    except Exception as e:
        logger.error(f"WebSocket baglanti hatasi: {str(e)}")
        # 5 saniye sonra tekrar dene
        threading.Timer(5.0, connect_websocket).start()

def update_gold_prices():
    """Manuel güncelleme (eski Selenium yöntemi - şimdi kullanılmıyor)"""
    logger.info("WebSocket zaten gercek zamanli veri saglıyor")

# Ana sayfa - Web arayüzü
@app.route('/')
def index():
    """Ana sayfa - HTML gösterim"""
    return render_template('index.html')

# API endpoint - JSON veri
@app.route('/api/gold-price')
def get_gold_price():
    """Altın fiyatlarını JSON olarak döndür"""
    return jsonify(current_data)

# Manuel güncelleme endpoint
@app.route('/api/update')
def manual_update():
    """WebSocket zaten gercek zamanli, ama eski endpoint için"""
    return jsonify({'status': 'success', 'message': 'WebSocket gercek zamanli veri sagliyor', 'data': current_data})

# Widget için basit HTML
@app.route('/widget')
def widget():
    """Embed edilebilir widget"""
    return render_template('widget.html')

if __name__ == '__main__':
    # Output klasörünü oluştur
    os.makedirs('output', exist_ok=True)
    
    # WebSocket handler'larını ayarla
    setup_websocket()
    
    # WebSocket bağlantısını başlat (ayrı thread'de)
    ws_thread = threading.Thread(target=connect_websocket, daemon=True)
    ws_thread.start()
    
    logger.info("="*60)
    logger.info("WEBSOCKET ile GERCEK ZAMANLI Altin Fiyatlari")
    logger.info("="*60)
    logger.info("Flask web sunucusu baslatiliyor...")
    logger.info("Ana sayfa: http://localhost:5000")
    logger.info("API: http://localhost:5000/api/gold-price")
    logger.info("Widget: http://localhost:5000/widget")
    logger.info("")
    logger.info("AVANTAJLAR:")
    logger.info("  - Gercek zamanli veri (1-2 saniyede guncellenir)")
    logger.info("  - Selenium yok, cok daha hizli")
    logger.info("  - Daha az kaynak kullanimi")
    logger.info("="*60)
    
    try:
        # Web sunucusunu başlat
        app.run(host='0.0.0.0', port=5000, debug=False)
    except (KeyboardInterrupt, SystemExit):
        sio.disconnect()
        logger.info("Sunucu durduruldu")
