#!/usr/bin/env python3
"""Run: python3 bin/test_grab.py. Checks grab.py's thin-file test."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from grab import thin

compact = '{"rows":[' + ",".join('{"a":%d,"b":"x%d"}' % (i, i) for i in range(60)) + "]}"
assert len(compact.split()) < 50 and not thin(compact, "json")  # few spaces, much text: passes
assert thin('{"a":1}', "json")  # tiny JSON: fails
assert thin(compact, "html")  # other types still count words
assert not thin("word " * 50, "html") and thin("word " * 49, "html")
print("ok")
