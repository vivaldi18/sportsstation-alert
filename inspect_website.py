"""
Website Inspector Tool
Script helper untuk inspect struktur HTML website Sports Station
Gunakan ini untuk menemukan selector yang tepat

Usage:
    python inspect_website.py
"""

import requests
from bs4 import BeautifulSoup
import json

def inspect_website(url):
    """
    Inspect struktur HTML website untuk menemukan selector
    """
    print(f"\n{'='*60}")
    print(f"INSPECTING: {url}")
    print(f"{'='*60}\n")
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=15)
        
        if response.status_code != 200:
            print(f"❌ Failed to fetch: Status {response.status_code}")
            return
        
        soup = BeautifulSoup(response.content, 'lxml')
        
        # Save HTML untuk inspeksi manual
        with open('page_source.html', 'w', encoding='utf-8') as f:
            f.write(soup.prettify())
        print("✓ HTML saved to: page_source.html")
        
        # Cari potential product containers
        print("\n" + "="*60)
        print("FINDING POTENTIAL PRODUCT CONTAINERS")
        print("="*60 + "\n")
        
        # Common class names untuk product
        common_classes = [
            'product', 'item', 'card', 'grid-item',
            'product-item', 'product-card', 'product-tile',
            'item-card', 'shop-item'
        ]
        
        found_containers = []
        
        for class_name in common_classes:
            # Cari dengan class yang mengandung keyword
            elements = soup.find_all(class_=lambda x: x and class_name in x.lower())
            
            if elements:
                for elem in elements[:2]:  # Ambil 2 contoh pertama
                    classes = elem.get('class', [])
                    found_containers.append({
                        'tag': elem.name,
                        'classes': classes,
                        'sample_text': elem.get_text(strip=True)[:100]
                    })
                    print(f"Found: <{elem.name} class=\"{' '.join(classes)}\">")
                    print(f"Sample text: {elem.get_text(strip=True)[:100]}...")
                    print()
        
        # Analisa struktur produk pertama
        if found_containers:
            print("\n" + "="*60)
            print("ANALYZING FIRST PRODUCT STRUCTURE")
            print("="*60 + "\n")
            
            first_product = soup.find(class_=found_containers[0]['classes'])
            if first_product:
                print("HTML Structure:")
                print(first_product.prettify()[:1000])
                print("\n...")
                
                # Cari potential price elements
                price_keywords = ['price', 'cost', 'amount', 'harga']
                for keyword in price_keywords:
                    price_elems = first_product.find_all(class_=lambda x: x and keyword in str(x).lower())
                    if price_elems:
                        print(f"\n✓ Found potential price element with '{keyword}':")
                        for p in price_elems[:2]:
                            print(f"  <{p.name} class=\"{' '.join(p.get('class', []))}\">")
                            print(f"  Text: {p.get_text(strip=True)}")
                
                # Cari potential link elements
                links = first_product.find_all('a', href=True)
                if links:
                    print(f"\n✓ Found {len(links)} link(s):")
                    for link in links[:2]:
                        print(f"  <a href=\"{link['href']}\">")
        
        # Statistik halaman
        print("\n" + "="*60)
        print("PAGE STATISTICS")
        print("="*60 + "\n")
        
        all_classes = set()
        for elem in soup.find_all(class_=True):
            all_classes.update(elem.get('class', []))
        
        print(f"Total unique classes: {len(all_classes)}")
        print(f"Total links: {len(soup.find_all('a'))}")
        print(f"Total images: {len(soup.find_all('img'))}")
        
        # Save class list
        with open('all_classes.txt', 'w') as f:
            for cls in sorted(all_classes):
                f.write(cls + '\n')
        print("\n✓ All classes saved to: all_classes.txt")
        
        # Rekomendasi
        print("\n" + "="*60)
        print("RECOMMENDATIONS")
        print("="*60 + "\n")
        
        if found_containers:
            print("Based on analysis, try these selectors in your bot:")
            print(f"1. Product container: class=\"{' '.join(found_containers[0]['classes'])}\"")
            print("\n2. Then find inside each product:")
            print("   - Name: Look in page_source.html")
            print("   - Price: Look for class with 'price', 'cost', or 'harga'")
            print("   - Link: Find <a> tag with href")
            print("   - Brand: Look for class with 'brand' or 'manufacturer'")
        else:
            print("⚠️ Could not automatically detect product structure.")
            print("Please manually inspect 'page_source.html'")
        
        print("\n" + "="*60 + "\n")
    
    except Exception as e:
        print(f"❌ Error: {e}")

def main():
    """
    Main function
    """
    print("\n" + "="*60)
    print("SPORTS STATION WEBSITE INSPECTOR")
    print("="*60 + "\n")
    
    # URL yang akan di-inspect
    # GANTI dengan URL actual Sports Station
    urls = [
        "https://www.sportsstation.id",
        "https://www.sportsstation.id/sale",
        # Tambah URL lain sesuai kebutuhan
    ]
    
    print("URLs to inspect:")
    for i, url in enumerate(urls, 1):
        print(f"{i}. {url}")
    
    print("\nChoose URL (1-{}) or press Enter for first: ".format(len(urls)), end='')
    choice = input().strip()
    
    if choice.isdigit() and 1 <= int(choice) <= len(urls):
        url = urls[int(choice) - 1]
    else:
        url = urls[0]
    
    inspect_website(url)

if __name__ == "__main__":
    main()
