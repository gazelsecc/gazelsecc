#!/usr/bin/env python3
"""
Güvenlik ve bypass araçları
"""

import random
import time
import hashlib
from colorama import Fore, Style

class SecurityTools:
    def __init__(self):
        self.user_agents = [
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
            'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36',
            'Mozilla/5.0 (iPhone; CPU iPhone OS 14_0 like Mac OS X) AppleWebKit/605.1.15',
            'Mozilla/5.0 (Android 10; Mobile; rv:91.0) Gecko/91.0 Firefox/91.0'
        ]
        
        self.proxies = []
        self.current_proxy = 0
        
    def rotate_user_agent(self):
        """Rastgele User-Agent döndür"""
        return random.choice(self.user_agents)
    
    def get_random_headers(self):
        """Rastgele headers oluştur"""
        headers = {
            'User-Agent': self.rotate_user_agent(),
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
            'Cache-Control': 'max-age=0'
        }
        return headers
    
    def rate_limit_bypass(self, delay=2):
        """Rate limit atlama için delay"""
        print(f"{Fore.YELLOW}[*] {delay} saniye bekleniyor (rate limit bypass)...{Style.RESET_ALL}")
        time.sleep(delay)
        return True
    
    def simple_captcha_solver(self, captcha_type="text"):
        """Basit CAPTCHA bypass yöntemleri"""
        methods = {
            'text': "OCR tabanlı çözüm",
            'audio': "Sesli CAPTCHA çözümü",
            'image': "Görsel işleme ile çözüm",
            'reCAPTCHA': "2Captcha/anti-captcha API",
            'hCaptcha': "hCaptcha bypass yöntemleri"
        }
        
        if captcha_type in methods:
            return f"Önerilen çözüm: {methods[captcha_type]}"
        else:
            return "Bilinmeyen CAPTCHA türü"
    
    def proxy_rotation(self, proxy_list):
        """Proxy rotasyonu"""
        if not proxy_list:
            return None
        
        if not hasattr(self, 'proxy_index'):
            self.proxy_index = 0
        
        proxy = proxy_list[self.proxy_index % len(proxy_list)]
        self.proxy_index += 1
        
        return {
            'http': proxy,
            'https': proxy
        }
    
    def session_management(self):
        """Oturum yönetimi için cookie ve session ID rotasyonu"""
        session_id = hashlib.md5(str(time.time()).encode()).hexdigest()[:16]
        return {
            'session_id': session_id,
            'cookies': {
                'sessionid': session_id,
                'csrftoken': hashlib.sha256(str(time.time()).encode()).hexdigest()[:32]
            }
        }
    
    def bypass_waf(self, url, payloads):
        """WAF bypass yöntemleri"""
        bypass_techniques = [
            "URL encoding",
            "Unicode encoding",
            "Case variation",
            "HTTP method tampering",
            "Parameter pollution",
            "Header injection",
            "Unicode normalization"
        ]
        
        results = []
        for payload in payloads:
            # Basit encoding bypass örnekleri
            encoded_payloads = [
                payload,
                payload.replace(" ", "%20"),
                payload.replace("'", "%27"),
                payload.replace('"', "%22"),
                payload.upper(),
                payload.lower()
            ]
            results.extend(encoded_payloads)
        
        return results
    
    def fingerprint_evasion(self):
        """Tarayıcı parmak izi değiştirme"""
        return {
            'user_agent': self.rotate_user_agent(),
            'screen_resolution': f"{random.randint(800, 1920)}x{random.randint(600, 1080)}",
            'timezone': random.choice(['Europe/Istanbul', 'America/New_York', 'Asia/Tokyo']),
            'language': random.choice(['en-US', 'tr-TR', 'de-DE', 'fr-FR']),
            'platform': random.choice(['Win32', 'Win64', 'MacIntel', 'Linux x86_64']),
            'hardware_concurrency': random.choice([2, 4, 6, 8]),
            'device_memory': random.choice([4, 8, 16, 32])
        }
    
    def generate_proxy_list(self, proxy_type='http'):
        """Ücretsiz proxy listesi oluştur (örnek)"""
        # Not: Gerçek proxy listesi için dış kaynaklardan alınmalı
        free_proxies = [
            'http://proxy1.example.com:8080',
            'http://proxy2.example.com:8080',
            'http://proxy3.example.com:8080'
        ]
        
        return free_proxies
    
    def captcha_bypass_tools(self):
        """CAPTCHA bypass araçları listesi"""
        tools = {
            '2captcha': "2Captcha API - Ücretli hizmet",
            'anti-captcha': "Anti-Captcha API",
            'deathbycaptcha': "DeathByCaptcha API",
            'capmonster': "CapMonster (self-hosted)",
            'puppeteer-extra': "Puppeteer ile otomasyon",
            'selenium': "Selenium + OCR çözümleri"
        }
        
        return tools
    
    def rate_limit_bypass_techniques(self):
        """Rate limit bypass teknikleri"""
        techniques = {
            'ip_rotation': "IP rotasyonu (proxy, VPN, TOR)",
            'user_agent_rotation': "User-Agent rotasyonu",
            'request_throttling': "İstekleri yavaşlatma (throttling)",
            'session_management': "Oturum yönetimi ve cookie rotasyonu",
            'request_randomization': "Rastgele istek zamanlaması",
            'referer_spoofing': "Referer başlığı manipülasyonu",
            'ajax_requests': "AJAX istekleri ile parçalı veri çekme"
        }
        
        return techniques
    
    def generate_fake_identity(self):
        """Sahte kimlik oluşturma (test amaçlı)"""
        first_names = ['Ahmet', 'Mehmet', 'Ayşe', 'Fatma', 'Mustafa', 'Zeynep']
        last_names = ['Yılmaz', 'Kaya', 'Demir', 'Çelik', 'Şahin']
        domains = ['gmail.com', 'hotmail.com', 'yahoo.com', 'outlook.com']
        
        import random
        import string
        
        first = random.choice(first_names)
        last = random.choice(last_names)
        email = f"{first.lower()}.{last.lower()}{random.randint(1, 99)}@{random.choice(domains)}"
        
        return {
            'first_name': first,
            'last_name': last,
            'email': email,
            'username': f"{first.lower()}{random.randint(1, 99)}",
            'password': ''.join(random.choices(string.ascii_letters + string.digits, k=12))
        }
    
    def detect_waf(self, url):
        """WAF tespit etme"""
        waf_signatures = {
            'Cloudflare': 'cf-bm',
            'Cloudflare': '__cfduid',
            'Cloudflare': 'cf_clearance',
            'Cloudflare': 'cf_clearance',
            'Cloudflare': 'cf_clearance',
            'Cloudflare': 'cf_clearance',
            'Cloudflare': 'cf_clearance',
            'Cloudflare': 'cf_clearance',
            'Cloudflare': 'cf_clearance',
        }
        
        # Basit WAF tespiti
        waf_indicators = {
            'Cloudflare': 'cf-bm',
            'Incapsula': 'incap_ses',
            'Akamai': 'akamai',
            'Sucuri': 'sucuri_cloudproxy',
            'AWS WAF': 'aws',
            'ModSecurity': 'mod_security'
        }
        
        return waf_indicators
    
    def bypass_cloudflare(self):
        """Cloudflare bypass yöntemleri"""
        techniques = [
            'User-Agent rotasyonu',
            'JavaScript çalıştırma (headless browser)',
            'Session yönetimi',
            'Rate limit atlama',
            '5 saniye kuralı (insan benzeri davranış)',
            'reCAPTCHA bypass (2captcha, anti-captcha)',
            'Cloudflare Turnstile bypass'
        ]
        return techniques
    
    def generate_fingerprint(self):
        """Tarayıcı parmak izi oluşturma"""
        return {
            'user_agent': self.rotate_user_agent(),
            'accept_language': 'tr-TR,tr;q=0.9,en;q=0.8',
            'screen': f"{random.randint(800, 1920)}x{random.randint(600, 1080)}",
            'timezone': 'Europe/Istanbul',
            'platform': random.choice(['Win32', 'Win64', 'MacIntel', 'Linux x86_64']),
            'hardware_concurrency': random.choice([2, 4, 6, 8]),
            'device_memory': random.choice([4, 8, 16, 32]),
            'hardware_concurrency': random.choice([2, 4, 6, 8, 12]),
            'pixel_ratio': random.choice([1, 1.5, 2, 3]),
            'color_depth': random.choice([24, 30, 32]),
            'timezone_offset': random.randint(-12, 12)
        }