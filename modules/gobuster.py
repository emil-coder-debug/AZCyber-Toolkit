import os

from modules.common import calistir, log_adi, alet_var, R, N

STANDART_WORDLIST = "/usr/share/wordlists/dirb/common.txt"


def wordlist_sorus():
    """İstifadəçidən wordlist yolunu alır. Enter basanda standart yol seçilir."""
    yol = input(f"Wordlist yolunu daxil edin (Enter = {STANDART_WORDLIST}): ").strip()
    return yol or STANDART_WORDLIST


def isle(hedef, wordlist=None):
    if not alet_var("gobuster"):
        print(f"{R}[-] gobuster quraşdırılmayıb. (sudo apt install -y gobuster){N}")
        input("Enter...")
        return

    if not wordlist:
        wordlist = wordlist_sorus()

    if not os.path.isfile(wordlist):
        print(f"{R}[-] Wordlist tapılmadı: {wordlist}{N}")
        input("Enter...")
        return

    url = input("URL (Enter = http://hədəf): ").strip() or f"http://{hedef}"

    calistir("Gizli qovluq və fayllar wordlist ilə axtarılır.",
             ["gobuster", "dir", "-u", url, "-w", wordlist, "-q"],
             log_adi(hedef, "gobuster"))
