# Elektron navbat tizimi (ENT)

Davlat xizmatlari markazi, bank yoki poliklinika kabi tashkilotlarda mijozlarni **elektron navbat** orqali qabul qilish veb-tizimi. Mijoz bo'lim va xizmatni tanlab navbat raqami oladi, operator mijozni chaqiradi va xizmat ko'rsatadi, administrator bo'limlar va xizmatlarni boshqaradi.

> «Loyihalarni boshqarish» fani laboratoriya ishlari uchun o'quv loyihasi.
> Muallif: Sirg‘abayeva Guljamal, Masofaviy KIDT-236 guruhi.

## Maqsad

Hozir mijozlar jonli navbatda turadi, kim qaysi xizmat uchun kelgani va qancha kutgani hisobga olinmaydi. ENT navbatni markazlashtiradi: har bir mijoz raqamli chipta oladi, tablo va ovozli chaqiruv orqali o'z navbatini biladi, rahbariyat esa kutish vaqti statistikasini ko'radi.

## Asosiy funksiyalar (MVP)

- Bo'lim va xizmatni tanlab navbat raqamini olish (masalan, `A-015`)
- Operator paneli: keyingi mijozni chaqirish, xizmatni yakunlash, mijozni boshqa oynaga yo'naltirish
- Navbat tablosi (zal ekrani)
- Administrator: bo'limlar, xizmatlar, operatorlar va oynalarni boshqarish
- Kunlik hisobot: xizmat ko'rsatilgan mijozlar soni, o'rtacha kutish vaqti

## O'rnatish

```bash
git clone https://github.com/Guljamol2027/elektron-navbat-tizimi.git
cd elektron-navbat-tizimi
python -m venv .venv
.venv\Scripts\activate        # Linux/macOS: source .venv/bin/activate
pip install -r requirements-dev.txt
```

## Foydalanish

```bash
python -m pytest -q           # testlarni ishga tushirish
```

## Hujjatlar

- [Loyiha xartiyasi](docs/project-charter.md)
- [Sprint 1 rejasi](https://github.com/Guljamol2027/elektron-navbat-tizimi/milestone/1)

## Jamoa

| Rol | Ism |
|---|---|
| Loyiha rahbari, dasturchi | Sirg‘abayeva Guljamal |
| Fan o'qituvchisi | Shixnazar Xusainov |

## Litsenziya

O'quv maqsadida, MIT litsenziyasi shartlari asosida.
# Elektron navbat tizimi (ENT)

Davlat xizmatlari markazi, bank yoki poliklinika kabi tashkilotlarda mijozlarni **elektron navbat** orqali qabul qilish veb-tizimi. Mijoz bo'lim va xizmatni tanlab navbat raqami oladi, operator mijozni chaqiradi va xizmat ko'rsatadi, administrator bo'limlar va xizmatlarni boshqaradi.

> «Loyihalarni boshqarish» fani laboratoriya ishlari uchun o'quv loyihasi.
> Muallif: Sirg‘abayeva Guljamal, Masofaviy KIDT-236 guruhi.

## Maqsad

Hozir mijozlar jonli navbatda turadi, kim qaysi xizmat uchun kelgani va qancha kutgani hisobga olinmaydi. ENT navbatni markazlashtiradi: har bir mijoz raqamli chipta oladi, tablo va ovozli chaqiruv orqali o'z navbatini biladi, rahbariyat esa kutish vaqti statistikasini ko'radi.

## Asosiy funksiyalar (MVP)

- Bo'lim va xizmatni tanlab navbat raqamini olish (masalan, `A-015`)
- Operator paneli: keyingi mijozni chaqirish, xizmatni yakunlash, mijozni boshqa oynaga yo'naltirish
- Navbat tablosi (zal ekrani)
- Administrator: bo'limlar, xizmatlar, operatorlar va oynalarni boshqarish
- Kunlik hisobot: xizmat ko'rsatilgan mijozlar soni, o'rtacha kutish vaqti

## O'rnatish

```bash
git clone https://github.com/Guljamol2027/elektron-navbat-tizimi.git
cd elektron-navbat-tizimi
python -m venv .venv
.venv\Scripts\activate        # Linux/macOS: source .venv/bin/activate
pip install -r requirements-dev.txt
```

## Foydalanish

```bash
python -m pytest -q           # testlarni ishga tushirish
```

## Hujjatlar

- [Loyiha xartiyasi](docs/project-charter.md)

## Jamoa

| Rol | Ism |
|---|---|
| Loyiha rahbari, dasturchi | Sirg‘abayeva Guljamal |
| Fan o'qituvchisi | Shixnazar Xusainov |

## Litsenziya

O'quv maqsadida, MIT litsenziyasi shartlari asosida.
# elektron-navbat-tizimi
Elektron navbat tizimi: bo'limlar, xizmatlar, navbat raqamlari va mijozlarga xizmat ko'rsatish (Loyihalarni boshqarish fani laboratoriya ishlari)
