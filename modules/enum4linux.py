from getpass import getpass

from modules.common import calistir, log_adi, alet_var, R, N

REJIMLER = {
    "1": ("-A", "Hamısı (istifadəçi, paylaşım, qrup, parol siyasəti, OS)"),
    "2": ("-U", "İstifadəçilərin siyahısı"),
    "3": ("-S", "Paylaşımların (shares) siyahısı"),
    "4": ("-G", "Qrupların siyahısı"),
    "5": ("-P", "Parol siyasəti"),
    "6": ("-R", "RID cycling (istifadəçi ID-ləri)"),
}


def isle(hedef):
    if not alet_var("enum4linux-ng"):
        print(f"{R}[-] enum4linux-ng quraşdırılmayıb. (sudo apt install -y enum4linux-ng){N}")
        input("Enter...")
        return

    print("Rejimlər:")
    for no, (_, izah) in REJIMLER.items():
        print(f"  {no} - {izah}")
    secim = input("Rejim (1-6, Enter = 1): ").strip() or "1"
    if secim not in REJIMLER:
        print(f"{R}[-] Yanlış rejim.{N}")
        input("Enter...")
        return

    flag, izah = REJIMLER[secim]
    cmd = ["enum4linux-ng", flag, hedef]

    user = input("İstifadəçi adı (Enter = null session): ").strip()
    if user:
        parol = getpass("Parol (boş ola bilər): ")
        cmd += ["-u", user, "-p", parol]

    calistir(izah, cmd, log_adi(hedef, "enum4linux"))
