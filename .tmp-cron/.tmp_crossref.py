#!/usr/bin/env python3
"""Valida DOIs registrados consultando la API de Crossref."""
import json, time, urllib.error, urllib.parse, urllib.request

UA = {"User-Agent": "newsletter-bot/1.0 (mailto:javier@javierpenate.com)"}
DOIS = {
    "43158314": "10.1001/jamanetworkopen.2026.48251",
    "43148114": "10.1200/CCI-26-00143",
    "43155893": "10.1002/nop2.71006",
    "43165806": "10.2196/101838",
    "43165184": "10.1001/jamanetworkopen.2026.48346",
    # extras citados en el boletin
    "43139994": "10.1007/s10916-026-02497-9",
    "43171535": "10.2196/104656",
    "43171960": "10.1016/j.compbiomed.2026.112143",
    "43174334": "10.3390/diagnostics16233939",
    "43169167": "10.1177/20552076261513977",
    "43174947": "10.3390/nu18233981",
}

for pmid, doi in DOIS.items():
    url = "https://api.crossref.org/works/" + urllib.parse.quote(doi)
    msg, status = None, "?"
    for i in range(3):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=45) as r:
                status = r.status
                msg = json.loads(r.read().decode("utf-8", "replace"))["message"]
            break
        except urllib.error.HTTPError as e:
            status = f"HTTP {e.code}"
            break
        except Exception as e:
            status = f"ERR {type(e).__name__}"
            time.sleep(2)
    if msg:
        title = (msg.get("title") or ["?"])[0]
        cont = (msg.get("container-title") or ["?"])[0]
        yr = msg.get("issued", {}).get("date-parts", [["?"]])[0]
        print(f"OK   {pmid} {doi}")
        print(f"     {cont} | {yr}")
        print(f"     {title[:120]}")
    else:
        print(f"FAIL {pmid} {doi} -> {status}")
    time.sleep(0.5)
