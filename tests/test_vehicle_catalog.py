from core.vehicle_catalog import OTHER_OPTION, VEHICLE_CATALOG, get_models


def test_lada_catalog_includes_classic_2107():
    assert "2107" in get_models("Lada")


def test_common_global_makes_are_available():
    for make in ("Toyota", "Mercedes-Benz", "BMW", "Chevrolet", "Hyundai", "Lada"):
        assert make in VEHICLE_CATALOG


def test_unknown_make_still_allows_manual_model_entry():
    assert get_models("A make not yet listed") == [OTHER_OPTION]
