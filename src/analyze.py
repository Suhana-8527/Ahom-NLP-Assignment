"""Basic reproducible corpus checks for the Ahom NLP assignment."""
from pathlib import Path
import re, csv, json, math, collections
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "corpus" / "ahom_corpus.csv"
TEMPLATE = ROOT / "corpus" / "ahom_corpus_template.csv"

def load_corpus(path=DATA):
    if not path.exists():
        raise FileNotFoundError(f"Create {path} from ahom_corpus_template.csv and add verified rows.")
    df = pd.read_csv(path).fillna("")
    required = {"sentence_id","ahom_romanized","source","page_or_entry"}
    missing = required - set(df.columns)
    if missing: raise ValueError(f"Missing columns: {sorted(missing)}")
    df["ahom_romanized"] = df["ahom_romanized"].astype(str).str.strip()
    df = df[df.ahom_romanized.ne("")]
    if len(df) < 100: raise ValueError(f"Need at least 100 sourced sentences; found {len(df)}.")
    if (df.source.astype(str).str.strip()=="").any() or (df.page_or_entry.astype(str).str.strip()=="").any():
        raise ValueError("Every sentence must have a source and page/entry locator.")
    return df

def tokenize(text):
    return re.findall(r"[A-Za-zÀ-ÖØ-öø-ÿ0-9'-]+", str(text).lower())

def main():
    df=load_corpus()
    sentences=df.ahom_romanized.tolist()
    toks=[tokenize(s) for s in sentences]
    flat=[w for sent in toks for w in sent]
    freq=collections.Counter(flat)
    summary={
        "sentences":len(sentences),
        "tokens":len(flat),
        "vocabulary":len(freq),
        "hapax":sum(v==1 for v in freq.values()),
        "avg_tokens_per_sentence":round(len(flat)/len(sentences),3)
    }
    out=ROOT/"results"; out.mkdir(exist_ok=True)
    (out/"tokenization_summary.json").write_text(json.dumps(summary,indent=2),encoding="utf-8")
    pd.DataFrame(freq.most_common(),columns=["token","frequency"]).to_csv(out/"word_frequency.csv",index=False)
    print(json.dumps(summary,indent=2))
    print("Saved results/tokenization_summary.json and results/word_frequency.csv")
if __name__=="__main__": main()
