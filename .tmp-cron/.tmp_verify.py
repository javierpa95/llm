#!/usr/bin/env python3
"""Metadata limpia (autores con iniciales reales) + verificacion de DOI."""
import json, time, urllib.error, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
UA = {"User-Agent": "Mozilla/5.0 (compatible; newsletter-bot/1.0)"}
CHOSEN = ["43158314", "43148114", "43155893", "43165806", "43165184"]


def fetch(url, tries=4, timeout=90):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as e:
            last = e
            time.sleep(3 + i * 3)
    raise RuntimeError(last)


def t(el):
    return "".join(el.itertext()).strip() if el is not None else ""


q = urllib.parse.urlencode({"db": "pubmed", "id": ",".join(CHOSEN),
                            "rettype": "abstract", "retmode": "xml"})
root = ET.fromstring(fetch(BASE + "efetch.fcgi?" + q))
out = {}
for art in root.findall(".//PubmedArticle"):
    pmid = t(art.find(".//MedlineCitation/PMID"))
    a = art.find(".//Article")
    authors = []
    for au in art.findall(".//AuthorList/Author"):
        ln = t(au.find("LastName"))
        ini = t(au.find("Initials"))
        col = t(au.find("CollectiveName"))
        if ln:
            authors.append(f"{ln} {ini}".strip())
        elif col:
            authors.append(col)
    doi = ""
    pd = art.find("PubmedData")
    if pd is not None:
        for aid in pd.findall("./ArticleIdList/ArticleId"):
            if aid.get("IdType") == "doi":
                doi = t(aid)
    jr = art.find(".//Journal")
    out[pmid] = {
        "pmid": pmid,
        "title": t(a.find("ArticleTitle")),
        "journal": t(jr.find("Title")),
        "journal_abbr": t(jr.find("ISOAbbreviation")),
        "volume": t(jr.find(".//Volume")),
        "issue": t(jr.find(".//Issue")),
        "pages": t(a.find(".//Pagination/MedlinePgn")),
        "doi": doi,
        "authors": authors,
        "n_authors": len(authors),
        "affil": t(art.find(".//AuthorList/Author/AffiliationInfo/Affiliation")),
        "abstract": " ".join((ab.get("Label") + ": " if ab.get("Label") else "") + t(ab)
                             for ab in art.findall(".//Abstract/AbstractText")),
    }

print("### VERIFICACION DOI (doi.org) ###")
for pmid in CHOSEN:
    d = out[pmid]["doi"]
    if not d:
        print(f"{pmid}: SIN DOI"); continue
    url = "https://doi.org/" + urllib.parse.quote(d)
    status, loc = "?", ""
    for i in range(3):
        try:
            req = urllib.request.Request(url, headers=UA, method="HEAD")
            with urllib.request.urlopen(req, timeout=40) as r:
                status, loc = r.status, r.geturl()
            break
        except urllib.error.HTTPError as e:
            status, loc = f"HTTP {e.code}", ""
            break
        except Exception as e:
            status = f"ERR {type(e).__name__}"
            time.sleep(2)
    print(f"{pmid}: {d} -> {status} {loc[:110]}")

json.dump(out, open("/opt/data/LLM/.tmp_final.json", "w"), ensure_ascii=False, indent=1)
print("\n### METADATA ###")
for pmid in CHOSEN:
    a = out[pmid]
    print("=" * 90)
    print(f"PMID {pmid} | {a['journal']} | vol {a['volume']} iss {a['issue']} p {a['pages']}")
    print(f"DOI {a['doi']}")
    print(f"TITLE {a['title']}")
    print(f"AUTHORS({a['n_authors']}): {', '.join(a['authors'])}")
