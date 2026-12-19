#!/usr/bin/env python3
"""Busca en PubMed articulos recientes con urllib (sin pipes)."""
import json, time, urllib.parse, urllib.request

BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
UA = {"User-Agent": "Mozilla/5.0 (compatible; newsletter-bot/1.0)"}


def fetch(url, tries=3):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=45) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as e:
            last = e
            time.sleep(2 + i * 2)
    raise RuntimeError(f"fallo tras {tries} intentos: {last}")


def esearch(term, reldate=10, retmax=80, sort="date"):
    q = urllib.parse.urlencode({
        "db": "pubmed", "term": term, "reldate": reldate, "datetype": "edat",
        "retmax": retmax, "sort": sort, "retmode": "json",
    })
    d = json.loads(fetch(BASE + "esearch.fcgi?" + q))
    res = d["esearchresult"]
    return int(res["count"]), res.get("idlist", [])


if __name__ == "__main__":
    queries = [
        "large language model",
        "generative artificial intelligence",
        "retrieval-augmented generation",
        "LLM agent clinical",
        "ChatGPT medicine",
        "artificial intelligence clinical decision",
        "foundation model medicine",
        "AI scribe clinical documentation",
    ]
    all_ids = []
    for q in queries:
        try:
            n, ids = esearch(q)
            print(f"=== {q} -> count={n} ids={len(ids)}")
            print(" ".join(ids))
            all_ids.extend(ids)
        except Exception as e:
            print(f"=== {q} ERROR {e}")
        time.sleep(0.6)
    seen, uniq = set(), []
    for i in all_ids:
        if i not in seen:
            seen.add(i)
            uniq.append(i)
    print("\nTOTAL UNICOS:", len(uniq))
    with open("/opt/data/LLM/.tmp_ids.txt", "w") as f:
        f.write(",".join(uniq))
