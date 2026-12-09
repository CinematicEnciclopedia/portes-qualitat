#!/usr/bin/env python3
"""check_accents (porta_accents) - find text files whose accents were lost by a bad encoding.

Usage: python porta_accents.py FILE [FILE...]

A file FAILS (exit code 1) if it has:
  - a BOM at the start (UTF-8 with BOM),
  - the replacement character U+FFFD,
  - a "?" with a letter right before it and right after it,
    which is what a lost accent usually looks like.
URLs (from "http://" or "https://" to the next space) are ignored,
so the "?" of a query string in a link does not raise a false alarm.
Standard library only. MIT License.
"""
import re
import sys

URL = re.compile(r"https?://\S+")
LETTER_QMARK_LETTER = re.compile(r"[A-Za-z\u00C0-\u017F]\?[A-Za-z\u00C0-\u017F]")

ok = True
for f in sys.argv[1:]:
    b = open(f, "rb").read()
    errs = []
    if b.startswith(b"\xef\xbb\xbf"):
        errs.append("BOM")
    t = b.decode("utf-8", errors="replace")
    if "\ufffd" in t:
        errs.append("U+FFFD: %d" % t.count("\ufffd"))
    without_urls = URL.sub(" ", t)
    m = [x.group(0) for x in LETTER_QMARK_LETTER.finditer(without_urls)]
    if m:
        errs.append("lost accent: %d (e.g. %s)" % (len(m), ", ".join(m[:5])))
    print(("FAIL" if errs else "PASS") + " - " + f + ("" if not errs else " - " + " - ".join(errs)))
    ok = ok and not errs
sys.exit(0 if ok else 1)
