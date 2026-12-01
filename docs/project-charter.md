# Loyiha xartiyasi — Elektron navbat tizimi (ENT)

| Band | Mazmuni |
|---|---|
| Loyiha nomi | Elektron navbat tizimi (ENT) |
| Loyiha rahbari | Sirg‘abayeva Guljamal |
| Buyurtmachi (homiy) | Xizmat ko'rsatish markazi rahbariyati |
| Boshlanish sanasi | 01.12.2026 |
| Davomiyligi | 4 hafta |
| Repozitoriya | https://github.com/Guljamol2027/elektron-navbat-tizimi |

## 1. Muammo

Mijozlar jonli navbatda turadi; kim qaysi xizmat uchun kelgani, qancha kutgani va qaysi operator xizmat ko'rsatgani qayd etilmaydi. Natijada navbatda tortishuvlar bo'ladi, ba'zi oynalar bo'sh turadi, rahbariyat esa xizmat sifatini o'lchay olmaydi.

## 2. Maqsad

4 hafta ichida mijoz, operator va administrator rollari uchun ishlaydigan MVP yaratish: navbat raqamini olish, operator tomonidan chaqirish va xizmatni yakunlash, kunlik hisobot.

## 3. Asosiy natijalar (deliverables)

1. Navbat olish sahifasi (bo'lim → xizmat → chipta)
2. Operator paneli va zal tablosi
3. Administrator paneli (bo'lim, xizmat, oyna, operator)
4. Kunlik hisobot
5. README, xartiya, testlar va GitHub repozitoriyasi

## 4. Qamrov (scope)

**Kiradi:** tizimga kirish (operator va admin), navbat raqamini berish, chaqirish/yakunlash/yo'naltirish, tablo, bo'lim va xizmatlar ma'lumotnomasi, kunlik hisobot.

**Kirmaydi (out of scope):** mobil ilova, SMS va Telegram xabarnomalari, onlayn oldindan yozilish, chipta printeri bilan integratsiya, to'lov qabul qilish.

## 5. Manfaatdor tomonlar

| Manfaatdor tomon | Manfaati | Ta'siri |
|---|---|---|
| Mijoz | Kutish vaqtini bilish, adolatli navbat | O'rta |
| Operator | Mijozni tez chaqirish, ish yuklamasini ko'rish | Yuqori |
| Administrator | Bo'lim va xizmatlarni oson sozlash | Yuqori |
| Markaz rahbariyati | Xizmat sifati va kutish statistikasi | Yuqori |
| IT bo'limi | Tizimni joriy qilish va qo'llab-quvvatlash | O'rta |

## 6. Muvaffaqiyat mezonlari (KPI)

1. 20 ta sinov mijoz 1 daqiqadan kam vaqtda navbat raqamini oladi.
2. Operator keyingi mijozni bitta tugma bilan chaqiradi; tablo 3 soniya ichida yangilanadi.
3. Kunlik hisobotda o'rtacha kutish vaqti va xizmat ko'rsatilgan mijozlar soni to'g'ri chiqadi.
4. Avtomatik testlar 100% o'tadi (CI yashil holatda).

## 7. Bosqichlar (milestone)

| Hafta | Bosqich | Natija |
|---|---|---|
| 1 | Talablar va xartiya | Xartiya, user story'lar, backlog |
| 2 | Interfeys | Navbat olish sahifasi, tablo maketi |
| 3 | Backend | Navbat logikasi, operator va admin paneli |
| 4 | Test va namoyish | Testlar, CI, taqdimot |

## 8. Xatarlar va cheklovlar

- Talablarning o'zgarishi (yangi xizmat turlari qo'shilishi) — har sprint oxirida backlog qayta ko'rib chiqiladi.
- Bitta ishlab chiquvchi — vazifalar ustuvorlik bo'yicha tartiblanadi, MVP dan ortiq funksiyalar keyinga qoldiriladi.
- Cheklov: byudjet yo'q, faqat bepul vositalar (GitHub, Python).

## 9. Boshlang'ich vazifalar (GitHub Issues)

- [#1 Navbat raqamini olish sahifasi](https://github.com/Guljamol2027/elektron-navbat-tizimi/issues/1)
- [#2 Operator paneli: mijozni chaqirish](https://github.com/Guljamol2027/elektron-navbat-tizimi/issues/2)
- [#3 Zal tablosi](https://github.com/Guljamol2027/elektron-navbat-tizimi/issues/3)
- [#4 Bo'lim va xizmatlarni boshqarish](https://github.com/Guljamol2027/elektron-navbat-tizimi/issues/4)
- [#5 Kunlik hisobot](https://github.com/Guljamol2027/elektron-navbat-tizimi/issues/5)
