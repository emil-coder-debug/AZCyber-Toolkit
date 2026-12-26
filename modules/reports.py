import glob
import os
from datetime import datetime

from modules.common import G, Y, C, N, ROOT_DIR, qovluq_yarat


def loglar():
    naxis = os.path.join(ROOT_DIR, "results", "*.log")
    return sorted(glob.glob(naxis), key=os.path.getmtime, reverse=True)


def _enter():
    input(f"{C}Davam etmək üçün Enter...{N}")


def son_skanlar():
    fayllar = loglar()[:10]
    if not fayllar:
        print(f"{Y}Hələ nəticə yoxdur.{N}")
    for i, f in enumerate(fayllar, 1):
        vaxt = datetime.fromtimestamp(os.path.getmtime(f))
        print(f"[{i}] {os.path.basename(f)}  ({vaxt:%Y-%m-%d %H:%M})")
    _enter()


def log_bax():
    fayllar = loglar()[:10]
    if not fayllar:
        print(f"{Y}Hələ nəticə yoxdur.{N}")
        _enter()
        return

    for i, f in enumerate(fayllar, 1):
        print(f"[{i}] {os.path.basename(f)}")
    s = input("Fayl nömrəsi (Enter = geri): ").strip()
    if s.isdigit() and 1 <= int(s) <= len(fayllar):
        with open(fayllar[int(s) - 1], encoding="utf-8", errors="ignore") as x:
            print(x.read())
        _enter()


def hesabat_yarat():
    fayllar = loglar()
    if not fayllar:
        print(f"{Y}İxrac ediləcək nəticə yoxdur.{N}")
        _enter()
        return

    qovluq = qovluq_yarat("reports")
    yol = os.path.join(qovluq, f"hesabat_{datetime.now():%Y-%m-%d_%H%M%S}.txt")
    with open(yol, "w", encoding="utf-8") as h:
        h.write(f"ENUMERATION HESABATI - {datetime.now():%Y-%m-%d %H:%M}\n")
        for f in reversed(fayllar):
            h.write("\n" + "=" * 60 + f"\n{os.path.basename(f)}\n" + "=" * 60 + "\n")
            with open(f, encoding="utf-8", errors="ignore") as x:
                h.write(x.read())
    print(f"{G}[+] Hesabat yazıldı: {yol}{N}")
    _enter()
