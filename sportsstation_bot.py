"""
Sports Station Alert Bot
Bot untuk memantau diskon produk di sportsstation.id dan mengirim alert ke Telegram

Fungsi Utama:
1. Scrape website Sports Station
2. Filter produk berdasarkan kriteria (harga, brand)
3. Kirim notifikasi ke Telegram
4. Tracking produk untuk menghindari duplikasi
"""

import requests
from bs4 import BeautifulSoup
import json
import time
import schedule
from datetime import datetime
import os

# ==================== KONFIGURASI ====================
# PENTING: Ganti dengan credential Telegram Anda
TELEGRAM_BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"  # Dari @BotFather
TELEGRAM_CHAT_ID = "YOUR_CHAT_ID_HERE"      # ID chat/group Anda

# Kriteria pencarian
MIN_PRICE = 50000  # Harga minimum (50k)
MAX_PRICE = 80000  # Harga maksimum (80k)

# Brand yang dicari (lowercase untuk matching)
TARGET_BRANDS = [
    'converse', 'new balance', 'newbalance', 
    'adidas', 'nike', 'puma', 'reebok', 
    'skechers', 'sketcher'
]

# File untuk menyimpan produk yang sudah dikirim
SENT_PRODUCTS_FILE = "sent_products.json"

# ==================== FUNGSI HELPER ====================

def load_sent_products():
    """
    Memuat daftar produk yang sudah dikirim dari file JSON
    Fungsi ini mencegah bot mengirim notifikasi duplikat
    """
    if os.path.exists(SENT_PRODUCTS_FILE):
        try:
            with open(SENT_PRODUCTS_FILE, 'r') as f:
                return json.load(f)
        except:
            return {}
    return {}

def save_sent_products(products_dict):
    """
    Menyimpan daftar produk yang sudah dikirim ke file JSON
    """
    with open(SENT_PRODUCTS_FILE, 'w') as f:
        json.dump(products_dict, f, indent=2)

def is_product_sent(product_url, sent_products):
    """
    Mengecek apakah produk sudah pernah dikirim
    """
    return product_url in sent_products

def mark_product_sent(product_url, product_info, sent_products):
    """
    Menandai produk sebagai sudah dikirim
    """
    sent_products[product_url] = {
        'name': product_info['name'],
        'price': product_info['price'],
        'sent_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }
    save_sent_products(sent_products)

# ==================== FUNGSI TELEGRAM ====================

def send_telegram_message(message):
    """
    Mengirim pesan ke Telegram menggunakan Bot API
    
    Parameter:
    - message: Teks pesan yang akan dikirim
    
    Return:
    - True jika berhasil, False jika gagal
    """
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    
    payload = {
        'chat_id': TELEGRAM_CHAT_ID,
        'text': message,
        'parse_mode': 'HTML',  # Menggunakan HTML formatting
        'disable_web_page_preview': False
    }
    
    try:
        response = requests.post(url, json=payload, timeout=10)
        if response.status_code == 200:
            print(f"✓ Pesan terkirim ke Telegram")
            return True
        else:
            print(f"✗ Gagal kirim: {response.text}")
            return False
    except Exception as e:
        print(f"✗ Error mengirim pesan: {e}")
        return False

def format_product_message(product):
    """
    Memformat informasi produk menjadi pesan Telegram yang rapi
    """
    message = f"""
🔥 <b>DISKON DITEMUKAN!</b> 🔥

📦 <b>Produk:</b> {product['name']}
🏷️ <b>Brand:</b> {product['brand']}
💰 <b>Harga:</b> Rp {product['price']:,}
📏 <b>Size:</b> {product.get('size', 'N/A')}

🛒 <b>Link:</b> {product['url']}

⏰ <i>Ditemukan pada: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}</i>
"""
    return message

# ==================== FUNGSI SCRAPING ====================

def scrape_sportsstation():
    """
    Fungsi utama untuk scraping website Sports Station
    
    CATATAN PENTING:
    Website e-commerce modern biasanya menggunakan JavaScript untuk load produk.
    Script ini adalah template dasar. Anda mungkin perlu:
    1. Menggunakan Selenium untuk website yang heavy JavaScript
    2. Menyesuaikan selector sesuai struktur HTML aktual
    3. Handle pagination untuk scrape lebih banyak produk
    
    Return:
    - List of products yang sesuai kriteria
    """
    
    print(f"\n{'='*60}")
    print(f"Starting scrape at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*60}")
    
    products_found = []
    sent_products = load_sent_products()
    
    # Headers untuk menghindari block
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.5',
        'Connection': 'keep-alive',
    }
    
    try:
        # URL yang akan di-scrape
        # NOTE: Sesuaikan URL ini dengan halaman produk sale/diskon di Sports Station
        base_url = "https://www.sportsstation.id"
        
        # Contoh URL untuk kategori sale
        # Anda perlu menyesuaikan ini dengan struktur actual website
        urls_to_check = [
            f"{base_url}/sale",
            f"{base_url}/products?on_sale=true",
            # Tambahkan URL lain sesuai kebutuhan
        ]
        
        for url in urls_to_check:
            print(f"\nChecking: {url}")
            
            try:
                response = requests.get(url, headers=headers, timeout=15)
                
                if response.status_code != 200:
                    print(f"✗ Failed to fetch {url}: Status {response.status_code}")
                    continue
                
                soup = BeautifulSoup(response.content, 'lxml')
                
                # IMPORTANT: Selector ini adalah contoh!
                # Anda perlu inspect website dan sesuaikan selector-nya
                product_items = soup.find_all('div', class_='product-item')
                
                print(f"Found {len(product_items)} products on page")
                
                for item in product_items:
                    try:
                        product = extract_product_info(item, base_url)
                        
                        if product and is_product_match(product):
                            if not is_product_sent(product['url'], sent_products):
                                products_found.append(product)
                                print(f"✓ Match found: {product['name']} - Rp {product['price']:,}")
                            else:
                                print(f"⊘ Already sent: {product['name']}")
                    
                    except Exception as e:
                        print(f"✗ Error processing product: {e}")
                        continue
                
                # Delay antar request untuk tidak overload server
                time.sleep(2)
            
            except requests.exceptions.RequestException as e:
                print(f"✗ Request error for {url}: {e}")
                continue
        
        print(f"\n{'='*60}")
        print(f"Scraping complete. Found {len(products_found)} new matching products")
        print(f"{'='*60}\n")
        
        return products_found
    
    except Exception as e:
        print(f"✗ Fatal error in scraping: {e}")
        return []

def extract_product_info(item, base_url):
    """
    Ekstrak informasi produk dari HTML element
    
    IMPORTANT: Sesuaikan selector dengan struktur HTML actual!
    Gunakan browser DevTools untuk inspect element
    
    Parameter:
    - item: BeautifulSoup element
    - base_url: Base URL website
    
    Return:
    - Dictionary berisi info produk atau None jika gagal
    """
    try:
        # Contoh selector - SESUAIKAN DENGAN WEBSITE ACTUAL!
        name_element = item.find('h3', class_='product-name')
        price_element = item.find('span', class_='price')
        link_element = item.find('a', class_='product-link')
        brand_element = item.find('span', class_='brand')
        
        if not all([name_element, price_element, link_element]):
            return None
        
        # Extract name
        name = name_element.get_text(strip=True)
        
        # Extract price (hapus karakter non-numerik)
        price_text = price_element.get_text(strip=True)
        price = int(''.join(filter(str.isdigit, price_text)))
        
        # Extract URL
        product_url = link_element.get('href', '')
        if not product_url.startswith('http'):
            product_url = base_url + product_url
        
        # Extract brand
        brand = brand_element.get_text(strip=True) if brand_element else ''
        
        # Extract size jika ada
        size_element = item.find('span', class_='size')
        size = size_element.get_text(strip=True) if size_element else 'All Sizes'
        
        return {
            'name': name,
            'price': price,
            'url': product_url,
            'brand': brand,
            'size': size
        }
    
    except Exception as e:
        print(f"✗ Error extracting product info: {e}")
        return None

def is_product_match(product):
    """
    Mengecek apakah produk sesuai dengan kriteria
    
    Kriteria:
    1. Harga dalam range MIN_PRICE - MAX_PRICE
    2. Brand ada dalam TARGET_BRANDS
    
    Parameter:
    - product: Dictionary info produk
    
    Return:
    - True jika match, False jika tidak
    """
    # Check harga
    if not (MIN_PRICE <= product['price'] <= MAX_PRICE):
        return False
    
    # Check brand
    product_name_lower = product['name'].lower()
    product_brand_lower = product['brand'].lower()
    
    for brand in TARGET_BRANDS:
        if brand in product_name_lower or brand in product_brand_lower:
            return True
    
    return False

# ==================== FUNGSI UTAMA ====================

def check_and_notify():
    """
    Fungsi utama yang dijalankan secara periodik
    1. Scrape website
    2. Filter produk
    3. Kirim notifikasi
    4. Update tracking
    """
    print("\n" + "="*60)
    print("STARTING PRODUCT CHECK")
    print("="*60)
    
    try:
        # Scrape produk
        products = scrape_sportsstation()
        
        if not products:
            print("No new matching products found")
            return
        
        # Load tracking
        sent_products = load_sent_products()
        
        # Kirim notifikasi untuk setiap produk baru
        for product in products:
            message = format_product_message(product)
            
            if send_telegram_message(message):
                mark_product_sent(product['url'], product, sent_products)
                print(f"✓ Notified: {product['name']}")
            else:
                print(f"✗ Failed to notify: {product['name']}")
            
            # Delay antar pesan untuk menghindari spam
            time.sleep(2)
        
        print(f"\nSent {len(products)} notifications")
    
    except Exception as e:
        error_message = f"❌ <b>Error in bot:</b>\n{str(e)}"
        send_telegram_message(error_message)
        print(f"✗ Error: {e}")

def test_connection():
    """
    Test koneksi Telegram bot
    """
    print("\n" + "="*60)
    print("TESTING TELEGRAM CONNECTION")
    print("="*60)
    
    test_message = """
🤖 <b>Sports Station Alert Bot</b>

✓ Bot is running successfully!

<b>Configuration:</b>
• Price Range: Rp 50,000 - Rp 80,000
• Target Brands: Converse, New Balance, Adidas, Nike, Puma, Reebok, Skechers

Bot will check for new products every 30 minutes.
"""
    
    if send_telegram_message(test_message):
        print("✓ Connection successful!")
        return True
    else:
        print("✗ Connection failed! Check your bot token and chat ID")
        return False

# ==================== MAIN ====================

def main():
    """
    Main function - Entry point program
    """
    print("\n" + "="*60)
    print("SPORTS STATION ALERT BOT")
    print("="*60)
    print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Price Range: Rp {MIN_PRICE:,} - Rp {MAX_PRICE:,}")
    print(f"Target Brands: {', '.join(TARGET_BRANDS)}")
    print("="*60 + "\n")
    
    # Test koneksi dulu
    if not test_connection():
        print("\n❌ Please fix your Telegram configuration before continuing!")
        return
    
    # Jalankan check pertama
    print("\nRunning initial check...")
    check_and_notify()
    
    # Schedule untuk run setiap 30 menit
    schedule.every(30).minutes.do(check_and_notify)
    
    print("\n✓ Bot is now running!")
    print("Checking every 30 minutes...")
    print("Press Ctrl+C to stop\n")
    
    # Loop utama
    try:
        while True:
            schedule.run_pending()
            time.sleep(60)  # Check schedule setiap 1 menit
    
    except KeyboardInterrupt:
        print("\n\n" + "="*60)
        print("Bot stopped by user")
        print("="*60)

if __name__ == "__main__":
    main()
