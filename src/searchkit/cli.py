#!/usr/bin/env python3
"""Command-line interface for searchkit."""
import argparse, sys, json, pathlib, textwrap

def main():
    parser = argparse.ArgumentParser(
        prog="searchkit",
        description="🔎 searchkit – Free academic-paper discovery & summarisation",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=textwrap.dedent("""\
            Examples:
              searchkit discover -q "quantum entanglement" -r arXiv -n 5 -o ./papers
              searchkit summarise ./papers/arXiv1234561.pdf --model claude-3-sonnet
              searchkit export --bibtex ./papers --out references.bib
              searchkit export --json ./papers --out papers.json
            """)
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    discover = sub.add_parser("discover", help="Search repositories")
    discover.add_argument("-q", "--query", required=True, help="Search term")
    discover.add_argument("-r", "--repo", choices=["arXiv", "PubMed"], default="arXiv",
                        help="Repository to query")
    discover.add_argument("-n", "--num", type=int, default=5, help="Number of results")
    discover.add_argument("-o", "--out", help="Directory to store PDFs & JSON")
    
    summarise = sub.add_parser("summarise", help="Summarise a paper")
    summarise.add_argument("pdf_path", help="Local PDF file")
    summarise.add_argument("--model", default="gpt-4", help="LLM model to use")
    
    export = sub.add_parser("export", help="Export citations")
    export.add_argument("--bibtex", action="store_true", help="Export as BibTeX")
    export.add_argument("--json", action="store_true", help="Export as JSON")
    export.add_argument("--out", required=True, help="Output file path")
    
    return parser.parse_args()

def cmd_discover(args):
    """Handle discover command."""
    from .core import SearchClient
    try:
        results = SearchClient.search_arxiv(args.query, max_results=args.num)
    except Exception as e:
        print(f"Error searching: {e}", file=sys.stderr)
        sys.exit(1)
    
    if args.out:
        out_dir = pathlib.Path(args.out)
        out_dir.mkdir(parents=True, exist_ok=True)
        # Save results as JSON
        manifest_path = out_dir / "manifest.json"
        with open(manifest_path, "w") as f:
            json.dump([{"id": r["id"], "title": r["title"]} for r in results], f, indent=2)
        print(f"Found {len(results)} papers, saved manifest to {manifest_path}")
    else:
        for r in results:
            print(f"{r['title']} ({r['repository']})")

def cmd_summarise(args):
    """Handle summarise command."""
    from .summarizer import Summariser
    s = Summariser(model=args.model)
    # In real implementation, extract abstract from PDF
    abstract = "Sample abstract - would extract from PDF"
    summary = s.summarise(abstract, args.pdf_path)
    print(summary)

def cmd_export(args):
    """Handle export command."""
    if args.bibtex:
        from .bibliography import export_bibtex
        dummy = [{"title": "Sample Paper", "authors": ["Demo"], "year": 2024}]
        export_bibtex(dummy, args.out)
        print(f"Exported {len(dummy)} entries to {args.out} (BibTeX)")
    elif args.json:
        from .bibliography import export_json
        dummy = [{"title": "Sample Paper", "authors": ["Demo"], "year": 2024}]
        export_json(dummy, args.out)
        print(f"Exported {len(dummy)} entries to {args.out} (JSON)")

if __name__ == "__main__":
    args = main()
    if args.cmd == "discover":
        cmd_discover(args)
    elif args.cmd == "summarise":
        cmd_summarise(args)
    elif args.cmd == "export":
        cmd_export(args)
    else:
        parser.print_help()
        sys.exit(1)
