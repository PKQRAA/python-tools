import json
import sys
from colorama import Fore, init
init()

def read_json(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        print(f"{Fore.CYAN}📄 {file_path}{Style.RESET_ALL}")
        
        if isinstance(data, dict):
            print(f"Keys: {list(data.keys())}")
            if 'data' in data:
                data = data['data']
        
        if isinstance(data, list):
            print(f"Items: {len(data)}")
            for i, item in enumerate(data[:5]):
                print(f"  {i+1}. {item}")
        else:
            print(json.dumps(data, indent=2)[:500])
            
    except Exception as e:
        print(f"{Fore.RED}Error: {e}{Style.RESET_ALL}")

def write_json(file_path, data):
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)
        print(f"{Fore.GREEN}✓ Saved: {file_path}{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Error: {e}{Style.RESET_ALL}")

def merge_json(file1, file2, output):
    try:
        with open(file1, 'r') as f:
            data1 = json.load(f)
        with open(file2, 'r') as f:
            data2 = json.load(f)
        
        if isinstance(data1, list) and isinstance(data2, list):
            merged = data1 + data2
        else:
            merged = {**data1, **data2}
        
        write_json(output, merged)
    except Exception as e:
        print(f"{Fore.RED}Error: {e}{Style.RESET_ALL}")

def json_to_csv(json_file, csv_file):
    try:
        with open(json_file, 'r') as f:
            data = json.load(f)
        
        if not isinstance(data, list):
            data = [data]
        
        if not data:
            print(f"{Fore.YELLOW}No data to convert{Style.RESET_ALL}")
            return
        
        import csv
        with open(csv_file, 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=data[0].keys())
            writer.writeheader()
            writer.writerows(data)
        
        print(f"{Fore.GREEN}✓ Converted to {csv_file}{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Error: {e}{Style.RESET_ALL}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        read_json(sys.argv[1])
    else:
        print("Usage: python json_tool.py file.json")