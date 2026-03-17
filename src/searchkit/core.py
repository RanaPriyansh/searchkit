"""
Core search logic for arXiv, PubMed, SSRN.
"""

import json, time, hashlib, pathlib
from typing import List, Dict, Optional, TypedDict
import requests

class SearchResult(TypedDict):
    id: str                # arXiv ID, SSRN handle, etc.
    title: str
    authors: List[str]
    abstract: str
    url: str
    repository: str        # e.g., "arXiv"
    cached_path: Optional[str]   # local PDF path after download

class SearchClient:
    """Unified client for several open-access repositories."""
    
    # ---------- arXiv ----------
    def search_arxiv(query: str, max_results: int = 20) -> List[SearchResult]:
        """Search arXiv.org using its public API."""
        base_url = "http://export.arxiv.org/api/query"
        params = {
            "search_query": query,
            "start": 0,
            "max_results": max_results,
        }
        resp = requests.get(base_url, params=params, timeout=15)
        resp.raise_for_status()
        data = resp.json()
        results = []
        for entry in data.get("entries", []):
            results.append(SearchResult(
                id=entry.get("id", ""),
                title=entry.get("title", ""),
                authors=[a["name"] for a in entry.get("authors", [])],
                abstract=entry.get("summary", ""),
                url=entry.get("id"),
                repository="arXiv",
                cached_path=None,
            ))
        return results

    # ---------- Generic download ----------
    @staticmethod
    def download_pdf(paper_id: str, dest_dir: str) -> str:
        """Given a paper identifier (arXiv id or pubmed id) download the PDF."""
        dest_dir = pathlib.Path(dest_dir)
        dest_dir.mkdir(parents=True, exist_ok=True)

        if paper_id.startswith("arxiv"):
            url = f"https://arxiv.org/pdf/{paper_id.split('/')[-1]}.pdf"
        elif paper_id.startswith("pubmed"):
            pmid = paper_id.split("/")[-1]
            url = f"https://www.ncbi.nlm.nih.gov/pmc/articles/P{pmid}/full.pdf"
        else:
            raise ValueError("Unsupported paper identifier")
        out_path = dest_dir / f"{hashlib.sha1(paper_id.encode()).hexdigest()}.pdf"
        with requests.get(url, timeout=30) as r:
            r.raise_for_status()
            with open(out_path, "wb") as f:
                f.write(r.content)
        return str(out_path)
