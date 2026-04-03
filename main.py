import os
import sys

def main_menu():
    print("""
╔════════════════════════════════════════╗
║         PYTHON TOOLS MENU 🛠️           ║
╠════════════════════════════════════════╣
║  1. Network Tools                      ║
║  2. Web Tools                          ║
║  3. Security Tools                     ║
║  4. Media Tools                        ║
║  5. Data Tools                         ║
║  6. Exit                               ║
╚════════════════════════════════════════╝
""")
    
    choice = input("Select option: ")
    
    if choice == "1":
        print("\nNetwork Tools:")
        print("  python network/network_scanner.py")
        print("  python network/port_scanner.py")
        print("  python network/ping_check.py")
    elif choice == "2":
        print("\nWeb Tools:")
        print("  python web/url_checker.py")
        print("  python web/web_scraper.py")
    elif choice == "3":
        print("\nSecurity Tools:")
        print("  python security/hash_generator.py")
        print("  python security/password_manager.py")
    elif choice == "4":
        print("\nMedia Tools:")
        print("  python media/image_resizer.py")
        print("  python media/image_converter.py")
    elif choice == "5":
        print("\nData Tools:")
        print("  python data/csv_tool.py")
        print("  python data/json_tool.py")
        print("  python data/excel_tool.py")
    elif choice == "6":
        print("Bye!")
    else:
        print("Invalid choice!")

if __name__ == "__main__":
    main_menu()