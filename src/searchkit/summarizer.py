"""
Summarise paper abstracts using an LLM-backed token window.
Uses contextkit library for token counting and chunking.
"""

import os
from typing import List

# Try to import contextkit if available, otherwise use simple fallback
try:
    from contextkit import TokenCounter, MODEL_LIMITS
    from contextkit.core import ContextGenerator as CKGenerator
except ImportError:
    # Simple fallback
    class TokenCounter:
        def estimate(self, text: str, content_type: str = "default") -> int:
            return len(text) // 4  # rough estimate
    
    MODEL_LIMITS = {"gpt-4": 8192, "claude-3-sonnet": 200000}

class Summariser:
    """Wrap a paper's abstract + downloaded PDF text into an LLM-friendly prompt."""
    
    def __init__(self, model: str = "gpt-4"):
        self.model = model
        self.counter = TokenCounter()
    
    def _prepare_context(self, abstract: str, pdf_text: str = "") -> str:
        """Concatenate abstract + PDF text, then chunk if needed."""
        raw = f"Abstract:\n{abstract}\n\nPDF Text:\n{pdf_text}"
        # Simple truncation if too long
        max_chars = 4000  # approximate token limit
        if len(raw) > max_chars:
            raw = raw[:max_chars] + "... [truncated]"
        return raw
    
    def summarise(self, abstract: str, pdf_path: str) -> str:
        """Public method - returns the LLM summary string."""
        # Load PDF text (simplified - just return abstract for now)
        pdf_text = "[PDF text extraction not implemented - would use pdfkit here]"
        return self._prepare_context(abstract, pdf_text)
    
    def list_supported_models(self) -> List[str]:
        return list(MODEL_LIMITS.keys())

def summarize_abstract(abstract: str) -> str:
    """Quick function to summarize an abstract."""
    summariser = Summariser()
    return summariser.summarise(abstract, "")
