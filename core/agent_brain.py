import os
import json
import time
from google import genai
from google.genai import types
from PIL import Image
import io

MODEL_PROVIDER = os.getenv("MODEL_PROVIDER", "gemini_free")

# Agar 1-model band bo'lsa (503 xato), avtomatik keyingi modellarga o'tadi
FALLBACK_MODELS = [
    "gemini-3.5-flash-lite",
    "gemini-3.5-flash",
    "gemini-2.5-flash-lite"
]

def get_gemini_client():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY topilmadi! .env faylini tekshiring.")
    return genai.Client(api_key=api_key)

def _call_with_fallback(client, contents, config):
    """
    Server band bo'lsa (503/429), avtomatik ravishda boshqa modelga o'tib natija oladi.
    """
    last_error = None
    for model_name in FALLBACK_MODELS:
        for attempt in range(2):
            try:
                return client.models.generate_content(
                    model=model_name,
                    contents=contents,
                    config=config
                )
            except Exception as e:
                last_error = e
                err_str = str(e)
                if "503" in err_str or "429" in err_str or "UNAVAILABLE" in err_str:
                    time.sleep(0.8)
                    continue
                break
    raise last_error

def _clean_json(raw_text: str) -> dict:
    txt = raw_text.strip()
    if txt.startswith("```"):
        txt = txt.split("\n", 1)[-1]
        if txt.endswith("```"):
            txt = txt[:-3].strip()
    return json.loads(txt, strict=False)

def run_diagnostic_agent(
    car_brand: str,
    car_year: int,
    engine_type: str,
    mileage: int,
    symptoms_text: str,
    target_language: str,
    audio_bytes: bytes = None,
    audio_mime: str = None,
    image_bytes: bytes = None
) -> dict:
    client = get_gemini_client()

    system_instruction = f"""
    You are 'Ahmedov's Motors AI', an expert master automotive mechanic and diagnostic AI agent built by Nurmuhammadjon Ahmedov.
    Analyze the vehicle details, symptom description, and any attached engine audio or dashboard warning light photo.

    CRITICAL RULES:
    1. Respond 100% in the following language: {target_language}.
    2. Be practical, accurate, and explain technical issues in clear terms any driver can understand.
    3. Return ONLY a valid JSON object (no markdown fences) with these exact keys:
       - "risk_level": Must be strictly one of ["LOW", "MODERATE", "HIGH", "CRITICAL"]
       - "risk_label": Translated risk level label in {target_language}
       - "primary_diagnosis": Short title of the most likely fault in {target_language}
       - "confidence_percent": Integer from 60 to 98
       - "detailed_explanation": Clear step-by-step explanation of why this happens and what parts are involved, in {target_language}
       - "action_steps": List of 3 clear next steps for the driver/mechanic in {target_language}
       - "driving_advice": Short safety advice (e.g., safe to drive to workshop, max 50 km/h, or stop immediately) in {target_language}
    """

    user_prompt = f"""
    Vehicle Profile:
    - Brand & Model: {car_brand}
    - Year: {car_year}
    - Engine Type: {engine_type}
    - Mileage: {mileage} km
    - Reported Symptoms: {symptoms_text if symptoms_text else "Audio/Image diagnostic requested"}
    """

    contents = [user_prompt]

    if audio_bytes and audio_mime:
        contents.append(
            types.Part.from_bytes(data=audio_bytes, mime_type=audio_mime)
        )

    if image_bytes:
        img = Image.open(io.BytesIO(image_bytes))
        contents.append(img)

    config = types.GenerateContentConfig(
        system_instruction=system_instruction,
        temperature=0.3,
        response_mime_type="application/json"
    )

    response = _call_with_fallback(client, contents, config)

    try:
        return _clean_json(response.text)
    except Exception:
        return {
            "risk_level": "MODERATE",
            "risk_label": "Moderate",
            "primary_diagnosis": "Diagnostic Analysis",
            "confidence_percent": 85,
            "detailed_explanation": response.text,
            "action_steps": ["Inspect engine bay", "Scan OBD-II codes", "Consult workshop"],
            "driving_advice": "Drive carefully to the nearest service center."
        }

def generate_simulator_challenge(target_language: str) -> dict:
    client = get_gemini_client()

    prompt = f"""
    Create a realistic automotive repair diagnostic challenge for a technical college student learning auto mechanics.
    Respond 100% in {target_language}.
    Return ONLY a valid JSON object with keys:
    - "scenario": A realistic description of a car arriving at the workshop with specific symptoms (sound, smoke, behavior).
    - "options": A list of 4 possible root causes (only 1 is correct).
    - "correct_index": Integer (0, 1, 2, or 3) of the correct option.
    - "mechanic_explanation": Detailed explanation of why that part failed and how to fix it properly.
    """

    config = types.GenerateContentConfig(
        temperature=0.7,
        response_mime_type="application/json"
    )
    response = _call_with_fallback(client, prompt, config)
    return _clean_json(response.text)

def translate_ui_strings(base_ui: dict, target_language: str) -> dict:
    if target_language == "English":
        return base_ui

    clean_lang = target_language.split("(")[-1].replace(")", "").strip() if "(" in target_language else target_language

    client = get_gemini_client()
    prompt = f"""
    You are a professional UI localizer. Translate all JSON values into {clean_lang} ({target_language}).
    Rules:
    1. Keep all JSON keys strictly unchanged in English.
    2. Keep emojis intact.
    3. Escape any internal double quotes properly so the output is 100% valid JSON.
    4. Output ONLY raw JSON without markdown backticks.

    Input JSON:
    {json.dumps(base_ui, ensure_ascii=False)}
    """
    try:
        config = types.GenerateContentConfig(
            temperature=0.1,
            response_mime_type="application/json"
        )
        response = _call_with_fallback(client, prompt, config)
        translated = _clean_json(response.text)
        return {**base_ui, **translated}
    except Exception:
        return base_ui
