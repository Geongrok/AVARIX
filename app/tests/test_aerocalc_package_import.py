import aerocalc_bridge


def test_aerocalc_is_available_and_registry_is_loaded():
    info = aerocalc_bridge.info()
    assert info["available"] is True, info.get("error")
    assert info["calculators"] >= 50
    assert info["categories"] >= 8


def test_reynolds_request_matches_engineering_calculator():
    question = (
        "Calculate the Reynolds number for an aircraft wing with air density "
        "1.225 kg/m³, velocity 50 m/s, characteristic length 2 m, and "
        "dynamic viscosity 1.789 × 10⁻⁵ Pa·s. Show all calculation steps."
    )
    spec = aerocalc_bridge.find_calculator(question)
    assert spec is not None
    assert spec["id"] == "reynolds-similarity"
