import csv
import sys
from colorama import Fore, init
init()

def read_csv(file_path, limit=10):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            headers = next(reader, None)
            
            print(f"{Fore.CYAN}📊 {file_path}{Style.RESET_ALL}")
            print(f"Columns: {headers}\n")
            
            rows = []
            for i, row in enumerate(reader):
                if i >= limit:
                    break
                rows.append(row)
                print(f"Row {i+1}: {row}")
            
            if limit == 10:
                print(f"\n{Fore.YELLOW}Showing first {limit} rows{Style.RESET_ALL}")
                
    except Exception as e:
        print(f"{Fore.RED}Error: {e}{Style.RESET_ALL}")

def write_csv(file_path, headers, rows):
    try:
        with open(file_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(headers)
            writer.writerows(rows)
        print(f"{Fore.GREEN}✓ Saved: {file_path}{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Error: {e}{Style.RESET_ALL}")

def filter_csv(input_file, output_file, column, value):
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            
            if column not in reader.fieldnames:
                print(f"{Fore.RED}Column '{column}' not found{Style.RESET_ALL}")
                return
            
            filtered = [row for row in reader if row[column] == value]
            
        with open(output_file, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=reader.fieldnames)
            writer.writeheader()
            writer.writerows(filtered)
        
        print(f"{Fore.GREEN}✓ Filtered {len(filtered)} rows to {output_file}{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Error: {e}{Style.RESET_ALL}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        read_csv(sys.argv[1])
    else:
        print("Usage: python csv_tool.py file.csv")
        print("Commands: read, filter, write")