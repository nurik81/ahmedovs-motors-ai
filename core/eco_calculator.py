def calculate_impact(severity: str, engine_type: str, monthly_km: int = 1500) -> dict:
    """
    Return only evidence-supported impact fields.

    A severity label alone cannot establish excess fuel use, emissions, or repair
    cost. Those require measured consumption, fuel type, confirmed fault data,
    local prices, and an appropriate emissions factor.
    """
    return {
        "repair_cost": None,
        "extra_co2_kg": None,
        "fuel_saved_percent": None,
        "estimate_available": False,
        "estimate_note": (
            "Not estimated: measured vehicle consumption, confirmed fault, "
            "fuel details, and local repair prices are required."
        )
    }
