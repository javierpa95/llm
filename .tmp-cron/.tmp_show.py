#!/usr/bin/env python3
import json
cands = json.load(open("/opt/data/LLM/.tmp_cands.json"))
byid = {a["pmid"]: a for a in cands}
short = ["43148114", "43155893", "43174947", "43158314", "43165184",
         "43149679", "43174381", "43171535", "43171960", "43165806",
         "43174334", "43173777", "43164294", "43169167", "43139994"]
for p in short:
    a = byid.get(p)
    if not a:
        print("MISSING", p); continue
    print("=" * 100)
    print(f"PMID {a['pmid']} | score {a['score']}")
    print(f"TITLE: {a['title']}")
    print(f"JOURNAL: {a['journal']} ({a['journal_abbr']}) | DATE: {a['year']}/{a['month']}/{a['day']} medline={a['medline_date']}")
    print(f"DOI: {a['doi']} | TYPES: {a['pubtypes']}")
    print(f"AUTHORS({len(a['authors'])}): {', '.join(a['authors'][:8])}")
    print(f"AFFIL: {a['affiliation'][:200]}")
    print(f"ABSTRACT:\n{a['abstract']}")
    print()
