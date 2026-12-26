import os

from modules.common import calistir, log_adi, alet_var, R, N
from modules.gobuster import wordlist_sorus


def isle(hedef, wordlist=None):
    if not alet_var("ffuf"):
        print(f"{R}[-] ffuf quraşdırılmayıb. (sudo apt install -y ffuf){N}")
        input("Enter...")
        return

    if not wordlist:
        wordlist = wordlist_sorus()

    if not os.path.isfile(wordlist):
        print(f"{R}[-] Wordlist tapılmadı: {wordlist}{N}")
        input("Enter...")
        return

    # ffuf URL-də FUZZ işarəsini axtarır, onu hədəfin yanına qoyuruq
    girdi = input(f"Hədəf URL (Enter = http://{hedef}/FUZZ): ").strip()
    if not girdi:
        url = f"http://{hedef}/FUZZ"
    elif "FUZZ" in girdi:
        url = girdi
    else:
        url = girdi.rstrip("/") + "/FUZZ"

    calistir("Gizli qovluq və fayllar ffuf ilə axtarılır.",
             ["ffuf", "-u", url, "-w", wordlist,
              "-s", "-mc", "200,204,301,302,307,401,403"],
             log_adi(hedef, "ffuf"))
