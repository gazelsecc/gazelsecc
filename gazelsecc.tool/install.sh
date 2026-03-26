#!/bin/bash

echo "OSINT Toolkit Kurulumu Başlıyor..."
echo "====================================="

# Python kontrolü
if ! command -v python3 &> /dev/null; then
    echo "Python3 bulunamadı! Kuruluyor..."
    if command -v apt &> /dev/null; then
        sudo apt update && sudo apt install -y python3 python3-pip
    elif command -v pkg &> /dev/null; then
        pkg update && pkg install -y python python-pip
    elif command -v pacman &> /dev/null; then
        sudo pacman -Syu --noconfirm python python-pip
    else
        echo "Paket yöneticisi bulunamadı. Lütfen manuel olarak Python3 kurun."
        exit 1
    fi
fi

# Pip kontrolü
if ! command -v pip3 &> /dev/null; then
    echo "pip3 bulunamadı! Kuruluyor..."
    if command -v apt &> /dev/null; then
        sudo apt install -y python3-pip
    elif command -v pkg &> /dev/null; then
        pkg install -y python-pip
    fi
fi

echo "Gerekli Python kütüphaneleri kuruluyor..."
echo "====================================="

# Temel kütüphaneler
pip3 install --upgrade pip

# OSINT kütüphaneleri
pip3 install requests beautifulsoup4 lxml
pip3 install colorama tabulate
pip3 install phonenumbers
pip3 install python-whois
pip3 install dnspython
pip3 install shodan
pip3 install instagram-scraper
pip3 install tweepy
pip3 install facebook-scraper
pip3 install linkedin-api
pip3 install TikTokApi
pip3 install praw
pip3 install PyGithub
pip3 install telethon
pip3 install pillow
pip3 install selenium
pip3 install webdriver-manager
pip3 install fake-useragent
pip3 install proxies
pip3 install scapy
pip3 install cryptography

echo "Kurulum tamamlandı!"
echo "====================================="
echo "Aracı çalıştırmak için:"
echo "python3 osint_toolkit.py"
echo ""
echo "Veya:"
echo "chmod +x osint_toolkit.py"
echo "./osint_toolkit.py"
echo "====================================="