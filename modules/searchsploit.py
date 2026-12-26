from modules.common import calistir, log_adi, alet_var, R, N

REJIMLER = {
    "1": ([], "Açar sözlə axtarış"),
    "2": (["-w"], "Açar sözlə axtarış (exploit URL-ləri ilə)"),
}


def isle(hedef):
    if not alet_var("searchsploit"):
        print(f"{R}[-] searchsploit quraşdırılmayıb. (sudo apt install -y exploitdb){N}")
        input("Enter...")
        return

    print("Rejimlər:")
    for no, (_, izah) in REJIMLER.items():
        print(f"  {no} - {izah}")
    secim = input("Rejim (1-2, Enter = 1): ").strip() or "1"
    if secim not in REJIMLER:
        print(f"{R}[-] Yanlış rejim.{N}")
        input("Enter...")
        return

    flaglar, izah = REJIMLER[secim]

    sorgu = input("Axtarış sözü (məs. Apache 2.4.49, OpenSSH 7.2): ").strip()
    if not sorgu:
        print(f"{R}[-] Axtarış sözü boş ola bilməz.{N}")
        input("Enter...")
        return

    # Sözləri ayrıca arqument kimi veririk: searchsploit onları AND şərti ilə axtarır
    cmd = ["searchsploit"] + flaglar + sorgu.split()

    calistir(f"Exploit-DB-də axtarış: {izah}.", cmd, log_adi(hedef, "searchsploit"))
