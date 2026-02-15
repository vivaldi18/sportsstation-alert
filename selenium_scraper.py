"""
Advanced Scraper menggunakan Selenium
Gunakan script ini jika website Sports Station menggunakan JavaScript heavy
dan produk tidak muncul dengan requests biasa

INSTALASI TAMBAHAN DIPERLUKAN:
pip install selenium webdriver-manager
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time

def setup_selenium_driver():
    """
    Setup Selenium WebDriver dengan Chrome
    Menggunakan headless mode (tanpa tampilan browser)
    """
    chrome_options = Options()
    chrome_options.add_argument('--headless')  # Run tanpa GUI
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument('--disable-dev-shm-usage')
    chrome_options.add_argument('--disable-gpu')
    chrome_options.add_argument('--window-size=1920,1080')
    chrome_options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')
    
    # Install ChromeDriver otomatis
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    return driver

def scrape_with_selenium(url):
    """
    Scrape website menggunakan Selenium
    Lebih lambat tapi bisa handle JavaScript
    
    Parameter:
    - url: URL yang akan di-scrape
    
    Return:
    - List of product dictionaries
    """
    driver = None
    products = []
    
    try:
        print(f"Opening browser for: {url}")
        driver = setup_selenium_driver()
        driver.get(url)
        
        # Tunggu halaman load (sesuaikan selector dengan website actual)
        wait = WebDriverWait(driver, 15)
        
        # Tunggu produk muncul
        # SESUAIKAN selector ini dengan website actual!
        wait.until(EC.presence_of_element_located((By.CLASS_NAME, "product-item")))
        
        # Scroll untuk load lazy-loaded products
        scroll_and_load(driver)
        
        # Extract produk
        product_elements = driver.find_elements(By.CLASS_NAME, "product-item")
        
        print(f"Found {len(product_elements)} products")
        
        for element in product_elements:
            try:
                # SESUAIKAN selector dengan struktur HTML actual!
                name = element.find_element(By.CLASS_NAME, "product-name").text
                price_text = element.find_element(By.CLASS_NAME, "price").text
                link = element.find_element(By.TAG_NAME, "a").get_attribute("href")
                
                try:
                    brand = element.find_element(By.CLASS_NAME, "brand").text
                except:
                    brand = ""
                
                # Clean price
                price = int(''.join(filter(str.isdigit, price_text)))
                
                products.append({
                    'name': name,
                    'price': price,
                    'url': link,
                    'brand': brand,
                    'size': 'All Sizes'
                })
            
            except Exception as e:
                print(f"Error extracting product: {e}")
                continue
        
        return products
    
    except Exception as e:
        print(f"Selenium error: {e}")
        return []
    
    finally:
        if driver:
            driver.quit()

def scroll_and_load(driver, scrolls=3):
    """
    Scroll halaman untuk trigger lazy loading
    
    Parameter:
    - driver: Selenium WebDriver
    - scrolls: Jumlah scroll yang akan dilakukan
    """
    for i in range(scrolls):
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)  # Tunggu produk load
        print(f"Scroll {i+1}/{scrolls}")

# ==================== INSTALASI CHROME DI VPS ====================
"""
Untuk menggunakan Selenium di VPS Ubuntu, jalankan:

# Install Chrome
wget https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb
sudo apt install ./google-chrome-stable_current_amd64.deb -y

# Install dependencies
sudo apt-get install -y xvfb libxi6 libgconf-2-4

# Install Python packages
pip install selenium webdriver-manager
"""
