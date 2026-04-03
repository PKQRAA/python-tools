from PIL import Image
import os
import sys
from colorama import Fore, init
init()

def convert_image(input_path, output_path):
    try:
        img = Image.open(input_path)
        
        if img.mode == 'RGBA' and output_path.lower().endswith('.jpg'):
            img = img.convert('RGB')
        
        img.save(output_path)
        ext = output_path.split('.')[-1].upper()
        print(f"{Fore.GREEN}✓ Converted to {ext}{Style.RESET_ALL}")
        print(f"  {input_path} → {output_path}")
    except Exception as e:
        print(f"{Fore.RED}Error: {e}{Style.RESET_ALL}")

def batch_convert(input_folder, output_format):
    output_folder = f"converted_{output_format}"
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    
    supported = {'.png', '.jpg', '.jpeg', '.bmp', '.gif', '.tiff', '.webp'}
    
    count = 0
    for file in os.listdir(input_folder):
        ext = os.path.splitext(file)[1].lower()
        if ext in supported:
            try:
                img = Image.open(os.path.join(input_folder, file))
                name = os.path.splitext(file)[0]
                output_path = os.path.join(output_folder, f"{name}.{output_format}")
                
                if output_format == 'jpg' and img.mode == 'RGBA':
                    img = img.convert('RGB')
                
                img.save(output_path)
                print(f"{Fore.GREEN}✓{Style.RESET_ALL} {file}")
                count += 1
            except Exception as e:
                print(f"{Fore.RED}✗{Style.RESET_ALL} {file}: {e}")
    
    print(f"\n{Fore.CYAN}Converted {count} images to {output_format}{Style.RESET_ALL}")

if __name__ == "__main__":
    if len(sys.argv) > 2:
        input_file = sys.argv[1]
        output_file = sys.argv[2]
        convert_image(input_file, output_file)
    elif len(sys.argv) > 1 and sys.argv[1] == "--batch":
        folder = input("Input folder: ")
        fmt = input("Output format (jpg, png, webp): ").lower()
        batch_convert(folder, fmt)
    else:
        print("Single: python image_converter.py input.png output.jpg")
        print("Batch:  python image_converter.py --batch")