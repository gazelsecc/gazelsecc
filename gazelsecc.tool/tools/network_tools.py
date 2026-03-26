#!/usr/bin/env python3
"""
Ağ araştırma araçları
"""

import socket
import requests
import json
import dns.resolver
from colorama import Fore, Style

class NetworkTools:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def ip_geolocation(self, ip_address):
        """IP adresi lokasyon bilgisi"""
        print(f"{Fore.CYAN}[*] IP lokasyon: {ip_address}{Style.RESET_ALL}")
        
        try:
            if ip_address == "self":
                # Kendi IP'mizi al
                response = self.session.get('https://api.ipify.org?format=json', timeout=10)
                ip_data = response.json()
                ip_address = ip_data['ip']
                print(f"{Fore.YELLOW}[*] Kendi IP'niz: {ip_address}{Style.RESET_ALL}")
            
            # IP bilgilerini al
            url = f"http://ip-api.com/json/{ip_address}"
            response = self.session.get(url, timeout=10)
            data = response.json()
            
            if data['status'] == 'success':
                info = {
                    'ip': data['query'],
                    'country': data['country'],
                    'countryCode': data['countryCode'],
                    'region': data['regionName'],
                    'city': data['city'],
                    'zip': data['zip'],
                    'lat': data['lat'],
                    'lon': data['lon'],
                    'timezone': data['timezone'],
                    'isp': data['isp'],
                    'org': data['org'],
                    'as': data['as']
                }
                return info
            else:
                return {'ip': ip_address, 'error': 'Bilgi alınamadı'}
                
        except Exception as e:
            return {'ip': ip_address, 'error': str(e)}
    
    def whois_lookup(self, domain):
        """WHOIS sorgulama"""
        print(f"{Fore.CYAN}[*] WHOIS: {domain}{Style.RESET_ALL}")
        
        try:
            # python-whois kullanımı
            import whois
            
            w = whois.whois(domain)
            
            info = {
                'domain': domain,
                'registrar': w.registrar,
                'creation_date': str(w.creation_date),
                'expiration_date': str(w.expiration_date),
                'updated_date': str(w.updated_date),
                'name_servers': w.name_servers,
                'status': w.status,
                'emails': w.emails,
                'org': w.org,
                'country': w.country
            }
            
            return info
            
        except ImportError:
            return {'domain': domain, 'error': 'python-whois kütüphanesi gerekli'}
        except Exception as e:
            return {'domain': domain, 'error': str(e)}
    
    def dns_lookup(self, domain, record_type='A'):
        """DNS kayıtları sorgulama"""
        print(f"{Fore.CYAN}[*] DNS: {domain} ({record_type}){Style.RESET_ALL}")
        
        try:
            resolver = dns.resolver.Resolver()
            resolver.timeout = 5
            resolver.lifetime = 5
            
            records = []
            
            if record_type == 'ALL':
                record_types = ['A', 'AAAA', 'MX', 'NS', 'TXT', 'CNAME', 'SOA']
            else:
                record_types = [record_type]
            
            for rt in record_types:
                try:
                    answers = resolver.resolve(domain, rt)
                    for rdata in answers:
                        records.append({
                            'type': rt,
                            'value': str(rdata)
                        })
                except:
                    pass
            
            return {
                'domain': domain,
                'records': records
            }
            
        except Exception as e:
            return {'domain': domain, 'error': str(e)}
    
    def port_scan(self, target, ports=None):
        """Basit port tarama"""
        print(f"{Fore.CYAN}[*] Port tarama: {target}{Style.RESET_ALL}")
        
        if ports is None:
            ports = [21, 22, 23, 25, 53, 80, 110, 143, 443, 465, 587, 993, 995, 3306, 3389, 5432, 8080]
        
        open_ports = []
        
        for port in ports:
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(1)
                result = sock.connect_ex((target, port))
                
                if result == 0:
                    service = socket.getservbyport(port) if port in range(1, 1024) else 'unknown'
                    open_ports.append({
                        'port': port,
                        'service': service,
                        'status': 'open'
                    })
                    print(f"  {Fore.GREEN}[+] Port {port} açık ({service}){Style.RESET_ALL}")
                sock.close()
                
            except:
                pass
        
        return {
            'target': target,
            'open_ports': open_ports,
            'total_scanned': len(ports)
        }
    
    def ssl_certificate_info(self, domain):
        """SSL sertifika bilgileri"""
        print(f"{Fore.CYAN}[*] SSL sertifika: {domain}{Style.RESET_ALL}")
        
        try:
            import ssl
            import socket
            from datetime import datetime
            
            context = ssl.create_default_context()
            with socket.create_connection((domain, 443), timeout=10) as sock:
                with context.wrap_socket(sock, server_hostname=domain) as ssock:
                    cert = ssock.getpeercert()
            
            info = {
                'domain': domain,
                'issuer': dict(x[0] for x in cert['issuer']),
                'subject': dict(x[0] for x in cert['subject']),
                'version': cert['version'],
                'serialNumber': cert['serialNumber'],
                'notBefore': cert['notBefore'],
                'notAfter': cert['notAfter'],
                'subjectAltName': cert.get('subjectAltName', [])
            }
            
            return info
            
        except Exception as e:
            return {'domain': domain, 'error': str(e)}
    
    def http_headers(self, url):
        """HTTP header analizi"""
        print(f"{Fore.CYAN}[*] HTTP headers: {url}{Style.RESET_ALL}")
        
        try:
            response = self.session.head(url, timeout=10, allow_redirects=True)
            
            headers = dict(response.headers)
            
            info = {
                'url': url,
                'status_code': response.status_code,
                'headers': headers,
                'server': headers.get('Server', 'Unknown'),
                'content_type': headers.get('Content-Type', 'Unknown'),
                'x_powered_by': headers.get('X-Powered-By', 'None'),
                'x_frame_options': headers.get('X-Frame-Options', 'None'),
                'content_security_policy': headers.get('Content-Security-Policy', 'None')
            }
            
            return info
            
        except Exception as e:
            return {'url': url, 'error': str(e)}