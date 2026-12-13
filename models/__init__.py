"""The nxus models layer: resource accounting and plan comparison.

Two things live here, and they are deliberately separate:

- :mod:`models.resource_accounting` does arithmetic on recorded plot
  bookkeeping. It does not convert units, price carbon or invent coefficients.
- :mod:`models.shadow_price_model` scores fixed activity plans against the
  synthetic scenario, using the optimiser in :mod:`engine.shadow_price` for the
  baseline only.

Neither module is a second optimiser.
"""

__all__ = ["resource_accounting", "shadow_price_model"]
