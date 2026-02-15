"""
Configuration File
Pisahkan konfigurasi dari kode utama untuk memudahkan management

CARA PAKAI:
1. Rename file ini menjadi: config.py
2. Isi dengan credential Anda
3. Import di bot: from config import *
"""

# ==================== TELEGRAM CONFIGURATION ====================
# Dapatkan dari @BotFather
TELEGRAM_BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"

# Dapatkan dari @userinfobot atau getUpdates
TELEGRAM_CHAT_ID = "YOUR_CHAT_ID_HERE"

# Untuk multiple recipients (optional)
# TELEGRAM_CHAT_IDS = ["chat_id_1", "chat_id_2", "-group_id"]

# ==================== PRODUCT FILTERING ====================
# Range harga (dalam Rupiah)
MIN_PRICE = 50000   # 50 ribu
MAX_PRICE = 80000   # 80 ribu

# Brand yang dicari (case-insensitive)
TARGET_BRANDS = [
    'converse',
    'new balance',
    'newbalance',
    'adidas',
    'nike',
    'puma',
    'reebok',
    'skechers',
    'sketcher'
]

# Kategori produk (optional filter)
# Uncomment jika ingin filter kategori tertentu
# TARGET_CATEGORIES = [
#     'sepatu',
#     'shoes',
#     'sneakers',
#     'running',
#     'basketball'
# ]

# ==================== SCRAPING CONFIGURATION ====================
# URL yang akan di-scrape
BASE_URL = "https://www.sportsstation.id"

# URL spesifik untuk scraping
# Tambahkan URL yang ingin di-monitor
URLS_TO_SCRAPE = [
    f"{BASE_URL}/sale",
    f"{BASE_URL}/products?on_sale=true",
    # Tambahkan URL lain sesuai kebutuhan
]

# User agent untuk request
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"

# Timeout untuk request (seconds)
REQUEST_TIMEOUT = 15

# Delay antar request (seconds)
REQUEST_DELAY = 2

# ==================== BOT BEHAVIOR ====================
# Interval check (minutes)
CHECK_INTERVAL = 30

# File untuk menyimpan tracking produk
SENT_PRODUCTS_FILE = "sent_products.json"

# Maximum retry jika scraping gagal
MAX_RETRY = 3

# ==================== HTML SELECTORS ====================
# IMPORTANT: Sesuaikan dengan struktur actual website!
# Gunakan inspect_website.py untuk menemukan selector yang tepat

# Selector untuk container produk
PRODUCT_CONTAINER_SELECTOR = {
    'tag': 'div',
    'class': 'product-item'  # Sesuaikan dengan actual class
}

# Selector untuk elemen di dalam produk
PRODUCT_NAME_SELECTOR = {
    'tag': 'h3',
    'class': 'product-name'  # Sesuaikan
}

PRODUCT_PRICE_SELECTOR = {
    'tag': 'span',
    'class': 'price'  # Sesuaikan
}

PRODUCT_LINK_SELECTOR = {
    'tag': 'a',
    'class': 'product-link'  # Sesuaikan
}

PRODUCT_BRAND_SELECTOR = {
    'tag': 'span',
    'class': 'brand'  # Sesuaikan
}

PRODUCT_SIZE_SELECTOR = {
    'tag': 'span',
    'class': 'size'  # Sesuaikan
}

# ==================== LOGGING ====================
# Enable/disable verbose logging
VERBOSE_LOGGING = True

# Log file paths
BOT_LOG_FILE = "bot.log"
ERROR_LOG_FILE = "bot_error.log"

# ==================== ADVANCED OPTIONS ====================
# Gunakan Selenium untuk scraping (jika website heavy JavaScript)
USE_SELENIUM = False

# Headless mode untuk Selenium
SELENIUM_HEADLESS = True

# Screenshot on error (untuk debugging)
SCREENSHOT_ON_ERROR = False

# ==================== NOTIFICATION CUSTOMIZATION ====================
# Custom message template (optional)
# Gunakan placeholder: {name}, {brand}, {price}, {url}, {size}
CUSTOM_MESSAGE_TEMPLATE = """
🔥 <b>DISKON DITEMUKAN!</b> 🔥

📦 <b>Produk:</b> {name}
🏷️ <b>Brand:</b> {brand}
💰 <b>Harga:</b> Rp {price:,}
📏 <b>Size:</b> {size}

🛒 <b>Link:</b> {url}

⏰ <i>Ditemukan pada: {timestamp}</i>
"""

# Send summary setiap X check (0 = disable)
SEND_SUMMARY_EVERY = 10  # Kirim summary setiap 10x check

# ==================== VALIDATION ====================
def validate_config():
    """
    Validasi konfigurasi sebelum bot dijalankan
    """
    errors = []
    
    if TELEGRAM_BOT_TOKEN == "YOUR_BOT_TOKEN_HERE":
        errors.append("❌ TELEGRAM_BOT_TOKEN belum diisi!")
    
    if TELEGRAM_CHAT_ID == "YOUR_CHAT_ID_HERE":
        errors.append("❌ TELEGRAM_CHAT_ID belum diisi!")
    
    if MIN_PRICE >= MAX_PRICE:
        errors.append("❌ MIN_PRICE harus lebih kecil dari MAX_PRICE!")
    
    if not TARGET_BRANDS:
        errors.append("⚠️ TARGET_BRANDS kosong, bot akan match semua brand!")
    
    if errors:
        print("\n" + "="*60)
        print("CONFIGURATION ERRORS")
        print("="*60)
        for error in errors:
            print(error)
        print("="*60 + "\n")
        return False
    
    return True

# Run validation saat import
if __name__ != "__main__":
    if not validate_config():
        print("\n⚠️ Please fix configuration errors before running the bot!\n")
