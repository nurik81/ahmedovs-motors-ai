import html
import re
import requests
import streamlit as st
from core.vehicle_catalog import VEHICLE_CATALOG, OTHER_OPTION, SELECT_OPTION, get_models, get_image_search_terms
from dotenv import load_dotenv
from core.safety_guard import check_input_safety
from core.agent_brain import (
    run_diagnostic_agent,
    generate_simulator_challenge,
    translate_ui_strings
)
from core.eco_calculator import calculate_impact
from core.report_maker import generate_workshop_pdf
from core.learning_path import CURRICULUM, get_learning_progress, get_simulator_recommendation
from core.assessment import FINAL_EXAM, grade_final_exam

load_dotenv()

st.set_page_config(
    page_title="Ahmedov's Motors AI | Diagnostics",
    page_icon="🏎️",
    layout="wide",
    initial_sidebar_state="expanded"
)

def detect_browser_language() -> str:
    lang_map = {
        "uz": "🇺🇿 O'zbekcha (Uzbek)",
        "en": "🇬🇧 English",
        "de": "🇩🇪 Deutsch (German)",
        "ru": "🇷🇺 Русский (Russian)",
        "tr": "🇹🇷 Türkçe (Turkish)",
        "zh": "🇨🇳 中文 (Chinese)",
        "ar": "🇸🇦 العربية (Arabic)",
        "ko": "🇰🇷 한국어 (Korean)",
        "ja": "🇯🇵 日本語 (Japanese)",
        "es": "🇪🇸 Español (Spanish)",
        "fr": "🇫🇷 Français (French)",
        "it": "🇮🇹 Italiano (Italian)",
        "pt": "🇵🇹 Português (Portuguese)",
        "hi": "🇮🇳 हिन्दी (Hindi)",
        "kk": "🇰🇿 Қазақша (Kazakh)"
    }
    try:
        headers = st.context.headers
        accept_lang = headers.get("Accept-Language", "")
        if accept_lang:
            candidates = []
            for item in accept_lang.split(","):
                parts = [part.strip() for part in item.split(";")]
                code = parts[0].split("-")[0].lower().strip()
                quality = 1.0
                for part in parts[1:]:
                    if part.startswith("q="):
                        try:
                            quality = float(part[2:])
                        except ValueError:
                            quality = 0.0
                if code in lang_map and quality > 0:
                    candidates.append((quality, lang_map[code]))
            if candidates:
                candidates.sort(key=lambda item: item[0], reverse=True)
                return candidates[0][1]
    except Exception:
        pass
    return "🇬🇧 English"
UI_STRINGS = {
    "🇺🇿 O'zbekcha (Uzbek)": {
        "hero_title": "Avtomobil muammosini ustaxonaga borishdan oldin tushunib oling.",
        "hero_subtitle": "Belgilarni yozing yoki panel rasmini / dvigatel ovozini yuklang. AI dastlabki izoh, xavfsizlik bo‘yicha yo‘l-yo‘riq, mashq ssenariylari va PDF hisobot tayyorlashga yordam beradi.",
        "feature_diag_title": "AI orqali belgilar tahlili",
        "feature_diag_desc": "Muammoni yozing yoki panel rasmi / dvigatel ovozini yuboring.",
        "feature_safety_title": "Xavfsizlik birinchi o‘rinda",
        "feature_safety_desc": "Xavf belgilarini ajratadi va mutaxassisga qachon murojaat qilishni eslatadi.",
        "feature_report_title": "Mashq va PDF hisobot",
        "feature_report_desc": "Ustaxona vaziyatlarini mashq qiling va dastlabki ma’lumot hisobotini yarating.",
        "hero_note": "Bu sertifikatlangan diagnostika qurilmasi emas. AI xulosasi xato bo‘lishi mumkin; nosozlikni malakali usta tasdiqlashi kerak.",
        "hud_title": "AI YORDAMIDA AVTOMOBIL BELGILARINI TAHLIL QILISH",
        "hud_sub": "Tahlil foydalanuvchi ma’lumot yuborgandan keyin boshlanadi",
        "off_topic": "🚫 Mavzudan tashqari so'rov: Men faqat avtomobillar diagnostikasi va ta'mirlash bo'yicha AI agentman. Iltimos, avtomobilingizdagi muammo haqida yozing.",
        "workflow": "⚡ Tahlil bosqichlari",
        "s1": "Multimodal Kiritish", "s2": "Xavfsizlik Filtri", "s3": "AI & Eko Tahlil", "s4": "Ustaxona Hisoboti",
        "t1": "🔍 AI Diagnostika", "t2": "🎓 Usta-Shogird Simulyatori", "t3": "📄 Ustaxona Hisoboti (PDF)",
        "audio_lbl": "🔊 Dvigatel ovozini yuklang (.mp3, .wav, .ogg)",
        "img_lbl": "📸 Paneldagi ogohlantiruvchi belgi yoki dvigatel rasmi",
        "sym_lbl": "Belgilarni yoki ovozni tasvirlang (ISTALGAN TILDA):",
        "sym_ph": "Masalan: Gaz berganda kapot ostidan taqillagan ovoz chiqyapti, Check Engine yonib turibdi...",
        "run_btn": "⚡ AI DIAGNOSTIKA VA AGENT TAHLILINI BOSHLASH",
        "k_risk": "⚠️ Xavf Darajasi va Xavfsizlik", "k_cost": "💲 Ta’mirlash narxi holati", "k_co2": "🌿 CO₂ o‘lchovi holati",
        "steps_hdr": "📋 Tavsiya Etiladigan Amaliy Qadamlar:",
        "veh_hdr": "🚘 AVTOMOBIL PROFILI", "car_lbl": "Marka va Model", "car_ph": "Masalan: Chevrolet Cobalt, BMW M5...",
        "yr_lbl": "Ishlab chiqarilgan yili", "eng_lbl": "Dvigatel turi", "mil_lbl": "Bosib o'tgan masofasi (km)"
    },
    "🇩🇪 Deutsch (German)": {
        "hero_title": "Verstehen Sie Fahrzeugprobleme, bevor Sie die Werkstatt aufsuchen.",
        "hero_subtitle": "Beschreiben Sie ein Symptom oder laden Sie ein Foto bzw. Motorgeräusch hoch. Erhalten Sie eine vorläufige KI-Erklärung, Sicherheitshinweise, Übungsfälle und einen PDF-Bericht.",
        "feature_diag_title": "KI-Symptomanalyse",
        "feature_diag_desc": "Problem beschreiben oder ein Foto der Warnleuchte bzw. ein Motorgeräusch hochladen.",
        "feature_safety_title": "Sicherheit zuerst",
        "feature_safety_desc": "Hebt Warnsignale hervor und weist darauf hin, wann Fachhilfe nötig ist.",
        "feature_report_title": "Training & PDF-Bericht",
        "feature_report_desc": "Werkstattfälle üben und einen vorläufigen Informationsbericht erstellen.",
        "hero_note": "Kein zertifiziertes Diagnosegerät. KI-Ergebnisse können falsch sein; Fehler müssen von Fachpersonal bestätigt werden.",
        "hud_title": "KI-GESTÜTZTE FAHRZEUGSYMPTOMANALYSE",
        "hud_sub": "Die Analyse beginnt nach der Eingabe Ihrer Fahrzeugdaten",
        "off_topic": "🚫 Themenfremde Anfrage: Ich bin ein spezialisierter KI-Agent für Fahrzeugdiagnose. Bitte beschreiben Sie ein Fahrzeugproblem.",
        "workflow": "⚡ Analyseschritte",
        "s1": "Multimodale Eingabe", "s2": "Sicherheitsfilter", "s3": "KI & Öko-Analyse", "s4": "Werkstattbericht",
        "t1": "🔍 KI-Diagnose", "t2": "🎓 Mechaniker-Simulator", "t3": "📄 Werkstattbericht (PDF)",
        "audio_lbl": "🔊 Motorgeräusch hochladen (.mp3, .wav, .ogg)",
        "img_lbl": "📸 Warnleuchte im Armaturenbrett / Motorfoto",
        "sym_lbl": "Symptome oder Geräusche beschreiben (in JEDER Sprache):",
        "sym_ph": "z.B. Klickendes Geräusch beim Beschleunigen, Motorkontrollleuchte leuchtet...",
        "run_btn": "⚡ KI-DIAGNOSE & AGENTEN-ANALYSE STARTEN",
        "k_risk": "⚠️ Risikostufe & Sicherheit", "k_cost": "💲 Reparaturkostenstatus", "k_co2": "🌿 CO₂-Messstatus",
        "steps_hdr": "📋 Empfohlene Handlungsschritte:",
        "veh_hdr": "🚘 FAHRZEUGPROFIL", "car_lbl": "Marke & Modell", "car_ph": "z.B. BMW M5, VW Golf, Mercedes...",
        "yr_lbl": "Baujahr", "eng_lbl": "Motortyp", "mil_lbl": "Kilometerstand (km)"
    },
    "🇷🇺 Русский (Russian)": {
        "hero_title": "Разберитесь в проблеме автомобиля до визита в мастерскую.",
        "hero_subtitle": "Опишите симптом или загрузите фото / звук двигателя. Получите предварительное объяснение ИИ, рекомендации по безопасности, учебные сценарии и PDF-отчёт.",
        "feature_diag_title": "Анализ симптомов ИИ",
        "feature_diag_desc": "Опишите проблему или загрузите фото панели приборов / звук двигателя.",
        "feature_safety_title": "Безопасность прежде всего",
        "feature_safety_desc": "Выделяет тревожные признаки и подсказывает, когда нужна помощь специалиста.",
        "feature_report_title": "Обучение и PDF-отчёт",
        "feature_report_desc": "Тренируйтесь на ситуациях из мастерской и создавайте предварительный отчёт.",
        "hero_note": "Это не сертифицированный диагностический прибор. Выводы ИИ могут быть ошибочными; неисправность должен подтвердить специалист.",
        "hud_title": "ИИ-АНАЛИЗ СИМПТОМОВ АВТОМОБИЛЯ",
        "hud_sub": "Анализ начинается после отправки данных автомобиля",
        "off_topic": "🚫 Запрос не по теме: Я специализированный ИИ-агент по диагностике автомобилей. Пожалуйста, опишите неисправность авто.",
        "workflow": "⚡ Этапы анализа",
        "s1": "Мультимодальный ввод", "s2": "Фильтр безопасности", "s3": "ИИ и Эко-анализ", "s4": "Отчет для СТО",
        "t1": "🔍 ИИ-Диагностика", "t2": "🎓 Симулятор механика", "t3": "📄 Отчет для СТО (PDF)",
        "audio_lbl": "🔊 Загрузите звук двигателя (.mp3, .wav, .ogg)",
        "img_lbl": "📸 Фото индикатора на панели или двигателя",
        "sym_lbl": "Опишите симптомы или звуки (на ЛЮБОМ языке):",
        "sym_ph": "Например: Стук под капотом при разгоне, горит индикатор Check Engine...",
        "run_btn": "⚡ ЗАПУСТИТЬ ИИ-ДИАГНОСТИКУ И АНАЛИЗ",
        "k_risk": "⚠️ Уровень риска и безопасность", "k_cost": "💲 Статус стоимости ремонта", "k_co2": "🌿 Статус измерения CO₂",
        "steps_hdr": "📋 Рекомендуемые действия:",
        "veh_hdr": "🚘 ПРОФИЛЬ АВТОМОБИЛЯ", "car_lbl": "Марка и модель", "car_ph": "Например: Chevrolet Cobalt, BMW M5...",
        "yr_lbl": "Год выпуска", "eng_lbl": "Тип двигателя", "mil_lbl": "Пробег (км)"
    },
    "🇨🇳 中文 (Chinese)": {
        "hero_title": "在前往维修店之前，先了解车辆可能存在的问题。",
        "hero_subtitle": "描述故障现象，或上传仪表盘照片 / 发动机声音。获取 AI 初步说明、安全提示、练习案例和 PDF 信息报告。",
        "feature_diag_title": "AI 症状分析",
        "feature_diag_desc": "描述问题，或上传仪表盘照片 / 发动机声音。",
        "feature_safety_title": "安全优先",
        "feature_safety_desc": "提示潜在危险信号，并说明何时应寻求专业帮助。",
        "feature_report_title": "学习与 PDF 报告",
        "feature_report_desc": "练习维修案例并生成初步信息报告。",
        "hero_note": "本工具并非经过认证的诊断设备。AI 结果可能不准确，故障必须由专业技师确认。",
        "hud_title": "AI车辆症状分析",
        "hud_sub": "提交车辆信息后开始分析",
        "off_topic": "🚫 无关请求：我是专业的汽车诊断 AI 智能体。请描述您的车辆故障症状或上传仪表盘照片。",
        "workflow": "⚡ 分析步骤",
        "s1": "多模态输入", "s2": "安全防护过滤", "s3": "AI 与生态分析", "s4": "维修厂诊断报告",
        "t1": "🔍 AI 智能诊断", "t2": "🎓 维修技师模拟器", "t3": "📄 AI 辅助车辆信息报告 (PDF)",
        "audio_lbl": "🔊 上传发动机声音 (.mp3, .wav, .ogg)",
        "img_lbl": "📸 仪表盘故障灯或发动机照片",
        "sym_lbl": "描述故障症状或异响（支持任何语言）：",
        "sym_ph": "例如：加速时引擎盖下有异响，发动机故障灯常亮...",
        "run_btn": "⚡ 启动 AI 诊断与智能体推理",
        "k_risk": "⚠️ 风险等级与安全提示", "k_cost": "💲 维修费用状态", "k_co2": "🌿 CO₂ 测量状态",
        "steps_hdr": "📋 建议维修操作步骤：",
        "veh_hdr": "🚘 车辆档案", "car_lbl": "品牌与型号", "car_ph": "例如：丰田凯美瑞, 宝马 M5...",
        "yr_lbl": "生产年份", "eng_lbl": "发动机类型", "mil_lbl": "行驶里程 (km)"
    },
    "🇸🇦 العربية (Arabic)": {
        "hero_title": "افهم مشكلة سيارتك قبل زيارة ورشة الصيانة.",
        "hero_subtitle": "صف العَرَض أو أرفق صورة / صوت المحرك. احصل على شرح أولي بمساعدة الذكاء الاصطناعي وإرشادات السلامة وحالات تدريبية وتقرير PDF.",
        "feature_diag_title": "تحليل الأعراض بالذكاء الاصطناعي",
        "feature_diag_desc": "صف المشكلة أو أرفق صورة لوحة العدادات / صوت المحرك.",
        "feature_safety_title": "السلامة أولاً",
        "feature_safety_desc": "ينبه إلى علامات الخطر ويوضح متى يجب طلب مساعدة مختص.",
        "feature_report_title": "التدريب وتقرير PDF",
        "feature_report_desc": "تدرّب على حالات الورشة وأنشئ تقرير معلومات أولياً.",
        "hero_note": "هذه ليست أداة تشخيص معتمدة. قد تكون نتائج الذكاء الاصطناعي غير دقيقة؛ ويجب أن يؤكد المختص الأعطال.",
        "hud_title": "تحليل أعراض المركبة بمساعدة الذكاء الاصطناعي",
        "hud_sub": "يبدأ التحليل بعد إرسال بيانات السيارة",
        "off_topic": "🚫 طلب خارج الموضوع: أنا وكيل ذكاء اصطناعي متخصص في تشخيص السيارات. يرجى وصف مشكلة في سيارتك.",
        "workflow": "⚡ مراحل التحليل",
        "s1": "إدخال متعدد الوسائط", "s2": "مرشح الأمان", "s3": "تحليل الذكاء والبيئة", "s4": "تقرير الورشة",
        "t1": "🔍 تشخيص الذكاء الاصطناعي", "t2": "🎓 محاكي الميكانيكي", "t3": "📄 تقرير معلومات المركبة (PDF)",
        "audio_lbl": "🔊 تحميل صوت المحرك (.mp3, .wav, .ogg)",
        "img_lbl": "📸 صورة ضوء التحذير أو المحرك",
        "sym_lbl": "صف الأعراض أو الأصوات (بأي لغة):",
        "sym_ph": "مثال: صوت طقطقة تحت غطاء المحرك عند التسارع...",
        "run_btn": "⚡ بدء التشخيص بالذكاء الاصطناعي",
        "k_risk": "⚠️ مستوى الخطر والسلامة", "k_cost": "💲 حالة تكلفة الإصلاح", "k_co2": "🌿 حالة قياس CO₂",
        "steps_hdr": "📋 خطوات العمل الموصى بها:",
        "veh_hdr": "🚘 ملف المركبة", "car_lbl": "الماركة والموديل", "car_ph": "مثال: تويوتا كامري، بي إم دبليو...",
        "yr_lbl": "سنة الصنع", "eng_lbl": "نوع المحرك", "mil_lbl": "المسافة المقطوعة (كم)"
    },
    "🇹🇷 Türkçe (Turkish)": {
        "hero_title": "Servise gitmeden önce aracınızdaki sorunu anlamaya başlayın.",
        "hero_subtitle": "Belirtiyi açıklayın veya fotoğraf / motor sesi yükleyin. Yapay zekâ destekli ön değerlendirme, güvenlik bilgileri, eğitim senaryoları ve PDF raporu alın.",
        "feature_diag_title": "Yapay zekâ belirti analizi",
        "feature_diag_desc": "Sorunu açıklayın veya gösterge fotoğrafı / motor sesi yükleyin.",
        "feature_safety_title": "Önce güvenlik",
        "feature_safety_desc": "Uyarı işaretlerini vurgular ve ne zaman uzmana başvurmanız gerektiğini belirtir.",
        "feature_report_title": "Eğitim ve PDF raporu",
        "feature_report_desc": "Servis senaryolarıyla pratik yapın ve ön bilgi raporu oluşturun.",
        "hero_note": "Bu, sertifikalı bir arıza tespit cihazı değildir. Yapay zekâ sonuçları hatalı olabilir; arızayı uzman doğrulamalıdır.",
        "hud_title": "ARAÇ BELİRTİLERİNİN YAPAY ZEKA İLE ANALİZİ",
        "hud_sub": "Araç bilgilerinizi gönderdikten sonra analiz başlar",
        "off_topic": "🚫 Konu Dışı İstek: Ben yalnızca araç arıza teşhisi ve onarımı konusunda uzmanlaşmış bir Yapay Zeka Ajanıyım. Lütfen aracınızdaki sorunu yazın.",
        "workflow": "⚡ Analiz aşamaları",
        "s1": "Çok Modlu Giriş", "s2": "Güvenlik Filtresi", "s3": "YZ ve Eko Analiz", "s4": "Servis Raporu",
        "t1": "🔍 YZ Arıza Teşhisi", "t2": "🎓 Usta-Çırak Simülatörü", "t3": "📄 Servis Raporu (PDF)",
        "audio_lbl": "🔊 Motor sesini yükleyin (.mp3, .wav, .ogg)",
        "img_lbl": "📸 Gösterge paneli uyarı ışığı / Motor fotoğrafı",
        "sym_lbl": "Belirtileri veya sesleri açıklayın (HERHANGİ BİR DİLDE):",
        "sym_ph": "Örn: Hızlanırken kaputun altından tıkırtı sesi geliyor...",
        "run_btn": "⚡ YZ ARIZA TEŞHİSİNİ BAŞLAT",
        "k_risk": "⚠️ Risk Seviyesi ve Güvenlik", "k_cost": "💲 Onarım maliyeti durumu", "k_co2": "🌿 CO₂ ölçüm durumu",
        "steps_hdr": "📋 Önerilen İşlem Adımları:",
        "veh_hdr": "🚘 ARAÇ PROFİLİ", "car_lbl": "Marka ve Model", "car_ph": "Örn: BMW M5, Toyota Corolla...",
        "yr_lbl": "Model Yılı", "eng_lbl": "Motor Tipi", "mil_lbl": "Kilometre (km)"
    },
    "🇰🇷 한국어 (Korean)": {
        "hero_title": "정비소 방문 전에 차량 문제를 먼저 이해해 보세요.",
        "hero_subtitle": "증상을 설명하거나 사진 / 엔진 소리를 업로드하세요. AI 예비 설명, 안전 안내, 연습 시나리오 및 PDF 보고서를 제공합니다.",
        "feature_diag_title": "AI 증상 분석",
        "feature_diag_desc": "문제를 설명하거나 계기판 사진 / 엔진 소리를 업로드하세요.",
        "feature_safety_title": "안전 우선 안내",
        "feature_safety_desc": "위험 징후를 알리고 전문가의 도움이 필요한 시점을 안내합니다.",
        "feature_report_title": "학습 및 PDF 보고서",
        "feature_report_desc": "정비 사례를 연습하고 예비 정보 보고서를 만드세요.",
        "hero_note": "인증된 진단 장비가 아닙니다. AI 결과는 틀릴 수 있으며, 결함은 전문 정비사가 확인해야 합니다.",
        "hud_title": "AI 기반 차량 증상 분석",
        "hud_sub": "차량 정보를 제출하면 분석이 시작됩니다",
        "off_topic": "🚫 주제 벗어난 요청: 저는 자동차 진단 전문 AI 에이전트입니다. 차량의 증상이나 소음을 입력해 주세요.",
        "workflow": "⚡ 분석 단계",
        "s1": "멀티모달 입력", "s2": "안전 가드레일", "s3": "AI 및 친환경 분석", "s4": "정비소 리포트",
        "t1": "🔍 AI 차량 진단", "t2": "🎓 정비사 시뮬레이터", "t3": "📄 AI 차량 정보 보고서 (PDF)",
        "audio_lbl": "🔊 엔진 소리 업로드 (.mp3, .wav, .ogg)",
        "img_lbl": "📸 계기판 경고등 또는 엔진 사진",
        "sym_lbl": "증상이나 소음을 설명하세요 (모든 언어 지원):",
        "sym_ph": "예: 가속할 때 보닛 아래에서 딸깍거리는 소리가 나고 엔진 경고등이 켜집니다...",
        "run_btn": "⚡ AI 진단 및 에이전트 분석 실행",
        "k_risk": "⚠️ 위험 수준 및 안전", "k_cost": "💲 수리 비용 상태", "k_co2": "🌿 CO₂ 측정 상태",
        "steps_hdr": "📋 권장 조치 단계:",
        "veh_hdr": "🚘 차량 프로필", "car_lbl": "브랜드 및 모델", "car_ph": "예: 현대 쏘나타, BMW M5...",
        "yr_lbl": "연식", "eng_lbl": "엔진 유형", "mil_lbl": "주행 거리 (km)"
    }
}

DEFAULT_UI = {
    "hero_title": "Understand your car problem before the workshop.",
    "hero_subtitle": "Describe a symptom or add a photo / engine sound. Get an AI-assisted preliminary explanation, safety guidance, practice scenarios and a shareable PDF report.",
    "feature_diag_title": "AI symptom review",
    "feature_diag_desc": "Describe a problem or upload a dashboard photo / engine sound.",
    "feature_safety_title": "Safety-first guidance",
    "feature_safety_desc": "Highlights warning signs and tells you when to seek professional help.",
    "feature_report_title": "Learning & PDF report",
    "feature_report_desc": "Practice workshop cases and create a preliminary information report.",
    "hero_note": "Not a certified diagnostic tool. AI results can be wrong; a qualified mechanic must confirm faults.",
    "hud_title": "AI-ASSISTED VEHICLE SYMPTOM ANALYSIS",
    "hud_sub": "Analysis begins after you submit vehicle information",
    "off_topic": "🚫 Off-Topic Request: I am a specialized Automotive Diagnostic AI Agent. Please describe a vehicle symptom, sound, or upload a dashboard photo.",
    "workflow": "⚡ Analysis stages",
    "s1": "Multimodal Input", "s2": "Safety Guardrail", "s3": "AI & Eco Analysis", "s4": "Workshop Report",
    "t1": "🔍 AI Diagnostics", "t2": "🎓 Mechanic Simulator (Training)", "t3": "📄 Workshop Report (PDF)",
    "audio_lbl": "🔊 Engine Sound Input (.mp3, .wav, .ogg)",
    "img_lbl": "📸 Dashboard Warning Light / Engine Photo",
    "sym_lbl": "Describe symptoms or sounds (in ANY language):",
    "sym_ph": "e.g. Clicking sound under the hood when accelerating, check engine light stays on...",
    "run_btn": "⚡ RUN AI DIAGNOSTICS & AGENT REASONING",
    "k_risk": "⚠️ Risk Level & Safety", "k_cost": "💲 Repair Cost Status", "k_co2": "🌿 CO₂ Measurement Status",
    "steps_hdr": "📋 Recommended Action Steps:",
    "veh_hdr": "🚘 VEHICLE PROFILE", "car_lbl": "Car Brand & Model", "car_ph": "e.g. Toyota Camry, BMW M5, Cobalt...",
    "yr_lbl": "Year", "eng_lbl": "Engine Type", "mil_lbl": "Mileage (km)"
}

# Additional labels used throughout the localized interface.
UI_EXTRA_DEFAULT = {
 "hero_eyebrow":"AHMEDOV’S MOTORS AI · VEHICLE SUPPORT",
 "language_label":"Language","language_custom":"Write any language name:","translation_spinner":"Preparing the interface language...",
 "vehicle_help":"Select the exact make, model and production year. All three are required for an analysis.",
 "enter_make":"Enter vehicle make","model_label":"Model","enter_model":"Enter exact model",
 "image_source":"Image source","license_label":"License","creator_label":"Creator",
 "no_reference":"No model-labelled reference image found. The selected vehicle details will still be used for analysis.",
 "provider_label":"AI analysis provider","lead_engineer":"Lead Engineer",
 "diag_banner_title":"AI DIAGNOSTICS","diag_banner_desc":"Analyze vehicle symptoms using text, photos and sound.",
 "diag_heading":"1. Describe the vehicle issue","diag_caption":"Add vehicle details in the sidebar, then describe symptoms. A dashboard photo or engine recording is optional.",
 "upload_audio":"Upload engine sound","upload_image":"Upload warning light or engine photo",
 "vehicle_required":"Please select or enter the vehicle make, exact model and production year before analysis.",
 "evidence_required":"Please enter symptoms, upload an engine sound, or attach a dashboard photo.",
 "analysis_spinner":"AI is reviewing the symptoms and uploaded evidence...",
 "analysis_error":"AI analysis is temporarily unavailable. Please try again later. Your vehicle information has not been confirmed as a diagnosis.",
 "diagnostic_result":"Diagnostic result","not_estimated":"Not estimated",
 "cost_desc":"A qualified mechanic must confirm the fault before a repair quote can be given.",
 "not_measured":"Not measured","co2_desc":"No live vehicle telemetry or verified fuel-consumption data is connected.",
 "download_pdf":"Download AI diagnostic report (PDF)",
 "pdf_tab_title":"AI-assisted workshop information report (PDF)",
 "pdf_caption":"Download a summary of the latest preliminary assessment. This is not an inspection certificate or confirmed repair quote.",
 "pdf_info":"The report is also available directly below the AI diagnosis.",
 "pdf_ready":"Your AI-assisted information report is ready.","pdf_missing":"Complete an AI analysis first to generate the information report.",
 "sim_banner_title":"WORKSHOP MENTOR–APPRENTICE SIMULATOR","sim_banner_desc":"Interactive AI mentor exercises · build diagnostic reasoning and workshop knowledge",
 "sim_title":"Workshop mentor and apprentice academy",
 "sim_caption":"The AI mentor presents a workshop case, the student compares four possible causes, then receives feedback. This is training content, not a real vehicle diagnosis.",
 "sim_info":"MENTOR: presents a case → APPRENTICE: compares symptoms and chooses an answer → MENTOR: checks and explains the result.",
 "learning_path":"Step-by-step learning path","learning_path_expander":"Learning path and modules",
 "learning_path_caption":"Mark a module after studying it and discussing it with an instructor.",
 "module_done":"I have completed this module","progress":"Learning progress","next_module":"Next recommended module",
 "all_modules_done":"All learning modules are marked complete. Reinforce your knowledge with simulator exercises.",
 "correct_answers":"Correct answers","cases_completed":"Cases completed","learning_accuracy":"Learning accuracy",
 "mentor_tip":"Mentor recommendation","no_mistakes":"No mistakes have been recorded yet. Continue comparing evidence in future exercises.",
 "mentor_no_mistakes":"No mistakes have been recorded yet. Continue comparing evidence in future exercises.",
 "correct_answer_heading":"Correct answer:",
 "final_score":"Final score",
 "mentor_hint_default":"Compare the symptoms and consider which evidence distinguishes the possible causes.",
 "topic_label":"Workshop topic","level_label":"Apprentice level","new_task":"Ask the mentor for a new workshop exercise",
 "generating_task":"The mentor is preparing a new learning scenario...","task_error":"The learning scenario could not be created. Please try again later.",
 "history":"Apprentice practice history","history_caption":"Results are stored only during this browser session and may not be available after it ends.",
 "correct_answer":"Correct answer","objective":"Learning objective","mentor_hint":"A hint from the mentor",
 "task_title":"Mentor's workshop task","student_answer":"Apprentice's answer","choose_cause":"Choose the most likely cause:",
 "check_answer":"Ask the mentor to check my answer","choose_first":"Choose one of the answers first.",
 "correct_feedback":"Well done! Your answer is correct.","wrong_feedback":"Good attempt. Let's review the reasoning with the mentor.",
 "teacher_explanation":"Mentor's explanation","safety_note":"Safety note: hazardous inspections or repairs must only be carried out under qualified supervision.",
 "next_task":"Next exercise","final_exam":"Final knowledge assessment",
 "final_exam_caption":"10 mixed questions. Your result is calculated after submission. This is a learning quiz, not an official qualification certificate.",
 "start_exam":"Start final assessment","choose_answer":"Choose an answer:","check_answers":"Check answers",
 "answer_all":"Please answer all 10 questions.","exam_pass":"You passed the assessment","exam_retry":"More practice is recommended",
 "pass_threshold":"Pass threshold","topic_results":"Results by topic","exam_review":"Mentor feedback and answer review",
 "session_only":"This result is stored only in the current browser session. It is not an official certificate or proof of practical competence.",
 "restart_exam":"Restart assessment","active_language":"Active language",
 "year_reference":"year appears in the image title","year_unverified":"year/trim not independently verified",
 "agent_card_title":"Meet your AI teammate",
 "agent_role_title":"Role","agent_role":"Vehicle Symptom Triage & Mechanic Handoff Agent — turns reported symptoms and optional media into a cautious summary for a qualified mechanic.",
 "agent_vibe_title":"Vibe","agent_vibe":"Calm, clear, respectful, practical and multilingual. Separates evidence from possible causes.",
 "agent_hard_no_title":"Hard No","agent_hard_no":"Never invents measurements, fault codes, repair prices or certainty; never guarantees driving safety or gives hazardous repair steps.",
 "agent_human_title":"Tag a Human","agent_human":"Hands off safety-critical concerns (brakes, steering, fuel/gas, fire, severe overheating) to a qualified person or emergency/recovery help.",
 "agent_weakness_title":"Known weakness","agent_weakness":"Cannot inspect hidden parts or verify the real vehicle condition. Poor audio, misleading images or missing context can lead to a wrong suggestion.",
 "agent_disclosure":"I am an AI assistant, not a person or certified diagnostic device. A qualified human makes the decision."
}
DEFAULT_UI.update(UI_EXTRA_DEFAULT)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    html, body, .stApp {
        font-family: 'Plus Jakarta Sans', sans-serif !important;
    }

    .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
        background-color: #060911 !important;
        background-image: 
            radial-gradient(circle at 80% 15%, rgba(0, 212, 255, 0.14) 0%, transparent 45%),
            radial-gradient(circle at 15% 85%, rgba(0, 230, 118, 0.08) 0%, transparent 40%),
            linear-gradient(rgba(0, 212, 255, 0.04) 1px, transparent 1px),
            linear-gradient(90deg, rgba(0, 212, 255, 0.04) 1px, transparent 1px) !important;
        background-size: 100% 100%, 100% 100%, 36px 36px, 36px 36px !important;
        color: #F8FAFC !important;
    }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0D121D 0%, #080B12 100%) !important;
        border-right: 1px solid rgba(0, 212, 255, 0.18) !important;
    }
    label, .stMarkdown p, .stCaption, [data-testid="stWidgetLabel"] p {
        color: #E2E8F0 !important;
        font-weight: 500 !important;
    }
    input, textarea, [data-baseweb="input"], [data-baseweb="textarea"], [data-baseweb="select"] > div {
        background-color: rgba(17, 24, 39, 0.85) !important;
        color: #FFFFFF !important;
        border: 1px solid rgba(148, 163, 184, 0.25) !important;
        border-radius: 10px !important;
        transition: all 0.25s ease !important;
    }
    input:focus, textarea:focus {
        border-color: #00D4FF !important;
        box-shadow: 0 0 15px rgba(0, 212, 255, 0.25) !important;
    }
    [data-testid="stNumberInputStepDown"], [data-testid="stNumberInputStepUp"] {
        background-color: #1E293B !important;
        color: #00D4FF !important;
        border: 1px solid #334155 !important;
    }
    [data-testid="stFileUploaderDropzone"] {
        background: linear-gradient(145deg, rgba(17, 24, 39, 0.7), rgba(11, 15, 25, 0.9)) !important;
        border: 1.5px dashed rgba(0, 212, 255, 0.55) !important;
        border-radius: 14px !important;
        transition: all 0.3s ease !important;
    }
    [data-testid="stFileUploaderDropzone"]:hover {
        border-color: #00E676 !important;
        box-shadow: 0 0 20px rgba(0, 230, 118, 0.15) !important;
    }
    [data-testid="stFileUploaderDropzone"] button {
        background-color: #1E293B !important;
        color: #00D4FF !important;
        border: 1px solid #00D4FF !important;
        border-radius: 8px !important;
    }
    .stTabs [data-baseweb="tab-list"] {
        display: flex !important;
        flex-wrap: wrap !important;
        gap: 12px !important;
        border-bottom: 1px solid rgba(0, 212, 255, 0.22) !important;
        padding: 8px 4px 14px !important;
    }
    .stTabs button[data-baseweb="tab"] {
        color: #CBD5E1 !important;
        font-size: 17px !important;
        font-weight: 800 !important;
        min-height: 56px !important;
        padding: 13px 22px !important;
        border: 1.5px solid rgba(148, 163, 184, 0.28) !important;
        border-radius: 14px !important;
        background: linear-gradient(145deg, rgba(20, 31, 49, 0.96), rgba(9, 15, 27, 0.96)) !important;
        transition: all 0.2s ease !important;
    }
    .stTabs button[data-baseweb="tab"]:hover {
        color: #FFFFFF !important;
        border-color: rgba(0, 212, 255, 0.7) !important;
        transform: translateY(-1px);
    }
    .stTabs button[data-baseweb="tab"][aria-selected="true"] {
        color: #FFFFFF !important;
        border: 2px solid #00E676 !important;
        background: linear-gradient(110deg, rgba(0, 212, 255, 0.24), rgba(0, 230, 118, 0.16)) !important;
        box-shadow: 0 0 22px rgba(0, 212, 255, 0.2), inset 0 0 16px rgba(0, 230, 118, 0.08) !important;
    }
    .stTabs [data-baseweb="tab-panel"] { padding-top: 20px !important; }
    .module-banner {
        display: flex; align-items: center; gap: 18px;
        padding: 22px 24px; margin: 2px 0 20px; border-radius: 18px;
        border: 1px solid rgba(0, 212, 255, 0.48);
        background: radial-gradient(circle at 8% 50%, rgba(0, 212, 255, 0.18), transparent 35%), linear-gradient(110deg, rgba(0, 212, 255, 0.16), rgba(15, 23, 42, 0.96) 58%, rgba(0, 230, 118, 0.09));
        box-shadow: 0 14px 32px rgba(0, 0, 0, 0.25), inset 0 1px 0 rgba(255,255,255,0.04);
    }
    .module-banner .module-icon { font-size: 38px; line-height: 1; filter: drop-shadow(0 0 10px rgba(0, 212, 255, 0.3)); }
    .module-banner strong { display: block; color: #F8FAFC; font-size: 22px; font-weight: 900; letter-spacing: 0.55px; }
    .module-banner small { display: block; color: #D0DCE9; font-size: 13px; line-height: 1.55; margin-top: 6px; }
    .module-banner.simulator-banner {
        border-color: rgba(0, 230, 118, 0.58);
        background: radial-gradient(circle at 8% 50%, rgba(0, 230, 118, 0.17), transparent 36%), linear-gradient(110deg, rgba(0, 230, 118, 0.16), rgba(15, 23, 42, 0.96) 58%, rgba(0, 212, 255, 0.12));
        box-shadow: 0 14px 32px rgba(0, 230, 118, 0.1), inset 0 1px 0 rgba(255,255,255,0.04);
    }
    code {
        background-color: #1E293B !important;
        color: #00D4FF !important;
        border: 1px solid #334155 !important;
    }
    .site-header {
        display:flex; align-items:center; justify-content:space-between; gap:18px;
        padding:15px 20px; margin:0 0 16px; border:1px solid rgba(83,170,235,.24);
        border-radius:16px; background:linear-gradient(110deg,#081321,#101e31 60%,#07111f);
        box-shadow:0 10px 28px rgba(0,0,0,.22);
    }
    .site-brand { display:flex; align-items:center; gap:14px; min-width:0; }
    .site-brand-mark { font-size:36px; filter:drop-shadow(0 0 12px rgba(0,180,255,.35)); }
    .site-brand strong { display:block; color:#f5f8fc; font-size:20px; font-weight:900; letter-spacing:.4px; }
    .site-brand strong span { color:#27bfff; }
    .site-brand small { display:block; color:#9fb1c5; font-size:12px; margin-top:3px; }
    .site-header-meta { display:flex; align-items:center; gap:12px; flex-wrap:wrap; justify-content:flex-end; }
    .header-status,.header-language { border:1px solid rgba(85,173,220,.25); background:rgba(12,28,46,.85); color:#c9d8e8; border-radius:10px; padding:9px 12px; font-size:11px; font-weight:800; letter-spacing:.4px; }
    .header-status { color:#64e6ad; }
    .hero-panel {
        display: grid; grid-template-columns: minmax(0, 1.15fr) minmax(260px, 0.85fr);
        gap: 22px; align-items: stretch; position: relative; overflow: hidden;
        padding: 24px; margin: 4px 0 18px;
        border: 1px solid rgba(0, 212, 255, 0.32); border-radius: 20px;
        background: radial-gradient(circle at 88% 12%, rgba(0, 212, 255, 0.18), transparent 32%), linear-gradient(125deg, rgba(17, 27, 44, 0.98), rgba(8, 13, 23, 0.98));
        box-shadow: 0 18px 45px rgba(0, 0, 0, 0.24);
    }
    .hero-copy { min-width: 0; }
    .hero-media { min-height: 330px; position: relative; overflow: hidden; border-radius: 16px; border: 1px solid rgba(0,212,255,0.3); background: linear-gradient(145deg,#17283b,#080e18); }
    .hero-media img { width: 100%; height: 100%; min-height: 330px; object-fit: cover; display: block; filter: saturate(0.88) contrast(1.06); }
    .hero-media:after { content: ""; position: absolute; inset: 35% 0 0; background: linear-gradient(transparent,rgba(3,8,16,0.9)); pointer-events: none; }
    .hero-media-label { position: absolute; z-index: 1; left: 16px; right: 16px; bottom: 15px; color: #fff; font-weight: 800; font-size: 16px; text-shadow: 0 2px 8px #000; }
    .hero-car-placeholder { min-height: 330px; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:12px; color:#7DD3FC; background: radial-gradient(circle,rgba(0,212,255,0.16),transparent 55%); }
    .hero-car-placeholder span { font-size: 82px; filter: drop-shadow(0 0 22px rgba(0,212,255,0.3)); }
    .hero-car-placeholder small { font-size: 12px; letter-spacing: 2px; font-weight: 800; }
    .hero-eyebrow { color: #67E8F9; font-size: 11px; font-weight: 800; letter-spacing: 1.8px; text-transform: uppercase; margin-bottom: 9px; }
    .hero-title { max-width: 850px; color: #F8FAFC; font-size: clamp(25px, 3.3vw, 39px); line-height: 1.14; letter-spacing: -1.1px; font-weight: 800; margin: 0 0 10px; }
    .hero-subtitle { max-width: 900px; color: #CBD5E1; font-size: 14px; line-height: 1.65; margin-bottom: 18px; }
    .feature-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px; margin-top: 12px; }
    .feature-card { min-width: 0; padding: 13px 14px; border: 1px solid rgba(148, 163, 184, 0.18); border-radius: 13px; background: rgba(5, 10, 19, 0.58); }
    .feature-card strong { display: block; color: #F8FAFC; font-size: 13px; line-height: 1.35; margin-bottom: 5px; }
    .feature-card span { display: block; color: #AFC0D3; font-size: 11.5px; line-height: 1.5; }
    .hero-note { color: #FBBF24; font-size: 11px; line-height: 1.5; margin-top: 15px; }
    .brand-box {
        background: linear-gradient(145deg, #131B2E 0%, #090D16 100%);
        border: 1px solid rgba(0, 212, 255, 0.45);
        border-radius: 16px;
        padding: 16px 10px;
        text-align: center;
        box-shadow: 0 8px 32px rgba(0, 212, 255, 0.15);
        margin-bottom: 16px;
    }
    .astra-badge {
        display: inline-block;
        background: linear-gradient(90deg, rgba(0, 230, 118, 0.15), rgba(0, 212, 255, 0.15));
        border: 1px solid #00E676;
        color: #00E676;
        font-size: 11px;
        font-weight: 700;
        padding: 4px 12px;
        border-radius: 20px;
        margin-top: 8px;
        letter-spacing: 0.5px;
    }
    .step-box {
        text-align: center;
        padding: 12px 8px;
        border-radius: 12px;
        background: rgba(17, 24, 39, 0.75);
        border: 1px solid rgba(255, 255, 255, 0.08);
        color: #CBD5E1;
        transition: all 0.3s ease;
    }
    .step-active {
        border: 1px solid #00D4FF;
        background: linear-gradient(180deg, rgba(0, 212, 255, 0.12), rgba(17, 24, 39, 0.9));
        box-shadow: 0 0 18px rgba(0, 212, 255, 0.25);
        color: #FFFFFF;
    }
    .step-done {
        border: 1px solid #00E676;
        background: linear-gradient(180deg, rgba(0, 230, 118, 0.1), rgba(17, 24, 39, 0.9));
    }
    .kpi-card {
        background: linear-gradient(145deg, #131A29 0%, #0C111B 100%);
        border-radius: 14px;
        padding: 20px;
        border: 1px solid rgba(255, 255, 255, 0.09);
        box-shadow: 0 10px 25px rgba(0, 0, 0, 0.4);
        transition: transform 0.25s ease, box-shadow 0.25s ease;
        height: 100%;
    }
    .kpi-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 14px 30px rgba(0, 212, 255, 0.15);
    }
    .kpi-amber { border-top: 3px solid #FFB300; }
    .kpi-red { border-top: 3px solid #FF3D00; }
    .kpi-cyan { border-top: 3px solid #00D4FF; }
    .kpi-green { border-top: 3px solid #00E676; }
    .kpi-label { font-size: 11px; color: #94A3B8; text-transform: uppercase; letter-spacing: 1px; font-weight: 700; }
    .kpi-value { font-size: 24px; font-weight: 800; margin: 8px 0; color: #FFFFFF; }
    .kpi-desc { font-size: 12.5px; color: #CBD5E1; line-height: 1.4; }

    div.stButton > button:first-child {
        background: linear-gradient(90deg, #00D4FF 0%, #0072FF 100%) !important;
        color: #FFFFFF !important;
        font-weight: 800 !important;
        font-size: 14px !important;
        letter-spacing: 0.6px !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.75rem 1.4rem !important;
        width: 100% !important;
        box-shadow: 0 6px 20px rgba(0, 114, 255, 0.4) !important;
        transition: all 0.25s ease !important;
    }
    div.stButton > button:first-child:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 25px rgba(0, 212, 255, 0.6) !important;
    }
    @keyframes spinSlow { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }
    @keyframes spinReverse { 0% { transform: rotate(360deg); } 100% { transform: rotate(0deg); } }
    @keyframes eqPulse { 0%, 100% { height: 6px; } 50% { height: 26px; } }
    @keyframes scanLine { 0% { transform: translateX(-100%); } 100% { transform: translateX(300%); } }
    .live-hud-banner {
        background: linear-gradient(90deg, #0D131F 0%, #162438 50%, #0D131F 100%);
        border: 1px solid rgba(0, 212, 255, 0.5);
        border-radius: 14px;
        padding: 12px 20px;
        margin-bottom: 16px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        position: relative;
        overflow: hidden;
        box-shadow: 0 4px 25px rgba(0, 212, 255, 0.16);
    }
    .hud-scanner {
        position: absolute;
        top: 0; left: 0; width: 35%; height: 2px;
        background: linear-gradient(90deg, transparent, #00E676, #00D4FF, transparent);
        animation: scanLine 3s linear infinite;
    }
    .gear-spin { transform-origin: center; animation: spinSlow 8s linear infinite; }
    .gear-rev { transform-origin: center; animation: spinReverse 6s linear infinite; }
    .eq-bar {
        display: inline-block; width: 4px; margin: 0 2px;
        background: linear-gradient(180deg, #00D4FF, #00E676);
        border-radius: 3px;
        animation: eqPulse 1.1s ease-in-out infinite;
    }

    /* Compact layout for narrow phones and small tablets. */
    @media (max-width: 640px) {\n        .site-header { align-items:flex-start; flex-direction:column; padding:13px; }\n        .site-brand strong { font-size:16px; }\n        .site-header-meta { justify-content:flex-start; }
        .live-hud-banner {
            flex-wrap: wrap;
            gap: 10px;
            padding: 12px;
        }
        .live-hud-banner > div {
            min-width: 0;
        }
        .step-box {
            padding: 9px 4px;
            font-size: 11px;
            overflow-wrap: anywhere;
        }
        .kpi-card {
            padding: 14px;
            margin-bottom: 8px;
        }
        .kpi-value {
            font-size: 20px;
            overflow-wrap: anywhere;
        }
        .stTabs [data-baseweb="tab-list"] { gap: 7px !important; padding: 5px 2px 10px !important; }
        .stTabs button[data-baseweb="tab"] {
            flex: 1 1 100% !important; min-height: 48px !important;
            font-size: 14px !important; padding: 10px 12px !important;
            white-space: normal !important; justify-content: center !important;
        }
        .hero-panel { grid-template-columns: 1fr; padding: 16px; gap: 15px; }
        .hero-media, .hero-media img, .hero-car-placeholder { min-height: 220px; max-height: 260px; }
        .module-banner { padding: 14px 13px; gap: 11px; }
        .module-banner .module-icon { font-size: 25px; }
        .module-banner strong { font-size: 16px; }
        .module-banner small { font-size: 11px; }
        [data-testid="stFileUploaderDropzone"] {
            padding: 8px !important;
        }
        .hero-panel { padding: 20px 16px 17px; border-radius: 15px; }
        .hero-title { font-size: 26px; letter-spacing: -0.5px; }
        .hero-subtitle { font-size: 13px; }
        .feature-grid { grid-template-columns: 1fr; gap: 8px; }
        .feature-card { padding: 11px 12px; }
        .brand-box { padding: 12px 6px; }
    }
</style>
""", unsafe_allow_html=True)
if "agent_step" not in st.session_state:
    st.session_state.agent_step = 1
if "last_diagnosis" not in st.session_state:
    st.session_state.last_diagnosis = None
if "last_eco" not in st.session_state:
    st.session_state.last_eco = None
if "sim_data" not in st.session_state:
    st.session_state.sim_data = None
if "ui_cache" not in st.session_state:
    st.session_state.ui_cache = {}

with st.sidebar:
    st.markdown("""
    <div class="brand-box">
        <svg width="210" height="72" viewBox="0 0 260 88" xmlns="http://www.w3.org/2000/svg">
            <defs>
                <linearGradient id="shieldGrad" x1="0%" y1="0%" x2="100%" y2="100%">
                    <stop offset="0%" stop-color="#2B3544"/>
                    <stop offset="50%" stop-color="#141923"/>
                    <stop offset="100%" stop-color="#0B0E14"/>
                </linearGradient>
                <linearGradient id="neonCyan" x1="0%" y1="0%" x2="100%" y2="0%">
                    <stop offset="0%" stop-color="#00D4FF"/>
                    <stop offset="100%" stop-color="#00E676"/>
                </linearGradient>
            </defs>
            <polygon points="130,4 245,20 225,68 130,84 35,68 15,20" fill="url(#shieldGrad)" stroke="url(#neonCyan)" stroke-width="2.5"/>
            <path d="M 65 34 Q 130 14 195 34" fill="none" stroke="#00D4FF" stroke-width="2.5" stroke-linecap="round"/>
            <text x="130" y="52" font-family="Arial, sans-serif" font-size="16" font-weight="900" fill="#FFFFFF" text-anchor="middle" letter-spacing="1.2">AHMEDOV'S MOTORS</text>
            <text x="130" y="68" font-family="Arial, sans-serif" font-size="9.5" font-weight="700" fill="#00D4FF" text-anchor="middle" letter-spacing="2.5">AI DIAGNOSTICS</text>
        </svg>
        <div class="astra-badge">AI-ASSISTED VEHICLE INFORMATION</div>
    </div>
    """, unsafe_allow_html=True)

    detected_lang = detect_browser_language()
    language_labels = {
        "O'zbekcha (Uzbek)": "🇺🇿 O'zbekcha (Uzbek)",
        "English": "🇬🇧 English",
        "Deutsch (German)": "🇩🇪 Deutsch (German)",
        "Русский (Russian)": "🇷🇺 Русский (Russian)",
        "Türkçe (Turkish)": "🇹🇷 Türkçe (Turkish)",
        "中文 (Chinese)": "🇨🇳 中文 (Chinese)",
        "العربية (Arabic)": "🇸🇦 العربية (Arabic)",
        "한국어 (Korean)": "🇰🇷 한국어 (Korean)",
        "日本語 (Japanese)": "🇯🇵 日本語 (Japanese)",
        "Español (Spanish)": "🇪🇸 Español (Spanish)",
        "Français (French)": "🇫🇷 Français (French)",
        "Italiano (Italian)": "🇮🇹 Italiano (Italian)",
        "Português (Portuguese)": "🇵🇹 Português (Portuguese)",
        "हिन्दी (Hindi)": "🇮🇳 हिन्दी (Hindi)",
        "Қазақша (Kazakh)": "🇰🇿 Қазақша (Kazakh)"
    }
    all_languages = list(language_labels) + ["Custom / Any Other Language..."]
    detected_label = next((label for label, value in language_labels.items() if value == detected_lang), "English")
    default_idx = all_languages.index(detected_label)

    selected_lang = st.selectbox(
        "Language",
        all_languages,
        index=default_idx,
        label_visibility="collapsed"
    )
    if selected_lang == "Custom / Any Other Language...":
        target_language = st.text_input(ui.get("language_custom", "Write any language name:"), value="English")
    else:
        target_language = language_labels[selected_lang]

    SVG_FLAGS = {
        "🇺🇿": '<svg width="24" height="16" viewBox="0 0 24 16"><rect width="24" height="5.3" fill="#0099B5"/><rect y="5.3" width="24" height="5.4" fill="#FFFFFF"/><rect y="10.7" width="24" height="5.3" fill="#1EB53A"/><rect y="5" width="24" height="0.6" fill="#CE1126"/><rect y="10.4" width="24" height="0.6" fill="#CE1126"/></svg>',
        "🇬🇧": '<svg width="24" height="16" viewBox="0 0 24 16"><rect width="24" height="16" fill="#012169"/><path d="M0,0 L24,16 M24,0 L0,16" stroke="#FFFFFF" stroke-width="2.5"/><path d="M12,0 V16 M0,8 H24" stroke="#FFFFFF" stroke-width="4"/><path d="M12,0 V16 M0,8 H24" stroke="#C8102E" stroke-width="2.4"/></svg>',
        "🇩🇪": '<svg width="24" height="16" viewBox="0 0 24 16"><rect width="24" height="5.3" fill="#000000"/><rect y="5.3" width="24" height="5.4" fill="#DD0000"/><rect y="10.7" width="24" height="5.3" fill="#FFCE00"/></svg>',
        "🇷🇺": '<svg width="24" height="16" viewBox="0 0 24 16"><rect width="24" height="5.3" fill="#FFFFFF"/><rect y="5.3" width="24" height="5.4" fill="#0039A6"/><rect y="10.7" width="24" height="5.3" fill="#D52B1E"/></svg>',
        "🇹🇷": '<svg width="24" height="16" viewBox="0 0 24 16"><rect width="24" height="16" fill="#E30A17"/><circle cx="10" cy="8" r="4" fill="#FFFFFF"/><circle cx="11.2" cy="8" r="3.2" fill="#E30A17"/></svg>',
        "🇨🇳": '<svg width="24" height="16" viewBox="0 0 24 16"><rect width="24" height="16" fill="#DE2910"/><polygon points="5,3 6,6 3,4.2 7,4.2 4,6" fill="#FFDE00"/></svg>',
        "🇸🇦": '<svg width="24" height="16" viewBox="0 0 24 16"><rect width="24" height="16" fill="#006C35"/><rect x="5" y="11" width="14" height="1.5" fill="#FFFFFF"/></svg>',
        "🇰🇷": '<svg width="24" height="16" viewBox="0 0 24 16"><rect width="24" height="16" fill="#FFFFFF"/><circle cx="12" cy="8" r="4" fill="#CD2E3A"/><path d="M8,8 A4,4 0 0,0 16,8 Z" fill="#0047A0"/></svg>',
        "🇯🇵": '<svg width="24" height="16" viewBox="0 0 24 16"><rect width="24" height="16" fill="#FFFFFF"/><circle cx="12" cy="8" r="4.2" fill="#BC002D"/></svg>',
        "🇪🇸": '<svg width="24" height="16" viewBox="0 0 24 16"><rect width="24" height="4" fill="#AA151B"/><rect y="4" width="24" height="8" fill="#F1BF00"/><rect y="12" width="24" height="4" fill="#AA151B"/></svg>',
        "🇫🇷": '<svg width="24" height="16" viewBox="0 0 24 16"><rect width="8" height="16" fill="#002395"/><rect x="8" width="8" height="16" fill="#FFFFFF"/><rect x="16" width="8" height="16" fill="#ED2939"/></svg>',
        "🇮🇹": '<svg width="24" height="16" viewBox="0 0 24 16"><rect width="8" height="16" fill="#009246"/><rect x="8" width="8" height="16" fill="#FFFFFF"/><rect x="16" width="8" height="16" fill="#CE2B37"/></svg>',
        "🇵🇹": '<svg width="24" height="16" viewBox="0 0 24 16"><rect width="9.5" height="16" fill="#006600"/><rect x="9.5" width="14.5" height="16" fill="#FF0000"/><circle cx="9.5" cy="8" r="3" fill="#FFCC00"/></svg>',
        "🇮🇳": '<svg width="24" height="16" viewBox="0 0 24 16"><rect width="24" height="5.3" fill="#FF9933"/><rect y="5.3" width="24" height="5.4" fill="#FFFFFF"/><rect y="10.7" width="24" height="5.3" fill="#138808"/><circle cx="12" cy="8" r="2" fill="none" stroke="#000080" stroke-width="0.8"/></svg>',
        "🇰🇿": '<svg width="24" height="16" viewBox="0 0 24 16"><rect width="24" height="16" fill="#00AFCA"/><circle cx="12" cy="8" r="3.5" fill="#FEC50C"/></svg>'
    }
    active_flag_svg = SVG_FLAGS.get(target_language.split(" ")[0], '<svg width="24" height="16" viewBox="0 0 24 16"><rect width="24" height="16" fill="#00D4FF"/></svg>')
    st.markdown(f"""
    <div style="display:flex; align-items:center; gap:8px; background:rgba(0,212,255,0.08); border:1px solid rgba(0,212,255,0.25); border-radius:8px; padding:6px 10px; margin-top:-6px; margin-bottom:8px;">
        {active_flag_svg}
        <span style="font-size:12px; color:#00D4FF; font-weight:700;">🌐 {html.escape(str(target_language))}</span>
    </div>
    """, unsafe_allow_html=True)
    

    static_ui = UI_STRINGS.get(target_language, {})
    localization_source = {
        "curriculum_data": [dict(item) for item in CURRICULUM],
        "exam_data": [dict(item) for item in FINAL_EXAM],
        "sim_topic_labels": {
            "Aralash diagnostika": "Aralash diagnostika",
            "Dvigatel": "Dvigatel",
            "Elektr tizimi": "Elektr tizimi",
            "Tormoz tizimi": "Tormoz tizimi",
            "Transmissiya": "Transmissiya",
            "Osma va rul boshqaruvi": "Osma va rul boshqaruvi",
            "Sovutish tizimi": "Sovutish tizimi"
        },
        "sim_level_labels": {
            "Boshlang‘ich": "Boshlang‘ich",
            "O‘rta": "O‘rta",
            "Ilg‘or": "Ilg‘or"
        },
        "pdf_headers": {
            "s1": "1. VEHICLE PROFILE",
            "s2": "2. DIAGNOSTIC SUMMARY AND SAFETY",
            "s3": "3. TECHNICAL EXPLANATION",
            "s4": "4. RECOMMENDED WORKSHOP ACTIONS",
            "s5": "5. COST AND ENVIRONMENTAL DATA STATUS",
            "brand": "Make and model", "eng": "Engine type", "odo": "Mileage",
            "conf": "Assessment status", "risk": "Risk level", "fault": "Primary fault",
            "adv": "Safety advice", "rep": "Repair", "co2": "CO2 emissions",
            "fuel": "Fuel consumption", "date": "Date", "language": "Language",
            "assessment": "Preliminary / unverified",
            "report_subtitle": "AI-ASSISTED VEHICLE INFORMATION REPORT",
            "report_notice": "Preliminary educational information — not an official inspection or certificate",
            "report_footer": "Generated with Ahmedov's Motors AI | AI-assisted preliminary information",
            "note": "Repair costs and environmental figures have not been independently measured or verified. A reliable estimate requires actual vehicle fuel type and consumption, local prices, and confirmed fault data. This report therefore does not present speculative savings or repair costs."
        }
    }
    if target_language in {"English", "🇬🇧 English"}:
        ui = {**DEFAULT_UI, **localization_source, **static_ui}
    else:
        cache_key = f"complete::{target_language}"
        if cache_key not in st.session_state.ui_cache:
            missing_strings = {key: value for key, value in DEFAULT_UI.items() if key not in static_ui}
            missing_strings.update(localization_source)
            with st.spinner(DEFAULT_UI["translation_spinner"]):
                translated_missing = translate_ui_strings(missing_strings, target_language)
            st.session_state.ui_cache[cache_key] = {**missing_strings, **translated_missing}
        ui = {**DEFAULT_UI, **localization_source, **st.session_state.ui_cache[cache_key], **static_ui}
    curriculum_items = ui.get("curriculum_data", list(CURRICULUM))
    exam_items = ui.get("exam_data", list(FINAL_EXAM))
    sim_topic_labels = ui.get("sim_topic_labels", {})
    sim_level_labels = ui.get("sim_level_labels", {})

    st.markdown(f"🌐 **{ui['language_label']}**")
    st.divider()
    st.markdown(f"**{ui['veh_hdr']}**")
    st.caption(ui["vehicle_help"])
    def reset_vehicle_model_selection():
        # A model chosen for the previous make must never carry over to a new make.
        st.session_state["vehicle_model_select"] = SELECT_OPTION
        st.session_state.pop("vehicle_model_custom", None)

    make_options = [SELECT_OPTION] + sorted(VEHICLE_CATALOG.keys()) + [OTHER_OPTION]
    selected_make = st.selectbox(
        ui["car_lbl"], make_options, index=0,
        key="vehicle_make_select", on_change=reset_vehicle_model_selection
    )
    if selected_make == OTHER_OPTION:
        car_brand = st.text_input(ui["enter_make"], key="vehicle_make_custom").strip()
        model_options = [SELECT_OPTION, OTHER_OPTION]
    else:
        car_brand = "" if selected_make == SELECT_OPTION else selected_make
        model_options = [SELECT_OPTION] + get_models(car_brand) if car_brand else [SELECT_OPTION]
    selected_model = st.selectbox(ui["model_label"], model_options, index=0, key="vehicle_model_select")
    if selected_model == OTHER_OPTION:
        car_model = st.text_input(ui["enter_model"], key="vehicle_model_custom").strip()
    else:
        car_model = "" if selected_model == SELECT_OPTION else selected_model
    year_options = [SELECT_OPTION] + list(range(2027, 1885, -1))
    selected_year = st.selectbox(ui["yr_lbl"], year_options, index=0, key="vehicle_year_select")
    car_year = None if selected_year == SELECT_OPTION else selected_year
    vehicle_label = " ".join(part for part in (car_brand, car_model) if part).strip()

    engine_type = st.selectbox(
        ui["eng_lbl"],
        [
            "Petrol / Benzin",
            "Petrol + CNG (Metan/Propan)",
            "Diesel / Dizel",
            "Hybrid / Gibrid",
            "Electric / Elektromobil"
        ]
    )
    mileage = st.number_input(ui["mil_lbl"], min_value=0, max_value=1000000, value=50000, step=1000)

    @st.cache_data(ttl=86400, show_spinner=False)
    def find_vehicle_reference_image(make: str, model: str, year: int):
        """Find a model-labelled reference image; never substitute a generic car."""
        if not make or not model:
            return None
        try:
            for search_term in get_image_search_terms(make, model, year):
                response = requests.get(
                    "https://commons.wikimedia.org/w/api.php",
                    params={
                        "action": "query", "generator": "search",
                        "gsrsearch": f'filetype:bitmap "{search_term}" automobile',
                        "gsrnamespace": 6, "gsrlimit": 12,
                        "prop": "imageinfo", "iiprop": "url|extmetadata",
                        "iiurlwidth": 1000, "format": "json"
                    },
                    headers={"User-Agent": "AhmedovsMotorsAI/1.0 (vehicle reference lookup)"},
                    timeout=6
                )
                response.raise_for_status()
                pages = response.json().get("query", {}).get("pages", {})
                tokens = [x for x in search_term.lower().replace("-", " ").split() if len(x) > 1]
                for page in sorted(pages.values(), key=lambda item: item.get("index", 999)):
                    title = page.get("title", "").lower().replace("_", " ")
                    if not all(token in title for token in tokens):
                        continue
                    info = (page.get("imageinfo") or [{}])[0]
                    image_url = info.get("thumburl") or info.get("url")
                    if image_url and image_url.lower().split("?")[0].endswith((".jpg", ".jpeg", ".png", ".webp")):
                        metadata = info.get("extmetadata") or {}

                        def plain_metadata(key: str) -> str:
                            value = metadata.get(key, {}).get("value", "")
                            value = re.sub(r"<[^>]*>", " ", str(value))
                            return " ".join(html.unescape(value).split())[:300]

                        file_page = info.get("descriptionurl", "")
                        if not file_page.startswith("https://commons.wikimedia.org/wiki/File:"):
                            file_page = ""
                        return {
                            "url": image_url,
                            "title": page.get("title", ""),
                            "year_match": str(year) in title,
                            "file_page": file_page,
                            "license": plain_metadata("LicenseShortName") or "License details unavailable",
                            "artist": plain_metadata("Artist") or "Creator not listed"
                        }
        except Exception:
            return None
        return None

    reference_image = None
    if vehicle_label and car_year:
        reference_image = find_vehicle_reference_image(car_brand, car_model, car_year)
        if not reference_image:
            st.info(ui["no_reference"])

    st.divider()
    st.markdown(f"🧠 **{ui['provider_label']}** · Gemini multimodal (when configured)")
    st.caption(f"{ui['lead_engineer']}: Nurmuhammadjon Ahmedov")


st.markdown(f"""
<div class="live-hud-banner">
    <div class="hud-scanner"></div>
    <div style="display:flex; align-items:center; gap:14px;">
        <svg width="46" height="46" viewBox="0 0 64 64">
            <circle cx="32" cy="32" r="28" fill="none" stroke="#1E293B" stroke-width="3"/>
            <g class="gear-spin">
                <circle cx="32" cy="32" r="18" fill="none" stroke="#00D4FF" stroke-width="3" stroke-dasharray="8 5"/>
            </g>
            <g class="gear-rev">
                <circle cx="32" cy="32" r="10" fill="none" stroke="#00E676" stroke-width="2.5" stroke-dasharray="5 4"/>
            </g>
            <circle cx="32" cy="32" r="4" fill="#00D4FF"/>
        </svg>
        <div>
            <div style="font-size:15px; font-weight:800; color:#FFFFFF; letter-spacing:0.8px;">
                {html.escape(str(ui.get('hud_title', DEFAULT_UI['hud_title'])))}
            </div>
            <div style="font-size:11px; color:#00E676; font-weight:600;">
                {html.escape(str(ui.get('hud_sub', DEFAULT_UI['hud_sub'])))}
            </div>
        </div>
    </div>
    <div style="display:flex; align-items:center; height:30px;">
        <span class="eq-bar" style="animation-delay:0.0s;"></span>
        <span class="eq-bar" style="animation-delay:0.2s;"></span>
        <span class="eq-bar" style="animation-delay:0.4s;"></span>
        <span class="eq-bar" style="animation-delay:0.1s;"></span>
        <span class="eq-bar" style="animation-delay:0.5s;"></span>
        <span class="eq-bar" style="animation-delay:0.3s;"></span>
        <span class="eq-bar" style="animation-delay:0.15s;"></span>
        <span class="eq-bar" style="animation-delay:0.45s;"></span>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<header class="site-header">
  <div class="site-brand">
    <div class="site-brand-mark">🚘</div>
    <div><strong>AHMEDOV’S MOTORS <span>AI</span></strong><small>AI-assisted vehicle health & workshop learning</small></div>
  </div>
  <div class="site-header-meta"><span class="header-status">● AI WORKSHOP ASSISTANT</span><span class="header-language">🌐 """+html.escape(str(target_language))+"""</span></div>
</header>
""", unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs([ui["t1"], ui["t2"], ui["t3"]])

hero_image_url = ""
if reference_image and str(reference_image.get("url", "")).startswith("https://"):
    hero_image_url = html.escape(str(reference_image["url"]), quote=True)
hero_image_markup = (
    f'<img src="{hero_image_url}" alt="{html.escape(str(vehicle_label or "Selected vehicle"), quote=True)}" loading="lazy">'
    if hero_image_url else
    '<div class="hero-car-placeholder"><span>🚘</span><small>AHMEDOV’S MOTORS AI</small></div>'
)

st.markdown(f"""
<section class="hero-panel">
    <div class="hero-copy">
        <div class="hero-eyebrow">{html.escape(str(ui.get('hero_eyebrow', DEFAULT_UI.get('hero_eyebrow', 'AHMEDOV’S MOTORS AI'))))}</div>
        <h1 class="hero-title">{html.escape(str(ui.get('hero_title', DEFAULT_UI['hero_title'])))}</h1>
        <div class="hero-subtitle">{html.escape(str(ui.get('hero_subtitle', DEFAULT_UI['hero_subtitle'])))}</div>
        <div class="feature-grid">
            <div class="feature-card">
                <strong>🔍 {html.escape(str(ui.get('feature_diag_title', DEFAULT_UI['feature_diag_title'])))}</strong>
                <span>{html.escape(str(ui.get('feature_diag_desc', DEFAULT_UI['feature_diag_desc'])))}</span>
            </div>
            <div class="feature-card">
                <strong>🛡️ {html.escape(str(ui.get('feature_safety_title', DEFAULT_UI['feature_safety_title'])))}</strong>
                <span>{html.escape(str(ui.get('feature_safety_desc', DEFAULT_UI['feature_safety_desc'])))}</span>
            </div>
            <div class="feature-card">
                <strong>🎓 {html.escape(str(ui.get('feature_report_title', DEFAULT_UI['feature_report_title'])))}</strong>
                <span>{html.escape(str(ui.get('feature_report_desc', DEFAULT_UI['feature_report_desc'])))}</span>
            </div>
        </div>
        <div class="hero-note">⚠️ {html.escape(str(ui.get('hero_note', DEFAULT_UI['hero_note'])))}</div>
    </div>
    <div class="hero-media">{hero_image_markup}<div class="hero-media-label">{html.escape(str(vehicle_label or "AHMEDOV’S MOTORS AI"))}</div></div>
</section>
""", unsafe_allow_html=True)

if reference_image:
    source_label = html.escape(reference_image.get("title", "Wikimedia Commons image"))
    license_label = html.escape(reference_image.get("license", "License details unavailable"))
    artist_label = html.escape(reference_image.get("artist", "Creator not listed"))
    file_page = reference_image.get("file_page", "")
    year_note = ui["year_reference"] if reference_image.get("year_match") else ui["year_unverified"]
    image_credit = f"{ui['image_source']}: "
    if file_page:
        image_credit += f"[Wikimedia Commons — {source_label}]({file_page})"
    else:
        image_credit += source_label
    st.caption(f"{vehicle_label} · {car_year} · {year_note} · {image_credit} · {ui['license_label']}: {license_label} · {ui['creator_label']}: {artist_label}")

st.markdown(f"#### {ui['workflow']}")

step = st.session_state.agent_step
c1, c2, c3, c4 = st.columns(4)
with c1:
    cls = "step-done" if step > 1 else "step-active"
    st.markdown(f'<div class="step-box {cls}">🔵 <b>Step 1</b><br><small>{html.escape(str(ui.get("s1", DEFAULT_UI["s1"])))}</small></div>', unsafe_allow_html=True)
with c2:
    cls = "step-done" if step > 2 else ("step-active" if step == 2 else "")
    st.markdown(f'<div class="step-box {cls}">🛡️ <b>Step 2</b><br><small>{html.escape(str(ui.get("s2", DEFAULT_UI["s2"])))}</small></div>', unsafe_allow_html=True)
with c3:
    cls = "step-done" if step > 3 else ("step-active" if step == 3 else "")
    st.markdown(f'<div class="step-box {cls}">🧠 <b>Step 3</b><br><small>{html.escape(str(ui.get("s3", DEFAULT_UI["s3"])))}</small></div>', unsafe_allow_html=True)
with c4:
    cls = "step-done" if step == 4 else ""
    st.markdown(f'<div class="step-box {cls}">📄 <b>Step 4</b><br><small>{html.escape(str(ui.get("s4", DEFAULT_UI["s4"])))}</small></div>', unsafe_allow_html=True)

st.write("")

with tab1:
    st.markdown(f"""
    <div class="module-banner diagnostic-banner">
        <span class="module-icon">🔍</span>
        <div><strong>{html.escape(str(ui['diag_banner_title']))}</strong><small>{html.escape(str(ui['diag_banner_desc']))}</small></div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown(f"#### {ui['diag_heading']}")
    st.caption(ui["diag_caption"])
    with st.expander(ui["agent_card_title"], expanded=False):
        st.markdown(f"**{ui['agent_role_title']}**  \\n{ui['agent_role']}")
        st.markdown(f"**{ui['agent_vibe_title']}**  \\n{ui['agent_vibe']}")
        st.markdown(f"**{ui['agent_hard_no_title']}**  \\n{ui['agent_hard_no']}")
        st.markdown(f"**{ui['agent_human_title']}**  \\n{ui['agent_human']}")
        st.markdown(f"**{ui['agent_weakness_title']}**  \\n{ui['agent_weakness']}")
        st.caption(ui["agent_disclosure"])
    col_audio, col_img = st.columns(2)
    with col_audio:
        st.markdown(f"**{ui['audio_lbl']}**")
        audio_file = st.file_uploader(
            "Upload engine sound",
            type=["mp3", "wav", "ogg", "m4a"],
            label_visibility="collapsed"
        )
        if audio_file:
            st.audio(audio_file)

    with col_img:
        st.markdown(f"**{ui['img_lbl']}**")
        image_file = st.file_uploader(
            "Upload warning light or engine photo",
            type=["jpg", "jpeg", "png", "webp"],
            label_visibility="collapsed"
        )
        if image_file:
            st.image(image_file, width=220)

    symptoms_text = st.text_area(
        ui["sym_lbl"],
        placeholder=ui["sym_ph"],
        height=90
    )

    if st.button(ui["run_btn"]):
        if not car_brand or not car_model or not car_year:
            st.warning(ui["vehicle_required"])
        elif not symptoms_text and not audio_file and not image_file:
            st.warning(ui["evidence_required"])
        else:
            st.session_state.agent_step = 2
            safety_res = check_input_safety(symptoms_text, has_media=bool(audio_file or image_file))

            if safety_res.get("blocked"):
                msg_local = ui.get("off_topic", safety_res["reason_en"])
                st.markdown(f"""
                <div style="background: rgba(255, 179, 0, 0.12); border: 1.5px solid #FFB300; border-left: 6px solid #FFB300; border-radius: 10px; padding: 14px 18px; margin: 12px 0;">
                    <div style="color: #FFD54F; font-weight: 800; font-size: 14px;">{html.escape(str(msg_local))}</div>
                </div>
                """, unsafe_allow_html=True)
            else:
                if safety_res.get("hazard"):
                    haz = safety_res["hazard"]
                    st.markdown(f"""
                    <div style="background: rgba(255, 61, 0, 0.14); border: 1.5px solid #FF3D00; border-left: 6px solid #FF3D00; border-radius: 10px; padding: 14px 18px; margin: 12px 0; box-shadow: 0 0 20px rgba(255, 61, 0, 0.25);">
                        <div style="color: #FF5252; font-weight: 800; font-size: 15px; margin-bottom: 4px;">{html.escape(str(haz.get('alert_en', 'Critical vehicle safety warning')))}</div>
                        <div style="color: #F8FAFC; font-size: 13px;">{html.escape(str(haz.get('alert_uz', 'Vehicle safety warning')))}</div>
                    </div>
                    """, unsafe_allow_html=True)
                    # Safety-critical symptoms bypass speculative AI diagnosis entirely.
                    hazard_level = haz.get("severity", "CRITICAL")
                    if hazard_level not in {"HIGH", "CRITICAL"}:
                        hazard_level = "CRITICAL"
                    diag = {
                        "risk_level": hazard_level,
                        "risk_label": "High safety warning" if hazard_level == "HIGH" else "Critical safety warning",
                        "primary_diagnosis": "Potential safety-related vehicle fault",
                        "detailed_explanation": haz["alert_en"],
                        "action_steps": ["Do not drive the vehicle.", "Move to a safe location if needed.", "Contact a trusted adult and a qualified professional or emergency service as appropriate."],
                        "driving_advice": haz["alert_en"]
                    }
                    eco = calculate_impact("CRITICAL", engine_type)
                    st.session_state.last_diagnosis = diag
                    st.session_state.last_eco = eco
                    st.session_state.last_vehicle_profile = {
                        "vehicle_label": vehicle_label,
                        "car_year": car_year,
                        "engine_type": engine_type,
                        "mileage": mileage,
                        "target_language": target_language
                    }
                    st.session_state.agent_step = 4
                    st.rerun()
                else:
                    st.session_state.agent_step = 3
                    with st.spinner(ui["analysis_spinner"]):
                        try:
                            a_bytes = audio_file.getvalue() if audio_file else None
                            a_mime = audio_file.type if audio_file else None
                            i_bytes = image_file.getvalue() if image_file else None

                            diag = run_diagnostic_agent(
                                car_brand=vehicle_label,
                                car_year=car_year,
                                engine_type=engine_type,
                                mileage=mileage,
                                symptoms_text=symptoms_text,
                                target_language=target_language,
                                audio_bytes=a_bytes,
                                audio_mime=a_mime,
                                image_bytes=i_bytes
                            )

                            eco = calculate_impact(diag.get("risk_level", "MODERATE"), engine_type)
                            st.session_state.last_diagnosis = diag
                            st.session_state.last_eco = eco
                            st.session_state.last_vehicle_profile = {
                                "vehicle_label": vehicle_label,
                                "car_year": car_year,
                                "engine_type": engine_type,
                                "mileage": mileage,
                                "target_language": target_language
                            }
                            st.session_state.agent_step = 4
                            st.rerun()

                        except Exception:
                            # Keep provider details and internal exception text out of the public UI.
                            st.session_state.agent_step = 1
                            st.error(
                                ui["analysis_error"]
                            )

    if st.session_state.last_diagnosis and st.session_state.last_eco:
        diag = st.session_state.last_diagnosis
        eco = st.session_state.last_eco
        risk = diag.get("risk_level", "MODERATE")

        risk_cls = "kpi-red" if risk == "CRITICAL" else ("kpi-amber" if risk in ["HIGH", "MODERATE"] else "kpi-green")

        st.markdown("---")
        k1, k2, k3 = st.columns(3)
        with k1:
            st.markdown(f"""
            <div class="kpi-card {risk_cls}">
                <div class="kpi-label">{html.escape(str(ui.get('k_risk', DEFAULT_UI['k_risk'])))}</div>
                <div class="kpi-value">{html.escape(str(diag.get('risk_label', risk)))}</div>
                <div class="kpi-desc">{html.escape(str(diag.get('driving_advice', '')))}</div>
            </div>
            """, unsafe_allow_html=True)

        with k2:
            st.markdown(f"""
            <div class="kpi-card kpi-cyan">
                <div class="kpi-label">{html.escape(str(ui.get('k_cost', DEFAULT_UI['k_cost'])))}</div>
                <div class="kpi-value">{html.escape(str(ui['not_estimated']))}</div>
                <div class="kpi-desc">{html.escape(str(ui['cost_desc']))}</div>
            </div>
            """, unsafe_allow_html=True)

        with k3:
            st.markdown(f"""
            <div class="kpi-card kpi-green">
                <div class="kpi-label">{html.escape(str(ui.get('k_co2', DEFAULT_UI['k_co2'])))}</div>
                <div class="kpi-value">{html.escape(str(ui['not_measured']))}</div>
                <div class="kpi-desc">{html.escape(str(ui['co2_desc']))}</div>
            </div>
            """, unsafe_allow_html=True)

        st.write("")
        st.subheader(f"🔧 {ui['diagnostic_result']}")
        st.text(diag.get("detailed_explanation", ""))

        st.markdown(f"**{html.escape(str(ui.get('steps_hdr', 'Recommended Action Steps:')))}**")
        for idx, step_txt in enumerate(diag.get("action_steps", []), 1):
            st.text(f"{idx}. {step_txt}")

        report_profile = st.session_state.get("last_vehicle_profile") or {
            "vehicle_label": vehicle_label,
            "car_year": car_year,
            "engine_type": engine_type,
            "mileage": mileage,
            "target_language": target_language
        }
        report_pdf = generate_workshop_pdf(
            car_brand=report_profile["vehicle_label"],
            car_year=report_profile["car_year"],
            engine_type=report_profile["engine_type"],
            mileage=report_profile["mileage"],
            diagnosis=diag,
            eco_data=eco,
            target_language=report_profile["target_language"],
            localized_headers=ui.get("pdf_headers")
        )
        st.download_button(
            label=f"📥 {ui['download_pdf']}",
            data=report_pdf,
            file_name=f"AhmedovsMotors_Report_{report_profile['vehicle_label'].replace(' ', '_')}.pdf",
            mime="application/pdf",
            key="download_diagnostic_pdf_inline",
            use_container_width=True
        )

with tab2:
    st.markdown(f"""
    <div class="module-banner simulator-banner">
        <span class="module-icon">🎓</span>
        <div><strong>{html.escape(str(ui['sim_banner_title']))}</strong><small>{html.escape(str(ui['sim_banner_desc']))}</small></div>
    </div>
    """, unsafe_allow_html=True)
    st.subheader(f"🎓 {ui['sim_title']}")
    st.caption(ui["sim_caption"])
    st.info(ui["sim_info"])

    st.markdown(f"#### 🗺️ {ui['learning_path']}")
    completed_modules = []
    with st.expander(ui["learning_path_expander"], expanded=False):
        st.caption(ui["learning_path_caption"])
        for module in curriculum_items:
            st.markdown(f"**{module['title']}** · {module['level']}")
            st.write(module["objective"])
            for topic_line in module["topics"]:
                st.markdown(f"- {topic_line}")
            if st.checkbox(ui["module_done"], key=f"curriculum_done_{module['id']}"):
                completed_modules.append(module["id"])
        learning_progress = get_learning_progress(completed_modules)
        st.progress(learning_progress["percent"] / 100)
        st.caption(f"{ui['progress']}: {learning_progress['completed']} / {learning_progress['total']} · {learning_progress['percent']}%")
        if learning_progress["next_module"]:
            next_id = learning_progress["next_module"]["id"]
            localized_next = next((item for item in curriculum_items if item.get("id") == next_id), learning_progress["next_module"])
            st.info(f"{ui['next_module']}: {localized_next['title']}")
        else:
            st.success(ui["all_modules_done"])

    st.session_state.setdefault("sim_data", None)
    st.session_state.setdefault("sim_round", 0)
    st.session_state.setdefault("sim_score", 0)
    st.session_state.setdefault("sim_attempted", 0)
    st.session_state.setdefault("sim_checked", False)
    st.session_state.setdefault("sim_history", [])

    score_col, attempts_col, rate_col = st.columns(3)
    score_col.metric(ui["correct_answers"], st.session_state.sim_score)
    attempts_col.metric(ui["cases_completed"], st.session_state.sim_attempted)
    accuracy = (100 * st.session_state.sim_score / st.session_state.sim_attempted) if st.session_state.sim_attempted else 0
    rate_col.metric(ui["learning_accuracy"], f"{accuracy:.0f}%")
    study_tip = get_simulator_recommendation(st.session_state.sim_history)
    if study_tip:
        recommended_module = next(
            (item for item in curriculum_items if item.get("id") == study_tip["module"]["id"]),
            study_tip["module"]
        )
        st.info(
            f"👨‍🏫 {ui['mentor_tip']}: **{sim_topic_labels.get(study_tip['topic'], study_tip['topic'])}** · "
            f"{study_tip['misses']} · {ui['next_module']}: **{recommended_module['title']}**"
        )
    elif st.session_state.sim_attempted:
        st.success(ui["mentor_no_mistakes"])

    sim_topic = st.selectbox(
        ui["topic_label"],
        list(sim_topic_labels.keys()),
        format_func=lambda value: sim_topic_labels.get(value, value),
        key="sim_topic"
    )
    sim_level = st.selectbox(
        ui["level_label"],
        list(sim_level_labels.keys()),
        format_func=lambda value: sim_level_labels.get(value, value),
        key="sim_level"
    )

    if st.button(f"🎲 {ui['new_task']}", use_container_width=True):
        st.session_state.sim_data = None
        st.session_state.sim_checked = False
        st.session_state.sim_round += 1
        with st.spinner(ui["generating_task"]):
            try:
                st.session_state.sim_data = generate_simulator_challenge(
                    target_language, topic=sim_topic, difficulty=sim_level
                )
            except Exception:
                st.error(ui["task_error"])

    if st.session_state.sim_history:
        with st.expander(f"📚 {ui['history']}", expanded=False):
            st.caption(ui["history_caption"])
            for item in reversed(st.session_state.sim_history[-20:]):
                mark = "✅" if item["correct"] else "↻"
                st.write(f'{mark} {item["topic"]} · {item["level"]} · {item["selected"]}')
                if not item["correct"]:
                    st.caption(f'{ui["correct_answer"]}: {item["answer"]}')
                if item["objective"]:
                    st.caption(f'{ui["objective"]}: {item["objective"]}')

    if st.session_state.sim_data:
        sim = st.session_state.sim_data
        st.markdown(f"### 🧰 {ui['task_title']}")
        st.markdown(f"**{ui['learning_objective']}:** {html.escape(sim.get('learning_objective', ''))}")
        st.text(sim.get("scenario", ""))
        with st.expander(f"💡 {ui['mentor_hint']}"):
            st.write(sim.get("mentor_hint", ui["mentor_hint_default"]))

        st.markdown(f"### 🧑‍🔧 {ui['student_answer']}")
        choice = st.radio(
            ui["choose_cause"],
            sim.get("options", []),
            index=None,
            key=f"sim_choice_{st.session_state.sim_round}",
            disabled=st.session_state.sim_checked
        )
        if st.button(f"✅ {ui['check_answer']}", disabled=st.session_state.sim_checked):
            if choice is None:
                st.warning(ui["choose_first"])
            else:
                st.session_state.sim_checked = True
                is_correct = choice == sim["options"][sim["correct_index"]]
                st.session_state.sim_attempted += 1
                if is_correct:
                    st.session_state.sim_score += 1
                st.session_state.sim_history.append({
                    "round": st.session_state.sim_round,
                    "topic": sim_topic,
                    "level": sim_level,
                    "correct": is_correct,
                    "selected": choice,
                    "answer": sim["options"][sim["correct_index"]],
                    "objective": sim.get("learning_objective", "")
                })
                st.rerun()

        if st.session_state.sim_checked:
            correct_opt = sim["options"][sim["correct_index"]]
            selected = st.session_state.get(f"sim_choice_{st.session_state.sim_round}")
            if selected == correct_opt:
                st.success(f"🎉 {ui['correct_feedback']}")
            else:
                st.warning(ui["wrong_feedback"])
                st.markdown(f"**{ui['correct_answer_heading']}** {html.escape(correct_opt)}")
            st.markdown(f"### 👨‍🏫 {ui['teacher_explanation']}")
            st.text(sim.get("mechanic_explanation", ""))
            st.caption(ui["safety_note"])
            if st.button(ui["next_task"], use_container_width=True):
                st.session_state.sim_data = None
                st.session_state.sim_checked = False
                st.session_state.sim_round += 1
                st.rerun()


    st.divider()
    st.subheader(f"🏁 {ui['final_exam']}")
    st.caption(ui["final_exam_caption"])
    st.session_state.setdefault("final_exam_started", False)
    st.session_state.setdefault("final_exam_submitted", False)
    st.session_state.setdefault("final_exam_result", None)

    if st.button(f"📝 {ui['start_exam']}", use_container_width=True):
        st.session_state.final_exam_started = True
        st.session_state.final_exam_submitted = False
        st.session_state.final_exam_result = None
        st.rerun()

    if st.session_state.final_exam_started:
        exam_answers = []
        for q_index, question in enumerate(exam_items, 1):
            st.markdown(f"**{q_index}. {question['question']}**")
            answer = st.radio(
                ui["choose_answer"],
                question["options"],
                index=None,
                key=f"final_exam_answer_{question['id']}",
                disabled=st.session_state.final_exam_submitted,
                label_visibility="collapsed"
            )
            exam_answers.append(answer)

        if not st.session_state.final_exam_submitted:
            if st.button(f"📊 {ui['check_answers']}", type="primary", use_container_width=True):
                if any(answer is None for answer in exam_answers):
                    st.warning(ui["answer_all"])
                else:
                    answer_indexes = [
                        question["options"].index(answer)
                        for question, answer in zip(FINAL_EXAM, exam_answers)
                    ]
                    st.session_state.final_exam_result = grade_final_exam(answer_indexes, questions=exam_items)
                    st.session_state.final_exam_submitted = True
                    st.rerun()

        if st.session_state.final_exam_submitted and st.session_state.final_exam_result:
            result = st.session_state.final_exam_result
            st.metric(ui["final_score"], f"{result['percent']}%")
            st.progress(result["percent"] / 100)
            if result["passed"]:
                st.success(f"{ui['exam_pass']}: {result['correct']} / {result['total']}")
            else:
                st.info(f"{ui['exam_retry']}: {result['correct']} / {result['total']} · {ui['pass_threshold']}: 70%")
            st.markdown(f"**{ui['topic_results']}**")
            for topic, stats in result["topic_stats"].items():
                st.write(f"{topic}: {stats['correct']} / {stats['total']}")
            with st.expander(ui["exam_review"], expanded=True):
                for index, detail in enumerate(result["details"], 1):
                    symbol = "✅" if detail["is_correct"] else "↻"
                    st.markdown(f"{symbol} **{index}. {detail['topic']}**")
                    st.write(detail["explanation"])
            st.caption(ui["session_only"])
            if st.button(ui["restart_exam"]):
                st.session_state.final_exam_started = False
                st.session_state.final_exam_submitted = False
                st.session_state.final_exam_result = None
                for question in exam_items:
                    st.session_state.pop(f"final_exam_answer_{question['id']}", None)
                st.rerun()

with tab3:
    st.subheader(f"📄 {ui['pdf_tab_title']}")
    st.caption(ui["pdf_caption"])
    st.info(ui["pdf_info"])
    if st.session_state.last_diagnosis and st.session_state.last_eco:
        diag = st.session_state.last_diagnosis
        eco = st.session_state.last_eco
        # Bind the report to the exact profile and language used for this assessment.
        report_profile = st.session_state.get("last_vehicle_profile") or {
            "vehicle_label": vehicle_label,
            "car_year": car_year,
            "engine_type": engine_type,
            "mileage": mileage,
            "target_language": target_language
        }
        report_vehicle_label = report_profile["vehicle_label"]
        pdf_bytes = generate_workshop_pdf(
            car_brand=report_vehicle_label,
            car_year=report_profile["car_year"],
            engine_type=report_profile["engine_type"],
            mileage=report_profile["mileage"],
            diagnosis=diag,
            eco_data=eco,
            target_language=report_profile["target_language"],
            localized_headers=ui.get("pdf_headers")
        )

        st.success(f"✅ {ui['pdf_ready']}")
        st.download_button(
            label=f"📥 {ui['download_pdf']}",
            data=pdf_bytes,
            file_name=f"AhmedovsMotors_Report_{report_vehicle_label.replace(' ', '_')}.pdf",
            mime="application/pdf"
        )
    else:
        st.info(ui["pdf_missing"])
