try:
    import openpyxl
    import pandas as pd
    from colorama import Fore, init
    init()
    
    def read_excel(file_path, sheet=0):
        try:
            df = pd.read_excel(file_path, sheet_name=sheet)
            print(f"{Fore.CYAN}📊 {file_path} - Sheet {sheet}{Style.RESET_ALL}")
            print(f"Rows: {len(df)}, Columns: {len(df.columns)}")
            print(f"Columns: {list(df.columns)}")
            print(f"\nFirst 5 rows:")
            print(df.head())
        except Exception as e:
            print(f"{Fore.RED}Error: {e}{Style.RESET_ALL}")

    def write_excel(data, output_file, sheet_name="Sheet1"):
        try:
            df = pd.DataFrame(data)
            df.to_excel(output_file, sheet_name=sheet_name, index=False)
            print(f"{Fore.GREEN}✓ Saved: {output_file}{Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.RED}Error: {e}{Style.RESET_ALL}")

    def excel_to_csv(excel_file, csv_file, sheet=0):
        try:
            df = pd.read_excel(excel_file, sheet_name=sheet)
            df.to_csv(csv_file, index=False)
            print(f"{Fore.GREEN}✓ Converted to {csv_file}{Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.RED}Error: {e}{Style.RESET_ALL}")

    if __name__ == "__main__":
        import sys
        if len(sys.argv) > 1:
            read_excel(sys.argv[1])
        else:
            print("Usage: python excel_tool.py file.xlsx")
    
except ImportError:
    print("Please install: pip install openpyxl pandas")
    print("Excel tools require openpyxl and pandas")