# Problem 1: Web Crawler & Phone Number Extraction

## Overview
A Python-based web crawler that:
- Crawls all accessible pages within the same domain
- Extracts phone numbers from page content
- Normalizes phone numbers to a consistent format
- Returns unique phone numbers

## Features
✅ **Domain-restricted crawling** - Only crawls links belonging to the same domain  
✅ **Phone extraction** - Uses regex to find various phone formats  
✅ **Normalization** - Converts all numbers to (XXX) XXX-XXXX format  
✅ **Deduplication** - Returns only unique phone numbers  
✅ **Error handling** - Gracefully handles network and parsing errors  

## Phone Number Format Support
- (123) 456-7890
- 123-456-7890
- 123.456.7890
- 1234567890
- +1 123 456 7890

**Normalized Output:** (XXX) XXX-XXXX

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```python
from crawler import WebCrawler

# Create a crawler instance
crawler = WebCrawler("https://example.com", max_pages=50)

# Start crawling
phone_numbers = crawler.crawl()

# Display results
for phone in sorted(phone_numbers):
    print(phone)
```

## Configuration

- `start_url`: The URL to start crawling from
- `max_pages`: Maximum number of pages to crawl (default: 50)
- `timeout`: Request timeout in seconds (default: 10)

## Time Complexity
- **Crawling:** O(n) where n = number of pages
- **Phone extraction:** O(m) where m = content length  
- **Overall:** O(n × m) for n pages with average content length m

## Space Complexity
- O(n + p) where n = visited URLs, p = unique phone numbers

## Design Decisions
1. **BFS approach** - Queue-based to ensure comprehensive crawling
2. **Regex matching** - Easy to extend for international formats
3. **User-Agent header** - Prevents 403 errors from some servers
4. **Set for deduplication** - O(1) lookup and automatic uniqueness
