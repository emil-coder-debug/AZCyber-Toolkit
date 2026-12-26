from modules.common import calistir, log_adi, alet_var, R, N


def isle(hedef):
    if not alet_var("nikto"):
        print(f"{R}[-] nikto quraşdırılmayıb.{N}")
        input("Enter...")
        return

    calistir("Nikto ilə veb server zəiflikləri yoxlanılır.",
             ["nikto", "-h", f"http://{hedef}"],
             log_adi(hedef, "nikto"))
