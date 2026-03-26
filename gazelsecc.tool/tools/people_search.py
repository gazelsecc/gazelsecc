#!/usr/bin/env python3
"""
Kişi araştırma araçları
"""

import re
import requests
import phonenumbers
from colorama import Fore, Style

class PeopleSearchTools:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def email_validation(self, email):
        """E-posta adresi doğrulama"""
        print(f"{Fore.CYAN}[*] E-posta doğrulama: {email}{Style.RESET_ALL}")
        
        # Temel format kontrolü
        email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        is_valid_format = bool(re.match(email_regex, email))
        
        info = {
            'email': email,
            'valid_format': is_valid_format,
            'domain': email.split('@')[1] if '@' in email else None
        }
        
        if is_valid_format:
            # Domain MX kaydı kontrolü
            try:
                import dns.resolver
                domain = email.split('@')[1]
                resolver = dns.resolver.Resolver()
                mx_records = resolver.resolve(domain, 'MX')
                info['mx_records'] = [str(rdata.exchange) for rdata in mx_records]
                info['has_mx'] = len(info['mx_records']) > 0
            except:
                info['has_mx'] = False
            
            # Disposable email kontrolü
            disposable_domains = [
                'tempmail.com', '10minutemail.com', 'guerrillamail.com',
                'mailinator.com', 'yopmail.com', 'trashmail.com'
            ]
            info['is_disposable'] = any(domain in email for domain in disposable_domains)
        
        return info
    
    def phone_number_info(self, phone_number):
        """Telefon numarası bilgileri"""
        print(f"{Fore.CYAN}[*] Telefon araştırma: {phone_number}{Style.RESET_ALL}")
        
        try:
            # phonenumbers kütüphanesi
            parsed_number = phonenumbers.parse(phone_number, None)
            
            info = {
                'phone': phone_number,
                'is_valid': phonenumbers.is_valid_number(parsed_number),
                'country_code': parsed_number.country_code,
                'national_number': parsed_number.national_number,
                'type': str(phonenumbers.number_type(parsed_number)),
                'carrier': None,
                'region': None
            }
            
            # Ülke bilgisi
            try:
                from phonenumbers import geocoder
                info['region'] = geocoder.description_for_number(parsed_number, "en")
            except:
                pass
            
            # Operatör bilgisi
            try:
                from phonenumbers import carrier
                info['carrier'] = carrier.name_for_number(parsed_number, "en")
            except:
                pass
            
            # Formatlı numara
            info['formatted'] = phonenumbers.format_number(parsed_number, phonenumbers.PhoneNumberFormat.INTERNATIONAL)
            
            return info
            
        except Exception as e:
            return {'phone': phone_number, 'error': str(e)}
    
    def username_search(self, username):
        """Kullanıcı adı araştırma"""
        print(f"{Fore.CYAN}[*] Kullanıcı adı araştırma: {username}{Style.RESET_ALL}")
        
        # Platform listesi
        platforms = {
            'Instagram': f'https://instagram.com/{username}',
            'Twitter': f'https://twitter.com/{username}',
            'GitHub': f'https://github.com/{username}',
            'Reddit': f'https://reddit.com/user/{username}',
            'YouTube': f'https://youtube.com/@{username}',
            'TikTok': f'https://tiktok.com/@{username}',
            'Facebook': f'https://facebook.com/{username}',
            'LinkedIn': f'https://linkedin.com/in/{username}',
            'Pinterest': f'https://pinterest.com/{username}',
            'Twitch': f'https://twitch.tv/{username}',
            'Spotify': f'https://open.spotify.com/user/{username}',
            'Snapchat': f'https://snapchat.com/add/{username}',
            'Medium': f'https://medium.com/@{username}',
            'Dev.to': f'https://dev.to/{username}',
            'ProductHunt': f'https://producthunt.com/@{username}'
        }
        
        results = {}
        
        for platform, url in platforms.items():
            try:
                response = self.session.head(url, timeout=5, allow_redirects=True)
                exists = response.status_code == 200
                results[platform] = {
                    'url': url,
                    'exists': exists,
                    'status_code': response.status_code
                }
            except:
                results[platform] = {'url': url, 'exists': False, 'error': 'Timeout'}
        
        return {
            'username': username,
            'platforms': results,
            'total_checked': len(platforms),
            'found_on': sum(1 for p in results.values() if p.get('exists'))
        }
    
    def name_search(self, full_name):
        """İsim-soyisim araştırma"""
        print(f"{Fore.CYAN}[*] İsim araştırma: {full_name}{Style.RESET_ALL}")
        
        # Google arama URL'si
        search_query = f'"{full_name}" site:linkedin.com OR site:facebook.com OR site:twitter.com'
        search_url = f"https://www.google.com/search?q={requests.utils.quote(search_query)}"
        
        info = {
            'name': full_name,
            'search_url': search_url,
            'suggested_searches': [
                f'"{full_name}" LinkedIn',
                f'"{full_name}" Facebook',
                f'"{full_name}" Twitter',
                f'"{full_name}" Instagram',
                f'"{full_name}" GitHub'
            ]
        }
        
        return info
    
    def reverse_image_search(self, image_url):
        """Görsel tersine arama"""
        print(f"{Fore.CYAN}[*] Görsel tersine arama{Style.RESET_ALL}")
        
        # Google Images tersine arama URL'si
        google_url = f"https://www.google.com/searchbyimage?image_url={requests.utils.quote(image_url)}"
        
        # TinEye URL'si
        tineye_url = f"https://tineye.com/search?url={requests.utils.quote(image_url)}"
        
        info = {
            'image_url': image_url,
            'google_search': google_url,
            'tineye_search': tineye_url,
            'yandex_search': f"https://yandex.com/images/search?url={requests.utils.quote(image_url)}&rpt=imageview"
        }
        
        return info
    
    def data_breach_check(self, email):
        """Veri sızıntısı kontrolü"""
        print(f"{Fore.CYAN}[*] Veri sızıntısı kontrolü: {email}{Style.RESET_ALL}")
        
        # Have I Been Pwned API (v3)
        url = f"https://haveibeenpwned.com/api/v3/breachedaccount/{email}"
        headers = {
            'User-Agent': 'OSINT-Toolkit',
            'hibp-api-key': ''  # API key gerekli
        }
        
        try:
            response = self.session.get(url, headers=headers, timeout=10)
            
            if response.status_code == 200:
                breaches = response.json()
                return {
                    'email': email,
                    'breached': True,
                    'breach_count': len(breaches),
                    'breaches': breaches[:5]  # İlk 5 sızıntı
                }
            elif response.status_code == 404:
                return {'email': email, 'breached': False, 'message': 'Sızıntı bulunamadı'}
            else:
                return {'email': email, 'error': f'API hatası: {response.status_code}'}
                
        except Exception as e:
            return {'email': email, 'error': str(e)}