import aerocalc_bridge


def test_reynolds_with_unicode_superscript_viscosity_routes_and_computes():
    question = (
        "Calculate the Reynolds number for an aircraft wing with air density "
        "1.225 kg/m³, velocity 50 m/s, characteristic length 2 m, and "
        "dynamic viscosity 1.789 × 10⁻⁵ Pa·s. Show all calculation steps."
    )
    match = aerocalc_bridge.find_calculator(question)
    assert match is not None
    assert match["id"] == "reynolds-similarity"

    values = aerocalc_bridge._direct_reynolds_values(question)
    assert values == {"rho": 1.225, "V": 50.0, "L": 2.0, "mu": 1.789e-5}

    result = aerocalc_bridge.compute(question)
    assert result is not None
    assert result["matched"] is True
    assert result["error"] == ""
    assert result["match_name"] == "Reynolds number (direct fluid properties)"
    assert abs(result["groups"][1]["rows"][0]["value"] - 6_847_400.78246) < 1
    assert result["steps"]


def test_reynolds_with_decimal_viscosity_routes_and_computes():
    question = (
        "Calculate Reynolds number: density 1.225, velocity 50, "
        "characteristic length 2, dynamic viscosity 0.00001789 Pa.s."
    )
    values = aerocalc_bridge._direct_reynolds_values(question)
    assert values["mu"] == 0.00001789
    result = aerocalc_bridge.compute(question)
    assert result is not None and result["error"] == ""
