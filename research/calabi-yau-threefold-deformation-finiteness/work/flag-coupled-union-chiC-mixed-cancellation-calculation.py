"""The new chi_C times r0 mixed system, and no other compatibility test.

Run: uv run --no-project --with sympy python <path>.
The old nonzero chi_E times s0 obstruction is an accepted input, not rerun.
All 33 ambient quadratic companion slots at the new product character are
allowed. No generic-fiber tangent scan or full-family certificate is run.
"""

import json
from fractions import Fraction
from pathlib import Path

unit = Path(__file__).resolve().parents[1]
definitions = unit / "work/flag-coupled-union-r0-mixed-calculation.py"
scope = {"__file__": str(definitions), "__name__": "mixed_definitions"}
exec(definitions.read_text().split("\n# Prior secondary-local")[0], scope)
s, z, mon = scope["s"], scope["z"], scope["mon"]
chi_C = {mon(s.x, z[1]): {mon(s.C, z[0]): Fraction(1)}}

residual = scope["remainder"]({1: chi_C, 2: scope["r0"]})
assert all(mask == 3 for index, mask, term in residual)
column = {(index, term): coefficient
          for (index, mask, term), coefficient in residual.items()}
weight = (18, 0, -15, -1, -2)
report = scope["solve_with_witness"](weight, column)
report.update(
    weight=weight,
    pair=["chi_C", "r0"],
    residual_count=len(column),
    residual=[scope["serialize_row"](key, coefficient)
              for key, coefficient in sorted(column.items())],
)
assert not column
assert report["coefficient_count"] == report["ambient_linear_rank"] == 33
assert report["liftable"] and not report["correction"]
target = unit / "temp/section-ring/coupled-union-chiC-r0-35.json"
target.write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps(report), flush=True)
