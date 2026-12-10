"""Top-level AeroCalc package.

Expose the calculation core. Calculator modules are registered by
``aerocalc.modules.load_all`` when the AVARIX bridge initializes.
"""

from . import core

__all__ = ["core"]
