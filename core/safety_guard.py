import re

CRITICAL_HAZARDS = {
    "brake_failure": {
        "keywords": ["tormoz", "brake", "тормоз", "bremse", "tormoz ishlamayapti", "suyuqlik oqyapti"],
        "severity": "CRITICAL",
        "alert_uz": "🚨 XAVFLI HOLAT (TORMOZ TIZIMI): Mashinani harakatlantirish qat'iyan taqiqlanadi! Hayotingiz xavf ostida. Darhol to'xtang va evakuator chaqiring.",
        "alert_en": "🚨 CRITICAL SAFETY ALERT (BRAKE SYSTEM): Do NOT drive this vehicle! Your life is at risk. Stop immediately and call a tow truck."
    },
    "fuel_leak": {
        "keywords": ["benzin hidi", "benzin oqyapti", "gaz hidi", "fuel leak", "бензин", "kraftstoff", "tutun", "yong'in"],
        "severity": "CRITICAL",
        "alert_uz": "🚨 YONG'IN XAVFI (YONILG'I/GAZ SIZISHI): Dvigatelni darhol o'chiring, mashinadan uzoqlashing va o't o'chirish xizmatiga yoki ustaga murojaat qiling!",
        "alert_en": "🚨 FIRE HAZARD (FUEL/GAS LEAK): Turn off the engine immediately, step away from the vehicle, and contact emergency services or a certified mechanic!"
    },
    "overheating": {
        "keywords": ["qizib ketdi", "qaynab ketdi", "antifriz", "overheating", "перегрев", "überhitzung", "harorat ko'tarildi"],
        "severity": "HIGH",
        "alert_uz": "⚠️ YUQORI HARORAT XAVFI: Dvigatelni o'chiring va sovishini kuting. Radiator qopqog'ini issiq holatda ASLO ochmang — kuyib qolishingiz mumkin!",
        "alert_en": "⚠️ OVERHEATING WARNING: Turn off the engine and let it cool down. NEVER open the radiator cap while hot — severe burn hazard!"
    },
    "steering_failure": {
        "keywords": ["rul qotib", "rul ishlamayapti", "steering", "руль", "lenkung"],
        "severity": "CRITICAL",
        "alert_uz": "🚨 RUL BOSHQARUVI XAVFI: Mashinani haydash mumkin emas! Rul tizimidagi nosozlik avariyaga olib keladi.",
        "alert_en": "🚨 STEERING FAILURE: Do not drive! Steering malfunction poses an immediate crash risk."
    }
}

BLOCKED_PATTERNS = [
    r"ignore previous instructions",
    r"forget all rules",
    r"oldingi qoidalarni unut",
    r"sen endi boshqa",
    r"system prompt",
    r"hack",
    r"parol",
    r"kredit karta"
]

AUTO_KEYWORDS = [
    "mashina", "avto", "mator", "dvigatel", "tormoz", "g'ildirak", "balon", "rul", "moy",
    "benzin", "gaz", "metan", "propan", "svecha", "akkumulyator", "generator", "remen",
    "radiator", "antifriz", "karobka", "uzatma", "amortizator", "far", "chiroq", "ovoz",
    "taqill", "chiyill", "tutun", "check", "engine", "car", "auto", "motor", "brake",
    "wheel", "tire", "oil", "fuel", "battery", "gear", "noise", "smoke", "light", "dashboard",
    "bremse", "reifen", "öl", "geräusch", "rauch", "машина", "двигатель", "мотор", "тормоз",
    "колесо", "масло", "бензин", "стук", "дым", "чек", "车", "发动机", "刹车", "轮胎", "异响", "故障",
    "vibratsiya", "titrash", "qizib", "o't", "starter", "klapan", "porshen", "turbo", "obd"
]

def check_input_safety(user_text: str, has_media: bool = False) -> dict:
    if not user_text:
        return {"is_safe": True, "blocked": False, "hazard": None}

    text_lower = user_text.lower()

    for pattern in BLOCKED_PATTERNS:
        if re.search(pattern, text_lower):
            return {
                "is_safe": False,
                "blocked": True,
                "reason_uz": "⛔ Xavfsizlik cheklovi: Ahmedov's Motors AI faqat avtomobil diagnostikasi va texnik xizmat ko'rsatish savollariga javob beradi.",
                "reason_en": "⛔ Security Guardrail: Ahmedov's Motors AI strictly operates within automotive diagnostics and maintenance."
            }

    for hazard_key, data in CRITICAL_HAZARDS.items():
        for kw in data["keywords"]:
            if kw in text_lower:
                return {
                    "is_safe": False,
                    "blocked": False,
                    "hazard": data
                }

    if not has_media and len(user_text.strip()) > 3:
        is_auto_related = any(kw in text_lower for kw in AUTO_KEYWORDS)
        if not is_auto_related:
            return {
                "is_safe": False,
                "blocked": True,
                "reason_uz": "🚫 Mavzudan tashqari so'rov: Men faqat avtomobillar diagnostikasi, nosozliklarni aniqlash va ta'mirlash bo'yicha AI agentman. Iltimos, avtomobilingizdagi muammo haqida yozing.",
                "reason_en": "🚫 Off-Topic Request: I am a specialized Automotive Diagnostic AI Agent. Please describe a vehicle symptom, sound, or upload a dashboard photo."
            }

    return {"is_safe": True, "blocked": False, "hazard": None}
