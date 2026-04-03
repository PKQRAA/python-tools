import hashlib
import sys
from colorama import Fore, init
init()

def generate_hash(file_path, algorithm='sha256'):
    try:
        if algorithm == 'md5':
            hasher = hashlib.md5()
        elif algorithm == 'sha1':
            hasher = hashlib.sha1()
        elif algorithm == 'sha256':
            hasher = hashlib.sha256()
        elif algorithm == 'sha512':
            hasher = hashlib.sha512()
        else:
            print(f"{Fore.RED}Unknown algorithm: {algorithm}{Style.RESET_ALL}")
            return
        
        with open(file_path, 'rb') as f:
            for chunk in iter(lambda: f.read(4096), b''):
                hasher.update(chunk)
        
        print(f"{Fore.GREEN}✓ {algorithm.upper()} Hash:{Style.RESET_ALL} {hasher.hexdigest()}")
        
    except FileNotFoundError:
        print(f"{Fore.RED}File not found: {file_path}{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Error: {e}{Style.RESET_ALL}")

def generate_string_hash(text, algorithm='sha256'):
    if algorithm == 'md5':
        hasher = hashlib.md5()
    elif algorithm == 'sha1':
        hasher = hashlib.sha1()
    else:
        hasher = hashlib.sha256()
    
    hasher.update(text.encode())
    print(f"{Fore.GREEN}✓ Hash:{Style.RESET_ALL} {hasher.hexdigest()}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        if len(sys.argv) > 2:
            alg = sys.argv[2].lower()
        else:
            alg = 'sha256'
        generate_hash(sys.argv[1], alg)
    else:
        text = input("Enter text to hash: ")
        generate_string_hash(text)