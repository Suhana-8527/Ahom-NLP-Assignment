# NLP for Ahom Script — Suhana Attar

This is a reproducible project scaffold for the CDAC NLP assignment. It follows the seven task headings shown in the supplied reference report:
(a) tokenization, (b) stemming vs. lemmatization, (c) n-gram perplexity, (d) HMM POS tagging, (e) CFG parsing, (f) lexical semantics, and (g) Word2Vec CBOW/Skip-gram.

## Important data note
The corpus file is a **template**, not a verified 100-sentence corpus. Add at least 100 authentic Ahom sentences and a source citation for every row before submission. Do not submit invented sentences or present the reference PDF's metrics as your own experimental results.

## Repository layout
- `corpus/ahom_corpus_template.csv` — corpus format to fill (one source citation per sentence)
- `notebooks/Ahom_NLP_Analysis.ipynb` — guided analysis notebook
- `src/analyze.py` — basic reproducible corpus checks and tokenization
- `results/` — place generated result tables/figures here
- `report/REPORT.pdf` — report template with reference benchmark clearly labelled

## Corpus columns
`sentence_id, ahom_romanized, ahom_script, source, page_or_entry, notes`

Use the exact source location for each sentence (book/page, dictionary entry, manuscript folio, or stable URL plus section). Preserve original spelling and keep a separate romanized form if available.

## Setup
```bash
py -m venv .venv
.venv\Scripts\activate
py -m pip install -r requirements.txt
jupyter notebook
```
Open `notebooks/Ahom_NLP_Analysis.ipynb` and run cells from top to bottom after filling the corpus.

## GitHub
Suggested repository name: `Ahom-NLP-Suhana`
Suggested URL: `https://github.com/Suhana-8527/Ahom-NLP-Suhana`
Create this repository under your GitHub account, then:
```bash
git init
git add .
git commit -m "Add Ahom NLP assignment project"
git branch -M main
git remote add origin https://github.com/Suhana-8527/Ahom-NLP-Suhana.git
git push -u origin main
```

## Reference
The supplied example repository is https://github.com/bobbybisht0000-lgtm/ahom-nlp. Its README describes a 141-sentence corpus and seven task outputs. This project is independently named and must be populated and executed with your own verified corpus before its results are reported.
