from modules.common import calistir, log_adi, sudo_ile, alet_var, config_yukle, R, N

CFG = config_yukle()["nmap"]

SECIMLER = [
    ("Sürətli port skanı", "Ən məşhur 1000 port yoxlanılır.", ["-Pn", "-T4"]),
    ("Bütün portlar", "Bütün 65535 port yoxlanılır (uzun çəkə bilər).", ["-Pn", "-p-", "-T4"]),
    ("Servis aşkarlanması", "Açıq portlarda servis və versiya təyin edilir.", ["-Pn", "-sV"]),
    ("OS aşkarlanması", "Əməliyyat sistemi aşkarlanır (root tələb edir).", ["-Pn", "-O"]),
    ("Zəiflik yoxlaması", "NSE 'vuln' skriptləri ilə zəifliklər yoxlanılır.", ["-Pn", "--script", "vuln"]),
]


def ad_siyahisi():
    return [ad for ad, _, _ in SECIMLER]


def isle(index, hedef):
    if not alet_var("nmap"):
        print(f"{R}[-] nmap quraşdırılmayıb.{N}")
        input("Enter...")
        return

    _, izah, args = SECIMLER[index]
    cmd = ["nmap"] + args + ["--stats-every", CFG["stats_every"], hedef]
    if "-O" in args:
        cmd = sudo_ile(cmd)
    calistir(izah, cmd, log_adi(hedef, "nmap"))