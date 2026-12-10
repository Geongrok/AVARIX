# AVARIX stabilization patch

## Updated files
- `app/aerocalc_bridge.py`
  - Prioritizes Standard Atmosphere for Mach-at-altitude ISA/ISO questions.
  - Calculates local atmospheric properties without fabricating aircraft velocity.
  - Requests true airspeed only when it is absent.
  - If TAS is explicitly supplied, computes Mach using the local speed of sound and appends explicit calculation steps.
  - Activates optional flow inputs only when a velocity is actually present.
- `app/chatbot.py`
  - Updates the routing/memory documentation to match the existing five-turn window.
  - Context resolution now scores the last five turns and selects the most relevant recent topic rather than always selecting the immediately previous turn.
- `app/static/app.js`
  - Each answer now owns its visual collection, so later questions do not overwrite earlier answer images.
  - User questions and assistant answers are individually expandable/collapsible.
  - Retains the existing AeroCalc step renderer.
- `app/static/style.css`
  - Adds a restrained light slate/blue palette, sharper 4px corners and clearer text contrast without changing the layout structure.
- `app/tests/test_aerocalc_stabilization.py`
  - Adds two regression tests for missing-TAS and supplied-TAS Mach-at-altitude behaviour.

## Validation
- Python compilation: passed for `app/chatbot.py`, `app/aerocalc_bridge.py`, and `app/main.py`.
- JavaScript syntax check (`node --check app/static/app.js`): passed.
- New regression tests: 2 passed.
- Existing `aerocalc/tests/test_steps_api.py` could not be collected in this environment because its `from app import app` import resolves to the AVARIX `app` package, which does not export that symbol. This is a test-runner/import-path issue; it is not reported as a passing test.

## Important
This is a source patch bundle, not a deployed release. The zip intentionally excludes `.env`, `.git`, `avarix_users.db`, and cache data. Keep the live environment secrets and user database outside this bundle.
