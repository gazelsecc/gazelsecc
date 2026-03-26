#!/bin/bash

# OSINT Toolkit Güncelleme Scripti

echo "OSINT Toolkit Güncelleme Başlıyor..."
echo "====================================="

# Git kontrolü
if command -v git &> /dev/null; then
    echo "Git reposu güncelleniyor..."
    git pull origin main
else
    echo "Git bulunamadı, manuel güncelleme gerekli."
fi

# Gereksinimleri güncelle
echo "Python kütüphaneleri güncelleniyor..."
pip3 install --upgrade -r requirements.txt

# Çalıştırma izinleri
chmod +x install.sh run.sh osint_toolkit.py

echo "Güncelleme tamamlandı!"
echo "Aracı çalıştırmak için: ./run.sh"