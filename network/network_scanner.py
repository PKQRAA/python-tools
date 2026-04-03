import socket
import subprocess
from colorama import Fore, init
init()

def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('8.8.8.8', 80))
        ip = s.getsockname()[0]
    except:
        ip = '127.0.0.1'
    s.close()
    return ip

def scan_network():
    local_ip = get_local_ip()
    base_ip = ".".join(local_ip.split(".")[:3])
    
    print(f"{Fore.CYAN}🔍 Scanning network: {base_ip}.1-254{Style.RESET_ALL}\n")
    
    for i in range(1, 255):
        ip = f"{base_ip}.{i}"
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.1)
            result = sock.connect_ex((ip, 80))
            if result == 0:
                print(f"{Fore.GREEN}✓{Style.RESET_ALL} {ip} - Port 80 open")
            sock.close()
        except:
            pass

if __name__ == "__main__":
    scan_network()