from modules.common import calistir, log_adi, alet_var, config_yukle, R, N

CFG = config_yukle()["sqlmap"]


def standart_flaglar():
    return CFG["default_flags"]


def isle(url, hedef, ek_arqumentler):
    """url: tam URL. ek_arqumentler: --dbs, --tables, -D və s."""
    if not alet_var("sqlmap"):
        print(f"{R}[-] sqlmap quraşdırılmayıb.{N}")
        input("Enter...")
        return

    cmd = ["sqlmap", "-u", url]
    if CFG["batch"]:
        cmd.append("--batch")
    cmd += ek_arqumentler

    calistir("SQL inyeksiya yoxlanışı (yalnız icazəli hədəf!).",
             cmd, log_adi(hedef, "sqlmap"))
