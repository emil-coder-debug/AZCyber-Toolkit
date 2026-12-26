from modules.common import calistir, log_adi, alet_var, R, N

REJIMLER = {
    "1": (["--sweet32"], "Tam yoxlama (protokollar, şifrələr, sertifikat, zəifliklər)"),
    "2": (["-U"], "Yalnız məlum zəifliklər (Heartbleed, POODLE, ROBOT və s.)"),
    "3": (["-p"], "Yalnız protokollar (SSLv2/v3, TLS 1.0/1.1/1.2/1.3)"),
    "4": (["-S"], "Yalnız server-side şifrə dəstəyi"),
}


def isle(hedef):
    if not alet_var("testssl.sh"):
        print(f"{R}[-] testssl.sh quraşdırılmayıb. (sudo apt install -y testssl.sh){N}")
        input("Enter...")
        return

    print("Rejimlər:")
    for no, (_, izah) in REJIMLER.items():
        print(f"  {no} - {izah}")
    secim = input("Rejim (1-4, Enter = 1): ").strip() or "1"
    if secim not in REJIMLER:
        print(f"{R}[-] Yanlış rejim.{N}")
        input("Enter...")
        return

    flaglar, izah = REJIMLER[secim]

    port = input(f"Port (Enter = 443): ").strip() or "443"
    if not port.isdigit():
        print(f"{R}[-] Port rəqəm olmalıdır.{N}")
        input("Enter...")
        return

    hedef_adres = hedef if port == "443" else f"{hedef}:{port}"

    # --color 0: rəngsiz çıxış, log faylı təmiz olur
    # --warnings batch: interaktiv sualları atlayır (boru ilə işləyəndə lazımdır)
    cmd = ["testssl.sh", "--color", "0", "--warnings", "batch"] + flaglar + [hedef_adres]

    calistir(f"SSL/TLS yoxlaması: {izah}.", cmd, log_adi(hedef, "testssl"))
