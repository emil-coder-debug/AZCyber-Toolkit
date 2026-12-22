import json
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime

G, Y, C, R, N = "\033[0;32m", "\033[1;33m", "\033[0;36m", "\033[0;31m", "\033[0m"
B = "\033[1;34m"

PERCENT_RE = re.compile(r"([\d.]+)% done")
BAR_UZUNLUQ = 30

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def config_yukle():
    yol = os.path.join(ROOT_DIR, "config", "settings.json")
    with open(yol, encoding="utf-8") as f:
        return json.load(f)


def qovluq_yarat(ad):
    yol = os.path.join(ROOT_DIR, ad)
    os.makedirs(yol, exist_ok=True)
    return yol


def alet_var(ad):
    return shutil.which(ad) is not None


def sudo_ile(cmd):
    if hasattr(os, "geteuid") and os.geteuid() != 0:
        return ["sudo"] + cmd
    return cmd


def log_adi(hedef, alet):
    ad = re.sub(r"[^a-zA-Z0-9._-]", "_", hedef)
    vaxt = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    return os.path.join(qovluq_yarat("results"), f"{alet}_{ad}_{vaxt}.log")


def progress_ciz(faiz=None, tik=0):
    if faiz is None:
        hereket = BAR_UZUNLUQ - 6
        mov = tik % (2 * hereket)
        pos = mov if mov <= hereket else 2 * hereket - mov
        bar = " " * pos + "█" * 6 + " " * (BAR_UZUNLUQ - 6 - pos)
        sys.stdout.write(f"\r{Y}[{bar}]{N} işləyir...")
    else:
        n = int(BAR_UZUNLUQ * faiz / 100)
        bar = "█" * n + "░" * (BAR_UZUNLUQ - n)
        sys.stdout.write(f"\r{G}[{bar}] {faiz:5.1f}%{N}")
    sys.stdout.flush()


def calistir(izah, cmd, log_yolu):
    """Əmri işə salır, progress bar göstərir, çıxışı ekrana və loga yazır."""
    print(f"\n{C}>>> {izah}{N}")
    print(f"{C}    Əmr: {' '.join(cmd)}{N}\n")
    if input("Davam edilsin? (Enter = bəli, q = geri): ").strip().lower() == "q":
        return

    faiz = 0.0
    olcu_var = False
    tik = 0
    proses = None

    with open(log_yolu, "a", encoding="utf-8") as log:
        log.write(f"# {izah}\n# {' '.join(cmd)}\n")
        try:
            proses = subprocess.Popen(cmd, stdout=subprocess.PIPE,
                                      stderr=subprocess.STDOUT,
                                      text=True, bufsize=1)
            for xett in proses.stdout:
                m = PERCENT_RE.search(xett)
                if m:
                    faiz = float(m.group(1))
                    olcu_var = True
                    progress_ciz(faiz)
                    continue

                if xett.startswith("Stats:"):
                    continue

                sys.stdout.write("\r\033[K")
                print(xett, end="")
                log.write(xett)
                tik += 1
                progress_ciz(faiz if olcu_var else None, tik)

            proses.wait()
        except FileNotFoundError:
            print(f"\n{R}[-] Alət tapılmadı: {cmd[0]}{N}")
        except KeyboardInterrupt:
            if proses:
                proses.kill()
                proses.wait()
            print(f"\n{Y}[!] Əməliyyat istifadəçi tərəfindən dayandırıldı.{N}")

    sys.stdout.write("\r\033[K")
    if proses is not None and proses.returncode == 0:
        if olcu_var:
            progress_ciz(100)
            print()
        print(f"\n{G}[+] Bitdi.{N}")
    elif proses is not None:
        print(f"\n{Y}[!] Alət xəta ilə bitdi (kod {proses.returncode}).{N}")

    input(f"{C}Davam etmək üçün Enter...{N}")