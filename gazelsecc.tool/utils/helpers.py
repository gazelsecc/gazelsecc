#!/usr/bin/env python3
"""
Yardımcı fonksiyonlar
"""

import os
import json
import time
from datetime import datetime
from colorama import Fore, Style

def create_directory(path):
    """Dizin oluştur"""
    if not os.path.exists(path):
        os.makedirs(path)
        return True
    return False

def save_results(data, filename, output_dir="results"):
    """Sonuçları kaydet"""
    create_directory(output_dir)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filepath = os.path.join(output_dir, f"{filename}_{timestamp}.json")
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    return filepath

def print_banner(text, color=Fore.CYAN):
    """Banner yazdır"""
    print(f"\n{color}╔{'═' * (len(text) + 2)}╗")
    print(f"║ {text} ║")
    print(f"╚{'═' * (len(text) + 2)}╝{Style.RESET_ALL}")

def print_table(data, headers):
    """Tablo yazdır"""
    from tabulate import tabulate
    print(tabulate(data, headers=headers, tablefmt="grid"))

def loading_animation(text="Yükleniyor", duration=3):
    """Yükleme animasyonu"""
    import sys
    chars = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
    
    start_time = time.time()
    i = 0
    
    while time.time() - start_time < duration:
        sys.stdout.write(f"\r{Fore.YELLOW}{chars[i % len(chars)]}{Style.RESET_ALL} {text}")
        sys.stdout.flush()
        time.sleep(0.1)
        i += 1
    
    sys.stdout.write(f"\r{Fore.GREEN}✓{Style.RESET_ALL} {text} tamamlandı!\n")

def validate_input(prompt, validation_func=None, default=None):
    """Kullanıcı girişi doğrulama"""
    while True:
        value = input(f"{Fore.YELLOW}{prompt}: {Style.RESET_ALL}").strip()
        
        if not value and default is not None:
            return default
        
        if validation_func is None or validation_func(value):
            return value
        
        print(f"{Fore.RED}[!] Geçersiz giriş! Tekrar deneyin.{Style.RESET_ALL}")

def get_timestamp():
    """Zaman damgası al"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def format_size(size_bytes):
    """Byte boyutunu formatla"""
    if size_bytes < 1024:
        return f"{size_bytes} B"
    elif size_bytes < 1024 ** 2:
        return f"{size_bytes / 1024:.2f} KB"
    elif size_bytes < 1024 ** 3:
        return f"{size_bytes / (1024 ** 2):.2f} MB"
    else:
        return f"{size_bytes / (1024 ** 3):.2f} GB"

def check_internet_connection():
    """İnternet bağlantısı kontrolü"""
    import socket
    try:
        socket.create_connection(("8.8.8.8", 53), timeout=3)
        return True
    except OSError:
        return False

def clear_screen():
    """Ekranı temizle"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_colored(text, color=Fore.WHITE):
    """Renkli yazdır"""
    print(f"{color}{text}{Style.RESET_ALL}")

def get_yes_no(prompt):
    """Evet/Hayır sorusu"""
    while True:
        response = input(f"{Fore.YELLOW}{prompt} (e/h): {Style.RESET_ALL}").strip().lower()
        if response in ['e', 'evet', 'y', 'yes']:
            return True
        elif response in ['h', 'hayır', 'n', 'no']:
            return False
        else:
            print(f"{Fore.RED}[!] Lütfen 'e' veya 'h' girin.{Style.RESET_ALL}")

def progress_bar(iteration, total, prefix='', suffix='', length=50, fill='█'):
    """İlerleme çubuğu"""
    percent = ("{0:.1f}").format(100 * (iteration / float(total)))
    filled_length = int(length * iteration // total)
    bar = fill * filled_length + '-' * (length - filled_length)
    print(f'\r{prefix} |{bar}| {percent}% {suffix}', end='\r')
    if iteration == total:
        print()