# AVARIX Reynolds-number parsing fix

## Root cause
The direct Reynolds input parser accepted ASCII exponent forms such as `1.789 × 10^-5`, but did not normalize Unicode superscript exponent characters. For the commonly displayed `1.789 × 10⁻⁵ Pa·s`, it could read the viscosity as `1.789 Pa·s` (100,000 times too large). In some deployed versions, a Reynolds request also fell through to the generic Math Engine rather than the AeroCalc Reynolds route.

## Patch
- Normalize Unicode superscript digits and signs before parsing scientific notation.
- Preserve AeroCalc Reynolds calculator matching and direct use of density, velocity, characteristic length and dynamic viscosity.
- Add regression tests for the exact Unicode-formatted request and a decimal viscosity form.

## Expected test case
rho = 1.225 kg/m^3; V = 50 m/s; L = 2 m; mu = 1.789e-5 Pa.s
Re = rho*V*L/mu = 6,847,400.78 (approximately 6.8474e6)

## Validation
`PYTHONPATH=.:app pytest -q app/tests` -> 8 passed.
`python -m py_compile app/aerocalc_bridge.py app/chatbot.py` -> passed.

This is a source patch only. It has not been installed into the user's PyCharm environment or deployed.
