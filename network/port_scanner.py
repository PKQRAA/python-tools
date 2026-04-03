import socket
import sys
from colorama import Fore, init
init()

def scan_ports(target, start_port=1, end_port=1024):
    print(f"{Fore.CYAN}🔍 Scanning {target} ports {start_port}-{end_port}{Style.RESET_ALL}\n")
    
    open_ports = []
    for port in range(start_port, end_port + 1):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.1)
        result = sock.connect_ex((target, port))
        if result == 0:
            open_ports.append(port)
            print(f"{Fore.GREEN}✓ Port {port} open{Style.RESET_ALL}")
        sock.close()
    
    if not open_ports:
        print(f"{Fore.YELLOW}No open ports found{Style.RESET_ALL}")
    else:
        print(f"\n{Fore.CYAN}Summary: {len(open_ports)} open ports found{Style.RESET_ALL}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        target = sys.argv[1]
    else:
        target = input("Enter target IP/hostname: ")
    scan_ports(target)