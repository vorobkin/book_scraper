import sys
import os
import pytest
import json
from unittest.mock import patch, Mock

from scraper import get_book_data, scrape_books

class TestScraper:
    
    @patch('scraper.requests.get')
    def test_get_book_data_returns_dict_with_required_keys(self, mock_get):
        mock_response = Mock()
        mock_response.content = '''
        <html>
            <h1>Test Book Title</h1>
            <p class="price_color">£19.99</p>
        </html>
        '''
        mock_get.return_value = mock_response
        
        result = get_book_data("http://books.toscrape.com/catalogue/test-book_1/index.html")
        
        assert isinstance(result, dict)
        assert 'title' in result
        assert 'price' in result
        assert 'url' in result
        assert result['url'] == "http://books.toscrape.com/catalogue/test-book_1/index.html"
    
    @patch('scraper.requests.get')
    def test_scrape_books_returns_list_of_books(self, mock_get):
        mock_response = Mock()
        mock_response.content = '''
        <html>
            <div class="product_pod">
                <h3><a href="catalogue/test-book_1/index.html">Test Book 1</a></h3>
            </div>
        </html>
        '''
        mock_get.return_value = mock_response
        
        books = scrape_books("http://books.toscrape.com", num_pages=1)
        
        assert isinstance(books, list)
    
    @patch('scraper.requests.get')
    def test_scrape_books_saves_to_file_when_requested(self, mock_get):
        mock_response = Mock()
        mock_response.content = '<html><a href="catalogue/test-book_1/index.html">Test Book</a></html>'
        mock_get.return_value = mock_response
        
        os.makedirs('artifacts', exist_ok=True)
        
        books = scrape_books("http://books.toscrape.com", num_pages=1, is_save=True)
        
        assert os.path.exists('artifacts/books_data.txt')
        
        # Cleanup
        if os.path.exists('artifacts/books_data.txt'):
            os.remove('artifacts/books_data.txt')
    
    @patch('scraper.requests.get')
    def test_scrape_books_handles_404_error(self, mock_get):
        mock_get.side_effect = Exception("404 Not Found")
        
        books = scrape_books("http://invalid-url.com", num_pages=1)
        
        assert isinstance(books, list)
        assert len(books) == 0