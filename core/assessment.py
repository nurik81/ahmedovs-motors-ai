"""Fixed, safety-aware knowledge check for the workshop learning academy."""

FINAL_EXAM = (
    {"id":"q1","topic":"Avtomobil asoslari","question":"Avtomobilni ko‘tarish yoki tagiga kirishdan oldin eng to‘g‘ri yondashuv qaysi?","options":("Faqat domkratga tayanish","Faqat tekis joy va mos tayanchlardan foydalanib, ustoz ko‘rsatmasiga amal qilish","Dvigatelni yuqori aylanishda ishlatish","Shinalarni yechmasdan tagiga kirish"),"answer":1,"explanation":"Avtomobilni ko‘tarish bilan bog‘liq ishlar faqat mos tayanchlar, xavfsiz sharoit va malakali ustoz nazoratida bajariladi."},
    {"id":"q2","topic":"Dvigatel","question":"Dvigatel notekis ishlayotganini ko‘rsangiz, birinchi navbatda nima qilish kerak?","options":("Sababni taxmin qilib, qismlarni almashtirish","Belgilarni, qachon paydo bo‘lishini va ogohlantirish chiroqlarini qayd etish","Dvigatelni uzoq vaqt zo‘riqtirish","Har qanday simni uzib ko‘rish"),"answer":1,"explanation":"Tizimli diagnostika kuzatuv va aniq qaydlardan boshlanadi; taxmin asosida qismlarni almashtirish to‘g‘ri emas."},
    {"id":"q3","topic":"Elektr tizimi","question":"Akkumulyator belgisi panelda yonib qolsa, bu nimani anglatishi mumkin?","options":("Zaryadlash tizimida muammo bo‘lishi mumkin","Shina bosimi albatta past","Sovutish suyuqligi yangi","Tormoz kolodkalari albatta yeyilgan"),"answer":0,"explanation":"Bu zaryadlash tizimi bilan bog‘liq muammoni ko‘rsatishi mumkin, ammo aniq sabab tekshiruv bilan tasdiqlanadi."},
    {"id":"q4","topic":"Tormoz va rul","question":"Tormoz pedali odatdagidan boshqacha sezilsa, qanday yo‘l tutish xavfsizroq?","options":("Haydashni davom ettirib, keyinroq ko‘rish","Tezlikni oshirib sinash","Xavfsiz joyda to‘xtash va malakali mutaxassisdan yordam olish","Faqat panelni suratga olish"),"answer":2,"explanation":"Tormozdagi o‘zgarish xavfsizlikka bevosita ta’sir qilishi mumkin. Avtomobilni ishlatishni davom ettirmasdan mutaxassisga murojaat qilish kerak."},
    {"id":"q5","topic":"Transmissiya","question":"Uzatma almashganda yangi tovush paydo bo‘lsa, qaysi ma’lumot foydali?","options":("Faqat avtomobil rangi","Tovush qachon, qaysi uzatmada va qanday sharoitda paydo bo‘lishi","Haydovchining sevimli markasi","Radio ovozining balandligi"),"answer":1,"explanation":"Alomatning paydo bo‘lish sharoitini qayd etish ehtimoliy sabablarni farqlashga yordam beradi."},
    {"id":"q6","topic":"Sovutish tizimi","question":"Harorat ko‘rsatkichi xavfli darajaga ko‘tarilsa, nima qilish kerak?","options":("Harakatni davom ettirish","Dvigatelni zo‘riqtirish","Xavfsiz joyda to‘xtash, dvigatelni sovitish uchun xavfsiz masofada kutish va yordam so‘rash","Issiq tizim qopqog‘ini darhol ochish"),"answer":2,"explanation":"Qizib ketish jiddiy xavf tug‘dirishi mumkin. Xavfsiz joyda to‘xtang; issiq sovutish tizimini ochmang va mutaxassis yordamiga murojaat qiling."},
    {"id":"q7","topic":"Diagnostik fikrlash","question":"Yaxshi diagnostik xulosa nimaga asoslanishi kerak?","options":("Bitta taxminga","Tekshirilgan dalillar, alomatlar va noaniqliklarni aniq ajratishga","Internetdagi tasodifiy izohga","Faqat avtomobil yoshiga"),"answer":1,"explanation":"Dalil va taxminni ajratish, noaniqlikni tan olish hamda tekshiruvni mutaxassis bilan tasdiqlash muhim."},
    {"id":"q8","topic":"Shinalar va yurish qismi","question":"Shinada notekis yeyilish kuzatilsa, qaysi yondashuv ma’qul?","options":("Buni e’tiborsiz qoldirish","Faqat shina rangini tekshirish","Yeyilish ko‘rinishini qayd etib, shina va yurish qismini mutaxassisga tekshirtirish","Shinani qo‘l bilan kesib ko‘rish"),"answer":2,"explanation":"Notekis yeyilish turli sabablar bilan bog‘liq bo‘lishi mumkin; xavfsiz ko‘rik va mutaxassis bahosi zarur."},
    {"id":"q9","topic":"Ustaxona xavfsizligi","question":"Yoqilg‘i hidi yoki sizish gumoni sezilsa, eng xavfsiz qaror qaysi?","options":("Ochiq olov bilan tekshirish","Elektr jihozlarini yoqib ko‘rish","Manbani o‘zingiz ajratishga urinish","Avtomobildan uzoqlashib, olov va uchqundan saqlanish hamda yordam chaqirish"),"answer":3,"explanation":"Yoqilg‘i sizishi yong‘in xavfini keltirishi mumkin. Manbani izlamang; xavfsiz masofaga chiqing va tegishli yordamni chaqiring."},
    {"id":"q10","topic":"Muloqot va hisobot","question":"Ustaxonaga topshiriladigan foydali dastlabki qaydda nimalar bo‘lishi kerak?","options":("Faqat taxminiy ta’mirlash narxi","Avtomobil ma’lumoti, alomatlar, paydo bo‘lish sharoiti va bajarilgan kuzatuvlar","Tasdiqlanmagan nosozlik kodi","Faqat avtomobil fotosurati"),"answer":1,"explanation":"Aniq avtomobil ma’lumoti va kuzatilgan alomatlar mutaxassisga tekshiruvni to‘g‘ri rejalashtirishga yordam beradi."},
)


def grade_final_exam(answers, questions=FINAL_EXAM, pass_percent=70):
    """Grade one selected zero-based option per question; reject malformed submissions."""
    if not isinstance(answers, (list, tuple)) or len(answers) != len(questions):
        raise ValueError("A complete answer is required for every question.")
    if isinstance(pass_percent, bool) or not isinstance(pass_percent, int) or not 1 <= pass_percent <= 100:
        raise ValueError("Invalid pass threshold.")
    topic_stats = {}
    correct = 0
    details = []
    for question, selected in zip(questions, answers):
        if isinstance(selected, bool) or not isinstance(selected, int) or not 0 <= selected < len(question["options"]):
            raise ValueError("Each answer must be a valid option index.")
        is_correct = selected == question["answer"]
        correct += int(is_correct)
        stats = topic_stats.setdefault(question["topic"], {"correct": 0, "total": 0})
        stats["total"] += 1
        stats["correct"] += int(is_correct)
        details.append({
            "question_id": question["id"],
            "topic": question["topic"],
            "selected": selected,
            "correct": question["answer"],
            "is_correct": is_correct,
            "explanation": question["explanation"],
        })
    total = len(questions)
    percent = round(100 * correct / total) if total else 0
    return {
        "correct": correct,
        "total": total,
        "percent": percent,
        "passed": percent >= pass_percent,
        "topic_stats": topic_stats,
        "details": details,
    }
