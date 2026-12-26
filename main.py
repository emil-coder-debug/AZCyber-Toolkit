#!/usr/bin/env python3
# AZCyber-Toolkit - Azərbaycanca enumeration menyusu (Linux)
# YALNIZ icazəniz olan hədəflərdə istifadə edin!

import subprocess
import sys

from modules.common import G, Y, C, R, N, B, alet_var, sudo_ile, config_yukle, ROOT_DIR
from modules import nmap, nikto, sqlmap, web_scanner, reports, gobuster, ffuf, whatweb, dnsrecon, enum4linux, wafw00f, wpscan, hydra, searchsploit, testssl

ALETLER = ["nmap", "nikto", "sqlmap", "curl", "gobuster", "ffuf", "whatweb", "dnsrecon", "enum4linux-ng", "wafw00f", "wpscan", "hydra", "searchsploit", "testssl"]

BANNER = [
    r"    _    _____   ____      _                _____           _ _    _ _   ",
    r"   / \  |__  /  / ___|   _| |__   ___ _ __  |_   _|__   ___ | | | _(_) |_ ",
    r"  / _ \   / /  | |  | | | | '_ \ / _ \ '__|   | |/ _ \ / _ \| | |/ / | __|",
    r" / ___ \ / /_  | |__| |_| | |_) |  __/ |      | | (_) | (_) | |   <| | |_ ",
    r"/_/   \_\____|  \____\__, |_.__/ \___|_|      |_|\___/ \___/|_|_|\_\_|\__|",
    r"                    |___/                                                  ",
]


hedef = ""


# ---------- Köməkçilər ----------

def temizle():
    print("\033[2J\033[H", end="")


def banner_goster():
    temizle()
    for satir in BANNER:
        print(f"{B}{satir}{N}")
    print(f"{B}{' ' * 73}by Emil{N}")


def dayandir():
    input(f"{C}Davam etmək üçün Enter...{N}")


def alet_yoxla():
    eksik = [a for a in ALETLER if not alet_var(a)]
    if not eksik:
        print(f"{G}[+] Bütün alətlər hazırdır.{N}")
        return
    print(f"{Y}[!] Əskik alətlər: {' '.join(eksik)}{N}")
    if input("Avtomatik quraşdırılsın? (y/n): ").strip().lower() == "y":
        subprocess.run(sudo_ile(["apt-get", "update", "-y"]))
        subprocess.run(sudo_ile(["apt-get", "install", "-y"] + eksik))


def hedef_sec():
    global hedef
    girdi = input("Hədəf IP və ya domen: ").strip()
    if not girdi:
        print(f"{R}[-] Hədəf boş ola bilməz.{N}")
        dayandir()
        return
    hedef = girdi
    print(f"{G}[+] Hədəf təyin edildi: {hedef}{N}")
    dayandir()


def hedef_var():
    if not hedef:
        print(f"{R}[-] Əvvəlcə hədəf təyin edin (ana menyuda T).{N}")
        return False
    return True


def url_sor():
    return input("Tam URL (məs. http://site/page.php?id=1): ").strip()


def hedefli(funksiya):
    """Hədəf yoxdursa xəbərdarlıq verir, varsa funksiyanı işə salır."""
    def sarğı():
        if not hedef_var():
            dayandir()
            return
        funksiya()
    return sarğı


def alt_menyu(basliq, secimler):
    """secimler: [(ad, funksiya), ...]. 0 ilə geri qayıdılır."""
    while True:
        temizle()
        print(f"{C}{'=' * 40}\n{basliq}\n{'=' * 40}{N}")
        print(f"TARGET: {Y}{hedef or 'seçilməyib'}{N}\n")
        for i, (ad, _) in enumerate(secimler, 1):
            print(f"[{i}] - {ad}")
        print("[0] - Geri\n")

        s = input("Seçim: ").strip()
        if s == "0":
            return
        if s.isdigit() and 1 <= int(s) <= len(secimler):
            secimler[int(s) - 1][1]()
        else:
            print(f"{R}Yanlış seçim.{N}")
            dayandir()


# ---------- 1. NMAP ----------

def nmap_menyu():
    secimler = [
        (ad, hedefli(lambda i=i: nmap.isle(i, hedef)))
        for i, ad in enumerate(nmap.ad_siyahisi())
    ]
    alt_menyu("NMAP SCANNER", secimler)


# ---------- 2. WEB SCANNER ----------

def web_menyu():
    alt_menyu("WEB SCANNER", [
        ("Nikto", hedefli(lambda: nikto.isle(hedef))),
        ("HTTP Header analizi", hedefli(lambda: web_scanner.header_isle(hedef))),
        ("SSL/TLS yoxlaması", hedefli(lambda: web_scanner.ssl_isle(hedef))),
        ("SSL/TLS yoxlaması (testssl.sh)", hedefli(lambda: testssl.isle(hedef))),
        ("Gobuster (qovluq axtarışı)", hedefli(lambda: gobuster.isle(hedef))),
        ("FFUF (sürətli fuzzing)", hedefli(lambda: ffuf.isle(hedef))),
        ("WhatWeb (texnologiya aşkarlanması)", hedefli(lambda: whatweb.isle(hedef))),
        ("WAFW00F (WAF aşkarlanması)", hedefli(lambda: wafw00f.isle(hedef))),
        ("WPScan (WordPress skanı)", hedefli(lambda: wpscan.isle(hedef))),
    ])


# ---------- 3. SQL INJECTION ----------

def sql_isle(ek_arqumentler):
    def f():
        url = url_sor()
        if not url:
            print(f"{R}[-] URL boş ola bilməz.{N}")
            dayandir()
            return
        sqlmap.isle(url, hedef, ek_arqumentler)
    return hedefli(f)


def tablo_isle():
    def f():
        url = url_sor()
        db = input("Verilənlər bazası adı (məs. shop): ").strip()
        if not url or not db:
            print(f"{R}[-] URL və verilənlər bazası adı lazımdır.{N}")
            dayandir()
            return
        sqlmap.isle(url, hedef, ["-D", db, "--tables"])
    return hedefli(f)


def sql_menyu():
    alt_menyu("SQL INJECTION", [
        ("SQLmap (banner, istifadəçi, cari DB)", sql_isle(sqlmap.standart_flaglar())),
        ("Database enumeration", sql_isle(["--dbs"])),
        ("Table enumeration", tablo_isle()),
    ])


# ---------- 4. REPORTS ----------

def reports_menyu():
    alt_menyu("REPORTS", [
        ("Son skanlar", reports.son_skanlar),
        ("Nəticəyə bax", reports.log_bax),
        ("Hesabat ixracı", reports.hesabat_yarat),
    ])


# ---------- 5. SETTINGS ----------

def konfiqurasiya():
    temizle()
    print(f"Layihə qovluğu    : {ROOT_DIR}")
    print(f"Python versiyası  : {sys.version.split()[0]}")
    print("Alətlər:")
    for a in ALETLER:
        durum = f"{G}var{N}" if alet_var(a) else f"{R}yoxdur{N}"
        print(f"  {a:<10} {durum}")
    dayandir()


def settings_menyu():
    def alet_f():
        alet_yoxla()
        dayandir()

    alt_menyu("SETTINGS", [
        ("Alətlərin yoxlanılması", alet_f),
        ("Konfiqurasiya", konfiqurasiya),
    ])

# ---------- 6. DNS ----------

def dns_menyu():
    alt_menyu("DNS (DNSRECON)", [
        ("dnsrecon (std / axfr / brt / rvl)", hedefli(lambda: dnsrecon.isle(hedef))),
    ])
    
# ---------- 7. SMB (ENUM4LINUX-NG) ----------

def smb_menyu():
    alt_menyu("SMB (ENUM4LINUX-NG)", [
        ("enum4linux-ng (hamısı / users / shares / groups / policy / RID)",
         hedefli(lambda: enum4linux.isle(hedef))),
    ])

# ---------- 8. BRUTE-FORCE (HYDRA) ----------

def hydra_menyu():
    alt_menyu("BRUTE-FORCE (HYDRA)", [
        ("hydra (ssh / ftp / telnet / mysql / smb)", hedefli(lambda: hydra.isle(hedef))),
    ])

# ---------- 9. ZƏİFLİK AXTARIŞI (SEARCHSPLOIT) ----------

def exploit_menyu():
    alt_menyu("ZƏİFLİK AXTARIŞI (SEARCHSPLOIT)", [
        ("searchsploit (Exploit-DB axtarışı)", hedefli(lambda: searchsploit.isle(hedef))),
    ])

# ---------- Ana menyu ----------

ANA = [
    ("NMAP SCANNER", nmap.ad_siyahisi(), nmap_menyu),
    ("BRUTE-FORCE (HYDRA)", ["hydra (ssh / ftp / telnet / mysql / smb)"], hydra_menyu),
    ("WEB SCANNER", [
    "Nikto", 
    "HTTP Header analizi", 
    "SSL/TLS yoxlaması",
    "SSL/TLS yoxlaması (testssl.sh)",
    "Gobuster (qovluq axtarışı)", 
    "FFUF (sürətli fuzzing)", 
    "WhatWeb (texnologiya aşkarlanması)",
    "WAFW00F (WAF aşkarlanması)", 
    "WPScan (WordPress skanı)"], web_menyu),
    ("ZƏİFLİK AXTARIŞI (SEARCHSPLOIT)", ["searchsploit (Exploit-DB axtarışı)"], exploit_menyu),
    ("DNS (DNSRECON)", ["dnsrecon (std / axfr / brt / rvl)"], dns_menyu),
    ("SMB (ENUM4LINUX-NG)", ["enum4linux-ng (hamısı / users / shares / groups / policy / RID)"], smb_menyu),
    ("SQL INJECTION", ["SQLmap", "Database enumeration", "Table enumeration"], sql_menyu),
    ("REPORTS", ["Son skanlar", "Nəticəyə bax", "Hesabat ixracı"], reports_menyu),
    ("SETTINGS", ["Alətlərin yoxlanılması", "Konfiqurasiya"], settings_menyu),
    
]


def ana_menyu():
    temizle()
    print(f"{C}{'=' * 40}{N}")
    print(f"TARGET: {Y}{hedef or 'seçilməyib'}{N}\n")
    for i, (ad, alt, _) in enumerate(ANA, 1):
        print(f"[{i}] - {ad}")
        for a in alt:
            print(f"     - {a}")
        print()
    print("[T] - Hədəf təyin et (və ya dəyiş)")
    print("[0] - EXIT")
    print(f"{C}{'=' * 40}{N}")


def main():
    if sys.version_info < (3, 6):
        sys.exit("Python 3.6 və ya yuxarı lazımdır.")

    banner_goster()
    alet_yoxla()
    dayandir()

    while True:
        ana_menyu()
        s = input("Seçim: ").strip().lower()

        if s == "0":
            print("Çıxılır.")
            break
        if s == "t":
            hedef_sec()
            continue
        if s.isdigit() and 1 <= int(s) <= len(ANA):
            ANA[int(s) - 1][2]()
            continue
        print(f"{R}Yanlış seçim.{N}")
        dayandir()


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nÇıxılır.")
