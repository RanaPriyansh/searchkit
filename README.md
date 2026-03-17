# 🔎 searchkit – Free Academic-Paper Discovery & Summarisation

A **100% offline**, **no-paywall** CLI that lets students, researchers, and AI agents:

* Search arXiv, PubMed, and other open-access repositories.  
* Download PDFs locally (cached forever).  
* Generate **condensed, citation-ready summaries** with any LLM (GPT-4, Claude, Llama, etc.).  
* Export **BibTeX** or **JSON** citation collections.  

All without ever paying for journal subscriptions.

## Quick Start

```bash
# 1️⃣ Install (once)
pip install searchkit

# 2️⃣ Discover 5 recent "reinforcement learning" papers
searchkit discover -q "reinforcement learning" -n 5 -o ./papers

# 3️⃣ Summarise the first paper with Claude
searchkit summarise ./papers/0c9a3e5f.pdf --model claude-3-sonnet

# 4️⃣ Export a BibTeX file for your bibliography
searchkit export --bibtex --out my_bibliography.bib
```

## Commands Overview

| Command | What it does |
|---------|--------------|
| `discover` | Queries arXiv / PubMed, downloads PDFs, creates a `manifest.json`. |
| `summarise` | Feeds a PDF's abstract + full text to an LLM and prints a concise summary. |
| `export` | Takes the JSON manifest created by `discover` and writes **BibTeX** or **JSON** citations. |

## Why pay $30/mo for a journal subscription when you can get the same papers **for free**?

```
$ searchkit discover -q "transformer architecture" -n 3
Downloading 3 PDFs → /tmp/searchkit/papers/
✔ Saved 3 PDFs to /tmp/searchkit/papers/
```

## Installation

```bash
python -m pip install searchkit
# or, if you prefer a editable checkout:
git clone https://github.com/RanaPriyansh/searchkit.git
cd searchkit && pip install -e .
```

## License

MIT – use it in academia, research, or commercial products without restriction.

---

*Built with ❤️ by RanaPriyansh – an open-source alternative to costly research APIs.*
