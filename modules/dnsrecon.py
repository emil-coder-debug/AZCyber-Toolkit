import os

from modules.common import calistir, log_adi, alet_var, R, N

STANDART_SUBDOMAIN_LIST = "/usr/share/wordlists/amass/subdomains-top1mil-5000.txt"

REJIMLER = {
    "1": ("std", "Əsas DNS qeydləri (SOA, NS, MX, A, TXT)"),
    "2": ("axfr", "Zone transfer yoxlaması"),
    "3": ("brt", "Subdomain brute-force (wordlist ilə)"),
    "4": ("rvl", "Reverse lookup (IP diapazonu)"),
}


def isle(hedef):
    if not alet_var("dnsrecon"):
        print(f"{R}[-] dnsrecon quraşdırılmayıb. (sudo apt install -y dnsrecon){N}")
        input("Enter...")
        return

    print("Rejimlər:")
    for no, (_, izah) in REJIMLER.items():
        print(f"  {no} - {izah}")
    secim = input("Rejim (1-4): ").strip()
    if secim not in REJIMLER:
        print(f"{R}[-] Yanlış rejim.{N}")
        input("Enter...")
        return

    rejim, izah = REJIMLER[secim]

    if rejim == "rvl":
        aralik = input(f"IP diapazonu (məs. 192.168.1.0/24, Enter = {hedef}): ").strip() or hedef
        cmd = ["dnsrecon", "-r", aralik, "-t", "rvl"]
    else:
        domen = input(f"Domen (Enter = {hedef}): ").strip() or hedef
        cmd = ["dnsrecon", "-d", domen, "-t", rejim]

        if rejim == "brt":
            wordlist = input(f"Subdomain wordlist (Enter = {STANDART_SUBDOMAIN_LIST}): ").strip()
            wordlist = wordlist or STANDART_SUBDOMAIN_LIST
            if not os.path.isfile(wordlist):
                print(f"{R}[-] Wordlist tapılmadı: {wordlist}{N}")
                input("Enter...")
                return
            cmd += ["-D", wordlist]

    ns = input("DNS server IP (Enter = standart, daxili şəbəkə üçün yazın): ").strip()
    if ns:
        cmd += ["-n", ns]

    calistir(izah, cmd, log_adi(hedef, "dnsrecon"))
