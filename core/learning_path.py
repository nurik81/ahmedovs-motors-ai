"""Structured, safety-aware learning path for the workshop academy."""

CURRICULUM = (
    {
        "id": "vehicle_basics",
        "title": "Avtomobil tuzilishi va xavfsizlik",
        "level": "Boshlang‘ich",
        "objective": "Asosiy tizimlarni tanish va xavfli vaziyatda ishni to‘xtatish kerakligini bilish.",
        "topics": ("Dvigatel, transmissiya, tormoz, rul va osma tizimlarining vazifasi", "Asbob-uskunalar xavfsizligi va ustoz nazorati"),
    },
    {
        "id": "engine",
        "title": "Dvigatel asoslari",
        "level": "Boshlang‘ich",
        "objective": "Dvigatel ishlashidagi odatiy belgilarni farqlash.",
        "topics": ("Ishga tushish, notekis ishlash va noodatiy tovushlar", "Sovuq va qizigan dvigatel belgilarini qayd etish"),
    },
    {
        "id": "electrical",
        "title": "Elektr tizimi",
        "level": "Boshlang‘ich",
        "objective": "Elektr tizimidagi alomatlarni xavfsiz kuzatish va to‘g‘ri tavsiflash.",
        "topics": ("Akkumulyator, starter va generator vazifalari", "Ogohlantirish chiroqlari va elektr xavfsizligi"),
    },
    {
        "id": "brakes_steering",
        "title": "Tormoz va rul boshqaruvi",
        "level": "O‘rta",
        "objective": "Xavfsizlikka bevosita ta’sir qiladigan belgilarni aniqlash.",
        "topics": ("Tormoz yoki ruldagi o‘zgarishlarni tanish", "Xavf gumonida avtomobilni ishlatmaslik va mutaxassisga murojaat qilish"),
    },
    {
        "id": "transmission",
        "title": "Transmissiya va yurish qismi",
        "level": "O‘rta",
        "objective": "Harakat, uzatma va osma bilan bog‘liq simptomlarni taqqoslash.",
        "topics": ("Uzatma almashishdagi o‘zgarishlar", "Tebranish, taqillash va shina yeyilishini qayd etish"),
    },
    {
        "id": "cooling",
        "title": "Sovutish va moylash tizimlari",
        "level": "O‘rta",
        "objective": "Harorat va suyuqlik bilan bog‘liq ogohlantirishlarni tushunish.",
        "topics": ("Harorat ko‘rsatkichi va suyuqlik sizishi belgilari", "Qizib ketish gumonida xavfsiz to‘xtash va yordam chaqirish"),
    },
    {
        "id": "diagnostic_reasoning",
        "title": "Tizimli diagnostik fikrlash",
        "level": "Ilg‘or",
        "objective": "Alomat, dalil va ehtimoliy sababni bir-biridan ajratish.",
        "topics": ("Bir nechta ehtimoliy sababni dalil bilan solishtirish", "Ustoz bilan natijani tekshirish va xulosani hujjatlashtirish"),
    },
)


def get_learning_progress(completed_ids):
    """Return safe, deterministic progress for known curriculum modules only."""
    if not isinstance(completed_ids, (list, tuple, set, frozenset)):
        completed_ids = ()
    valid_ids = {item["id"] for item in CURRICULUM}
    completed = set(completed_ids) & valid_ids
    total = len(CURRICULUM)
    count = len(completed)
    next_module = next((item for item in CURRICULUM if item["id"] not in completed), None)
    return {
        "completed": count,
        "total": total,
        "percent": round(100 * count / total) if total else 0,
        "next_module": next_module,
    }


SIMULATOR_TOPIC_MODULES = {
    "Dvigatel": "engine",
    "Elektr tizimi": "electrical",
    "Tormoz tizimi": "brakes_steering",
    "Transmissiya": "transmission",
    "Osma va rul boshqaruvi": "brakes_steering",
    "Sovutish tizimi": "cooling",
    "Aralash diagnostika": "diagnostic_reasoning",
}


def get_simulator_recommendation(history):
    """Recommend a curriculum module from repeated incorrect simulator attempts."""
    if not isinstance(history, (list, tuple)):
        history = ()
    misses = {}
    for item in history:
        if not isinstance(item, dict) or item.get("correct") is not False:
            continue
        topic = item.get("topic")
        if topic in SIMULATOR_TOPIC_MODULES:
            misses[topic] = misses.get(topic, 0) + 1
    if not misses:
        return None
    topic = max(misses, key=lambda key: (misses[key], key))
    module_id = SIMULATOR_TOPIC_MODULES[topic]
    module = next((entry for entry in CURRICULUM if entry["id"] == module_id), None)
    if not module:
        return None
    return {"topic": topic, "misses": misses[topic], "module": module}
