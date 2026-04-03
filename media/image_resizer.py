from PIL import Image
import os
import sys
from colorama import Fore, init
init()

def resize_image(input_path, output_path, width, height):
    try:
        img = Image.open(input_path)
        img = img.resize((width, height), Image.Resampling.LANCZOS)
        img.save(output_path)
        print(f"{Fore.GREEN}✓ Resized: {width}x{height}{Style.RESET_ALL}")
        print(f"  Saved to: {output_path}")
    except Exception as e:
        print(f"{Fore.RED}Error: {e}{Style.RESET_ALL}")

def resize_by_percent(input_path, output_path, percent):
    try:
        img = Image.open(input_path)
        w, h = img.size
        new_w = int(w * percent / 100)
        new_h = int(h * percent / 100)
        img = img.resize((new_w, new_h), Image.Resampling.LANCZOS)
        img.save(output_path)
        print(f"{Fore.GREEN}✓ Resized to {percent}%: {new_w}x{new_h}{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Error: {e}{Style.RESET_ALL}")

def batch_resize(folder, output_folder, width, height):
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    
    for file in os.listdir(folder):
        if file.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp')):
            try:
                img = Image.open(os.path.join(folder, file))
                img = img.resize((width, height), Image.Resampling.LANCZOS)
                img.save(os.path.join(output_folder, file))
                print(f"{Fore.GREEN}✓{Style.RESET_ALL} {file}")
            except Exception as e:
                print(f"{Fore.RED}✗{Style.RESET_ALL} {file}: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
        output_file = sys.argv[2] if len(sys.argv) > 2 else f"resized_{input_file}"
        
        if len(sys.argv) > 4:
            width, height = int(sys.argv[3]), int(sys.argv[4])
            resize_image(input_file, output_file, width, height)
        elif len(sys.argv) > 3:
            percent = int(sys.argv[3])
            resize_by_percent(input_file, output_file, percent)
        else:
            print("Usage: python image_resizer.py input.jpg output.jpg 800 600")
    else:
        input_file = input("Input image: ")
        output_file = input("Output image: ") or f"resized_{input_file}"
        mode = input("Mode (1=exact size, 2=percent): ")
        
        if mode == "1":
            w, h = int(input("Width: ")), int(input("Height: "))
            resize_image(input_file, output_file, w, h)
        else:
            p = int(input("Percent: "))
            resize_by_percent(input_file, output_file, p)