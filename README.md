# SAST praktikası · Kitabxana rezervasiyası

Kitabxananın iki Python funksiyasını yoxlayacaqsan. Birincisi oxucunun yazdığı ada görə kitab axtarır. İkincisi kitabın təhvil alınması üçün məxfi kod yaradır və rezervasiyanı jurnala yazır. Kodu təqdim edən şəxs kitabı götürə bildiyi üçün bu kod məxfi qalmalıdır.

**Təhvil veriləcək iş:** Öz reponda işləyən Semgrep workflow-u, üç tapıntının düzəlişi və əvvəlki və sonrakı skanlara keçidləri olan bir pull request (PR). Bütün işi GitHub-da brauzerdən yerinə yetirə bilərsən.

## 1. Skanı öz repona qoş

1. Müəllimin repositarisində **Use this template → Create a new repository** seç. Reponu öz hesabında yarat.
2. Öz reponda `ci/sast.yml` faylını aç və **Copy raw file** ilə məzmununu köçür.
3. Reponun **Code** səhifəsində **Add file → Create new file** seç. Faylın adını tam olaraq `.github/workflows/sast.yml` yaz. Köçürdüyün YAML mətnini yerləşdir və `main` budağına commit et. Skanı aktiv edən dəyişiklik budur.
4. **Actions → SAST → son run → Semgrep → Semgrep scan** aç. **3 findings** gözlənilir. Bu addımın qırmızı olması dərsin başlanğıc nəticəsidir. Funksional testlərin nəticəsinə də bax.
5. Run səhifəsinin **Artifacts** hissəsindən `sast-report` hesabatını endirə bilərsən. Hər tapıntının qayda adı, faylı və sətir nömrəsi skanın mətn çıxışında da görünür.

Skan üçün Semgrep hesabı və token tələb olunmur. Workflow görünmürsə, öz reponda faylın məhz `.github/workflows/sast.yml` yolunda və GitHub Actions-ın aktiv olduğunu yoxla. Fayl əsas budaqdadırsa, **Actions → SAST → Run workflow** ilə skanı əl ilə də başlada bilərsən.

## 2. Hər tapıntını kodla əsaslandır

`app/books.py` və `app/reservations.py` fayllarını aç. İlk skanın keçidini saxla. Hər tapıntı üçün üç suala cavab yaz.

| Sual | Cavabda nə göstərilməlidir? |
| --- | --- |
| Semgrep haranı işarələdi? | Rule ID, fayl və sətir. |
| Niyə risk var? | Taint qaydasında source, sink və həssas arqument. Struktur qaydasında təhlükəli API və onun bu funksiyadakı məqsədi. |
| Kod necə dəyişməlidir? | Kök səbəbi aradan qaldıran dəyişiklik və funksiyanın saxlamalı olduğu davranış. |

**Sinif sualı:** Ad eyni funksiyanın daxilində həm SQL mətnində, həm də ayrıca parametr kimi istifadə oluna bilər. Skaner üçün hansı arqumentin izlənməsi vacibdir?

## 3. Kodu düzəlt və yenidən skan et

Öz reponda `fix/sast-findings` budağı yarat. Hər düzəlişi ayrıca commit et və nəticəni **Actions** bölməsində izlə. Sonra bu budaqdan öz `main` budağına PR aç. Yalnız `app/` daxilindəki tətbiq kodunu dəyiş. Qiymətləndirmə üçün eyni qaydalarla və eyni testlərlə nəticəni müqayisə edəcəyik.

Düzəlişdən sonra kitab axtarışı eyni ada uyğun bütün ID-ləri sıralı qaytarmalı, kənar boşluqları silməli və boş sorğuda boş siyahı verməlidir. Rezervasiya oxucuya 32 simvolluq kiçik hərfli hex kod qaytarmalı, jurnal isə kitabın ID-sinə görə rezervasiyanı tapmağa imkan verməlidir.

PR təsvirinə ilk və son skanın keçidlərini qoy. Hər tapıntı üçün nəyi dəyişdiyini bir cümlə ilə izah et. **Bitmə meyarı:** dörd funksional test keçir, eyni üç qayda iki Python faylını skan edir və nəticə sıfır tapıntı olur.

## Eyni skanı lokal işlətmək

Windows-da WSL/Ubuntu və ya Linux terminalında reponun kökündən aşağıdakı əmrləri icra et. GitHub üzərindən işləyirsənsə bu mərhələ seçimlidir.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -v
semgrep scan --config semgrep.yml --strict --error --metrics=off --sarif-output=sast.sarif app/
```

`--config` bu repodakı üç dərs qaydasını seçir. `--error` tapıntı olduqda çıxış kodunu 1 edir. Uğurlu, tapıntısız skan 0 qaytarır. Quraşdırma və ya qayda xətası görsən, həmin addımın log-unu oxu. Tapıntı sayını yalnız uğurla tamamlanmış skanın nəticəsindən götür.
