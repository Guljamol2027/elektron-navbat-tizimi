# US-01: Navbat raqamini olish — spetsifikatsiya

**Issue:** #6 · **Sprint:** Sprint 1 · **Story point:** 5 · **Ustuvorlik:** Yuqori

## User story

Mijoz sifatida bo'lim va xizmatni tanlab elektron navbat raqamini olmoqchiman, toki jonli navbatda turmasdan o'z navbatimni kutsam.

## Ekran oqimi

1. Bosh sahifa — bo'limlar ro'yxati (masalan: A — Pasport stoli, B — Kommunal to'lovlar, C — Nafaqa bo'limi).
2. Bo'lim tanlanganda — shu bo'lim xizmatlari ro'yxati.
3. Xizmat tanlanganda — chipta: navbat raqami, bo'lim, xizmat, sana va vaqt, oldindagi mijozlar soni.

## Raqam berish qoidasi

- Format: `<bo'lim harfi>-<3 xonali tartib raqami>`, masalan `A-015`.
- Tartib raqami har kuni soat 00:00 da 1 dan boshlanadi.
- Bir bo'limda bir kunda raqam takrorlanmaydi.

## Qabul mezonlari

- [ ] Bo'limlar va xizmatlar ro'yxati ko'rinadi
- [ ] Raqam bo'lim harfi va tartib raqamidan iborat (A-015)
- [ ] Bir kunda raqamlar takrorlanmaydi
