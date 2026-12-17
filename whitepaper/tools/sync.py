"""Offline, incremental translation of VE Markdown. SPDX-License-Identifier: AGPL-3.0-only"""
import argparse, hashlib, json, os, re, shutil, tempfile, urllib.request, zipfile
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

ROOT = Path(__file__).resolve().parents[1]
CACHE = Path(os.environ.get("VE_MODEL_DIR", Path.home()/".cache"/"ve-whitepaper"))
LANGS = ("zh-TW", "en", "fr", "es")
MODELS = {
    "en": ("zh_en-1_9", "62e7af5a3a48b530e47b7b3e5c78c2de79073ecd815750d2bf3ab35b4a67da2d"),
    "fr": ("en_fr-1_9", "3a65ed83364f4e7b06e30f9dd823db1934899ed3ce839e63f46dc7b09dc797b4"),
    "es": ("en_es-1_0", "d698d0ef87ad70d5d184b7fa6965905bf4368f09a2bb9ffb165a79bac96af0c4"),
}
def model_path(lang):
    name, digest = MODELS[lang]
    path = CACHE / name
    if not (path / "ready").exists():
        path.mkdir(parents=True, exist_ok=True)
        print("Downloading Argos model", name, flush=True)
        with tempfile.TemporaryDirectory(dir=path) as tmp:
            f = Path(tmp)/"model.zip"
            urllib.request.urlretrieve("https://argos-net.com/v1/translate-"+name+".argosmodel", f)
            if hashlib.sha256(f.read_bytes()).hexdigest() != digest:
                raise ValueError("Model checksum mismatch: "+name)
            with zipfile.ZipFile(f) as z:
                for member in z.namelist():
                    bits = member.split("/")[1:]
                    if bits == ["sentencepiece.model"] or (len(bits)==2 and bits[0]=="model" and bits[1]):
                        if any(re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.-]*", b) is None for b in bits):
                            raise ValueError(member)
                        dest = path.joinpath(*bits)
                        dest.parent.mkdir(exist_ok=True)
                        with z.open(member) as r, dest.open("wb") as w:
                            shutil.copyfileobj(r,w)
        (path/"ready").write_text(digest)
    return path

def fingerprint(text):
    return hashlib.sha256(text.encode()).hexdigest()[:32]

def blocks(lang):
    data = (ROOT/(lang+".md")).read_text(encoding="utf-8").strip()
    return re.split(r"\n{2,}",data)

def prefix(s):
    return re.match(r"^(?:(?:#{1,4} |> )(?:[A-C0-9]+(?:\.\d+)+ )?)?",s)[0]

def split(s):
    if s.startswith("|"):
        rows=s.splitlines()
        if any(not r.startswith("|") or not r.endswith("|") or r.count("|")!=rows[0].count("|") for r in rows):
            raise ValueError("Malformed table: "+s[:55])
        return [c for r in rows for c in r[1:-1].split("|")]
    return [s[len(prefix(s)):]]

def rebuild(s, values):
    if s.startswith("|"):
        n=s.splitlines()[0].count("|")-1
        return "\n".join("|"+"|".join(values[i:i+n])+"|" for i in range(0,len(values),n))
    return prefix(s)+values[0]

def frozen(s):
    return (re.fullmatch(r"`[^`]*`",s) is not None or
            s.startswith(("[简体中文]","Veritas Enuntiationis ·")) or
            not re.search(r"[\u3400-\u9fffA-Za-zÀ-ÿ]",s) or
            s in {"K","S","D","Abst","Flow","T_exist","T_observe","T_judge","x ∈ S","S ⊆ T","T ⊃ S","H(V, R)","A1","A2","A3"})

def structure(a,b):
    if "<unk>" in b or re.search(r"[\x00-\x09\x0b-\x1f]",b):
        raise ValueError("Invalid translation token: "+b[:64])
    if not b.strip() or prefix(a)!=prefix(b) or a.startswith("|")!=b.startswith("|"):
        raise ValueError("Block mismatch: "+b[:64])
    if a.startswith("|") and [l.count("|") for l in a.splitlines()]!=[l.count("|") for l in b.splitlines()]:
        raise ValueError("Table changed: "+b[:64])
    for x,y in zip(split(a),split(b),strict=True):
        if frozen(x) and x!=y:raise ValueError("Protected text changed: "+x+" => "+y)
    for pattern in (r"https?://[A-Za-z0-9._:/-]+",r"\]\(([^)]*)\)",r"\x60[^\x60]*\x60"):
        if re.findall(pattern,a)!=re.findall(pattern,b):
            raise ValueError("URL or formula changed: "+b[:100])

def translate(lang,items):
    if not items:return {}
    if lang=="zh-TW":
        from opencc import OpenCC
        convert=OpenCC("s2twp").convert
        def traditional(s):
            if frozen(s):return s
            parts=re.split(r"(`[^`]*`|\]\([^)]+\)|https?://\S+)",s)
            return "".join(x if i%2 else convert(x) for i,x in enumerate(parts))
        return {s:traditional(s) for s in items}
    lex=json.loads((ROOT/"terms.json").read_text(encoding="utf8"))[lang]
    out={s:lex.get(s,s) for s in items if frozen(s) or s in lex}
    todo=[s for s in items if s not in out]
    if not todo:return out
    import ctranslate2, sentencepiece
    path=model_path(lang)
    sp=sentencepiece.SentencePieceProcessor(model_file=str(path/"sentencepiece.model"))
    mt=ctranslate2.Translator(str(path/"model"),device="cpu",compute_type="int8",intra_threads=3)
    def cut(s):
        # Keep URLs, math notation, section references and stable identifiers intact.
        parts=re.split(r"(\[[^\]]+\]\([^)]+\)|https?://\S+|[\w+.-]+@[\w.-]+|\x60[^\x60]*\x60|On\(c,m,s,Te\)|[⇔⇒∧∃∀∈⇏⊆⊃⊊∩∪⊂∉∅∧∨¬→≠≥≤⊗↦⟶↝]+|\b(?:T_judge|T_exist|T_observe|P_[ESO]|R_[ESO])\b)",s)
        for i,p in enumerate(parts):
            if i%2:yield True,p
            else:
                for t in re.split(r"(?<=[。？！])|(?<=[.!?])\s+(?=[A-Z“])",p):
                    if t.strip():yield frozen(t.strip()),t.strip()
    units={s:list(cut(s)) for s in todo}
    seq=list(dict.fromkeys(t for pp in units.values() for keep,t in pp if not keep))
    words=[sp.encode(t,out_type=str) for t in seq]
    if any(len(w)>440 for w in words): raise ValueError("Split long sentences before translating.")
    result=mt.translate_batch(words,beam_size=3,max_batch_size=24,max_input_length=0,max_decoding_length=510,
                              repetition_penalty=1.08)
    translated={}
    for t,r in zip(seq,result,strict=True):
        hyp=r.hypotheses[0]
        v="".join(hyp).replace("▁"," ").strip()
        if not v or len(hyp)>=510 or "<unk>" in v or "|" in v:
            raise ValueError("Review this translation manually: "+t)
        translated[t]=v
    for s,parts in units.items():
        v=" ".join(t if keep else translated[t] for keep,t in parts)
        out[s]=v
    return out

def keys(rows):
    return [fingerprint(s) for s in rows]

def update(lang,source,old_keys,old,check):
    if len(old_keys)!=len(old):
        raise ValueError(lang+": local block count changed. Restore alignment before syncing.")
    if check and old_keys!=keys(source):
        raise ValueError(lang+": source has changed. Run sync.py.")
    index=dict(zip(old_keys,old))
    pending=[s for s in source if fingerprint(s) not in index]
    values=translate(lang,list(dict.fromkeys(v for p in pending for v in split(p))))
    rows=[]
    for i,s in enumerate(source):
        k=fingerprint(s)
        if i<len(old_keys) and old_keys[i]==k:b=old[i]
        elif k in index:b=index[k]
        else:b=rebuild(s,[values[t] for t in split(s)])
        structure(s,b)
        rows.append(b)
    print(lang,len(rows),"blocks,",len(pending),"new or changed",flush=True)
    return rows

def main(check=False):
    stamp=ROOT/"alignment.json"
    history=json.loads(stamp.read_text(encoding="utf-8"))
    zh=blocks("zh-CN")
    data={l:blocks(l) for l in LANGS}
    if check and keys(data["en"])!=history["en"]:
        raise ValueError("English has changed. Sync dependent editions.")
    with ThreadPoolExecutor(max_workers=2) as pool:
        for languages in (LANGS[:2], LANGS[2:]):
            src = zh if languages[0]=="zh-TW" else data["en"]
            jobs={l:pool.submit(update,l,src,history["en" if l in ("fr","es") else "zh-CN"],data[l],check) for l in languages}
            for l,job in jobs.items():data[l]=job.result()
    if check:return
    batch={l+".md":"\n\n".join(data[l])+"\n" for l in LANGS}
    batch["alignment.json"]=json.dumps({"zh-CN":keys(zh),"en":keys(data["en"])},indent=2)+"\n"
    with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
        for name,text in batch.items():(Path(tmp)/name).write_bytes(text.encode())
        for name in batch:(Path(tmp)/name).replace(ROOT/name)

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true",help="Check alignment without models or writes.")
    main(parser.parse_args().check)
