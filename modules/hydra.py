import os

from modules.common import calistir, log_adi, alet_var, R, Y, N

SERVISLER = {
    "1": ("ssh", 22),
    "2": ("ftp", 21),
    "3": ("telnet", 23),
    "4": ("mysql", 3306),
    "5": ("smb", 445),
}

STANDART_USER = "/usr/share/seclists/Usernames/top-usernames-shortlist.txt"
STANDART_PASS = "/usr/share/wordlists/rockyou.txt"


def _fayl_sor(etiket, standart):
    yol = input(f"{etiket} (Enter = {standart}): ").strip() or standart
    if not os.path.isfile(yol):
        print(f"{R}[-] Fayl tapılmadı: {yol}{N}")
        return None
    return yol


def isle(hedef):
    if not alet_var("hydra"):
        print(f"{R}[-] hydra quraşdırılmayıb. (sudo apt install -y hydra){N}")
        input("Enter...")
        return

    print("Servislər:")
    for no, (ad, port) in SERVISLER.items():
        print(f"  {no} - {ad} (standart port {port})")
    secim = input("Servis (1-5): ").strip()
    if secim not in SERVISLER:
        print(f"{R}[-] Yanlış servis.{N}")
        input("Enter...")
        return

    servis, standart_port = SERVISLER[secim]

    port = input(f"Port (Enter = {standart_port}): ").strip() or str(standart_port)
    if not port.isdigit():
        print(f"{R}[-] Port rəqəm olmalıdır.{N}")
        input("Enter...")
        return

    users = _fayl_sor("İstifadəçi siyahısı", STANDART_USER)
    passes = _fayl_sor("Parol siyahısı", STANDART_PASS)
    if not users or not passes:
        input("Enter...")
        return

    thr = input("Thread sayı (Enter = 4, çox yüksək qoymayın): ").strip() or "4"
    if not thr.isdigit() or not 1 <= int(thr) <= 16:
        thr = "4"

    print(f"{Y}[!] Brute-force hesab kilidinə və hədəf sistemdə xəbərdarlığa səbəb ola bilər.{N}")
    onay = input("Bu hədəfə icazəniz var? Davam etmək üçün 'beli' yazın: ").strip().lower()
    if onay != "beli":
        print(f"{Y}[!] Ləğv edildi.{N}")
        input("Enter...")
        return

    cmd = ["hydra", "-I", "-L", users, "-P", passes,
           "-t", thr, "-s", port, hedef, servis]

    calistir(f"{servis.upper()} üzərində parol brute-force (port {port}).",
             cmd, log_adi(hedef, "hydra"))
