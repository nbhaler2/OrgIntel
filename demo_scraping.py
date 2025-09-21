#!/usr/bin/env python3
"""
Demo script to show BeautifulSoup integration with KnowYourCompany
This demonstrates the difference between using search results vs full web scraping
"""

from crewai_tools import SerperDevTool, ScrapeWebsiteTool
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def demo_comparison():
    """Compare search results vs web scraping results"""
    
    print("🚀 BeautifulSoup Integration Demo")
    print("=" * 50)
    
    # Initialize tools
    search_tool = SerperDevTool()
    scrape_tool = ScrapeWebsiteTool()
    
    # Example company
    company = "OpenAI"
    
    print(f"\n📊 Analyzing: {company}")
    print("-" * 30)
    
    # 1. Show search results (current approach)
    print("\n1️⃣ SEARCH RESULTS (Current Approach)")
    print("=" * 40)
    try:
        search_results = search_tool.run(query=f"{company} about company mission")
        print("🔍 Search snippets:")
        print(search_results[:500] + "..." if len(search_results) > 500 else search_results)
    except Exception as e:
        print(f"❌ Search error: {e}")
    
    # 2. Show web scraping results (new approach)
    print("\n2️⃣ WEB SCRAPING RESULTS (New Approach)")
    print("=" * 45)
    try:
        # Scrape a simpler website for demo (GitHub's about page)
        scraped_content = scrape_tool.run(website_url="https://github.com/about")
        print("🌐 Full webpage content:")
        print(scraped_content[:800] + "..." if len(scraped_content) > 800 else scraped_content)
    except Exception as e:
        print(f"❌ Scraping error: {e}")
    
    print("\n3️⃣ KEY DIFFERENCES")
    print("=" * 20)
    print("📋 Search Results:")
    print("  ✅ Fast and efficient")
    print("  ✅ Multiple sources in one call")
    print("  ❌ Limited to snippets (150-200 chars)")
    print("  ❌ May miss recent updates")
    print("  ❌ No control over content depth")
    
    print("\n🌐 Web Scraping:")
    print("  ✅ Full content access (4000+ chars)")
    print("  ✅ Latest information directly from source")
    print("  ✅ Structured data extraction")
    print("  ✅ Better context and details")
    print("  ❌ Slower (one page at a time)")
    print("  ❌ May be blocked by some sites")
    
    print("\n4️⃣ BEST PRACTICE WORKFLOW")
    print("=" * 30)
    print("🎯 Recommended approach:")
    print("  1. Use search to find relevant URLs")
    print("  2. Scrape 1-2 most important pages")
    print("  3. Combine search breadth with scraping depth")
    print("  4. Focus scraping on official company pages")

if __name__ == "__main__":
    demo_comparison()
