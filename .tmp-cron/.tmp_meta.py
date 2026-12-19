#!/usr/bin/env python3
"""Re-extrae DOI solo de PubmedData/ArticleIdList y valida fechas con esummary."""
import json, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET

BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
UA = {"User-Agent": "Mozilla/5.0 (compatible; newsletter-bot/1.0)"}

SHORT = ["43148114", "43155893", "43174947", "43158314", "43165184",
         "43149679", "43174381", "43171535", "43171960", "43165806",
         "43174334", "43173777", "43164294", "43169167", "43139994"]


def fetch(url, tries=4):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=90) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as e:
            last = e
            time.sleep(3 + i * 3)
    raise RuntimeError(last)


def t(el):
    return "".join(el.itertext()).strip() if el is not None else ""


q = urllib.parse.urlencode({"db": "pubmed", "id": ",".join(SHORT),
                            "rettype": "abstract", "retmode": "xml"})
root = ET.fromstring(fetch(BASE + "efetch.fcgi?" + q))
info = {}
for art in root.findall(".//PubmedArticle"):
    pmid = t(art.find(".//MedlineCitation/PMID"))
    doi = ""
    # SOLO el ArticleIdList de nivel articulo (PubmedData), NO los de ReferenceList
    pd = art.find("PubmedData")
    if pd is not None:
        for aid in pd.findall("./ArticleIdList/ArticleId"):
            if aid.get("IdType") == "doi":
                doi = t(aid)
    ptypes = [t(p) for p in art.findall(".//PublicationTypeList/PublicationType")]
    pubdate = art.find(".//JournalIssue/PubDate")
    info[pmid] = {
        "doi": doi,
        "pubdate_raw": t(pubdate),
        "year": t(pubdate.find("Year")) if pubdate is not None else "",
        "month": t(pubdate.find("Month")) if pubdate is not None else "",
        "day": t(pubdate.find("Day")) if pubdate is not None else "",
        "medline_date": t(pubdate.find("MedlineDate")) if pubdate is not None else "",
        "types": ptypes,
        "journal_abbr": t(art.find(".//Journal/ISOAbbreviation")),
    }
    # fechas de historia
    hist = {}
    for h in art.findall(".//PubMedPubDate"):
        hist[h.get("PubStatus")] = t(h)
    info[pmid]["history"] = hist

time.sleep(0.5)

# esummary para sortpubdate/epubdate
q2 = urllib.parse.urlencode({"db": "pubmed", "id": ",".join(SHORT),
                             "retmode": "json"})
es = json.loads(fetch(BASE + "esummary.fcgi?" + q2))["result"]
for pmid in SHORT:
    d = es.get(pmid, {})
    if pmid in info:
        info[pmid]["pubdate_summary"] = d.get("pubdate", "")
        info[pmid]["epubdate"] = d.get("epubdate", "")
        info[pmid]["sortpubdate"] = d.get("sortpubdate", "")
        info[pmid]["source"] = d.get("source", "")
        info[pmid]["title_summary"] = d.get("title", "")[:110]

json.dump(info, open("/opt/data/LLM/.tmp_meta.json", "w"), ensure_ascii=False, indent=1)
for p in SHORT:
    m = info[p]
    print(f"{p} | {m['journal_abbr']} | pub={m['pubdate_summary']} | epub={m['epubdate']} | sort={m['sortpubdate']}")
    print(f"   DOI={m['doi']}  types={m['types']}")
    print(f"   hist={m['history']}")
