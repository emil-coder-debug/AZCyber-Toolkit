# AZCyber-Toolkit

Azərbaycanca, menyu əsaslı enumeration və təhlükəsizlik test aləti (Linux, Kali üçün optimallaşdırılıb).

Alət bir neçə Linux təhlükəsizlik alətini bir menyuda birləşdirir. Hər əmr ayrıca modulda yazılıb, nəticələr avtomatik loglanır, uzun işlər üçün progress bar göstərilir.

> ⚠️ **Yalnız icazəniz olan hədəflərdə istifadə edin.** Öz laboratoriyanız (Metasploitable, DVWA, HackTheBox, TryHackMe), CTF və ya yazılı razılaşdırılmış pentest. İcazəsiz skan hüquqi məsuliyyət yarada bilər.

---

## Xüsusiyyətlər

- Azərbaycanca menyu və izahlar
- Hər alət üçün ayrıca modul
- Əmr yalnız siyahı (`list`) kimi işə düşür, shell injection riski yoxdur
- Nmap üçün real faiz (`% done`) əsaslı progress bar, digər alətlər üçün hərəkətli bar
- Bütün nəticələr `results/` qovluğunda hədəf və tarix adı ilə loglanır
- Loglardan hesabat birləşdirmə (`reports/`)
- Açılışda əskik alətləri yoxlayır və istəsəniz avtomatik quraşdırır

---

## Alətlər

| Bölmə | Alət | Nə edir |
|---|---|---|
| NMAP | nmap | Sürətli, bütün portlar, servis versiyası, OS, zəiflik skriptləri |
| Zəiflik axtarışı | searchsploit | Exploit-DB-də versiya üzrə axtarış (yerli baza, hədəfə sorğu getmir) |
| Veb | nikto | Veb server zəiflikləri |
| Veb | curl | HTTP başlıqlarının analizi |
| Veb | nmap | 443 portda SSL/TLS şifrələri |
| Veb | testssl.sh | Ətraflı SSL/TLS yoxlaması (Heartbleed, POODLE, köhnə protokollar) |
| Veb | gobuster | Qovluq və fayl axtarışı |
| Veb | ffuf | Sürətli fuzzing |
| Veb | whatweb | CMS, server və framework aşkarlanması |
| Veb | wafw00f | WAF (veb firewall) aşkarlanması |
| Veb | wpscan | WordPress plagin, tema və istifadəçi skanı |
| DNS | dnsrecon | DNS qeydləri, zone transfer, subdomain brute-force, reverse lookup |
| SMB | enum4linux-ng | SMB istifadəçi, paylaşım, qrup və parol siyasəti |
| Brute-force | hydra | ssh, ftp, telnet, mysql, smb üzərində parol yoxlaması |
| SQL | sqlmap | SQL injection yoxlanışı, DB, cədvəl enumeration |

---

## Quraşdırma

### Tələblər

- Linux (Kali Linux tövsiyə olunur)
- Python 3.6 və ya yuxarı (standart kitabxanalardan başqa heç nə tələb etmir)
- Bəzi alətlər üçün `sudo` hüququ

### Alətləri quraşdırmaq

Əsas alətlər:

```bash
sudo apt update
sudo apt install -y nmap nikto sqlmap curl gobuster ffuf whatweb dnsrecon \
                    enum4linux-ng wafw00f wpscan hydra exploitdb testssl.sh
```

Wordlist-lər:

```bash
sudo apt install -y wordlists seclists
sudo gunzip /usr/share/wordlists/rockyou.txt.gz   # əgər sıxılıbsa
```

Quraşdırmanı yoxlamaq üçün proqram açılanda əskik alətlər göstərilir və `y` ilə avtomatik quraşdırmaq olar.

### Layihəni işə salmaq

```bash
git clone https://github.com/istifadeciadi/AZCyber-Toolkit.git
cd AZCyber-Toolkit
chmod +x main.py
./main.py
```

---

## İstifadə

1. Proqramı işə salın və banner-dən sonra Enter basın.
2. Ana menyuda `T` ilə hədəfi təyin edin (IP və ya domen).
3. Bölmə nömrəsini seçin, sonra alt menyudan alətin nömrəsini yazın.
4. Lazım olan sualları cavablandırın (URL, wordlist, port və s.). Enter standart dəyəri qəbul edir.
5. Əmr göstərilir, `Enter` ilə davam edin, `q` ilə geri qayıdın.
6. Nəticə ekranda və `results/` qovluğundakı log faylında yazılır.

Ana menyuda `0` çıxış, alt menyuda `0` geri deməkdir.

---

## Layihə strukturu

```
AZCyber-Toolkit/
├── main.py                 # Menyu və əsas axın
├── modules/
│   ├── __init__.py
│   ├── common.py           # Ortaq funksiyalar: calistir, progress bar, log
│   ├── nmap.py             # Nmap seçimləri
│   ├── nikto.py            # Nikto
│   ├── sqlmap.py           # SQLmap
│   ├── web_scanner.py      # HTTP başlıqları, nmap ilə SSL
│   ├── gobuster.py         # Qovluq axtarışı
│   ├── ffuf.py             # FFUF fuzzing
│   ├── whatweb.py          # Texnologiya aşkarlanması
│   ├── wafw00f.py          # WAF aşkarlanması
│   ├── wpscan.py           # WordPress skanı
│   ├── dnsrecon.py         # DNS enumeration
│   ├── enum4linux.py       # SMB enumeration
│   ├── hydra.py            # Parol brute-force
│   ├── searchsploit.py     # Exploit-DB axtarışı
│   ├── testssl.py          # SSL/TLS yoxlaması
│   └── reports.py          # Nəticələrə baxış və hesabat
├── config/
│   └── settings.json       # Parametrlər
├── results/                # Alət nəticə logları (git-ə göndərilmir)
├── reports/                # Birləşdirilmiş hesabatlar (git-ə göndərilmir)
└── README.md
```

---

## Yeni alət əlavə etmək

1. `modules/yeni_alet.py` faylı yaradın və `isle(hedef)` funksiyası yazın. Funksiya `calistir(izah, cmd, log_adi(hedef, "yeni_alet"))` ilə işə salmalıdır.
2. `main.py`-də modulu import edin.
3. `ALETLER` siyahısına alətin adını əlavə edin.
4. Uyğun menyunun (`web_menyu` və ya yeni `*_menyu`) `alt_menyu` siyahısına seçim əlavə edin.
5. `ANA` siyahısındakı alt seçimlərin mətn siyahısını yeniləyin.

---

## Hesabatlar

`REPORTS` bölməsində:
- **Son skanlar**: son 10 log faylı
- **Nəticəyə bax**: seçilmiş logun məzmunu
- **Hesabat ixracı**: bütün logları `reports/hesabat_tarix.txt` faylına birləşdirir

---

## Təhlükəsizlik və etik qaydalar

- Yalnız yazılı icazəniz olan sistemlərdə istifadə edin.
- Hydra və hər hansı brute-force əməliyyatı hesab bloklanmasına və sistem xəbərdarlığına səbəb ola bilər. Kiçik siyahılarla başlayın.
- Parollar və API tokenləri `Əmr:` sətrində görünə bilər. Ekran görüntüsü paylaşmadan əvvəl yoxlayın.
- `results/` və `reports/` hədəf məlumatı ehtiva edir. Onları heç vaxt açıq repozitoriyaya göndərməyin (`.gitignore`-da artıq var).
- Alətin özü exploit icra etmir, searchsploit yalnız yerli bazada axtarır. Tapılan exploitləri yalnız icazəli laboratoriyada yoxlayın.

---

## Məhdudiyyətlər

- Bütün alətlər Kali Linux-un paket adları ilə test olunub. Başqa paylanmalarda adlar və wordlist yolları fərqli ola bilər.
- Nikto, gobuster, ffuf, hydra və wafw00f faiz vermədiyi üçün progress bar yalnız hərəkət edir.
- Wordlist yolları (`/usr/share/wordlists/...`) Kali üçündür.

---

## Gələcək planlar

- Menyu siyahılarının təkrarını aradan qaldırmaq (hər alət adını bir yerdə saxlamaq)
- Hesabat üçün HTML çıxışı
- Nuclei modulunun geri qaytarılması (şablon əsaslı zəiflik skanı)
- masscan ilə geniş diapazon skanı

---

## Lisenziya

Şəxsi və təhsil məqsədli layihədir. Lisenziya seçimi müəllifin qərarıdır.

---

## Müəllif

**Emil** — by Emil Surxayev