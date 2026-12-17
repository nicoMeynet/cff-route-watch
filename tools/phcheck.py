"""Check the translations in cff_dashboard.html.

Every key of the English texts (I18N.en) must exist in fr, de, it, es and ja, with the same
{placeholders}. Prints the differences per language and exits with 1 when there are any.

Usage:  python tools/phcheck.py [cff_dashboard.html]
"""
import re, sys

path = sys.argv[1] if len(sys.argv) > 1 else "cff_dashboard.html"
s = open(path, encoding="utf-8").read()
i = s.index("const I18N = {"); e = s.index("\n};", i); I = s[i:e]

def texts(lg):
    a = I.index(f"\n  {lg}: {{"); b = I.index("\n  },", a); blk = I[a:b]
    return {m.group(1): set(re.findall(r"\{(\w+)\}", m.group(2)))
            for m in re.finditer(r'(\w+): "((?:[^"\\]|\\.)*)"', blk)}

en = texts("en")
bad = False
for lg in ["fr", "de", "it", "es", "ja"]:
    o = texts(lg)
    diff = {k: (sorted(en[k]), sorted(o[k]) if k in o else "missing") for k in en if en[k] != o.get(k)}
    extra = sorted(k for k in o if k not in en)
    print(f"{lg}: {'ok' if not diff and not extra else ''}{diff or ''}{' extra: ' + str(extra) if extra else ''}")
    bad = bad or bool(diff) or bool(extra)
sys.exit(1 if bad else 0)
