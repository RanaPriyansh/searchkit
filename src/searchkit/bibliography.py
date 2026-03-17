"""
Export bibliographies in BibTeX and JSON formats.
"""

import json
from pathlib import Path
from typing import List, Dict

def export_bibtex(papers: List[dict], outfile: str) -> None:
    """Export a list of paper metadata to BibTeX."""
    from datetime import datetime
    lines = ["@"]
    for i, p in enumerate(papers, start=1):
        year = p.get("year", datetime.now().year)
        key = f"p_{i}"
        lines.append(f"@{key} {{")
        lines.append(f"  title = {{{{{p.get('title')}}}}}")
        lines.append(f"  author = {{{{{', '.join(p.get('authors', []))}}}}}")
        lines.append(f"  journal = {{{{{p.get('journal')}}}}}")
        lines.append(f"  year = {{{{{year}}}}}")
        lines.append(f"  number = {{{{{p.get('number')}}}}}")
        lines.append(f"  doi = {{{{{p.get('doi')}}}}}")
        lines.append("}")
        lines.append("")
    with open(outfile, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

def export_json(papers: List[dict], outfile: str) -> None:
    """Export raw metadata as JSON."""
    with open(outfile, "w", encoding="utf-8") as f:
        json.dump(papers, f, indent=2, ensure_ascii=False)
