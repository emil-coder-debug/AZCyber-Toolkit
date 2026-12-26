from getpass import getpass

from modules.common import calistir, log_adi, alet_var, R, N

REJIMLER = {
    "1": ("u,p,t", "İstifadəçilər, plaginlər və temalar"),
    "2": ("u", "Yalnız istifadəçilər"),
    "3": ("vp", "Yalnız zəif plaginlər"),
    "4": ("vt", "Yalnız zəif temalar"),
}


def isle(hedef):
    if not alet_var("wpscan"):
        print(f"{R}[-] wpscan quraşdırılmayıb. (sudo apt install -y wpscan){N}")
        input("Enter...")
        return

    url = input(f"Hədəf URL (Enter = http://{hedef}): ").strip() or f"http://{hedef}"

    print("Rejimlər:")
    for no, (_, izah) in REJIMLER.items():
        print(f"  {no} - {izah}")
    secim = input("Rejim (1-4, Enter = 1): ").strip() or "1"
    if secim not in REJIMLER:
        print(f"{R}[-] Yanlış rejim.{N}")
        input("Enter...")
        return

    enum, izah = REJIMLER[secim]
    cmd = ["wpscan", "--url", url, "--enumerate", enum,
           "--no-banner", "--no-colour"]

    token = getpass("WPScan API token (Enter = yoxdur, zəifliklər göstərilməyə bilər): ").strip()
    if token:
        cmd += ["--api-token", token]

    calistir(f"WordPress skanı: {izah}.", cmd, log_adi(hedef, "wpscan"))
