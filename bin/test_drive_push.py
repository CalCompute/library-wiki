"""Check that a raw/ path of any length fits Drive's 124-byte limit on each property and reads back whole.
Run: .venv/bin/python bin/test_drive_push.py"""
import os
import sys

sys.argv = sys.argv[:1]
sys.path.insert(0, os.path.dirname(__file__))
import drive_push as d

for name in ["raw/web/short.pdf",
             "raw/web/2026-12-26 HHS Implementation Guidance for PIs and Institutions on Stopping High-Risk Life Sciences Research 2026-12.pdf",
             "raw/web/" + "\u2019\u00e9" * 150 + ".pdf"]:
    props = d.raw_props(os.path.join(d.ROOT, name))
    assert all(len((k + v).encode("utf-8")) <= 124 for k, v in props.items()), props
    assert d.raw_of({"appProperties": dict(props, library="pushed")}) == name
assert d.raw_props(os.path.join(d.ROOT, "raw/web/short.pdf")) == {"raw": "raw/web/short.pdf"}  # short paths as before
assert d.raw_of({}) == ""
print("test_drive_push ok")
