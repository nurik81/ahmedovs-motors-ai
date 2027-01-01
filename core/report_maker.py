import os
from datetime import datetime
from fpdf import FPDF

PDF_HEADERS = {
    "O'zbekcha (Uzbek)": {
        "s1": "1. AVTOMOBIL PROFILI",
        "s2": "2. DIAGNOSTIKA XULOSASI VA XAVFSIZLIK",
        "s3": "3. TEXNIK TUSHUNTIRISH",
        "s4": "4. USTAXONA UCHUN AMALIY QADAMLAR",
        "s5": "5. MOLIYAVIY VA EKOLOGIK MA'LUMOTLAR HOLATI",
        "brand": "Marka va Model", "eng": "Dvigatel", "odo": "Masofa", "conf": "Baholash holati",
        "risk": "Xavf Darajasi", "fault": "Asosiy Nosozlik", "adv": "Xavfsizlik Maslahati",
        "rep": "Ta'mirlash", "co2": "CO2 Yuklama", "fuel": "Yoqilg'i Isrofi"
    },
    "Deutsch (German)": {
        "s1": "1. FAHRZEUGPROFIL",
        "s2": "2. DIAGNOSEZUSAMMENFASSUNG & SICHERHEIT",
        "s3": "3. TECHNISCHE ERKLÄRUNG",
        "s4": "4. EMPFOHLENE WERKSTATTSCHRITTE",
        "s5": "5. STATUS NICHT VERIFIZIERTER KOSTEN- & UMWELTDATEN",
        "brand": "Marke & Modell", "eng": "Motortyp", "odo": "Kilometerstand", "conf": "Bewertungsstatus",
        "risk": "Risikostufe", "fault": "Hauptfehler", "adv": "Sicherheitshinweis",
        "rep": "Reparatur", "co2": "CO2-Last", "fuel": "Mehrverbrauch"
    },
    "Русский (Russian)": {
        "s1": "1. ПРОФИЛЬ АВТОМОБИЛЯ",
        "s2": "2. РЕЗЮМЕ ДИАГНОСТИКИ И БЕЗОПАСНОСТЬ",
        "s3": "3. ТЕХНИЧЕСКОЕ ОБЪЯСНЕНИЕ",
        "s4": "4. РЕКОМЕНДУЕМЫЕ ДЕЙСТВИЯ ДЛЯ СТО",
        "s5": "5. СТАТУС ФИНАНСОВЫХ И ЭКОЛОГИЧЕСКИХ ДАННЫХ",
        "brand": "Марка и модель", "eng": "Двигатель", "odo": "Пробег", "conf": "Статус оценки",
        "risk": "Уровень риска", "fault": "Основная неисправность", "adv": "Совет по безопасности",
        "rep": "Ремонт", "co2": "Выброс CO2", "fuel": "Перерасход"
    }
}

DEFAULT_PDF_HEADERS = {
    "s1": "1. VEHICLE PROFILE",
    "s2": "2. DIAGNOSTIC SUMMARY & SAFETY STATUS",
    "s3": "3. TECHNICAL EXPLANATION",
    "s4": "4. RECOMMENDED WORKSHOP ACTION STEPS",
    "s5": "5. UNVERIFIED COST & ENVIRONMENTAL DATA STATUS",
    "brand": "Brand & Model", "eng": "Engine Type", "odo": "Odometer", "conf": "Assessment status",
    "risk": "RISK LEVEL", "fault": "Primary Fault", "adv": "Safety Advice",
    "rep": "Est. Repair", "co2": "CO2 Load", "fuel": "Fuel Waste"
}

PDF_NOTES = {
    "O'zbekcha (Uzbek)": (
        "Ta'mirlash xarajatlari va ekologik ko'rsatkichlar mustaqil ravishda o'lchanmagan yoki tasdiqlanmagan. "
        "Ishonchli hisob-kitob uchun avtomobilning haqiqiy yoqilg'i turi, sarfi, mahalliy narxlar "
        "va tasdiqlangan nosozlik ma'lumotlari kerak. Shu sababli ushbu hisobotda taxminiy tejamkorlik "
        "yoki ta'mirlash narxi keltirilmaydi."
    ),
    "Deutsch (German)": (
        "Reparaturkosten und Umweltwerte wurden nicht unabhängig gemessen oder bestätigt. "
        "Eine verlässliche Schätzung erfordert die tatsächliche Kraftstoffart und den Verbrauch, "
        "örtliche Preise sowie bestätigte Fehlerdaten. Daher enthält dieser Bericht keine spekulativen "
        "Einsparungen oder Reparaturkosten."
    ),
    "Русский (Russian)": (
        "Стоимость ремонта и экологические показатели не были независимо измерены или подтверждены. "
        "Для достоверной оценки нужны фактический тип топлива и расход, местные цены и подтверждённые "
        "данные о неисправности. Поэтому в отчёте не приводятся предположительные суммы экономии "
        "или стоимости ремонта."
    )
}

def get_pdf_note(target_language: str) -> str:
    """Return a clear, language-appropriate note about unverified cost and environmental data."""
    target_language = target_language if isinstance(target_language, str) else "English"
    language_key = target_language.split(" ", 1)[-1] if " " in target_language else target_language
    return PDF_NOTES.get(target_language, PDF_NOTES.get(language_key,
        "Environmental and cost figures are not independently measured or verified. "
        "A reliable estimate requires the vehicle's actual fuel type, consumption, local prices, "
        "and confirmed fault data. This report therefore does not present speculative savings or repair costs."
    ))

def _find_unicode_font() -> str | None:
    """Windows va Linux (Streamlit Cloud) tizimlaridagi Unicode TTF shriftni topadi."""
    candidates = [
        r"C:\Windows\Fonts\arial.ttf",
        r"C:\Windows\Fonts\segoeui.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        "/usr/share/fonts/truetype/freefont/FreeSans.ttf"
    ]
    for path in candidates:
        if os.path.exists(path):
            return path
    return None

def _clean_text(text: str, has_unicode: bool) -> str:
    """Preserve all characters when a Unicode font is available."""
    if text is None:
        return ""
    text = str(text)
    if not text:
        return ""
    replacements = {"‘": "'", "’": "'", "ʻ": "'", "ʼ": "'", "“": '"', "”": '"', "—": "-", "–": "-", "₂": "2", "•": "|"}
    for k, v in replacements.items():
        text = text.replace(k, v)
    if has_unicode:
        return text
    return text.encode("latin-1", "replace").decode("latin-1")

class AhmedovReportPDF(FPDF):
    def __init__(self, font_path: str | None = None, report_labels: dict | None = None):
        super().__init__()
        self.report_labels = report_labels or {}
        self.font_family_name = "Helvetica"
        self.has_unicode = False
        if font_path:
            try:
                self.add_font("UniFont", "", font_path)
                self.add_font("UniFont", "B", font_path)
                self.add_font("UniFont", "I", font_path)
                self.font_family_name = "UniFont"
                self.has_unicode = True
            except Exception:
                self.font_family_name = "Helvetica"
                self.has_unicode = False

    def header(self):
        self.set_fill_color(11, 14, 20)
        self.rect(0, 0, 210, 38, "F")

        self.set_draw_color(0, 212, 255)
        self.set_line_width(0.8)
        self.line(10, 38, 200, 38)

        # Qalqon logotip
        self.set_fill_color(22, 30, 44)
        self.set_draw_color(0, 212, 255)
        self.polygon([(22, 6), (34, 9), (31, 26), (22, 32), (13, 26), (10, 9)], style="FD")
        self.set_font(self.font_family_name, "B", 10)
        self.set_text_color(0, 212, 255)
        self.set_xy(10, 15)
        self.cell(24, 6, "AM", align="C")

        # Kompaniya sarlavhasi
        self.set_xy(40, 8)
        self.set_font(self.font_family_name, "B", 16)
        self.set_text_color(255, 255, 255)
        self.cell(160, 8, "AHMEDOV'S MOTORS AI", ln=True)

        self.set_x(40)
        self.set_font(self.font_family_name, "B", 9)
        self.set_text_color(0, 212, 255)
        self.cell(160, 5, self.report_labels.get("report_subtitle", "AI-ASSISTED VEHICLE INFORMATION REPORT"), ln=True)

        self.set_x(40)
        self.set_font(self.font_family_name, "", 8)
        self.set_text_color(160, 174, 192)
        self.cell(160, 5, self.report_labels.get("report_notice", "Preliminary educational information — not an official inspection or certificate"), ln=True)
        self.ln(10)

    def footer(self):
        self.set_y(-18)
        self.set_draw_color(200, 210, 220)
        self.line(10, self.get_y(), 200, self.get_y())
        self.set_font(self.font_family_name, "I", 8)
        self.set_text_color(100, 116, 139)
        self.cell(0, 10, self.report_labels.get("report_footer", "Generated with Ahmedov's Motors AI | AI-assisted preliminary information"), align="C")

def generate_workshop_pdf(
    car_brand: str,
    car_year: int,
    engine_type: str,
    mileage: int,
    diagnosis: dict,
    eco_data: dict,
    target_language: str,
    localized_headers: dict | None = None
) -> bytes:
    # Treat model- and localization-provided values as untrusted display data.
    if not isinstance(diagnosis, dict):
        diagnosis = {}
    if not isinstance(eco_data, dict):
        eco_data = {}
    if not isinstance(target_language, str):
        target_language = "English"
    raw_headers = localized_headers if isinstance(localized_headers, dict) else {}
    # FPDF header/footer write these labels directly; normalize them before passing
    # them to the PDF object so nested AI/localization values cannot break .cell().
    safe_headers = {
        str(key): str(value)
        for key, value in raw_headers.items()
        if value is not None and isinstance(key, str)
    }
    raw_steps = diagnosis.get("action_steps", [])
    action_steps = raw_steps if isinstance(raw_steps, (list, tuple)) else []
    font_path = _find_unicode_font()
    pdf = AhmedovReportPDF(font_path=font_path, report_labels=safe_headers)
    fn = pdf.font_family_name
    u = pdf.has_unicode
    language_key = target_language.split(" ", 1)[-1] if " " in target_language else target_language
    h = dict(PDF_HEADERS.get(target_language, PDF_HEADERS.get(language_key, DEFAULT_PDF_HEADERS)))
    h.update(safe_headers)

    pdf.set_left_margin(10)
    pdf.set_right_margin(10)
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=22)

    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    risk_lvl = diagnosis.get("risk_level", "MODERATE")

    pdf.set_x(10)
    pdf.set_font(fn, "", 9)
    pdf.set_text_color(80, 90, 105)
    pdf.cell(95, 6, f"Date: {now}", border=0)
    pdf.cell(95, 6, _clean_text(f"Language: {target_language}", u), border=0, align="R", ln=True)
    pdf.ln(3)

    pdf.set_x(10)
    pdf.set_fill_color(240, 244, 248)
    pdf.set_font(fn, "B", 11)
    pdf.set_text_color(15, 23, 42)
    pdf.cell(190, 8, _clean_text(f"  {h['s1']}", u), fill=True, ln=True)
    pdf.ln(2)

    pdf.set_x(10)
    pdf.set_font(fn, "", 10)
    pdf.set_text_color(30, 41, 59)
    pdf.cell(95, 7, _clean_text(f"{h['brand']}: {car_brand} ({car_year})", u), border=1)
    pdf.cell(95, 7, _clean_text(f"{h['eng']}: {engine_type}", u), border=1, ln=True)
    pdf.set_x(10)
    pdf.cell(95, 7, _clean_text(f"{h['odo']}: {mileage:,} km", u), border=1)
    pdf.cell(95, 7, _clean_text(f"{h['conf']}: {h.get('assessment', 'Preliminary / unverified')}", u), border=1, ln=True)
    pdf.ln(5)

    pdf.set_x(10)
    pdf.set_fill_color(240, 244, 248)
    pdf.set_font(fn, "B", 11)
    pdf.set_text_color(15, 23, 42)
    pdf.cell(190, 8, _clean_text(f"  {h['s2']}", u), fill=True, ln=True)
    pdf.ln(2)

    if risk_lvl == "CRITICAL":
        pdf.set_text_color(220, 38, 38)
    elif risk_lvl in ["HIGH", "MODERATE"]:
        pdf.set_text_color(217, 119, 6)
    else:
        pdf.set_text_color(22, 163, 74)

    pdf.set_x(10)
    pdf.set_font(fn, "B", 11)
    pdf.cell(190, 7, _clean_text(f"{h['risk']}: {diagnosis.get('risk_label', risk_lvl)} [{risk_lvl}]", u), ln=True)

    pdf.set_x(10)
    pdf.set_text_color(15, 23, 42)
    pdf.set_font(fn, "B", 10)
    pdf.multi_cell(190, 6, _clean_text(f"{h['fault']}: {diagnosis.get('primary_diagnosis', '')}", u))
    pdf.ln(1)

    pdf.set_x(10)
    pdf.set_font(fn, "I", 10)
    pdf.multi_cell(190, 6, _clean_text(f"{h['adv']}: {diagnosis.get('driving_advice', '')}", u))
    pdf.ln(4)

    pdf.set_x(10)
    pdf.set_fill_color(240, 244, 248)
    pdf.set_font(fn, "B", 11)
    pdf.set_text_color(15, 23, 42)
    pdf.cell(190, 8, _clean_text(f"  {h['s3']}", u), fill=True, ln=True)
    pdf.ln(2)

    pdf.set_x(10)
    pdf.set_font(fn, "", 10)
    pdf.set_text_color(51, 65, 85)
    pdf.multi_cell(190, 6, _clean_text(diagnosis.get("detailed_explanation", ""), u))
    pdf.ln(4)

    pdf.set_x(10)
    pdf.set_fill_color(240, 244, 248)
    pdf.set_font(fn, "B", 11)
    pdf.set_text_color(15, 23, 42)
    pdf.cell(190, 8, _clean_text(f"  {h['s4']}", u), fill=True, ln=True)
    pdf.ln(2)

    pdf.set_font(fn, "", 10)
    for i, step in enumerate(action_steps, 1):
        pdf.set_x(10)
        pdf.multi_cell(190, 6, _clean_text(f"{i}. {step}", u))
    pdf.ln(4)

    pdf.set_x(10)
    pdf.set_fill_color(240, 244, 248)
    pdf.set_font(fn, "B", 11)
    pdf.set_text_color(15, 23, 42)
    pdf.cell(190, 8, _clean_text(f"  {h['s5']}", u), fill=True, ln=True)
    pdf.ln(2)

    pdf.set_x(10)
    pdf.set_font(fn, "", 9)
    pdf.set_text_color(71, 85, 105)
    pdf.multi_cell(190, 6, _clean_text((h.get("note") or get_pdf_note(target_language)), u))

    return bytes(pdf.output())
