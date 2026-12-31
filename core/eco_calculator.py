def calculate_impact(severity: str, engine_type: str, monthly_km: int = 1500) -> dict:
    """
    Nosozlik darajasi va dvigatel turiga qarab oylik ortiqcha yonilg'i sarfi,
    CO2 zarari (kg) va taxminiy ta'mirlash xarajatini hisoblaydi.
    """
    # Dvigatel turi bo'yicha o'rtacha bazaviy sarf (100 km uchun litr/kub)
    base_consumption = {
        "Petrol / Benzin": 8.5,
        "Petrol + CNG (Metan/Propan)": 9.5,
        "Diesel / Dizel": 7.5,
        "Hybrid / Gibrid": 5.0,
        "Electric / Elektromobil": 0.0
    }

    liters_per_100 = base_consumption.get(engine_type, 8.5)

    # Nosozlik darajasiga qarab ortiqcha yoqilg'i isrofi (%) va narx oralig'i ($)
    if severity == "CRITICAL":
        waste_percent = 0.25  # +25% ortiqcha sarf
        repair_cost = "$120 – $450+"
    elif severity == "HIGH":
        waste_percent = 0.15  # +15% ortiqcha sarf
        repair_cost = "$60 – $180"
    elif severity == "MODERATE":
        waste_percent = 0.08  # +8% ortiqcha sarf
        repair_cost = "$25 – $85"
    else:
        waste_percent = 0.02  # +2% profilaktika
        repair_cost = "$10 – $35"

    if liters_per_100 == 0.0:
        extra_co2_kg = 0.0
        fuel_saved_percent = 0
    else:
        monthly_liters = (monthly_km / 100.0) * liters_per_100
        extra_liters = monthly_liters * waste_percent
        # 1 litr benzin yonganda o'rtacha 2.31 kg CO2 ajralib chiqadi
        extra_co2_kg = round(extra_liters * 2.31, 1)
        fuel_saved_percent = int(waste_percent * 100)

    return {
        "repair_cost": repair_cost,
        "extra_co2_kg": extra_co2_kg,
        "fuel_saved_percent": fuel_saved_percent
    }
