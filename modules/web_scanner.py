from modules.common import calistir, log_adi, alet_var, config_yukle, R, N

TIMEOUT = str(config_yukle()["web"]["timeout"])


def header_isle(hedef):
    calistir("HTTP başlıqları (Server, Set-Cookie, güvənlik başlıqları) yoxlanılır.",
             ["curl", "-sI", "-m", TIMEOUT, f"http://{hedef}"],
             log_adi(hedef, "headers"))


def ssl_isle(hedef):
    if not alet_var("nmap"):
        print(f"{R}[-] nmap quraşdırılmayıb.{N}")
        input("Enter...")
        return

    calistir("443 portda SSL/TLS protokolları və şifrələr yoxlanılır.",
             ["nmap", "-Pn", "-p", "443", "--script", "ssl-enum-ciphers", hedef],
             log_adi(hedef, "ssl"))
