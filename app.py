"""ENT: navbat raqamlarini tekshirish va yaratish funksiyalari (5-laboratoriya)."""
import re

MAX_RAQAM = 999
_NAMUNA = re.compile(r"^[A-Z]-\d{3}$")


def valid_ticket(raqam):
    """Navbat raqami 'A-015' ko'rinishida: katta lotin harfi, chiziqcha, 001..999."""
    if not isinstance(raqam, str) or not _NAMUNA.match(raqam):
        return False
    return 1 <= int(raqam[2:]) <= MAX_RAQAM


def next_ticket(bolim, oxirgi):
    """Bo'lim harfi va oxirgi berilgan tartib raqamidan keyingi chipta raqami."""
    if not (isinstance(bolim, str) and len(bolim) == 1 and "A" <= bolim <= "Z"):
        raise ValueError(f"Noto'g'ri bo'lim harfi: {bolim!r}")
    if not isinstance(oxirgi, int) or isinstance(oxirgi, bool) or oxirgi < 0:
        raise ValueError(f"Noto'g'ri tartib raqami: {oxirgi!r}")
    if oxirgi >= MAX_RAQAM:
        raise OverflowError("Bugungi navbat to'ldi")
    return f"{bolim}-{oxirgi + 1:03d}"


def oldindagilar(navbat, raqam):
    """Navbatda berilgan raqamdan oldin turgan mijozlar soni (raqam yo'q bo'lsa ValueError)."""
    if raqam not in navbat:
        raise ValueError(f"{raqam} navbatda yo'q")
    return navbat.index(raqam)
