#!/usr/bin/env python3
"""
Sosyal medya araştırma araçları
"""

import requests
import json
from bs4 import BeautifulSoup
from colorama import Fore, Style

class SocialMediaTools:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def instagram_profile(self, username):
        """Instagram profil bilgileri"""
        print(f"{Fore.CYAN}[*] Instagram: {username} araştırılıyor...{Style.RESET_ALL}")
        
        try:
            # Instagram web sayfası
            url = f"https://www.instagram.com/{username}/"
            response = self.session.get(url, timeout=10)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # Meta tag'lerden bilgi çekme
                title = soup.find('title')
                meta_description = soup.find('meta', {'name': 'description'})
                
                info = {
                    'username': username,
                    'url': url,
                    'title': title.text if title else 'Bulunamadı',
                    'description': meta_description.get('content') if meta_description else 'Bulunamadı',
                    'exists': True
                }
                
                return info
            else:
                return {'username': username, 'exists': False, 'error': 'Profil bulunamadı'}
                
        except Exception as e:
            return {'username': username, 'error': str(e)}
    
    def twitter_profile(self, username):
        """Twitter/X profil bilgileri"""
        print(f"{Fore.CYAN}[*] Twitter: {username} araştırılıyor...{Style.RESET_ALL}")
        
        try:
            url = f"https://twitter.com/{username}"
            response = self.session.get(url, timeout=10)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                title = soup.find('title')
                
                info = {
                    'username': username,
                    'url': url,
                    'title': title.text if title else 'Bulunamadı',
                    'exists': True
                }
                
                return info
            else:
                return {'username': username, 'exists': False}
                
        except Exception as e:
            return {'username': username, 'error': str(e)}
    
    def github_profile(self, username):
        """GitHub profil bilgileri"""
        print(f"{Fore.CYAN}[*] GitHub: {username} araştırılıyor...{Style.RESET_ALL}")
        
        try:
            url = f"https://api.github.com/users/{username}"
            response = self.session.get(url, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                
                info = {
                    'username': data.get('login'),
                    'name': data.get('name'),
                    'company': data.get('company'),
                    'blog': data.get('blog'),
                    'location': data.get('location'),
                    'email': data.get('email'),
                    'bio': data.get('bio'),
                    'public_repos': data.get('public_repos'),
                    'followers': data.get('followers'),
                    'following': data.get('following'),
                    'created_at': data.get('created_at'),
                    'url': data.get('html_url')
                }
                
                return info
            else:
                return {'username': username, 'exists': False}
                
        except Exception as e:
            return {'username': username, 'error': str(e)}
    
    def check_username(self, username):
        """Kullanıcı adını farklı platformlarda kontrol et"""
        print(f"{Fore.CYAN}[*] {username} farklı platformlarda kontrol ediliyor...{Style.RESET_ALL}")
        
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
            'Twitch': f'https://twitch.tv/{username}'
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
                print(f"  {Fore.GREEN if exists else Fore.RED}✓{Style.RESET_ALL} {platform}: {'Var' if exists else 'Yok'}")
            except:
                results[platform] = {'url': url, 'exists': False, 'error': 'Timeout'}
                print(f"  {Fore.RED}✗{Style.RESET_ALL} {platform}: Hata")
        
        return results