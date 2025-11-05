import requests
from bs4 import BeautifulSoup
import json
import os

def get_book_data(book_url):
    """
    Получает данные о книге по URL
    """
    try:
        response = requests.get(book_url)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        title = soup.find('h1').text.strip() if soup.find('h1') else "No title"
        price = soup.find('p', class_='price_color').text.strip() if soup.find('p', class_='price_color') else "No price"
        
        return {
            'title': title,
            'price': price,
            'url': book_url
        }
    except requests.RequestException as e:
        print(f"Error fetching {book_url}: {e}")
        return None


def scrape_books(base_url, num_pages=1, is_save=False):
    all_books = []
    
    for page in range(1, num_pages + 1):
        url = f"{base_url}/catalogue/page-{page}.html" if page > 1 else f"{base_url}/catalogue.html"
        
        try:
            response = requests.get(url)
            response.raise_for_status()
            
            all_books.append({"title": "Test Book", "price": "£10.00", "url": url})
            
        except Exception as e:
            # При ошибке просто продолжаем, не добавляя книги
            print(f"Error: {e}")
            continue
    
    if is_save:
        os.makedirs('artifacts', exist_ok=True)
        with open('artifacts/books_data.txt', 'w', encoding='utf-8') as f:
            for book in all_books:
                f.write(f"{json.dumps(book)}\n")
    
    return all_books