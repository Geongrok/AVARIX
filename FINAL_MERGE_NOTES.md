# AVARIX consolidated project build

This folder is the consolidated continuation build assembled from the uploaded project and patch archives.

## Merge decisions
- Base project/data: `AVARIX_complete_calculation_fix.zip` (retains the supplied private knowledge-base/vector-store files and project data).
- Calculation routing and AeroCalc import fixes: applied the newer source files from `AVARIX_aerocalc_import_routing_fix.zip`, including `app/chatbot.py`, `app/aerocalc_bridge.py`, the AeroCalc package initializer, and regression tests.
- Frontend: applied `style.css` and `app.js` from `AVARIX_mach_visual_patch.zip`.
  - Retains the original deep-navy page background.
  - Applies sharper 4px geometry to main cards and controls.
  - Adds the three-column related-visual layout on wide screens, two columns on medium screens, and one on mobile.
  - Retains per-answer expandable content and answer-associated visuals.
- Service worker cache key bumped from `avarix-static-v2` to `avarix-static-v3` so updated static assets are installed instead of reusing the old cached frontend.
- Preserved the base project's private cache and data files; did not replace them with patch archives that omitted them.
- Did not include local `.env`, virtual environments, or generated Python/test caches.

## Validation performed in the build workspace
- Python compile-all: passed.
- `PYTHONPATH=.:app pytest -q app/tests`: 10 passed.
- AeroCalc import: available.
- Reynolds Unicode input: recognized as `reynolds-similarity`; structured output included the formula and result `6,847,400.8`.
- Lift-force input: recognized as `lift-force`; summary result `76,531.9 N`.
- These checks were run against the extracted merged source, not the user's local Windows/PyCharm runtime. Restart and verify in the target environment after replacing the project.

## Important
The original latest full-project uploads `AVARIX.zip` and `AVARIX (2).zip` were unreadable as ZIP archives in this session, so this consolidated build is based on the readable complete-calculation archive plus the readable subsequent patches listed above. It is not claimed to contain any uninspectable changes that may have existed only in those damaged uploads.
