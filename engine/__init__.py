"""nxus value engine: a small, auditable pricing model in pure Python.

Public surface:

- :class:`Activity`, :class:`Constraint`, :class:`ValueResult` and
  :func:`solve` -- the linear value model and its shadow prices.
- :func:`claim_quantity`, :func:`claim_value`, :func:`convertible_amount`,
  :func:`issue_claim` -- turning a verified contribution into a claim.
- :func:`clear` -- multilateral netting before settlement.

No third-party packages are imported anywhere in this package.
"""

from .claim import claim_quantity, claim_value, clear, convertible_amount, issue_claim
from .shadow_price import Activity, Constraint, ValueResult, solve

__all__ = [
    "Activity",
    "Constraint",
    "ValueResult",
    "solve",
    "claim_quantity",
    "claim_value",
    "convertible_amount",
    "issue_claim",
    "clear",
]
