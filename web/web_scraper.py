import requests
from bs4 import BeautifulSoup
import sys
from colorama import Fore, init
init()

def scrape(url, tag=None):
    try:
        if not url.startswith("http"):
            url = "http://" + url
            
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        print(f"{Fore.CYAN}📄 Scraping: {url}{Style.RESET_ALL}")
        print(f"{Fore.GREEN}Status: {response.status_code}{Style.RESET_ALL}\n")
        
        if tag:
            elements = soup.find_all(tag)
            print(f"{Fore.YELLOW}Found {len(elements)} <{tag}> tags:{Style.RESET_ALL}")
            for i, elem in enumerate(elements[:10], 1):
                text = elem.get_text(strip=True)[:100]
                if text:
                    print(f"  {i}. {text}")
        else:
            title = soup.title.string if soup.title else "No title"
            print(f"{Fore.GREEN}Title: {title}{Style.RESET_ALL}")
            
            print(f"\n{Fore.YELLOW}Links found: {len(soup.find_all('a'))}{Style.RESET_ALL}")
            print(f"Images found: {len(soup.find_all('img'))}{Style.RESET_ALL}")
            
    except Exception as e:
        print(f"{Fore.RED}Error: {e}{Style.RESET_ALL}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        url = sys.argv[1]
        tag = sys.argv[2] if len(sys.argv) > 2 else None
    else:
        url = input("Enter URL: ")
        tag = input("Enter tag to extract (or press Enter for summary): ") or None
    
    scrape(url, tag)