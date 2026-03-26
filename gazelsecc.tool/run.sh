#!/bin/bash

# OSINT Toolkit Başlatıcı

echo "========================================="
echo "      OSINT Toolkit v1.0"
echo "========================================="

# Python kontrolü
if ! command -v python3 &> /dev/null; then
    echo "Python3 bulunamadı!"
    echo "Kurulum için: ./install.sh"
    exit 1
fi

# Gereksinimleri kontrol et
if [ ! -f "requirements.txt" ]; then
    echo "requirements.txt bulunamadı!"
    echo "Kurulum için: ./install.sh"
    exit 1
fi

# Ana programı çalıştır
echo "OSINT Toolkit başlatılıyor..."
echo ""

# Çalıştırma seçenekleri
if [ "$1" == "--install" ]; then
    ./install.sh
elif [ "$1" == "--update" ]; then
    echo "Güncelleme yapılıyor..."
    git pull origin main
    ./install.sh
elif [ "$1" == "--help" ]; then
    echo "Kullanım:"
    echo "  ./run.sh           - Aracı başlat"
    echo "  ./run.sh --install - Gereksinimleri kur"
    echo "  ./run.sh --update  - Güncelle"
    echo "  ./run.sh --help    - Yardım"
    echo ""
    echo "Alternatif: python3 osint_toolkit.py"
else
    python3 osint_toolkit.py
fi