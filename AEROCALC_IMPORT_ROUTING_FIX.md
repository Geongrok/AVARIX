# AeroCalc package loading and routing fix

## Root cause found in the uploaded AVARIX source

AeroCalc was not being imported by the AVARIX bridge. Two package-layout problems combined:

1. `app/aerocalc_bridge.py` added the `AVARIX/aerocalc` package directory itself to `sys.path`, although Python needs the package's parent (`AVARIX`) to resolve `import aerocalc`.
2. `aerocalc/__init__.py` contained the contents intended for `aerocalc/modules/__init__.py`. Its `from .. import core` relative import is invalid when `aerocalc` is imported as a top-level package.

As a result, the bridge caught the import exception, set `_AVAILABLE = False`, and `find_calculator()` returned `None`. The chatbot's priority guard therefore had no AeroCalc match and allowed the general Math Engine to intercept the Reynolds request. This is why changing the Math Engine parser alone could not fix the routing.

## Changes

- Corrected the bridge's `sys.path` entry to the AVARIX project root.
- Replaced the malformed top-level `aerocalc/__init__.py` with a proper package initializer. Calculator module registration remains in `aerocalc/modules/__init__.py`.
- Added regression tests asserting AeroCalc loads its calculator registry and the Unicode Reynolds request matches `reynolds-similarity`.
- Preserved the existing Reynolds Unicode parsing and calculation logic.

## Validation

- AeroCalc bridge reports available: true.
- Registry loads 58 calculators across 9 categories.
- The reported Reynolds request matches `reynolds-similarity` and computes approximately `6,847,401`.
- `pytest -q app/tests/test_reynolds_routing.py app/tests/test_aerocalc_stabilization.py app/tests/test_aerocalc_package_import.py`: 10 passed.

This is a source patch bundle; it has not been installed into the user's local PyCharm environment or deployed.
