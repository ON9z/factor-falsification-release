#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assert that assets/overview.svg numbers match the factor result JSON files (stdlib only)."""
import json, re, sys, xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def main():
    raw = (ROOT / "assets" / "overview.svg").read_text(encoding="utf-8")
    ET.fromstring(raw)
    text = " ".join(t.strip() for t in re.findall(r">([^<]*)<", raw) if t.strip())
    rows = json.loads((ROOT / "data" / "reverify_factors.json").read_text(encoding="utf-8"))
    verdicts = [r.get("verdict") for r in rows]
    pass_cells = {(r["factor"], r.get("direction"), r["h"]) for r in rows if r.get("verdict") == "PASS"}
    fail_n = sum(1 for v in verdicts if v == "FAIL")
    nosample = [r for r in rows if r.get("verdict") not in ("PASS", "FAIL")]
    assert len(rows) == 42 and len(pass_cells) == 3 and fail_n == 36 and len(nosample) == 3, (len(rows), len(pass_cells), fail_n, len(nosample))
    assert all(r["factor"] == "analyst_rating" for r in nosample)
    p = json.loads((ROOT / "data" / "post_protocol_checks.json").read_text(encoding="utf-8"))
    assert p["ten_gate_pass_cells"] == 3 and p["survivors_after_post_protocol_checks"] == 0
    cells = p["cells"]
    assert {(c["factor"], c.get("direction"), c["horizon"]) for c in cells} == pass_cells
    assert all(c["verdict"] == "PASS" and c["survives"] is False for c in cells)
    assert len(next(c for c in cells if c["factor"] == "analyst_upside")["reasons"]) == 4
    for s in ["42 cells, zero survivors", "Evaluable 39", "Pass ten-gate screen 3",
              "Survive post-protocol checks 0", "36 FAIL", "size h10/h20 (small-cap beta)",
              "analyst_upside h20 (four grounds)"]:
        assert s in text, s
    print("overview.svg matches results: 42 -> 39 -> 3 -> 0; 36 FAIL; 3 no-sample")
    return 0

if __name__ == "__main__":
    sys.exit(main())
