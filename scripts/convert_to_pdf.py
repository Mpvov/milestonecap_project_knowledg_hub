"""
Script: scripts/convert_to_pdf.py
Purpose: Render one or more Markdown files (with Mermaid + MathJax) into an A4 PDF via headless Chrome/Edge.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

ROOT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_OUT_DIR = ROOT_DIR / "dist" / "reports"
FRONTMATTER_RE = re.compile(r"^---\s*\r?\n.*?\r?\n---\s*\r?\n?", re.DOTALL)


def find_browser() -> str | None:
    candidates = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ]
    for path in candidates:
        if os.path.exists(path):
            return path
    for name in ("google-chrome", "chromium", "chromium-browser", "chrome", "msedge"):
        found = shutil.which(name)
        if found:
            return found
    return None


def read_markdown(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    return FRONTMATTER_RE.sub("", text, count=1).strip()


def build_html(md_content: str, title: str) -> str:
    md_json = json.dumps(md_content, ensure_ascii=False)
    safe_title = title.replace("<", "&lt;").replace(">", "&gt;")
    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <title>{safe_title}</title>
    <script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"></script>
    <script>
    window.MathJax = {{
        tex: {{
            inlineMath: [['$', '$'], ['\\\\(', '\\\\)']],
            displayMath: [['$$', '$$'], ['\\\\[', '\\\\]']]
        }},
        svg: {{ fontCache: 'global' }}
    }};
    </script>
    <script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
    <style>
        @page {{
            size: A4;
            margin: 15mm 15mm 15mm 15mm;
        }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
            font-size: 13px;
            line-height: 1.6;
            color: #24292f;
            max-width: 900px;
            margin: 0 auto;
            padding: 10px 20px;
        }}
        h1 {{
            font-size: 21px;
            border-bottom: 2px solid #0969da;
            padding-bottom: 8px;
            color: #1f2328;
            margin-top: 15px;
        }}
        h2 {{
            font-size: 16px;
            border-bottom: 1px solid #d0d7de;
            padding-bottom: 6px;
            margin-top: 24px;
            color: #0969da;
            page-break-after: avoid;
        }}
        h3 {{
            font-size: 14.5px;
            margin-top: 16px;
            color: #24292f;
            page-break-after: avoid;
        }}
        table {{
            border-collapse: collapse;
            width: 100%;
            margin: 14px 0;
            font-size: 12px;
            page-break-inside: avoid;
        }}
        th, td {{
            border: 1px solid #d0d7de;
            padding: 7px 9px;
            text-align: left;
        }}
        th {{
            background-color: #f6f8fa;
            font-weight: 600;
        }}
        tr:nth-child(even) {{
            background-color: #fcfcfc;
        }}
        blockquote {{
            margin: 12px 0;
            padding: 8px 14px;
            color: #57606a;
            background-color: #f6f8fa;
            border-left: 4px solid #0969da;
            border-radius: 3px;
            page-break-inside: avoid;
        }}
        .mermaid {{
            margin: 16px auto;
            text-align: center;
            background: #ffffff;
            page-break-inside: avoid;
        }}
        .mermaid svg {{
            max-width: 100% !important;
            height: auto !important;
        }}
        .page-break {{
            page-break-after: always;
            break-after: page;
        }}
        code {{
            background-color: #eff1f3;
            padding: 2px 4px;
            border-radius: 4px;
            font-family: ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, monospace;
            font-size: 11.5px;
        }}
        pre {{
            background-color: #f6f8fa;
            padding: 10px 12px;
            border-radius: 6px;
            overflow-x: auto;
        }}
        pre code {{
            background: transparent;
            padding: 0;
        }}
    </style>
</head>
<body>
    <div id="content"></div>
    <script>
        mermaid.initialize({{ startOnLoad: false, theme: 'default', securityLevel: 'loose' }});
        const rawMd = {md_json};
        document.getElementById('content').innerHTML = marked.parse(rawMd);
        document.querySelectorAll('pre code.language-mermaid').forEach(function(block) {{
            const div = document.createElement('div');
            div.className = 'mermaid';
            div.textContent = block.textContent;
            block.parentElement.replaceWith(div);
        }});
        async function renderAll() {{
            await mermaid.run({{ querySelector: '.mermaid' }});
            if (window.MathJax && window.MathJax.typesetPromise) {{
                await window.MathJax.typesetPromise();
            }}
            document.body.setAttribute('data-rendered', 'true');
        }}
        window.addEventListener('DOMContentLoaded', renderAll);
    </script>
</body>
</html>
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Export Omnichannel Markdown docs to A4 PDF.")
    parser.add_argument("input", nargs="?", help="Single Markdown file path.")
    parser.add_argument("--bundle", nargs="+", help="Ordered list of Markdown files to merge into one PDF.")
    parser.add_argument("-o", "--output", help="Output PDF path (default: dist/reports/<name>.pdf).")
    parser.add_argument("--title", default="Omnichannel Technical Report", help="Document HTML title.")
    args = parser.parse_args()

    inputs: list[Path] = []
    if args.bundle:
        inputs = [Path(p) for p in args.bundle]
    elif args.input:
        inputs = [Path(args.input)]
    else:
        parser.error("Provide an input file or --bundle <file1> <file2> ...")

    resolved_inputs: list[Path] = []
    for p in inputs:
        rp = p if p.is_absolute() else (ROOT_DIR / p)
        if not rp.exists():
            print(f"FAIL: input file not found: {p}", file=sys.stderr)
            return 1
        resolved_inputs.append(rp)

    if args.output:
        pdf_path = Path(args.output)
        if not pdf_path.is_absolute():
            pdf_path = ROOT_DIR / pdf_path
    else:
        stem = "omnichannel-bundle" if args.bundle else resolved_inputs[0].stem
        pdf_path = DEFAULT_OUT_DIR / f"{stem}.pdf"

    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    html_path = pdf_path.parent / "_render_tmp.html"

    browser = find_browser()
    if not browser:
        print("FAIL: Chrome or Edge executable not found.", file=sys.stderr)
        return 1

    sections = [read_markdown(p) for p in resolved_inputs]
    combined_md = "\n\n<div class=\"page-break\"></div>\n\n".join(sections)

    try:
        html_path.write_text(build_html(combined_md, args.title), encoding="utf-8")
        file_url = html_path.resolve().as_uri()
        cmd = [
            browser,
            "--headless=new",
            "--disable-gpu",
            "--allow-file-access-from-files",
            "--run-all-compositor-stages-before-draw",
            "--virtual-time-budget=6000",
            f"--print-to-pdf={pdf_path}",
            file_url,
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if not pdf_path.exists():
            print(f"FAIL: browser exit {res.returncode}: {res.stderr}", file=sys.stderr)
            return 1
        size_kb = pdf_path.stat().st_size / 1024
        print(f"OK PDF: {pdf_path.relative_to(ROOT_DIR)} ({size_kb:.2f} KB)")
        return 0
    finally:
        if html_path.exists():
            html_path.unlink()


if __name__ == "__main__":
    sys.exit(main())
