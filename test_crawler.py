"""
Test file for Web Crawler
This demonstrates the crawler functionality with a mock server
"""

from crawler import WebCrawler
import re


def test_phone_extraction():
    """Test phone number extraction and normalization."""
    print("=" * 60)
    print("Testing Phone Number Extraction")
    print("=" * 60)
    
    crawler = WebCrawler("https://example.com")
    
    test_cases = [
        ("Call us at (123) 456-7890", "(123) 456-7890"),
        ("Contact: 123-456-7890", "(123) 456-7890"),
        ("Phone: 1234567890", "(123) 456-7890"),
        ("Toll free: +1 123 456 7890", "(123) 456-7890"),
        ("123.456.7890", "(123) 456-7890"),
    ]
    
    print("\n📝 Testing phone extraction and normalization:")
    for text, expected in test_cases:
        phones = crawler._extract_phones_from_text(text)
        status = "✓" if expected in phones else "✗"
        print(f"  {status} '{text}'")
        if phones:
            print(f"      → {phones[0]}")
    
    print("\n" + "=" * 60)
    print("✅ Phone extraction tests completed!")
    print("=" * 60)


def test_domain_checking():
    """Test domain validation."""
    print("\n" + "=" * 60)
    print("Testing Domain Validation")
    print("=" * 60)
    
    crawler = WebCrawler("https://example.com/page1")
    
    test_cases = [
        ("https://example.com/page2", True),
        ("https://subdomain.example.com/page", False),
        ("https://other-site.com/page", False),
        ("http://example.com/path", True),
    ]
    
    print("\n🔍 Testing domain validation:")
    for url, expected in test_cases:
        result = crawler._is_same_domain(url)
        status = "✓" if result == expected else "✗"
        print(f"  {status} {url} - Same domain: {result}")
    
    print("\n" + "=" * 60)
    print("✅ Domain validation tests completed!")
    print("=" * 60)


def test_base62_encoding():
    """Quick encoding test."""
    print("\n" + "=" * 60)
    print("Testing Utility Functions")
    print("=" * 60)
    
    crawler = WebCrawler("https://example.com")
    
    # Test normalization edge cases
    print("\n🔧 Testing phone normalization edge cases:")
    edge_cases = [
        "(123) 456-7890",      # Already normalized
        "123-456-7890",        # Dashes
        "1 (123) 456-7890",    # With leading 1
        "11234567890",         # 11 digits
    ]
    
    for phone in edge_cases:
        normalized = crawler._normalize_phone(phone)
        print(f"  • {phone} → {normalized}")
    
    print("\n" + "=" * 60)
    print("✅ Utility tests completed!")
    print("=" * 60)


if __name__ == "__main__":
    test_phone_extraction()
    test_domain_checking()
    test_base62_encoding()
