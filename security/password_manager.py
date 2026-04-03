import os
import json
import hashlib
import base64
from colorama import Fore, init
init()

DATA_FILE = "passwords.enc"
SALT_FILE = "salt.bin"

def get_salt():
    if os.path.exists(SALT_FILE):
        with open(SALT_FILE, 'rb') as f:
            return f.read()
    else:
        salt = os.urandom(32)
        with open(SALT_FILE, 'wb') as f:
            f.write(salt)
        return salt

def derive_key(password):
    salt = get_salt()
    return hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 100000)

def encrypt(data, password):
    key = derive_key(password)
    iv = os.urandom(16)
    encrypted = bytearray()
    
    for i, byte in enumerate(data):
        encrypted.append(byte ^ key[i % len(key)] ^ iv[i % len(iv)])
    
    return base64.b64encode(iv + bytes(encrypted))

def decrypt(encrypted_data, password):
    try:
        key = derive_key(password)
        data = base64.b64decode(encrypted_data)
        iv = data[:16]
        encrypted = data[16:]
        
        decrypted = bytearray()
        for i, byte in enumerate(encrypted):
            decrypted.append(byte ^ key[i % len(key)] ^ iv[i % len(iv)])
        
        return bytes(decrypted)
    except:
        return None

def save_passwords(data, master_password):
    encrypted = encrypt(json.dumps(data).encode(), master_password)
    with open(DATA_FILE, 'wb') as f:
        f.write(encrypted)

def load_passwords(master_password):
    if not os.path.exists(DATA_FILE):
        return {}
    
    with open(DATA_FILE, 'rb') as f:
        encrypted_data = f.read()
    
    decrypted = decrypt(encrypted_data, master_password)
    if decrypted:
        return json.loads(decrypted.decode())
    return None

def add_entry(passwords, site, username, password):
    passwords[site] = {"username": username, "password": password}
    print(f"{Fore.GREEN}✓ Added: {site}{Style.RESET_ALL}")

def list_entries(passwords):
    if not passwords:
        print(f"{Fore.YELLOW}No passwords saved yet{Style.RESET_ALL}")
        return
    
    print(f"\n{Fore.CYAN}📂 Saved Passwords:{Style.RESET_ALL}")
    for site, data in passwords.items():
        print(f"  {site}: {data['username']}")

def main():
    print(f"{Fore.CYAN}🔐 Password Manager{Style.RESET_ALL}\n")
    
    master = input("Master Password: ")
    passwords = load_passwords(master)
    
    if passwords is None:
        print(f"{Fore.RED}Wrong master password!{Style.RESET_ALL}")
        return
    
    if not passwords:
        print(f"{Fore.YELLOW}New vault created{Style.RESET_ALL}")
    
    while True:
        print("\nCommands: add, list, get, delete, quit")
        cmd = input("> ").lower()
        
        if cmd == "add":
            site = input("Site/Service: ")
            username = input("Username: ")
            password = input("Password: ")
            add_entry(passwords, site, username, password)
            save_passwords(passwords, master)
        
        elif cmd == "list":
            list_entries(passwords)
        
        elif cmd == "get":
            site = input("Site: ")
            if site in passwords:
                print(f"Username: {passwords[site]['username']}")
                print(f"Password: {passwords[site]['password']}")
            else:
                print(f"{Fore.RED}Not found{Style.RESET_ALL}")
        
        elif cmd == "delete":
            site = input("Site: ")
            if site in passwords:
                del passwords[site]
                save_passwords(passwords, master)
                print(f"{Fore.GREEN}✓ Deleted{Style.RESET_ALL}")
            else:
                print(f"{Fore.RED}Not found{Style.RESET_ALL}")
        
        elif cmd == "quit":
            print(f"{Fore.GREEN}Bye!{Style.RESET_ALL}")
            break

if __name__ == "__main__":
    main()