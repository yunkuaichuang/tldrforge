#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tldrforge - Faithful summaries that keep the numbers, names, and caveats.
Zero dependencies (Python 3.9+ stdlib). Offline demo needs no key.
LLM mode uses YOUR key from TLDRFORGE_API_KEY (env only, never printed).
"""

import argparse, json, os, sys, urllib.error, urllib.request
def llm(prompt, env):
    key=os.environ.get(env+"_API_KEY","")
    if not key: raise SystemExit(f"error: {env}_API_KEY is not set. Set your own key, or run with --offline.")
    base=os.environ.get(env+"_BASE_URL","https://api.openai.com/v1").rstrip("/")
    model=os.environ.get(env+"_MODEL","gpt-4o-mini")
    payload=json.dumps({"model":model,"messages":[{"role":"system","content":"Follow the method exactly. No invented facts."},{"role":"user","content":prompt}],"temperature":0.7}).encode("utf-8")
    req=urllib.request.Request(base+"/chat/completions",data=payload,headers={"Content-Type":"application/json","Authorization":"Bearer "+key},method="POST")
    try:
        with urllib.request.urlopen(req,timeout=60) as r: body=json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e: raise SystemExit(f"error: API HTTP {e.code}: {e.read().decode('utf-8',errors='replace')[:300]}")
    except urllib.error.URLError as e: raise SystemExit(f"error: cannot reach {base}: {e.reason}")
    try: return body["choices"][0]["message"]["content"].strip()
    except Exception: raise SystemExit("error: unexpected API response shape")
def read_input(args):
    if getattr(args,"input",None):
        with open(args.input,encoding="utf-8",errors="replace") as f: return f.read().strip()
    return (getattr(args,"text","") or "").strip()

import re
def offline(text,a):
    sents=[s.strip() for s in re.split(r"(?<=[.!?。！？])\s+",text) if len(s.strip())>20]
    nums=re.findall(r"\d+(?:\.\d+)?%?",text)
    scored=sorted(sents,key=lambda s:-(sum(ch.isdigit() for ch in s)+len(s)/200))[:5]
    return {"tldr":scored[0] if scored else text[:200],"key_points":scored,"numbers_kept":nums[:10],"caveats":[s for s in sents if any(w in s.lower() for w in ("however","but ","only","pilot","missing","但是","仅"))][:3]}
def prompt(text,a): return f"Summarize faithfully. Extract claims, numbers, caveats first; keep numbers/names/dates verbatim; one claim per bullet; check each line against source. Target: {a.length}.\n\n{text[:12000]}"

def main():
    p=argparse.ArgumentParser(description="tldrforge")
    p.add_argument("text",nargs="?",default="")
    p.add_argument("--input"); p.add_argument("--offline",action="store_true")
    p.add_argument("--dry-run",action="store_true"); p.add_argument("--format",choices=["text","json"],default="text")
    p.add_argument("--output")
    p.add_argument("--length",default="short")
    a=p.parse_args(); text=read_input(a)
    if not text: raise SystemExit("error: give text or --input FILE")
    if a.dry_run: print(prompt(text,a)); return
    result=offline(text,a) if a.offline else {"result":llm(prompt(text,a),"TLDRFORGE")}
    out=json.dumps(result,ensure_ascii=False,indent=2) if a.format=="json" or a.offline else result["result"]
    if a.output:
        with open(a.output,"w",encoding="utf-8") as f: f.write(out+"\n")
    else: print(out)
if __name__=="__main__": main()
