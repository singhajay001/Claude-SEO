#!/usr/bin/env python3
"""Verify the SPIRITHAUS legal documents are clean after an admin paste.

Read-only: fetches public pages and asserts. Writes nothing, touches no admin API.
    python3 -I tools/verify_policies.py
Exit 0 = all checks pass, 1 = at least one failed.
"""
import html, re, sys, urllib.request

UA = "Mozilla/5.0 (compatible; SpirithausSEOAudit/1.0; agent-initiated; +owner-authorised)"
BASE = "https://www.spirithaus.com.au"

# (path, [(label, must_be_present, needle)])
CHECKS = [
    ("/pages/returns", [
        ("14-calendar-day change-of-mind window", True,  "14 calendar days"),
        ("five-business-day refund statement",    True,  "five business days"),
        ("store credit not a substitute",         True,  "store credit will not be imposed"),
        ("ACL rights preserved",                  True,  "cannot be excluded"),
        ("no unfilled placeholder",               False, "[INSERT"),
        ("no literal bold markers",               False, "**"),
        ("no EU cooling-off clause",              False, "cooling off"),
    ]),
    ("/policies/refund-policy", [
        ("14-calendar-day window",                True,  "14 calendar days"),
        ("five-business-day refund statement",    True,  "five business days"),
        ("no unfilled placeholder",               False, "[INSERT"),
        ("no literal bold markers",               False, "**"),
        ("no literal hash headings",              False, "## "),
        ("no contradictory 30-day claim",         False, "30 day"),
        ("no EU cooling-off clause",              False, "cooling off"),
    ]),
    ("/policies/terms-of-service", [
        ("leaked internal note removed",          False, "NOTE TO MERCHANT"),
        ("no unfilled placeholder",               False, "[INSERT"),
        ("no literal [LINK] token",               False, "[LINK]"),
        ("no VAT reference",                      False, "VAT"),
        ("IP clause not US-only",                 False, "U.S. and foreign"),
        # intentional Shopify template text - must SURVIVE editing
        ("agent user-agent template intact",      True,  "[agent name]"),
    ]),
]


def text_of(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read().decode("utf-8", "replace")
        code = r.status
    m = re.search(r"<main.*?</main>", raw, re.S)
    body = m.group(0) if m else raw
    body = re.sub(r"<(script|style).*?</\1>", "", body, flags=re.S)
    return code, re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", body)))


def main():
    failed = 0
    for path, checks in CHECKS:
        try:
            code, t = text_of(path)
        except Exception as e:
            print(f"\n{path}\n  ERROR fetching: {e}")
            failed += 1
            continue
        print(f"\n{path}  (HTTP {code}, {len(t.split())} words)")
        if code != 200:
            print("  FAIL  page did not return 200")
            failed += 1
            continue
        for label, want, needle in checks:
            found = needle.lower() in t.lower() if needle != "[agent name]" else needle in t
            ok = found if want else not found
            print(f"  {'PASS' if ok else 'FAIL'}  {label}")
            if not ok:
                failed += 1
    print(f"\n{'ALL CHECKS PASSED' if not failed else str(failed) + ' CHECK(S) FAILED'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
