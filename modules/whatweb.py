from modules.common import calistir, log_adi, alet_var, R, N


def isle(hedef):
    if not alet_var("whatweb"):
        print(f"{R}[-] whatweb quraşdırılmayıb. (sudo apt install -y whatweb){N}")
        input("Enter...")
        return

    url = input(f"Hədəf URL (Enter = http://{hedef}): ").strip() or f"http://{hedef}"

    seviyye = input("Səviyyə 1 (passiv) / 3 (aqressiv) (Enter = 1): ").strip() or "1"
    if seviyye not in ("1", "2", "3", "4"):
        seviyye = "1"

    calistir("Saytın texnologiyaları (CMS, server, framework) aşkarlanır.",
             ["whatweb", "-a", seviyye, "--color=never", url],
             log_adi(hedef, "whatweb"))
