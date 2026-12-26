from modules.common import calistir, log_adi, alet_var, R, N


def isle(hedef):
    if not alet_var("wafw00f"):
        print(f"{R}[-] wafw00f quraşdırılmayıb. (sudo apt install -y wafw00f){N}")
        input("Enter...")
        return

    url = input(f"Hədəf URL (Enter = http://{hedef}): ").strip() or f"http://{hedef}"

    rejim = input("Rejim: 1 - tək WAF (Enter), 2 - bütün WAF-ları yoxla: ").strip()
    cmd = ["wafw00f", url]
    if rejim == "2":
        cmd.append("-a")

    calistir("Saytın WAF ilə qorunub-qorunmadığı yoxlanılır.",
             cmd,
             log_adi(hedef, "wafw00f"))
