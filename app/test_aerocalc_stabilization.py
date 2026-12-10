"""Regression coverage for the AVARIX -> AeroCalc natural-language bridge."""
from aerocalc_bridge import compute


def _rows(result):
    return [row for group in result["groups"] for row in group.get("rows", [])]


def test_isa_mach_at_altitude_requests_only_missing_tas():
    result = compute("find the mach number at 10000m at ISO conditions")
    assert result["calculator"]["id"] == "standard-atmosphere"
    assert result["suggestions"]
    assert "true airspeed" in result["suggestions"][0].lower()
    rows = _rows(result)
    sound_rows = [r for r in rows if r["label"] == "Speed of sound" and r["unit"] == "m/s"]
    assert sound_rows
    assert not result["steps"]


def test_isa_mach_at_altitude_computes_when_tas_is_supplied():
    result = compute(
        "find the mach number at 10000m at ISO conditions "
        "with true airspeed 250 m/s"
    )
    assert result["calculator"]["id"] == "standard-atmosphere"
    assert not result["suggestions"]
    mach_rows = [r for r in _rows(result) if r.get("label") == "Mach number"]
    assert mach_rows
    assert abs(float(mach_rows[-1]["value"]) - (250 / 299.5316602620688)) < 1e-6
    assert len(result["steps"]) >= 2


def test_lift_force_routes_to_lift_calculator_not_atmosphere():
    from aerocalc_bridge import find_calculator

    question = (
        "Calculate the lift force acting on an aircraft wing with air density "
        "1.225 kg/m³, velocity 70 m/s, wing area 16.2 m², and coefficient "
        "of lift 0.8. Show all calculation steps."
    )
    spec = find_calculator(question)
    assert spec is not None
    assert spec["id"] == "lift-force"


def test_lift_force_uses_only_supplied_inputs_and_computes_steps():
    question = (
        "Calculate the lift force acting on an aircraft wing with air density "
        "1.225 kg/m³, velocity 70 m/s, wing area 16.2 m², and coefficient "
        "of lift 0.8. Show all calculation steps."
    )
    result = compute(question)
    assert result["calculator"]["id"] == "lift-force"
    assert result["payload"] == {"rho": 1.225, "V": 70.0, "S": 16.2, "CL": 0.8}
    lift_rows = [r for r in _rows(result) if r["label"] == "Lift force"]
    assert len(lift_rows) == 1
    assert abs(float(lift_rows[0]["value"]) - 38896.2) < 1e-8
    assert len(result["steps"]) == 2
    assert "q = 3001.25 Pa" in result["steps"][0]["result"]
    assert "L = 38896.2 N" in result["steps"][1]["result"]


def test_direct_reynolds_inputs_are_used_and_steps_are_returned():
    question = (
        "Calculate Reynolds number using density 1.225 kg/m³, velocity 50 m/s, "
        "characteristic length 2 m, dynamic viscosity 1.789 × 10^-5 Pa·s. "
        "Show calculation steps."
    )
    result = compute(question)
    assert result["matched"]
    assert result["suggestions"] == []
    rows = _rows(result)
    reynolds = [row for row in rows if row.get("label") == "Reynolds number"]
    assert reynolds
    expected = 1.225 * 50 * 2 / (1.789e-5)
    assert abs(float(reynolds[0]["value"]) - expected) / expected < 1e-9
    assert any(step.get("title") == "Reynolds number" for step in result["steps"])


def test_direct_reynolds_missing_input_requests_only_missing_value():
    result = compute(
        "Calculate Reynolds number with density 1.225 kg/m³, velocity 50 m/s "
        "and characteristic length 2 m."
    )
    assert result["matched"]
    assert "dynamic viscosity" in result["suggestions"][0].lower()
    assert not result["steps"]
