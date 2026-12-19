#!/usr/bin/env python3
"""Descarga abstracts de PubMed y los filtra por relevancia. Sin pipes."""
import json, re, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET

BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
UA = {"User-Agent": "Mozilla/5.0 (compatible; newsletter-bot/1.0)"}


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
    raise RuntimeError(f"fallo: {last}")


def text_of(el):
    return "".join(el.itertext()).strip() if el is not None else ""


def efetch(ids):
    q = urllib.parse.urlencode({"db": "pubmed", "id": ",".join(ids),
                                "rettype": "abstract", "retmode": "xml"})
    return fetch(BASE + "efetch.fcgi?" + q)


def parse(xml):
    out = []
    try:
        root = ET.fromstring(xml)
    except ET.ParseError as e:
        print("PARSE ERROR", e)
        return out
    for art in root.findall(".//PubmedArticle"):
        pmid = text_of(art.find(".//PMID"))
        ti = text_of(art.find(".//ArticleTitle"))
        jr = text_of(art.find(".//Journal/Title"))
        jr_abbr = text_of(art.find(".//Journal/ISOAbbreviation"))
        year = text_of(art.find(".//JournalIssue/PubDate/Year"))
        month = text_of(art.find(".//JournalIssue/PubDate/Month"))
        day = text_of(art.find(".//JournalIssue/PubDate/Day"))
        medline = text_of(art.find(".//JournalIssue/PubDate/MedlineDate"))
        doi = ""
        for aid in art.findall(".//ArticleId"):
            if aid.get("IdType") == "doi":
                doi = text_of(aid)
        ptypes = [text_of(p) for p in art.findall(".//PublicationType")]
        abst = []
        for ab in art.findall(".//Abstract/AbstractText"):
            lab = ab.get("Label")
            abst.append((lab + ": " if lab else "") + text_of(ab))
        authors = []
        for a in art.findall(".//AuthorList/Author"):
            ln, fn = text_of(a.find("LastName")), text_of(a.find("ForeName"))
            if ln:
                authors.append(f"{ln} {fn[:2]}" if fn else ln)
            elif a.find("CollectiveName") is not None:
                authors.append(text_of(a.find("CollectiveName")))
        affil = text_of(art.find(".//AuthorList/Author/AffiliationInfo/Affiliation"))
        out.append({"pmid": pmid, "title": ti, "journal": jr, "journal_abbr": jr_abbr,
                    "year": year, "month": month, "day": day, "medline_date": medline,
                    "doi": doi, "pubtypes": ptypes, "authors": authors,
                    "affiliation": affil, "abstract": " ".join(abst)})
    return out


if __name__ == "__main__":
    ids = open("/opt/data/LLM/.tmp_ids.txt").read().strip().split(",")
    ids = [i for i in ids if i]
    print("total ids:", len(ids))
    arts = []
    for i in range(0, len(ids), 60):
        chunk = ids[i:i + 60]
        try:
            arts.extend(parse(efetch(chunk)))
            print(f"batch {i} ok -> {len(arts)}")
        except Exception as e:
            print(f"batch {i} ERROR {e}")
        time.sleep(0.8)
    json.dump(arts, open("/opt/data/LLM/.tmp_arts.json", "w"), ensure_ascii=False, indent=1)
    print("descargados:", len(arts))

    KW = ["language model", "llm", "gpt", "chatgpt", "gemini", "claude", "llama",
          "generative", "retrieval-augmented", "retrieval augmented", "rag ",
          "chatbot", "agent", "artificial intelligence", "foundation model",
          "copilot", "deepseek", "qwen", "mcp ", "transformer"]
    EXCL = ["correction", "erratum", "retraction", "editorial", "comment on",
            "letter to the editor"]
    cands = []
    for a in arts:
        blob = (a["title"] + " " + a["abstract"]).lower()
        if any(x in blob for x in EXCL):
            continue
        score = 0
        tl = a["title"].lower()
        for kw in KW:
            if kw in tl:
                score += 3
            elif kw in blob:
                score += 1
        if "review" in " ".join(a["pubtypes"]).lower():
            score -= 2
        if a["abstract"] and len(a["abstract"]) > 1200:
            score += 1
        a["score"] = score
        if score >= 5:
            cands.append(a)
    cands.sort(key=lambda x: -x["score"])
    print("\n=== CANDIDATOS:", len(cands))
    for a in cands[:60]:
        print(f"[{a['score']}] {a['pmid']} | {a['year']}/{a['month']} | {a['journal_abbr'][:28]} | {a['title'][:130]}")
    json.dump(cands, open("/opt/data/LLM/.tmp_cands.json", "w"), ensure_ascii=False, indent=1)
