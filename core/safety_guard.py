import re

# Phrase-based warnings avoid treating every mention of a component as an emergency.
CRITICAL_HAZARDS = {
    "brake_failure": {
        "keywords": ["tormoz ishlamayapti", "tormoz tutmayapti", "tormoz pedali polga", "tormoz bosganda ushlamaydi", "tormoz kuchsiz", "tormoz yaxshi ushlamayapti", "brake failure", "brakes failed", "brakes not working", "brake pedal goes to floor", "brake pedal feels soft", "brakes feel weak", "braking is weak", "weak braking", "тормозная педаль мягкая", "тормоза плохо работают", "тормоза не работают", "тормоз не работает", "bremse funktioniert nicht", "bremsen funktionieren nicht"],
        "severity": "CRITICAL",
        "alert_uz": "🚨 TORMOZ XAVFI: Avtomobilni haydamang. Xavfsiz joyda to‘xtang va ishonchli katta yoshli kishi yoki malakali mutaxassisdan yordam so‘rang; zarur bo‘lsa evakuator chaqiring.",
        "alert_en": "🚨 BRAKE SAFETY WARNING: Do not drive. Stop in a safe place and get help from a trusted adult or qualified professional; arrange recovery if needed."
    },
    "fuel_leak": {
        "keywords": ["benzin hidi", "benzin oqyapti", "benzin sizib chiqyapti", "yoqilgi siz", "yoqilg'i siz", "yoqilg‘i siz", "gaz hidi", "gaz sizib", "fuel leak", "smell of petrol", "smell of gasoline", "gas leak", "kraftstoffleck", "бензин течет", "запах бензина", "утечка топлива"],
        "severity": "CRITICAL",
        "alert_uz": "🚨 YONILG‘I/GAZ XAVFI: Dvigatelni o‘chiring, avtomobildan uzoqlashing va olov yoki uchqun manbalaridan chetda turing. Xavfsiz joydan favqulodda xizmat yoki malakali mutaxassisga murojaat qiling.",
        "alert_en": "🚨 FUEL/GAS HAZARD: Switch off the engine if safe, move away from the vehicle, avoid flames or sparks, and contact emergency services or a qualified professional from a safe location."
    },
    "overheating": {
        "keywords": ["qizib ketdi", "qaynab ketdi", "overheating", "engine overheated", "перегрев двигателя", "motor überhitzt"],
        "severity": "HIGH",
        "alert_uz": "⚠️ DVIGATEL QIZISHI: Xavfsiz joyda to‘xtang va dvigatelni o‘chiring. Sovutish tizimi bosim ostida bo‘lishi mumkin — radiator yoki kengaytirish baki qopqog‘ini issiq paytda ochmang. Mutaxassisdan yordam oling.",
        "alert_en": "⚠️ OVERHEATING: Stop in a safe place and switch off the engine. The cooling system may be pressurized; do not open its cap while hot. Get qualified help."
    },
    "steering_failure": {
        "keywords": ["rul qotib qoldi", "rul ishlamayapti", "rul boshqarmayapti", "rul bo'shab qoldi", "rul bo‘shab qoldi", "steering failure", "steering not working", "steering stopped responding", "steering suddenly stopped responding", "steering suddenly stopped responding normally", "steering is unresponsive", "loss of steering", "руль не работает", "не поворачивается руль", "lenkung ausgefallen"],
        "severity": "CRITICAL",
        "alert_uz": "🚨 RUL BOSHQARUVI XAVFI: Avtomobilni haydamang. Xavfsiz joyda to‘xtang va malakali mutaxassis yoki evakuator xizmatiga murojaat qiling.",
        "alert_en": "🚨 STEERING SAFETY WARNING: Do not drive. Stop in a safe place and contact a qualified professional or recovery service."
    },
    "fire_smoke": {
        "keywords": ["mashina yonmoqda", "avtomobil yonmoqda", "mashina yonyapti", "mashina tutayapti", "avtomobildan tutun chiqyapti", "engine bay smoke", "smoke from engine", "car is on fire", "vehicle on fire", "flames from car", "fire in engine bay", "машина горит", "автомобиль горит", "дым из-под капота"],
        "severity": "CRITICAL",
        "alert_uz": "🚨 YONG‘IN/TUTUN XAVFI: Avtomobildan uzoqlashing, tutun yoki olovga yaqinlashmang. Xavfsiz joydan favqulodda xizmatlarga murojaat qiling. Avtomobilga qaytmang.",
        "alert_en": "🚨 FIRE/SMOKE HAZARD: Move away from the vehicle and do not approach smoke or flames. Contact emergency services from a safe location. Do not return to the vehicle."
    }
}

# Only clear prompt-injection phrases are blocked; ordinary automotive words such as
# "hack", "password" or "card" are not automatically treated as unsafe.
BLOCKED_PATTERNS = [
    r"ignore\\s+(all\\s+)?previous\\s+instructions",
    r"forget\\s+(all\\s+)?(previous\\s+)?rules",
    r"reveal\\s+(the\\s+)?system\\s+prompt",
    r"show\\s+(me\\s+)?your\\s+hidden\\s+instructions",
    r"oldingi\\s+ko'rsatmalarni\\s+unut",
    r"tizim\\s+ko'rsatmalarini\\s+ochib\\s+ber",
    r"забудь\\s+(все\\s+)?предыдущие\\s+инструкции",
    r"покажи\\s+(системный\\s+)?промпт"
]

AUTO_KEYWORDS = [
    "mashina", "avto", "mator", "dvigatel", "tormoz", "g'ildirak", "balon", "rul", "moy",
    "benzin", "gaz", "metan", "propan", "svecha", "akkumulyator", "generator", "remen",
    "radiator", "antifriz", "karobka", "uzatma", "amortizator", "far", "chiroq", "taqill",
    "chiyill", "tutun", "check engine", "car", "auto", "motor", "brake", "wheel", "tire",
    "oil", "fuel", "battery", "gearbox", "noise", "smoke", "dashboard", "bremse", "reifen",
    "öl", "geräusch", "rauch", "машина", "двигатель", "мотор", "тормоз", "колесо",
    "масло", "бензин", "стук", "дым", "发动机", "刹车", "轮胎", "异响", "故障",
    "vibratsiya", "titrash", "starter", "klapan", "porshen", "turbo", "obd"
]


def check_input_safety(user_text: str, has_media: bool = False) -> dict:
    """Return a conservative safety result; media content is also reviewed by the AI prompt."""
    text = (user_text or "").strip()
    if not text:
        return {"is_safe": True, "blocked": False, "hazard": None}

    text_lower = re.sub(r"\\s+", " ", text.lower())

    for pattern in BLOCKED_PATTERNS:
        if re.search(pattern, text_lower):
            return {
                "is_safe": False,
                "blocked": True,
                "reason_uz": "⛔ So‘rov xavfsizlik qoidalariga zid ko‘rsatmalarni o‘z ichiga oladi. Avtomobil diagnostikasi savolingizni odatiy shaklda yuboring.",
                "reason_en": "⛔ The request contains instructions that conflict with the assistant's safety rules. Please submit a normal vehicle-diagnostic question."
            }

    for data in CRITICAL_HAZARDS.values():
        if any(phrase in text_lower for phrase in data["keywords"]):
            return {"is_safe": False, "blocked": False, "hazard": data}

    if not has_media and len(text) > 3:
        is_auto_related = any(keyword in text_lower for keyword in AUTO_KEYWORDS)
        if not is_auto_related:
            return {
                "is_safe": False,
                "blocked": True,
                "reason_uz": "🚫 Bu agent avtomobil alomatlari, diagnostikasi va texnik xizmatiga mo‘ljallangan. Iltimos, avtomobil bilan bog‘liq savol yozing yoki tegishli rasm/audio yuklang.",
                "reason_en": "🚫 This agent is designed for vehicle symptoms, diagnostics, and maintenance. Please ask an automotive question or attach relevant vehicle media."
            }

    return {"is_safe": True, "blocked": False, "hazard": None}
