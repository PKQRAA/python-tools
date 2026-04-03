import requests
import sys
from colorama import Fore, init
init()

def check_url(url, timeout=5):
    try:
        if not url.startswith("http"):
            url = "http://" + url
        
        response = requests.get(url, timeout=timeout)
        return response.status_code, response.headers.get('content-type', 'Unknown')
    except requests.exceptions.ConnectionError:
        return "Connection Error", "-"
    except requests.exceptions.Timeout:
        return "Timeout", "-"
    except Exception as e:
        return f"Error: {e}", "-"

def check_multiple_urls(urls):
    print(f"{Fore.CYAN}🔗 Checking {len(urls)} URLs...{Style.RESET_ALL}\n")
    
    for url in urls:
        status, content_type = check_url(url)
        
        if isinstance(status, int):
            if status == 200:
                color = Fore.GREEN
            elif status >= 300 and status < 400:
                color = Fore.YELLOW
            else:
                color = Fore.RED
            print(f"{color}{status}{Style.RESET_ALL} | {content_type[:30]:30} | {url}")
        else:
            print(f"{Fore.RED}{status}{Style.RESET_ALL} | {url}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        urls = sys.argv[1:]
    else:
        urls = input("Enter URLs (comma separated): ").split(",")
        urls = [u.strip() for u in urls if u.strip()]
    
    check_multiple_urls(urls)