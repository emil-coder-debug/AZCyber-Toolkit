# AZCyber-Toolkit

Azərbaycanca menyu əsaslı enumeration aləti (Linux).

## Quraşdırma

    sudo apt-get install -y nmap nikto sqlmap curl
    chmod +x main.py
    ./main.py

## Struktur

- `main.py` — menyu və əsas axın
- `modules/common.py` — ortaq funksiyalar (calistir, progress bar, log, config)
- `modules/nmap.py` — nmap seçimləri
- `modules/nikto.py` — nikto
- `modules/sqlmap.py` — sqlmap
- `modules/web_scanner.py` — HTTP başlıqları və SSL/TLS
- `modules/reports.py` — nəticələrə baxış və hesabat
- `config/settings.json` — parametrlər
- `results/` — alət nəticə logları
- `reports/` — birləşdirilmiş hesabatlar

## Yeni alət əlavə etmək

1. `modules/yeni_alet.py` yaradın, `isle()` funksiyası yazın.
2. `main.py`-də uyğun menyuya əlavə edin.
3. Lazım olsa `config/settings.json`-a parametr əlavə edin.

## Təhlükəsizlik

YALNIZ icazəniz olan hədəflərdə istifadə edin (öz laboratoriyanız, CTF, razılaşdırılmış pentest).