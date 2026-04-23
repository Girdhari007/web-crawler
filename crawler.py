import re
import requests
from urllib.parse import urljoin, urlparse
from bs4 import BeautifulSoup
from typing import Set, List

class WebCrawler:
    """
    Web crawler that extracts phone numbers from all accessible pages
    within the same domain.
    """
    
    # Phone number pattern (US format, but flexible)
    # Matches: (123) 456-7890, 123-456-7890, 1234567890, +1 123 456 7890, etc.
    PHONE_PATTERN = r'(?:\+?1[-.\s]?)?\(?([0-9]{3})\)?[-.\s]?([0-9]{3})[-.\s]?([0-9]{4})'
    
    def __init__(self, start_url: str, max_pages: int = 50, timeout: int = 10):
        """
        Initialize the crawler.
        
        Args:
            start_url: The starting URL to crawl
            max_pages: Maximum number of pages to crawl
            timeout: Request timeout in seconds
        """
        self.start_url = start_url
        self.max_pages = max_pages
        self.timeout = timeout
        self.base_domain = self._extract_domain(start_url)
        self.visited_urls: Set[str] = set()
        self.phone_numbers: Set[str] = set()
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def _extract_domain(self, url: str) -> str:
        """Extract the domain from a URL."""
        parsed = urlparse(url)
        return f"{parsed.netloc}"
    
    def _is_same_domain(self, url: str) -> bool:
        """Check if URL belongs to the same domain."""
        domain = self._extract_domain(url)
        return domain == self.base_domain
    
    def _normalize_phone(self, phone: str) -> str:
        """
        Normalize phone number to format: (XXX) XXX-XXXX
        
        Args:
            phone: Raw phone number string
            
        Returns:
            Normalized phone number
        """
        digits = re.sub(r'\D', '', phone)
        
        # Handle 10-digit or 11-digit (with leading 1) numbers
        if len(digits) == 10:
            return f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"
        elif len(digits) == 11 and digits[0] == '1':
            return f"({digits[1:4]}) {digits[4:7]}-{digits[7:]}"
        elif len(digits) == 11:
            # International format or just 11 digits
            return f"({digits[:3]}) {digits[3:6]}-{digits[6:10]}"
        
        return phone  # Return as-is if doesn't match expected format
    
    def _extract_phones_from_text(self, text: str) -> List[str]:
        """Extract phone numbers from text."""
        matches = re.findall(self.PHONE_PATTERN, text)
        phones = []
        
        for match in matches:
            if isinstance(match, tuple):
                phone = f"{''.join(match)}"
            else:
                phone = match
            normalized = self._normalize_phone(phone)
            phones.append(normalized)
        
        return phones
    
    def _get_valid_links(self, url: str, html_content: str) -> List[str]:
        """Extract valid links from HTML that belong to the same domain."""
        soup = BeautifulSoup(html_content, 'lxml')
        links = []
        
        for link in soup.find_all('a', href=True):
            href = link['href']
            
            # Skip anchors and javascript
            if href.startswith('#') or href.startswith('javascript:'):
                continue
            
            # Convert relative URLs to absolute
            absolute_url = urljoin(url, href)
            
            # Remove fragments
            absolute_url = absolute_url.split('#')[0]
            
            # Check if same domain
            if self._is_same_domain(absolute_url) and absolute_url not in self.visited_urls:
                links.append(absolute_url)
        
        return links
    
    def _crawl_page(self, url: str) -> List[str]:
        """
        Crawl a single page and extract phone numbers and links.
        
        Args:
            url: URL to crawl
            
        Returns:
            List of new URLs to visit
        """
        try:
            print(f"Crawling: {url}")
            response = self.session.get(url, timeout=self.timeout)
            response.raise_for_status()
            
            # Extract phone numbers
            phones = self._extract_phones_from_text(response.text)
            self.phone_numbers.update(phones)
            
            # Extract links
            new_links = self._get_valid_links(url, response.text)
            
            return new_links
            
        except Exception as e:
            print(f"Error crawling {url}: {str(e)}")
            return []
    
    def crawl(self) -> Set[str]:
        """
        Start the crawling process.
        
        Returns:
            Set of unique normalized phone numbers found
        """
        to_visit = [self.start_url]
        
        while to_visit and len(self.visited_urls) < self.max_pages:
            url = to_visit.pop(0)
            
            if url in self.visited_urls:
                continue
            
            self.visited_urls.add(url)
            new_links = self._crawl_page(url)
            to_visit.extend(new_links)
        
        print(f"\nCrawling complete. Visited {len(self.visited_urls)} pages.")
        return self.phone_numbers


def main():
    """Main function to demonstrate usage."""
    # Example: Crawl a website
    url = "https://www.vfin.in/"
    
    crawler = WebCrawler(url, max_pages=10)
    phone_numbers = crawler.crawl()
    
    print(f"\nFound {len(phone_numbers)} unique phone numbers:")
    for phone in sorted(phone_numbers):
        print(f"  - {phone}")


if __name__ == "__main__":
    main()
