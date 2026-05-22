"""Inspector for the two private-sector job scrape folders. Outputs inspection.md."""
from __future__ import annotations
from pathlib import Path

ROOTS = [
    r"C:\Users\LSlater2\Department of Health and Social Care\NW025 - Research\1. Projects\Webscraping private sector jobs -- exploratory analysis",
    r"C:\Users\LSlater2\Department of Health and Social Care\NW025 - Research\1. Projects\Webscraping private sector jobs",
]
OUTPUT = Path(__file__).parent / "inspection.md"

CODE_EXTS = {".py", ".r", ".R", ".ipynb", ".sql", ".sh", ".ps1"}
DATA_EXTS = {".csv", ".tsv", ".parquet", ".json", ".jsonl", ".xlsx", ".xls", ".pkl", ".feather"}
TEXT_EXTS = {".md", ".txt", ".yml", ".yaml", ".toml", ".cfg", ".ini"}
MAX_CODE_BYTES = 200_000
HEAD_BYTES = 4_000

def tree(root: Path, prefix: str = "") -> list[str]:
    lines = []
    try:
        entries = sorted(root.iterdir(), key=lambda p: (p.is_file(), p.name.lower()))
    except OSError as e:
        return [f"{prefix}!! {e}"]
    for i, p in enumerate(entries):
        connector = "└── " if i == len(entries) - 1 else "├── "
        size = ""
        if p.is_file():
            try: size = f"  ({p.stat().st_size:,} B)"
            except OSError: size = "  (?)"
        lines.append(f"{prefix}{connector}{p.name}{size}")
        if p.is_dir() and not p.name.startswith("."):
            ext = "    " if i == len(entries) - 1 else "│   "
            lines.extend(tree(p, prefix + ext))
    return lines

def sample_tabular(path: Path) -> str:
    try:
        import pandas as pd
    except ImportError:
        return "  (pandas missing — pip install pandas pyarrow openpyxl)\n"
    try:
        suf = path.suffix.lower()
        if suf == ".csv": df = pd.read_csv(path, nrows=5)
        elif suf == ".tsv": df = pd.read_csv(path, sep="\t", nrows=5)
        elif suf == ".parquet": df = pd.read_parquet(path).head(5)
        elif suf in (".xlsx", ".xls"): df = pd.read_excel(path, nrows=5)
        elif suf == ".jsonl": df = pd.read_json(path, lines=True, nrows=5)
        elif suf == ".json": df = pd.read_json(path).head(5)
        else: return ""
        out = [f"  shape (head only): {df.shape}", f"  columns ({len(df.columns)}):"]
        for c, t in df.dtypes.items():
            out.append(f"    - {c}: {t}")
        out.append("  head(5):")
        out.append(df.to_markdown(index=False))
        return "\n".join(out) + "\n"
    except Exception as e:
        return f"  !! could not read: {e}\n"

def main() -> None:
    chunks = ["# Inspection report\n"]
    for root_str in ROOTS:
        root = Path(root_str)
        chunks.append(f"## {root}\n")
        if not root.exists():
            chunks.append("**MISSING**\n"); continue
        chunks.append("### Tree\n```\n" + root.name + "\n" + "\n".join(tree(root)) + "\n```\n")
        files = [p for p in root.rglob("*") if p.is_file()]
        code = [p for p in files if p.suffix in CODE_EXTS]
        data = [p for p in files if p.suffix.lower() in DATA_EXTS]
        text = [p for p in files if p.suffix.lower() in TEXT_EXTS]
        chunks.append(f"### Inventory\n- code: {len(code)}\n- data: {len(data)}\n- notes: {len(text)}\n- total: {len(files)}\n")
        for p in code:
            chunks.append(f"### CODE: `{p.relative_to(root)}`\n")
            try:
                txt = p.read_text(encoding="utf-8", errors="replace")
                if len(txt.encode()) > MAX_CODE_BYTES:
                    txt = txt[:MAX_CODE_BYTES] + "\n# ... TRUNCATED ..."
                lang = {"py":"python","r":"r","R":"r","sql":"sql","sh":"bash","ps1":"powershell","ipynb":"json"}.get(p.suffix.lstrip("."), "")
                chunks.append(f"```{lang}\n{txt}\n```\n")
            except Exception as e:
                chunks.append(f"!! could not read: {e}\n")
        for p in data:
            chunks.append(f"### DATA: `{p.relative_to(root)}`\n")
            chunks.append(sample_tabular(p))
        for p in text:
            chunks.append(f"### NOTE: `{p.relative_to(root)}`\n")
            try:
                txt = p.read_text(encoding="utf-8", errors="replace")
                if len(txt.encode()) > HEAD_BYTES:
                    txt = txt[:HEAD_BYTES] + "\n... TRUNCATED ..."
                chunks.append(f"```\n{txt}\n```\n")
            except Exception as e:
                chunks.append(f"!! could not read: {e}\n")
    OUTPUT.write_text("\n".join(chunks), encoding="utf-8")
    print(f"Wrote: {OUTPUT}  ({OUTPUT.stat().st_size:,} bytes)")

if __name__ == "__main__":
    main()