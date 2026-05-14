import re
import time
import requests
from bs4 import BeautifulSoup
import pandas as pd

def main():
    properties = []
    base_url = "https://nigeriapropertycentre.com"
    total_pages = 602

    print(f"Scraping started for {total_pages} pages...")

    for page in range(1, total_pages + 1):
        url = f"{base_url}/for-sale/flats-apartments/lagos/showtype?page={page}"
        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
        
        try:
            response = requests.get(url, headers=headers)
            soup = BeautifulSoup(response.text, 'html.parser')
        except Exception as e:
            print(f"Failed to fetch page {page}: {e}")
            time.sleep(5)
            continue
        
        listings = soup.find_all('div', class_='wp-block property list')
        
        for listing in listings:
            try:
                # Title & Link
                link_tag = listing.find('a', itemprop='url')
                if link_tag:
                    title = link_tag.text.strip()
                    property_link = base_url + link_tag.get('href', '')
                else:
                    title, property_link = None, None
                
                # Property Type
                type_tag = listing.find('h4', class_='content-title')
                prop_type = type_tag.text.strip() if type_tag else None
                
                # Location
                address_tag = listing.find('address')
                location = address_tag.text.strip().replace('\xa0', ' ') if address_tag else None
                
                # Price 
                price = None
                price_spans = listing.find_all('span', class_='price', content=True)
                for span in price_spans:
                    try:
                        price = float(span['content'])
                        break  
                    except ValueError:
                        continue
                
            
                beds = baths = toilets = parking = 0
                aux_info = listing.find('ul', class_='aux-info')
                
                if aux_info:
                    for li in aux_info.find_all('li'):
                        text_content = li.text.lower()
                        spans = li.find_all('span')
                        
                        if spans:
                            val_str = spans[0].text.strip()
                            if val_str.isdigit():
                                val = int(val_str)
                                if 'bedroom' in text_content: beds = val
                                elif 'bathroom' in text_content: baths = val
                                elif 'toilet' in text_content: toilets = val
                                elif 'parking' in text_content or 'car' in text_content: parking = val
                                    
                properties.append({
                    'Title': title,
                    'Property_Type': prop_type,
                    'Location_Text': location,
                    'Price_NGN': price,
                    'Bedrooms': beds,
                    'Bathrooms': baths,
                    'Toilets': toilets,
                    'Parking_Spaces': parking,
                    'Link': property_link 
                })
                
            except Exception as e:
                continue
                
        
        time.sleep(2)
        
        if page % 50 == 0:
            print(f"Progress: Scraped {page} pages...")


    # Create DataFrame and clean empty prices
    df = pd.DataFrame(properties)
    df = df.dropna(subset=['Price_NGN'])

    df.to_csv('lagos_flat_dataset.csv', index=False)
    print(f"Scraping completed! Successfully saved {len(df)} properties.")

if __name__ == "__main__":
    main()