# 📚 TUTORIAL LENGKAP: Sports Station Alert Bot

## 📋 Daftar Isi
1. [Persiapan Telegram Bot](#1-persiapan-telegram-bot)
2. [Setup VPS](#2-setup-vps)
3. [Instalasi Bot](#3-instalasi-bot)
4. [Konfigurasi](#4-konfigurasi)
5. [Menjalankan Bot](#5-menjalankan-bot)
6. [Troubleshooting](#6-troubleshooting)
7. [Tips & Tricks](#7-tips--tricks)

---

## 1. Persiapan Telegram Bot

### 1.1 Membuat Bot Telegram

1. **Buka Telegram** dan cari `@BotFather`
2. **Kirim perintah**: `/newbot`
3. **Ikuti instruksi**:
   - Masukkan nama bot (contoh: "Sports Station Alert")
   - Masukkan username bot (contoh: "sportsstation_alert_bot")
4. **Simpan Token**: BotFather akan memberikan token seperti:
   ```
   123456789:ABCdefGHIjklMNOpqrsTUVwxyz
   ```
   ⚠️ **PENTING**: Simpan token ini dengan aman!

### 1.2 Mendapatkan Chat ID

**Cara 1: Menggunakan Bot**
1. Kirim pesan ke bot Anda: `/start` atau "Hello"
2. Buka browser dan akses:
   ```
   https://api.telegram.org/bot[YOUR_BOT_TOKEN]/getUpdates
   ```
   Ganti `[YOUR_BOT_TOKEN]` dengan token Anda
3. Cari bagian `"chat":{"id":123456789}`
4. Angka `123456789` adalah Chat ID Anda

**Cara 2: Menggunakan @userinfobot**
1. Cari `@userinfobot` di Telegram
2. Kirim `/start`
3. Bot akan memberikan User ID Anda

### 1.3 Untuk Group Chat (Opsional)

Jika ingin notifikasi ke grup:
1. Tambahkan bot ke grup
2. Buat bot sebagai admin (agar bisa kirim pesan)
3. Kirim pesan di grup
4. Gunakan getUpdates untuk mendapat Chat ID grup (biasanya negatif: -123456789)

---

## 2. Setup VPS

### 2.1 Koneksi ke VPS

```bash
ssh username@your_vps_ip
```

### 2.2 Update System

```bash
sudo apt update && sudo apt upgrade -y
```

### 2.3 Install Dependencies

```bash
# Install Python dan tools
sudo apt install python3 python3-pip python3-venv git curl wget -y

# Verifikasi instalasi
python3 --version
pip3 --version
```

---

## 3. Instalasi Bot

### 3.1 Download Script

**Opsi A: Manual Upload**
1. Upload semua file Python ke VPS menggunakan SCP atau FileZilla
2. Taruh di direktori `/home/username/sportsstation-alert/`

**Opsi B: Git (jika Anda simpan di repository)**
```bash
cd ~
git clone https://github.com/yourusername/sportsstation-alert.git
cd sportsstation-alert
```

### 3.2 Setup Virtual Environment

```bash
# Buat direktori project
mkdir -p ~/sportsstation-alert
cd ~/sportsstation-alert

# Buat virtual environment
python3 -m venv venv

# Aktivasi virtual environment
source venv/bin/activate

# Install dependencies
pip install requests beautifulsoup4 lxml python-telegram-bot schedule

# Verifikasi instalasi
pip list
```

### 3.3 Upload File Script

Upload file berikut ke `/home/username/sportsstation-alert/`:
- `sportsstation_bot.py` (main script)
- `selenium_scraper.py` (optional, jika perlu Selenium)

---

## 4. Konfigurasi

### 4.1 Edit File Bot

```bash
cd ~/sportsstation-alert
nano sportsstation_bot.py
```

### 4.2 Ganti Konfigurasi

Cari dan ganti bagian ini:

```python
# GANTI INI
TELEGRAM_BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"
TELEGRAM_CHAT_ID = "YOUR_CHAT_ID_HERE"
```

Menjadi:

```python
# Contoh
TELEGRAM_BOT_TOKEN = "123456789:ABCdefGHIjklMNOpqrsTUVwxyz"
TELEGRAM_CHAT_ID = "987654321"
```

### 4.3 Sesuaikan Kriteria (Opsional)

```python
# Ubah range harga jika perlu
MIN_PRICE = 50000  # Rp 50k
MAX_PRICE = 80000  # Rp 80k

# Tambah/kurangi brand
TARGET_BRANDS = [
    'converse', 'new balance', 'newbalance', 
    'adidas', 'nike', 'puma', 'reebok', 
    'skechers', 'sketcher'
]
```

### 4.4 Simpan File

Tekan `Ctrl + X`, lalu `Y`, lalu `Enter`

---

## 5. Menjalankan Bot

### 5.1 Test Run Manual

```bash
cd ~/sportsstation-alert
source venv/bin/activate
python sportsstation_bot.py
```

**Apa yang terjadi**:
1. Bot akan test koneksi Telegram
2. Anda akan menerima pesan test di Telegram
3. Bot akan mulai scraping dan monitoring

**Stop bot**: Tekan `Ctrl + C`

### 5.2 Run Sebagai Background Service

#### A. Setup Systemd Service

```bash
# Edit service file
nano ~/sportsstation-alert/sportsstation-bot.service
```

Ganti `YOUR_USERNAME` dengan username VPS Anda:
```ini
User=YOUR_USERNAME
WorkingDirectory=/home/YOUR_USERNAME/sportsstation-alert
Environment="PATH=/home/YOUR_USERNAME/sportsstation-alert/venv/bin"
ExecStart=/home/YOUR_USERNAME/sportsstation-alert/venv/bin/python /home/YOUR_USERNAME/sportsstation-alert/sportsstation_bot.py
StandardOutput=append:/home/YOUR_USERNAME/sportsstation-alert/bot.log
StandardError=append:/home/YOUR_USERNAME/sportsstation-alert/bot_error.log
```

#### B. Install Service

```bash
# Copy service file ke systemd
sudo cp ~/sportsstation-alert/sportsstation-bot.service /etc/systemd/system/

# Reload systemd
sudo systemctl daemon-reload

# Enable service (auto-start saat reboot)
sudo systemctl enable sportsstation-bot

# Start service
sudo systemctl start sportsstation-bot
```

#### C. Cek Status

```bash
# Cek apakah bot running
sudo systemctl status sportsstation-bot

# Lihat log real-time
tail -f ~/sportsstation-alert/bot.log

# Lihat error log
tail -f ~/sportsstation-alert/bot_error.log
```

#### D. Kontrol Service

```bash
# Stop bot
sudo systemctl stop sportsstation-bot

# Restart bot
sudo systemctl restart sportsstation-bot

# Disable auto-start
sudo systemctl disable sportsstation-bot
```

---

## 6. Troubleshooting

### 6.1 Bot Tidak Kirim Pesan

**Problem**: Tidak ada pesan masuk ke Telegram

**Solusi**:
```bash
# Cek log error
tail -50 ~/sportsstation-alert/bot_error.log

# Test koneksi manual
cd ~/sportsstation-alert
source venv/bin/activate
python3 -c "
import requests
TOKEN = 'YOUR_BOT_TOKEN'
CHAT_ID = 'YOUR_CHAT_ID'
url = f'https://api.telegram.org/bot{TOKEN}/sendMessage'
r = requests.post(url, json={'chat_id': CHAT_ID, 'text': 'Test'})
print(r.text)
"
```

**Kemungkinan penyebab**:
- Token atau Chat ID salah
- Bot belum distart di Telegram (kirim `/start`)
- Firewall block koneksi

### 6.2 Tidak Ada Produk Ditemukan

**Problem**: Bot jalan tapi tidak ada alert

**Kemungkinan**:
1. Tidak ada produk yang match kriteria
2. Selector HTML salah (website berubah)
3. Website pakai JavaScript heavy

**Solusi**:
```bash
# Test scraping manual
cd ~/sportsstation-alert
source venv/bin/activate
python3

# Di Python console:
from sportsstation_bot import scrape_sportsstation
products = scrape_sportsstation()
print(f"Found {len(products)} products")
for p in products[:5]:
    print(p)
```

### 6.3 Update Selector HTML

Website sering berubah. Cara update selector:

1. **Buka website** Sports Station di browser
2. **Klik kanan** pada produk → "Inspect"
3. **Lihat class/id** element HTML
4. **Edit** di `sportsstation_bot.py`:

```python
# Contoh update selector
def extract_product_info(item, base_url):
    # SEBELUM
    name = item.find('h3', class_='product-name')
    
    # SESUDAH (sesuaikan dengan class actual)
    name = item.find('div', class_='product-title')
```

### 6.4 Service Tidak Start

```bash
# Cek error detail
sudo journalctl -u sportsstation-bot -n 50

# Cek permission file
ls -la ~/sportsstation-alert/

# Pastikan file executable
chmod +x ~/sportsstation-alert/sportsstation_bot.py
```

---

## 7. Tips & Tricks

### 7.1 Monitoring Bot

**Cek bot masih running**:
```bash
ps aux | grep sportsstation_bot
```

**Lihat resource usage**:
```bash
top -p $(pgrep -f sportsstation_bot)
```

### 7.2 Ubah Frekuensi Check

Edit di `sportsstation_bot.py`:
```python
# Default: setiap 30 menit
schedule.every(30).minutes.do(check_and_notify)

# Ubah jadi setiap 15 menit
schedule.every(15).minutes.do(check_and_notify)

# Atau setiap 1 jam
schedule.every(1).hours.do(check_and_notify)
```

### 7.3 Reset Tracking Produk

Jika ingin bot kirim ulang produk yang sudah pernah dikirim:
```bash
cd ~/sportsstation-alert
rm sent_products.json
sudo systemctl restart sportsstation-bot
```

### 7.4 Backup Konfigurasi

```bash
# Backup
cd ~
tar -czf sportsstation-backup.tar.gz sportsstation-alert/

# Restore
tar -xzf sportsstation-backup.tar.gz
```

### 7.5 Multiple Bot untuk Brand Berbeda

Buat multiple instance dengan konfigurasi berbeda:
```bash
# Bot 1: Nike & Adidas only
cp -r ~/sportsstation-alert ~/sportsstation-alert-nike
# Edit konfigurasi, ganti TARGET_BRANDS

# Bot 2: Converse & Vans
cp -r ~/sportsstation-alert ~/sportsstation-alert-converse
# Edit konfigurasi
```

### 7.6 Notifikasi ke Multiple Chat

Edit fungsi `send_telegram_message()`:
```python
CHAT_IDS = ["123456", "789012", "-111222"]  # Multiple IDs

for chat_id in CHAT_IDS:
    payload = {'chat_id': chat_id, 'text': message}
    requests.post(url, json=payload)
```

---

## 🎓 Penjelasan Cara Kerja

### Alur Kerja Bot:

```
1. BOT START
   ↓
2. Test koneksi Telegram (kirim pesan test)
   ↓
3. LOOP UTAMA (setiap 30 menit):
   ├── Scrape website Sports Station
   ├── Extract informasi produk (nama, harga, link, brand)
   ├── Filter produk (cek harga & brand)
   ├── Cek apakah produk sudah pernah dikirim
   ├── Jika produk baru & match kriteria:
   │   ├── Format pesan
   │   ├── Kirim ke Telegram
   │   └── Simpan ke tracking (agar tidak duplikat)
   └── Tunggu 30 menit, ulangi
```

### Komponen Utama:

1. **Scraping**: `requests` + `BeautifulSoup` untuk ambil HTML & parse
2. **Filtering**: Python logic untuk cek harga & brand
3. **Telegram**: API Telegram untuk kirim notifikasi
4. **Tracking**: JSON file untuk simpan produk yang sudah dikirim
5. **Scheduling**: `schedule` library untuk run periodic

---

## 📞 Need Help?

Jika ada error atau pertanyaan:
1. Cek log: `tail -50 ~/sportsstation-alert/bot_error.log`
2. Test manual: Run script dengan `python sportsstation_bot.py`
3. Cek syntax: Pastikan tidak ada typo di konfigurasi

---

## 🔒 Keamanan

⚠️ **PENTING**:
- JANGAN share bot token Anda
- JANGAN commit token ke git
- Gunakan environment variable untuk production
- Set permission file: `chmod 600 sportsstation_bot.py`

---

**Selamat mencoba! 🚀**
