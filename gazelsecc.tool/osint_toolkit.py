#!/usr/bin/env python3
"""
OSINT Toolkit - 30+ Open Source Intelligence Araçları
"""

import os
import sys
import json
import time
import subprocess
from datetime import datetime
from colorama import init, Fore, Style

# Colorama initialization
init(autoreset=True)

class OSINTToolkit:
    def __init__(self):
        self.tools = {
            "1": {"name": "Instagram Profil Araştırma", "function": self.instagram_investigate},
            "2": {"name": "Twitter/X Profil Araştırma", "function": self.twitter_investigate},
            "3": {"name": "Facebook Profil Araştırma", "function": self.facebook_investigate},
            "4": {"name": "LinkedIn Profil Araştırma", "function": self.linkedin_investigate},
            "5": {"name": "TikTok Profil Araştırma", "function": self.tiktok_investigate},
            "6": {"name": "Reddit Kullanıcı Analizi", "function": self.reddit_investigate},
            "7": {"name": "GitHub Profil Analizi", "function": self.github_investigate},
            "8": {"name": "Telegram Kullanıcı Araştırma", "function": self.telegram_investigate},
            "9": {"name": "IP Adresi Lokasyon", "function": self.ip_location},
            "10": {"name": "WHOIS Sorgulama", "function": self.whois_lookup},
            "11": {"name": "Subdomain Keşfi", "function": self.subdomain_discovery},
            "12": {"name": "Port Tarama", "function": self.port_scan},
            "13": {"name": "SSL Sertifika Bilgileri", "function": self.ssl_info},
            "14": {"name": "DNS Kayıtları Sorgulama", "function": self.dns_lookup},
            "15": {"name": "E-posta Doğrulama", "function": self.email_verify},
            "16": {"name": "Telefon Numarası Araştırma", "function": self.phone_investigate},
            "17": {"name": "Kullanıcı Adı Araştırma", "function": self.username_search},
            "18": {"name": "İsim-Soyisim Araştırma", "function": self.name_search},
            "19": {"name": "Görsel Tersine Arama", "function": self.reverse_image_search},
            "20": {"name": "Veri Sızıntısı Kontrolü", "function": self.data_breach_check},
            "21": {"name": "Şifre Sızıntısı Kontrolü", "function": self.password_breach_check},
            "22": {"name": "CAPTCHA Atlama Araçları", "function": self.captcha_bypass},
            "23": {"name": "Rate Limit Atlama", "function": self.rate_limit_bypass},
            "24": {"name": "User-Agent Rotasyonu", "function": self.user_agent_rotation},
            "25": {"name": "Proxy Yönetimi", "function": self.proxy_management},
            "26": {"name": "MAC Adresi Sorgulama", "function": self.mac_lookup},
            "27": {"name": "WiFi Ağ Tarama", "function": self.wifi_scan},
            "28": {"name": "HTTP Header Analizi", "function": self.http_header_analysis},
            "29": {"name": "SSL/TLS Güvenlik Kontrolü", "function": self.ssl_security_check},
            "30": {"name": "Web Teknolojisi Tespiti", "function": self.web_tech_detection},
            "31": {"name": "Çıkış", "function": self.exit_tool}
        }
        
    def display_banner(self):
        """Tool banner göster"""
        banner = f"""
{Fore.CYAN}
╔══════════════════════════════════════════════════════════════╗
║                    {Fore.YELLOW}OSINT TOOLKIT v1.0{Fore.CYAN}                    ║
║          30+ Open Source Intelligence Araçları              ║
║      Linux & Termux Uyumlu - GitHub: your-repo-here         ║
╚══════════════════════════════════════════════════════════════╝
{Style.RESET_ALL}
"""
        print(banner)
    
    def display_menu(self):
        """Ana menüyü göster"""
        print(f"{Fore.GREEN}╔══════════════════════════════════════════════════════════════╗")
        print(f"║                    {Fore.YELLOW}ANA MENÜ{Fore.GREEN}                           ║")
        print(f"╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}")
        print()
        
        # Araçları gruplara ayırarak göster
        categories = {
            "Sosyal Medya Araştırma": ["1", "2", "3", "4", "5", "6", "7", "8"],
            "IP/Domain Araştırma": ["9", "10", "11", "12", "13", "14"],
            "Kişi/İletişim Araştırma": ["15", "16", "17", "18", "19"],
            "Veri Sızıntısı/Bypass": ["20", "21", "22", "23", "24", "25"],
            "Ağ/Güvenlik Araçları": ["26", "27", "28", "29", "30"]
        }
        
        for category, tool_nums in categories.items():
            print(f"{Fore.MAGENTA}┌─ {category}")
            for num in tool_nums:
                if num in self.tools:
                    print(f"{Fore.CYAN}│  {num}. {self.tools[num]['name']}")
            print(f"{Fore.MAGENTA}└────────────────────────────────────────────────────────────{Style.RESET_ALL}")
        
        print(f"\n{Fore.YELLOW}31. Çıkış{Style.RESET_ALL}")
        print(f"{Fore.GREEN}══════════════════════════════════════════════════════════════{Style.RESET_ALL}")
    
    def run(self):
        """Ana çalıştırma fonksiyonu"""
        self.display_banner()
        
        while True:
            self.display_menu()
            choice = input(f"\n{Fore.YELLOW}[?] Seçiminiz (1-31): {Style.RESET_ALL}").strip()
            
            if choice in self.tools:
                if choice == "31":
                    self.tools[choice]["function"]()
                    break
                else:
                    print(f"\n{Fore.GREEN}[+] {self.tools[choice]['name']} başlatılıyor...{Style.RESET_ALL}")
                    print(f"{Fore.CYAN}══════════════════════════════════════════════════════════════{Style.RESET_ALL}")
                    try:
                        self.tools[choice]["function"]()
                    except Exception as e:
                        print(f"{Fore.RED}[!] Hata: {str(e)}{Style.RESET_ALL}")
                    print(f"{Fore.CYAN}══════════════════════════════════════════════════════════════{Style.RESET_ALL}")
                    input(f"\n{Fore.YELLOW}[?] Devam etmek için Enter'a basın...{Style.RESET_ALL}")
            else:
                print(f"{Fore.RED}[!] Geçersiz seçim! Lütfen 1-31 arası bir sayı girin.{Style.RESET_ALL}")
    
    # ===== TOOL FUNCTIONS =====
    
    def instagram_investigate(self):
        """Instagram profil araştırma"""
        print(f"{Fore.GREEN}[+] Instagram Profil Araştırma{Style.RESET_ALL}")
        username = input(f"{Fore.YELLOW}[?] Instagram kullanıcı adı: {Style.RESET_ALL}").strip()
        
        if not username:
            print(f"{Fore.RED}[!] Kullanıcı adı gerekli!{Style.RESET_ALL}")
            return
        
        print(f"\n{Fore.CYAN}[*] {username} kullanıcısı araştırılıyor...{Style.RESET_ALL}")
        
        # Burada instagram-scraper kullanılacak
        # Örnek bilgiler
        print(f"\n{Fore.GREEN}════════════════════ Instagram Bilgileri ════════════════════{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}Kullanıcı Adı:{Style.RESET_ALL} {username}")
        print(f"{Fore.YELLOW}Profil URL:{Style.RESET_ALL} https://instagram.com/{username}")
        print(f"{Fore.YELLOW}Takipçi Sayısı:{Style.RESET_ALL} Bilgi toplanıyor...")
        print(f"{Fore.YELLOW}Takip Edilen:{Style.RESETALL} Bilgi toplanıyor...")
        print(f"{Fore.YELLOW}Gönderi Sayısı:{Style.RESET_ALL} Bilgi toplanıyor...")
        print(f"{Fore.YELLOW}Biyografi:{Style.RESET_ALL} Bilgi toplanıyor...")
        print(f"{Fore.YELLOW}Profil Fotoğrafı:{Style.RESET_ALL} https://instagram.com/{username}/profile.jpg")
        
        # Ek bilgiler
        print(f"\n{Fore.GREEN}════════════════════ Ek Araştırma ════════════════════{Style.RESET_ALL}")
        print(f"{Fore.CYAN}[*] Diğer platformlarda araştırma yapılıyor...{Style.RESET_ALL}")
        print(f"{Fore.CYAN}[*] Görsel tersine arama yapılıyor...{Style.RESET_ALL}")
        print(f"{Fore.CYAN}[*] İlişkili hesaplar taranıyor...{Style.RESET_ALL}")
    
    def twitter_investigate(self):
        """Twitter/X profil araştırma"""
        print(f"{Fore.GREEN}[+] Twitter/X Profil Araştırma{Style.RESET_ALL}")
        username = input(f"{Fore.YELLOW}[?] Twitter kullanıcı adı: {Style.RESET_ALL}").strip()
        
        print(f"\n{Fore.CYAN}[*] {username} kullanıcısı araştırılıyor...{Style.RESET_ALL}")
        print(f"{Fore.GREEN}Twitter API ile bilgiler toplanacak...{Style.RESET_ALL}")
    
    def facebook_investigate(self):
        """Facebook profil araştırma"""
        print(f"{Fore.GREEN}[+] Facebook Profil Araştırma{Style.RESET_ALL}")
        profile_url = input(f"{Fore.YELLOW}[?] Facebook profil URL veya kullanıcı adı: {Style.RESET_ALL}").strip()
        
        print(f"\n{Fore.CYAN}[*] Facebook profili araştırılıyor...{Style.RESET_ALL}")
        print(f"{Fore.GREEN}Facebook-scraper kullanılacak...{Style.RESET_ALL}")
    
    def linkedin_investigate(self):
        """LinkedIn profil araştırma"""
        print(f"{Fore.GREEN}[+] LinkedIn Profil Araştırma{Style.RESET_ALL}")
        profile_url = input(f"{Fore.YELLOW}[?] LinkedIn profil URL: {Style.RESET_ALL}").strip()
        
        print(f"\n{Fore.CYAN}[*] LinkedIn profili araştırılıyor...{Style.RESET_ALL}")
        print(f"{Fore.GREEN}LinkedIn API ile bağlantı kurulacak...{Style.RESET_ALL}")
    
    def tiktok_investigate(self):
        """TikTok profil araştırma"""
        print(f"{Fore.GREEN}[+] TikTok Profil Araştırma{Style.RESET_ALL}")
        username = input(f"{Fore.YELLOW}[?] TikTok kullanıcı adı: {Style.RESET_ALL}").strip()
        
        print(f"\n{Fore.CYAN}[*] TikTok profili araştırılıyor...{Style.RESET_ALL}")
        print(f"{Fore.GREEN}TikTokApi kütüphanesi kullanılacak...{Style.RESET_ALL}")
    
    def reddit_investigate(self):
        """Reddit kullanıcı analizi"""
        print(f"{Fore.GREEN}[+] Reddit Kullanıcı Analizi{Style.RESET_ALL}")
        username = input(f"{Fore.YELLOW}[?] Reddit kullanıcı adı: {Style.RESET_ALL}").strip()
        
        print(f"\n{Fore.CYAN}[*] Reddit kullanıcısı analiz ediliyor...{Style.RESET_ALL}")
        print(f"{Fore.GREEN}PRAW (Python Reddit API Wrapper) kullanılacak...{Style.RESET_ALL}")
    
    def github_investigate(self):
        """GitHub profil analizi"""
        print(f"{Fore.GREEN}[+] GitHub Profil Analizi{Style.RESET_ALL}")
        username = input(f"{Fore.YELLOW}[?] GitHub kullanıcı adı: {Style.RESET_ALL}").strip()
        
        print(f"\n{Fore.CYAN}[*] GitHub profili analiz ediliyor...{Style.RESET_ALL}")
        print(f"{Fore.GREEN}PyGithub kütüphanesi kullanılacak...{Style.RESET_ALL}")
    
    def telegram_investigate(self):
        """Telegram kullanıcı araştırma"""
        print(f"{Fore.GREEN}[+] Telegram Kullanıcı Araştırma{Style.RESET_ALL}")
        username = input(f"{Fore.YELLOW}[?] Telegram kullanıcı adı (@ ile): {Style.RESET_ALL}").strip()
        
        print(f"\n{Fore.CYAN}[*] Telegram kullanıcısı araştırılıyor...{Style.RESET_ALL}")
        print(f"{Fore.GREEN}Telethon kütüphanesi kullanılacak...{Style.RESET_ALL}")
    
    def ip_location(self):
        """IP adresi lokasyon bilgisi"""
        print(f"{Fore.GREEN}[+] IP Adresi Lokasyon{Style.RESET_ALL}")
        ip = input(f"{Fore.YELLOW}[?] IP adresi (boş bırakırsanız kendi IP'niz): {Style.RESET_ALL}").strip()
        
        if not ip:
            ip = "self"
        
        print(f"\n{Fore.CYAN}[*] {ip} IP adresi araştırılıyor...{Style.RESET_ALL}")
        print(f"{Fore.GREEN}ip-api.com veya benzeri servis kullanılacak...{Style.RESET_ALL}")
    
    def whois_lookup(self):
        """WHOIS sorgulama"""
        print(f"{Fore.GREEN}[+] WHOIS Sorgulama{Style.RESET_ALL}")
        domain = input(f"{Fore.YELLOW}[?] Domain adı (örnek: example.com): {Style.RESET_ALL}").strip()
        
        print(f"\n{Fore.CYAN}[*] {domain} WHOIS bilgileri alınıyor...{Style.RESET_ALL}")
        print(f"{Fore.GREEN}python-whois kütüphanesi kullanılacak...{Style.RESET_ALL}")
    
    def subdomain_discovery(self):
        """Subdomain keşfi"""
        print(f"{Fore.GREEN}[+] Subdomain Keşfi{Style.RESET_ALL}")
        domain = input(f"{Fore.YELLOW}[?] Ana domain (örnek: example.com): {Style.RESET_ALL}").strip()
        
        print(f"\n{Fore.CYAN}[*] {domain} için subdomain'ler taranıyor...{Style.RESET_ALL}")
        print(f"{Fore.GREEN}Sublist3r veya benzeri araçlar kullanılacak...{Style.RESET_ALL}")
    
    def port_scan(self):
        """Port tarama"""
        print(f"{Fore.GREEN}[+] Port Tarama{Style.RESET_ALL}")
        target = input(f"{Fore.YELLOW}[?] Hedef IP veya domain: {Style.RESET_ALL}").strip()
        
        print(f"\n{Fore.CYAN}[*] {target} port taraması yapılıyor...{Style.RESET_ALL}")
        print(f"{Fore.GREEN}Nmap veya socket kütüphanesi kullanılacak...{Style.RESET_ALL}")
    
    def ssl_info(self):
        """SSL sertifika bilgileri"""
        print(f"{Fore.GREEN}[+] SSL Sertifika Bilgileri{Style.RESET_ALL}")
        domain = input(f"{Fore.YELLOW}[?] Domain adı (örnek: example.com): {Style.RESET_ALL}").strip()
        
        print(f"\n{Fore.CYAN}[*] {domain} SSL sertifikası inceleniyor...{Style.RESET_ALL}")
        print(f"{Fore.GREEN}ssl kütüphanesi kullanılacak...{Style.RESET_ALL}")
    
    def dns_lookup(self):
        """DNS kayıtları sorgulama"""
        print(f"{Fore.GREEN}[+] DNS Kayıtları Sorgulama{Style.RESET_ALL}")
        domain = input(f"{Fore.YELLOW}[?] Domain adı: {Style.RESET_ALL}").strip()
        
        print(f"\n{Fore.CYAN}[*] {domain} DNS kayıtları sorgulanıyor...{Style.RESET_ALL}")
        print(f"{Fore.GREEN}dnspython kütüphanesi kullanılacak...{Style.RESET_ALL}")
    
    def email_verify(self):
        """E-posta doğrulama"""
        print(f"{Fore.GREEN}[+] E-posta Doğrulama{Style.RESET_ALL}")
        email = input(f"{Fore.YELLOW}[?] E-posta adresi: {Style.RESET_ALL}").strip()
        
        print(f"\n{Fore.CYAN}[*] {email} doğrulanıyor...{Style.RESET_ALL}")
        print(f"{Fore.GREEN}SMTP doğrulama ve format kontrolü yapılacak...{Style.RESET_ALL}")
    
    def phone_investigate(self):
        """Telefon numarası araştırma"""
        print(f"{Fore.GREEN}[+] Telefon Numarası Araştırma{Style.RESET_ALL}")
        phone = input(f"{Fore.YELLOW}[?] Telefon numarası (ülke kodu ile): {Style.RESET_ALL}").strip()
        
        print(f"\n{Fore.CYAN}[*] {phone} numarası araştırılıyor...{Style.RESET_ALL}")
        print(f"{Fore.GREEN}phonenumbers kütüphanesi kullanılacak...{Style.RESET_ALL}")
    
    def username_search(self):
        """Kullanıcı adı araştırma"""
        print(f"{Fore.GREEN}[+] Kullanıcı Adı Araştırma{Style.RESET_ALL}")
        username = input(f"{Fore.YELLOW}[?] Kullanıcı adı: {Style.RESET_ALL}").strip()
        
        print(f"\n{Fore.CYAN}[*] {username} farklı platformlarda aranıyor...{Style.RESET_ALL}")
        print(f"{Fore.GREEN}Sherlock veya benzeri araçlar kullanılacak...{Style.RESET_ALL}")
    
    def name_search(self):
        """İsim-soyisim araştırma"""
        print(f"{Fore.GREEN}[+] İsim-Soyisim Araştırma{Style.RESET_ALL}")
        full_name = input(f"{Fore.YELLOW}[?] İsim ve soyisim: {Style.RESET_ALL}").strip()
        
        print(f"\n{Fore.CYAN}[*] {full_name} araştırılıyor...{Style.RESET_ALL}")
        print(f"{Fore.GREEN}Google, LinkedIn ve diğer platformlarda aranacak...{Style.RESET_ALL}")
    
    def reverse_image_search(self):
        """Görsel tersine arama"""
        print(f"{Fore.GREEN}[+] Görsel Tersine Arama{Style.RESET_ALL}")
        image_url = input(f"{Fore.YELLOW}[?] Görsel URL veya dosya yolu: {Style.RESET_ALL}").strip()
        
        print(f"\n{Fore.CYAN}[*] Görsel tersine arama yapılıyor...{Style.RESET_ALL}")
        print(f"{Fore.GREEN}Google Images, TinEye API kullanılacak...{Style.RESET_ALL}")
    
    def data_breach_check(self):
        """Veri sızıntısı kontrolü"""
        print(f"{Fore.GREEN}[+] Veri Sızıntısı Kontrolü{Style.RESET_ALL}")
        email = input(f"{Fore.YELLOW}[?] E-posta adresi veya kullanıcı adı: {Style.RESET_ALL}").strip()
        
        print(f"\n{Fore.CYAN}[*] {email} için veri sızıntısı kontrol ediliyor...{Style.RESET_ALL}")
        print(f"{Fore.GREEN}Have I Been Pwned API kullanılacak...{Style.RESET_ALL}")
    
    def password_breach_check(self):
        """Şifre sızıntısı kontrolü"""
        print(f"{Fore.GREEN}[+] Şifre Sızıntısı Kontrolü{Style.RESET_ALL}")
        password = input(f"{Fore.YELLOW}[?] Kontrol edilecek şifre: {Style.RESET_ALL}").strip()
        
        print(f"\n{Fore.CYAN}[*] Şifre sızıntısı kontrol ediliyor...{Style.RESET_ALL}")
        print(f"{Fore.GREEN}Have I Been Pwned API kullanılacak...{Style.RESET_ALL}")
    
    def captcha_bypass(self):
        """CAPTCHA atlama araçları"""
        print(f"{Fore.GREEN}[+] CAPTCHA Atlama Araçları{Style.RESET_ALL}")
        print(f"\n{Fore.CYAN}[*] CAPTCHA çözme yöntemleri:{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}1.{Style.RESET_ALL} OCR tabanlı çözüm (Tesseract)")
        print(f"{Fore.YELLOW}2.{Style.RESET_ALL} Sesli CAPTCHA çözümü")
        print(f"{Fore.YELLOW}3.{Style.RESET_ALL} 2Captcha API entegrasyonu")
        print(f"{Fore.YELLOW}4.{Style.RESET_ALL} Anti-Captcha servisleri")
        print(f"{Fore.YELLOW}5.{Style.RESET_ALL} Manuel çözüm için araçlar")
    
    def rate_limit_bypass(self):
        """Rate limit atlama"""
        print(f"{Fore.GREEN}[+] Rate Limit Atlama{Style.RESET_ALL}")
        print(f"\n{Fore.CYAN}[*] Rate limit atlama teknikleri:{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}1.{Style.RESET_ALL} IP rotasyonu")
        print(f"{Fore.YELLOW}2.{Style.RESET_ALL} User-Agent değiştirme")
        print(f"{Fore.YELLOW}3.{Style.RESET_ALL} Delay/Throttle ayarları")
        print(f"{Fore.YELLOW}4.{Style.RESET_ALL} Session yönetimi")
        print(f"{Fore.YELLOW}5.{Style.RESET_ALL} Proxy kullanımı")
    
    def user_agent_rotation(self):
        """User-Agent rotasyonu"""
        print(f"{Fore.GREEN}[+] User-Agent Rotasyonu{Style.RESET_ALL}")
        print(f"\n{Fore.CYAN}[*] Rastgele User-Agent üretiliyor...{Style.RESET_ALL}")
        
        # fake-useragent kütüphanesi örneği
        print(f"{Fore.GREEN}Örnek User-Agent'lar:{Style.RESET_ALL}")
        print("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")
        print("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15")
        print("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36")
    
    def proxy_management(self):
        """Proxy yönetimi"""
        print(f"{Fore.GREEN}[+] Proxy Yönetimi{Style.RESET_ALL}")
        print(f"\n{Fore.CYAN}[*] Proxy listesi yönetimi:{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}1.{Style.RESET_ALL} Proxy listesi yükle")
        print(f"{Fore.YELLOW}2.{Style.RESET_ALL} Proxy test et")
        print(f"{Fore.YELLOW}3.{Style.RESET_ALL} Proxy rotasyonu ayarla")
        print(f"{Fore.YELLOW}4.{Style.RESET_ALL} Ücretsiz proxy kaynakları")
    
    def mac_lookup(self):
        """MAC adresi sorgulama"""
        print(f"{Fore.GREEN}[+] MAC Adresi Sorgulama{Style.RESET_ALL}")
        mac = input(f"{Fore.YELLOW}[?] MAC adresi (örn: 00:1A:2B:3C:4D:5E): {Style.RESET_ALL}").strip()
        
        print(f"\n{Fore.CYAN}[*] {mac} MAC adresi araştırılıyor...{Style.RESET_ALL}")
        print(f"{Fore.GREEN}MAC adresi üretici bilgisi alınacak...{Style.RESET_ALL}")
    
    def wifi_scan(self):
        """WiFi ağ tarama"""
        print(f"{Fore.GREEN}[+] WiFi Ağ Tarama{Style.RESET_ALL}")
        print(f"\n{Fore.CYAN}[*] Yakındaki WiFi ağları taranıyor...{Style.RESET_ALL}")
        print(f"{Fore.GREEN}Scapy veya benzeri araçlar kullanılacak...{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}Not:{Style.RESET_ALL} Bu araç root/administrator yetkileri gerektirebilir.")
    
    def http_header_analysis(self):
        """HTTP header analizi"""
        print(f"{Fore.GREEN}[+] HTTP Header Analizi{Style.RESET_ALL}")
        url = input(f"{Fore.YELLOW}[?] URL (örn: https://example.com): {Style.RESET_ALL}").strip()
        
        print(f"\n{Fore.CYAN}[*] {url} HTTP header'ları analiz ediliyor...{Style.RESET_ALL}")
        print(f"{Fore.GREEN}requests kütüphanesi kullanılacak...{Style.RESET_ALL}")
    
    def ssl_security_check(self):
        """SSL/TLS güvenlik kontrolü"""
        print(f"{Fore.GREEN}[+] SSL/TLS Güvenlik Kontrolü{Style.RESET_ALL}")
        domain = input(f"{Fore.YELLOW}[?] Domain adı: {Style.RESET_ALL}").strip()
        
        print(f"\n{Fore.CYAN}[*] {domain} SSL/TLS güvenlik kontrolü yapılıyor...{Style.RESET_ALL}")
        print(f"{Fore.GREEN}SSL Labs API veya benzeri servisler kullanılacak...{Style.RESET_ALL}")
    
    def web_tech_detection(self):
        """Web teknolojisi tespiti"""
        print(f"{Fore.GREEN}[+] Web Teknolojisi Tespiti{Style.RESET_ALL}")
        url = input(f"{Fore.YELLOW}[?] URL: {Style.RESET_ALL}").strip()
        
        print(f"\n{Fore.CYAN}[*] {url} web teknolojileri tespit ediliyor...{Style.RESET_ALL}")
        print(f"{Fore.GREEN}Wappalyzer veya benzeri araçlar kullanılacak...{Style.RESET_ALL}")
    
    def exit_tool(self):
        """Çıkış"""
        print(f"\n{Fore.GREEN}[+] OSINT Toolkit kapatılıyor...{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}[*] İyi günler!{Style.RESET_ALL}")
        time.sleep(1)
        sys.exit(0)

def main():
    """Ana fonksiyon"""
    try:
        toolkit = OSINTToolkit()
        toolkit.run()
    except KeyboardInterrupt:
        print(f"\n\n{Fore.RED}[!] Program kullanıcı tarafından durduruldu.{Style.RESET_ALL}")
        sys.exit(0)
    except Exception as e:
        print(f"\n{Fore.RED}[!] Beklenmeyen hata: {str(e)}{Style.RESET_ALL}")
        sys.exit(1)

if __name__ == "__main__":
    main()