import subprocess
import sys
from colorama import Fore, init
init()

def ping_host(hostname):
    param = "-n" if sys.platform == "win32" else "-c"
    command = ["ping", param, "1", hostname]
    
    try:
        output = subprocess.check_output(command, stderr=subprocess.DEVNULL)
        return True
    except:
        return False

def ping_multiple(hosts):
    print(f"{Fore.CYAN}🏓 Pinging {len(hosts)} hosts...{Style.RESET_ALL}\n")
    
    for host in hosts:
        status = "✓ Online" if ping_host(host) else "✗ Offline"
        color = Fore.GREEN if "Online" in status else Fore.RED
        print(f"{color}{status}{Style.RESET_ALL} - {host}")

if __name__ == "__main__":
    hosts = input("Enter hosts (comma separated): ").split(",")
    hosts = [h.strip() for h in hosts if h.strip()]
    ping_multiple(hosts)