"""
searchkit – Free academic-paper discovery & summarisation.
Search arXiv, PubMed, SSRN; download PDFs; generate concise summaries.
"""

__version__ = "1.0.0"
from .core import SearchClient, Paper
from .summarizer import summarize_abstract
from .bibliography import export_bibtex, export_json
from .cli import main
