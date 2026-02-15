# 🔔 Sports Station Alert Bot

Bot Telegram untuk memantau diskon produk di sportsstation.id secara otomatis dan mengirimkan notifikasi real-time.

## 📦 Apa yang Ada di Package Ini?

### 📄 File Utama
- **sportsstation_bot.py** - Script bot utama (dengan dokumentasi lengkap)
- **requirements.txt** - Daftar dependencies Python
- **setup_vps.sh** - Script otomatis untuk setup VPS
- **sportsstation-bot.service** - File systemd service untuk auto-start

### 🛠️ File Tambahan
- **selenium_scraper.py** - Scraper advanced menggunakan Selenium (optional)
- **inspect_website.py** - Tool untuk inspect struktur HTML website
- **config.example.py** - Template konfigurasi (dengan validasi)

### 📚 Dokumentasi
- **QUICKSTART.md** - Panduan cepat 5 menit
- **TUTORIAL.md** - Tutorial lengkap step-by-step

---

## ⚡ Quick Start

### 1. Buat Bot Telegram
```
Cari @BotFather → /newbot → Simpan TOKEN
```

### 2. Upload ke VPS
```bash
# Upload semua file ke VPS
scp -r * username@your_vps_ip:~/sportsstation-alert/
```

### 3. Setup
```bash
ssh username@your_vps_ip
cd ~/sportsstation-alert
chmod +x setup_vps.sh
./setup_vps.sh
```

### 4. Konfigurasi
```bash
nano sportsstation_bot.py
# Ganti TELEGRAM_BOT_TOKEN dan TELEGRAM_CHAT_ID
```

### 5. Jalankan
```bash
source venv/bin/activate
python sportsstation_bot.py
```

**Lihat QUICKSTART.md untuk panduan lebih detail!**

---

## 🎯 Fitur

✅ **Auto-scraping** website Sports Station setiap 30 menit  
✅ **Filter otomatis** berdasarkan harga (50k-80k) dan brand  
✅ **Notifikasi real-time** ke Telegram  
✅ **Anti-duplikasi** - produk hanya dikirim sekali  
✅ **Background service** - jalan otomatis tanpa perlu login  
✅ **Auto-restart** jika crash  
✅ **Logging lengkap** untuk monitoring  

---

## 📋 Kriteria Default

- **Harga**: Rp 50.000 - Rp 80.000
- **Brand**: Converse, New Balance, Adidas, Nike, Puma, Reebok, Skechers
- **Item**: Semua kategori produk
- **Ukuran**: Semua ukuran

*Semua kriteria dapat disesuaikan di konfigurasi*

---

## 🔧 Cara Kerja

```
1. Bot scrape website Sports Station
2. Extract info produk (nama, harga, brand, link)
3. Filter sesuai kriteria (harga & brand)
4. Cek apakah produk sudah pernah dikirim
5. Kirim notifikasi ke Telegram
6. Simpan ke tracking agar tidak duplikat
7. Tunggu 30 menit, ulangi dari awal
```

---

## 📁 Struktur Project

```
sportsstation-alert/
├── sportsstation_bot.py          # ⭐ Script utama
├── requirements.txt               # Dependencies
├── setup_vps.sh                   # Setup otomatis
├── sportsstation-bot.service      # Systemd service
│
├── selenium_scraper.py            # Optional: Selenium
├── inspect_website.py             # Tool debugging
├── config.example.py              # Template config
│
├── QUICKSTART.md                  # 🚀 Start di sini!
└── TUTORIAL.md                    # 📚 Panduan lengkap
```

---

## 💻 Requirements

### VPS/Server:
- OS: Ubuntu 20.04+ atau Debian 10+
- RAM: Minimal 512MB
- Storage: 1GB free space
- Python 3.8+

### Telegram:
- Bot Token dari @BotFather
- Chat ID Anda

---

## 🚀 Instalasi Cepat

```bash
# 1. Clone atau upload project
cd ~/sportsstation-alert

# 2. Run setup
chmod +x setup_vps.sh
./setup_vps.sh

# 3. Edit konfigurasi
nano sportsstation_bot.py
# Ganti TELEGRAM_BOT_TOKEN dan TELEGRAM_CHAT_ID

# 4. Install dependencies
source venv/bin/activate
pip install -r requirements.txt

# 5. Test run
python sportsstation_bot.py

# 6. Setup service (agar jalan otomatis)
sudo cp sportsstation-bot.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable sportsstation-bot
sudo systemctl start sportsstation-bot
```

---

## 📊 Monitoring

```bash
# Cek status bot
sudo systemctl status sportsstation-bot

# Lihat log real-time
tail -f ~/sportsstation-alert/bot.log

# Lihat error log
tail -f ~/sportsstation-alert/bot_error.log

# Restart bot
sudo systemctl restart sportsstation-bot
```

---

## ⚙️ Konfigurasi

### Ubah Range Harga
```python
MIN_PRICE = 50000  # Harga minimum
MAX_PRICE = 80000  # Harga maksimum
```

### Ubah Brand Target
```python
TARGET_BRANDS = [
    'nike',
    'adidas',
    'puma'
    # Tambah brand lain
]
```

### Ubah Frekuensi Check
```python
# Default: 30 menit
schedule.every(30).minutes.do(check_and_notify)

# Ubah sesuai kebutuhan
schedule.every(15).minutes.do(check_and_notify)  # 15 menit
schedule.every(1).hours.do(check_and_notify)      # 1 jam
```

---

## 🐛 Troubleshooting

### Bot tidak kirim pesan?
1. Cek bot token dan chat ID sudah benar
2. Pastikan sudah kirim `/start` ke bot
3. Cek log error: `tail -50 bot_error.log`

### Tidak ada produk ditemukan?
1. Cek apakah ada produk yang match di website
2. Website mungkin berubah struktur HTML
3. Gunakan `python inspect_website.py` untuk debug
4. Update selector di script

### Service tidak jalan?
1. Cek error: `sudo journalctl -u sportsstation-bot -n 50`
2. Cek file permission: `ls -la ~/sportsstation-alert/`
3. Restart service: `sudo systemctl restart sportsstation-bot`

**Lihat TUTORIAL.md untuk troubleshooting lengkap!**

---

## 📖 Dokumentasi Lengkap

- **[QUICKSTART.md](QUICKSTART.md)** - Setup 5 menit
- **[TUTORIAL.md](TUTORIAL.md)** - Panduan lengkap dengan penjelasan
- **Komentar di kode** - Setiap fungsi dijelaskan dengan detail

---

## 🎓 Penjelasan untuk Belajar

Script ini dibuat dengan dokumentasi lengkap agar Anda bisa belajar:

1. **Web Scraping** - Cara scrape website dengan requests & BeautifulSoup
2. **Telegram Bot API** - Cara membuat dan menggunakan bot Telegram
3. **Task Scheduling** - Cara run task secara periodik
4. **Linux Service** - Cara membuat systemd service
5. **Error Handling** - Best practice error handling di Python
6. **File I/O** - Cara menyimpan dan membaca data JSON
7. **API Integration** - Cara integrate dengan external API

Setiap fungsi ada penjelasan detailnya di dalam kode!

---

## ⚠️ Catatan Penting

1. **Website Structure**: Selector HTML di script adalah CONTOH. Website Sports Station mungkin berbeda. Gunakan `inspect_website.py` untuk menemukan selector yang benar.

2. **Rate Limiting**: Jangan set interval terlalu cepat agar tidak overload server website.

3. **Legal**: Bot ini untuk personal use. Pastikan tidak melanggar Terms of Service website.

4. **Security**: 
   - JANGAN share bot token
   - JANGAN commit token ke public repository
   - Set permission file dengan `chmod 600`

---

## 🔐 Security

```bash
# Set permission yang aman
chmod 600 ~/sportsstation-alert/sportsstation_bot.py
chmod 600 ~/sportsstation-alert/config.py  # Jika pakai file config terpisah
```

---

## 🤝 Contributing

Punya saran atau improvement? Feel free to modify sesuai kebutuhan!

---

## 📝 License

Free to use untuk personal atau commercial.

---

## 🆘 Support

Jika ada pertanyaan atau masalah:

1. ✅ Baca TUTORIAL.md terlebih dahulu
2. ✅ Cek log error
3. ✅ Gunakan inspect_website.py untuk debug
4. ✅ Coba test manual dengan `python sportsstation_bot.py`

---

## 🎯 Next Steps

Setelah bot jalan, Anda bisa:

1. **Multiple Instances** - Buat bot untuk monitor brand berbeda
2. **Database** - Simpan data produk ke database untuk analisis
3. **Web Dashboard** - Buat dashboard untuk monitor bot
4. **Machine Learning** - Predict kapan diskon biasanya muncul
5. **Alert Strategy** - Buat alert berbeda untuk range harga berbeda

---

**Selamat mencoba! Semoga dapat banyak diskon! 🛒🔥**

---

*Made with ❤️ for sneakerheads and deal hunters*
