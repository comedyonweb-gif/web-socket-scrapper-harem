# 🌐 Web Sitesinde Altın Fiyatlarını Gösterme Rehberi

## 🚀 Hızlı Başlangıç

### 1. Web Sunucusunu Başlat

```bash
python web_app.py
```

Sunucu çalıştığında:
- **Ana Sayfa**: http://localhost:5000
- **Widget**: http://localhost:5000/widget
- **API**: http://localhost:5000/api/gold-price
- **Demo**: http://localhost:5000/demo

---

## 📱 Kullanım Yöntemleri

### Yöntem 1: Iframe ile Widget (En Kolay) ⭐

Kendi sitenize bu kodu ekleyin:

```html
<iframe 
    src="http://localhost:5000/widget" 
    width="400" 
    height="250" 
    frameborder="0"
    style="border-radius: 15px;"
></iframe>
```

**Avantajları:**
- Tek satır kod
- Otomatik güncelleme
- Responsive tasarım

---

### Yöntem 2: JavaScript API Kullanımı

Kendi özel tasarımınızı yapmak için:

```html
<div id="gold-prices"></div>

<script>
async function loadGoldPrices() {
    const response = await fetch('http://localhost:5000/api/gold-price');
    const data = await response.json();
    
    document.getElementById('gold-prices').innerHTML = `
        <div class="gold-widget">
            <h3>${data.urun}</h3>
            <div class="prices">
                <div>Alış: <strong>${data.alis} ₺</strong></div>
                <div>Satış: <strong>${data.satis} ₺</strong></div>
            </div>
            <div>Değişim: ${data.degisim}</div>
            <small>Son Güncelleme: ${data.son_guncelleme}</small>
        </div>
    `;
}

loadGoldPrices();
setInterval(loadGoldPrices, 30000); // Her 30 saniyede bir güncelle
</script>
```

---

### Yöntem 3: React/Vue/Angular için

```javascript
// React örneği
import { useState, useEffect } from 'react';

function GoldPriceWidget() {
    const [data, setData] = useState(null);
    
    useEffect(() => {
        const fetchData = async () => {
            const response = await fetch('http://localhost:5000/api/gold-price');
            const result = await response.json();
            setData(result);
        };
        
        fetchData();
        const interval = setInterval(fetchData, 30000);
        return () => clearInterval(interval);
    }, []);
    
    if (!data) return <div>Yükleniyor...</div>;
    
    return (
        <div className="gold-widget">
            <h3>{data.urun}</h3>
            <div>Alış: {data.alis} ₺</div>
            <div>Satış: {data.satis} ₺</div>
            <div>Değişim: {data.degisim}</div>
        </div>
    );
}
```

---

### Yöntem 4: WordPress için

1. **Özel HTML Bloğu** ekleyin
2. Iframe kodunu yapıştırın:

```html
<iframe src="http://SUNUCU-IP:5000/widget" width="400" height="250" frameborder="0"></iframe>
```

Veya **Code Snippets** eklentisi ile:

```php
function gold_price_widget_shortcode() {
    $response = file_get_contents('http://localhost:5000/api/gold-price');
    $data = json_decode($response, true);
    
    return '<div class="gold-widget">
        <h3>' . $data['urun'] . '</h3>
        <p>Alış: ' . $data['alis'] . ' ₺</p>
        <p>Satış: ' . $data['satis'] . ' ₺</p>
        <p>Değişim: ' . $data['degisim'] . '</p>
    </div>';
}
add_shortcode('gold_price', 'gold_price_widget_shortcode');
```

Kullanım: `[gold_price]`

---

### Yöntem 5: PHP ile

```php
<?php
$json = file_get_contents('http://localhost:5000/api/gold-price');
$data = json_decode($json, true);
?>

<div class="gold-widget">
    <h3><?php echo $data['urun']; ?></h3>
    <p>Alış: <?php echo $data['alis']; ?> ₺</p>
    <p>Satış: <?php echo $data['satis']; ?> ₺</p>
    <p>Değişim: <?php echo $data['degisim']; ?></p>
    <small>Güncelleme: <?php echo $data['son_guncelleme']; ?></small>
</div>
```

---

## 🔧 Sunucu Ayarları

### Otomatik Güncelleme Süresi

`web_app.py` dosyasında:

```python
# Her 5 dakikada bir güncelle (varsayılan)
scheduler.add_job(func=update_gold_prices, trigger="interval", minutes=5)

# Her 1 dakikada bir için:
scheduler.add_job(func=update_gold_prices, trigger="interval", minutes=1)
```

### Port Değiştirme

```python
app.run(host='0.0.0.0', port=8080, debug=False)  # Port 8080
```

### Farklı Bilgisayarlardan Erişim

```python
# Tüm IP'lerden erişim için
app.run(host='0.0.0.0', port=5000)

# Sonra sitenizde:
# http://SUNUCU-IP-ADRESI:5000/widget
```

---

## 🌍 Production (Canlı Sunucu) için

### Gunicorn ile Çalıştırma

```bash
# Gunicorn yükle
pip install gunicorn

# Çalıştır
gunicorn -w 4 -b 0.0.0.0:5000 web_app:app
```

### Systemd Service (Linux)

`/etc/systemd/system/gold-scraper.service`:

```ini
[Unit]
Description=Gold Price Scraper Web Service
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/path/to/VERİ-CEKME
ExecStart=/usr/bin/python3 web_app.py
Restart=always

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl enable gold-scraper
sudo systemctl start gold-scraper
```

### Nginx ile Reverse Proxy

```nginx
server {
    listen 80;
    server_name yourdomain.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

---

## 📊 API Endpoints

### GET /api/gold-price

Güncel altın fiyatlarını döndürür.

**Response:**
```json
{
  "tarih": "2025-12-12 12:47:00",
  "urun": "HAS ALTIN",
  "alis": "5899.010",
  "satis": "5921.740",
  "degisim": "%1.41",
  "son_guncelleme": "2025-12-12 12:47:00"
}
```

### GET /api/update

Manuel olarak veri günceller.

**Response:**
```json
{
  "status": "success",
  "data": { ... }
}
```

---

## 🎨 Özelleştirme

### Widget Renklerini Değiştirme

`templates/widget.html` dosyasında:

```css
.widget {
    /* Mavi tonlar */
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    
    /* Yeşil tonlar için */
    background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
    
    /* Altın tonlar için */
    background: linear-gradient(135deg, #f2994a 0%, #f2c94c 100%);
}
```

### Widget Boyutu

```html
<iframe 
    src="http://localhost:5000/widget" 
    width="500"    <!-- Genişlik -->
    height="300"   <!-- Yükseklik -->
    frameborder="0"
></iframe>
```

---

## 🔒 Güvenlik

### CORS Ayarları

Sadece belirli domainlerden erişim:

```python
from flask_cors import CORS

# Tüm domainler (varsayılan)
CORS(app)

# Sadece belirli domainler
CORS(app, origins=["https://yourdomain.com"])
```

### API Key ile Koruma

```python
@app.route('/api/gold-price')
def get_gold_price():
    api_key = request.args.get('key')
    if api_key != 'YOUR_SECRET_KEY':
        return jsonify({'error': 'Unauthorized'}), 401
    return jsonify(current_data)
```

Kullanım:
```javascript
fetch('http://localhost:5000/api/gold-price?key=YOUR_SECRET_KEY')
```

---

## ❓ Sorun Giderme

### Veri Güncellenmiyor
- Sunucunun çalıştığından emin olun
- Log dosyasını kontrol edin: `scraper.log`
- Manuel güncelleme yapın: `/api/update`

### CORS Hatası
```python
# web_app.py dosyasında CORS aktif mi?
CORS(app)
```

### ChromeDriver Hatası
```bash
# WebDriver Manager otomatik indirir
# Hata alırsanız manuel indirin:
https://chromedriver.chromium.org/
```

---

## 📝 Örnek Kullanım Senaryoları

### 1. Basit HTML Sayfası

```html
<!DOCTYPE html>
<html>
<head>
    <title>Altın Fiyatları</title>
</head>
<body>
    <h1>Güncel Altın Fiyatları</h1>
    <iframe src="http://localhost:5000/widget" width="400" height="250"></iframe>
</body>
</html>
```

### 2. Bootstrap ile

```html
<div class="container">
    <div class="row">
        <div class="col-md-6">
            <iframe src="http://localhost:5000/widget" 
                    width="100%" 
                    height="250" 
                    class="rounded shadow"></iframe>
        </div>
    </div>
</div>
```

### 3. Mobil Responsive

```html
<style>
    .gold-widget-container {
        width: 100%;
        max-width: 400px;
        margin: 0 auto;
    }
    
    .gold-widget-container iframe {
        width: 100%;
        height: 250px;
    }
</style>

<div class="gold-widget-container">
    <iframe src="http://localhost:5000/widget" frameborder="0"></iframe>
</div>
```

---

## 🎯 Sonuç

**En Kolay Yöntem:** Iframe ile widget kullanımı  
**En Esnek Yöntem:** JavaScript API kullanımı  
**En Hızlı:** Doğrudan JSON endpoint

**Sunucu Başlatma:**
```bash
python web_app.py
```

**Test:**
- Ana Sayfa: http://localhost:5000
- Widget: http://localhost:5000/widget
- API: http://localhost:5000/api/gold-price
