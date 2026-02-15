# 🚀 QUICK START GUIDE - Bahasa Indonesia

## Setup Super Cepat (5 Menit)

### 1️⃣ Buat Bot Telegram
```
1. Cari @BotFather di Telegram
2. Kirim: /newbot
3. Ikuti instruksi
4. SIMPAN TOKEN yang diberikan!
```

### 2️⃣ Setup VPS
```bash
# Login ke VPS
ssh username@your_vps_ip

# Jalankan setup otomatis
chmod +x setup_vps.sh
./setup_vps.sh
```

### 3️⃣ Konfigurasi Bot
```bash
cd ~/sportsstation-alert
nano sportsstation_bot.py
```

**Ganti 2 baris ini:**
```python
TELEGRAM_BOT_TOKEN = "123456789:ABCdefGHIjklMNOpqrsTUVwxyz"  # Dari BotFather
TELEGRAM_CHAT_ID = "987654321"  # ID Telegram Anda
```

### 4️⃣ Jalankan Bot
```bash
# Aktivasi virtual environment
source venv/bin/activate

# Test run
python sportsstation_bot.py

# Jika berhasil, Ctrl+C lalu jalankan sebagai service
sudo cp sportsstation-bot.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable sportsstation-bot
sudo systemctl start sportsstation-bot
```

### 5️⃣ Cek Status
```bash
# Lihat status
sudo systemctl status sportsstation-bot

# Lihat log
tail -f ~/sportsstation-alert/bot.log
```

---

## 📝 Cara Dapat Chat ID Telegram

### Method 1 (Termudah):
1. Kirim pesan apa saja ke bot Anda
2. Buka browser: `https://api.telegram.org/bot[TOKEN]/getUpdates`
3. Ganti `[TOKEN]` dengan bot token Anda
4. Cari `"chat":{"id":123456789}`
5. Angka itu adalah Chat ID Anda

### Method 2:
1. Cari `@userinfobot` di Telegram
2. Kirim `/start`
3. Bot akan kasih User ID

---

## ⚙️ Customize Bot

### Ubah Range Harga
```python
MIN_PRICE = 50000  # Ganti sesuai keinginan
MAX_PRICE = 80000
```

### Ubah Frekuensi Check
```python
# Default: 30 menit
schedule.every(30).minutes.do(check_and_notify)

# Ubah jadi 15 menit
schedule.every(15).minutes.do(check_and_notify)
```

### Tambah/Kurang Brand
```python
TARGET_BRANDS = [
    'nike',        # Aktif
    'adidas',      # Aktif
    # 'puma',      # Nonaktif (diberi #)
]
```

---

## 🔧 Troubleshooting Cepat

### Bot tidak kirim pesan?
```bash
# Cek error log
tail -50 ~/sportsstation-alert/bot_error.log

# Test manual
cd ~/sportsstation-alert
source venv/bin/activate
python sportsstation_bot.py
```

### Service tidak jalan?
```bash
# Cek detail error
sudo journalctl -u sportsstation-bot -n 50

# Restart
sudo systemctl restart sportsstation-bot
```

### Tidak ada produk ditemukan?
Kemungkinan selector HTML berubah. Gunakan tool inspector:
```bash
python inspect_website.py
```
Lalu update selector di bot script.

---

## 📊 Command Berguna

```bash
# Lihat bot running atau tidak
ps aux | grep sportsstation

# Stop bot
sudo systemctl stop sportsstation-bot

# Start bot
sudo systemctl start sportsstation-bot

# Restart bot
sudo systemctl restart sportsstation-bot

# Lihat log real-time
tail -f ~/sportsstation-alert/bot.log

# Reset tracking (bot kirim ulang semua produk)
cd ~/sportsstation-alert
rm sent_products.json
sudo systemctl restart sportsstation-bot
```

---

## 🎯 Struktur File

```
~/sportsstation-alert/
├── sportsstation_bot.py          # Script utama
├── config.example.py              # Contoh konfigurasi
├── selenium_scraper.py            # Optional: Selenium scraper
├── inspect_website.py             # Tool untuk inspect website
├── requirements.txt               # Dependencies Python
├── setup_vps.sh                   # Script setup VPS
├── sportsstation-bot.service      # Systemd service file
├── sent_products.json             # Tracking produk (auto-generated)
├── bot.log                        # Log bot (auto-generated)
└── bot_error.log                  # Error log (auto-generated)
```

---

## 💡 Tips

1. **Test dulu manual** sebelum setup service
2. **Selalu cek log** jika ada masalah
3. **Backup konfigurasi** sebelum update
4. **Update selector** jika website berubah
5. **Monitor resource** VPS (RAM, CPU)

---

## 📚 Dokumentasi Lengkap

Baca `TUTORIAL.md` untuk penjelasan detail lengkap!

---

## 🆘 Need Help?

1. Cek file `TUTORIAL.md` untuk panduan lengkap
2. Jalankan `python inspect_website.py` untuk debug scraping
3. Lihat error log: `tail -50 ~/sportsstation-alert/bot_error.log`

---

**Happy Shopping! 🛒🔥**
