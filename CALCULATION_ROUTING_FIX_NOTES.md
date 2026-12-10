# AVARIX calculation routing fix

## What changed

- Added an `Aircraft wing lift force` calculator to AeroCalc's Aerodynamics registry.
- Added explicit task-intent precedence so a request to calculate lift force is selected before generic aliases such as `air density` / `standard atmosphere`.
- The lift calculator extracts only the four supplied quantities (density, true airspeed, wing area, lift coefficient), computes dynamic pressure and lift, and emits two calculation steps.
- No changes were made to the working frontend files `app/static/app.js` and `app/static/style.css`; the latest supplied versions were retained.

## Regression coverage

- Existing Mach-at-altitude behavior remains: ISA properties are calculated and TAS is requested if missing; supplied TAS completes Mach.
- Lift-force routing selects `lift-force`, not `standard-atmosphere`.
- Lift-force calculation uses the current question's values and returns 38,896.2 N for the supplied test case, with dynamic pressure 3,001.25 Pa and two steps.

## Validation performed

- `python -m py_compile` on chatbot, AeroCalc bridge and AeroCalc aero module.
- `pytest -q app/tests/test_aerocalc_stabilization.py`: 4 passed.

This is a source patch bundle. It has not been installed into the user's PyCharm environment or deployed to a server.
