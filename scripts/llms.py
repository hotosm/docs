"""Write llms.txt (index) and llms-full.txt (all pages) to the site root.

See https://llmstxt.org. Run after `zensical build`, which has no hook support like mkdocs.
"""

import re
from pathlib import Path

SITE_URL = "https://docs.hotosm.org"
DOCS_DIR = Path("docs")
SITE_DIR = Path("site")

INTRO = """# HOT Docs

> Documentation for the Humanitarian OpenStreetMap Team (HOT) open source
> mapping tools. They chain together into an end-to-end workflow: imagery
> (Drone TM, OpenAerialMap) -> digitisation (Tasking Manager, fAIr) -> field
> data (Field-TM, ChatMap) -> data access and sharing (Export Tool, Raw Data
> API, uMap). Start with the tools summary to choose tools for a project.
"""

TOOL_DOCS = [
    ("Tasking Manager", "https://hotosm.github.io/tasking-manager/"),
    ("Field-TM", "https://docs.field.hotosm.org/"),
    ("Drone TM", "https://docs.drone.hotosm.org/"),
    ("OpenAerialMap", "https://docs.imagery.hotosm.org/"),
    ("fAIr", "https://github.com/hotosm/fAIr/tree/develop/docs"),
    ("ChatMap", "https://github.com/hotosm/chatmap/tree/master/docs"),
    ("Raw Data API", "https://hotosm.github.io/raw-data-api/"),
    ("Export Tool", "https://github.com/hotosm/osm-export-tool"),
    ("Roadmap", "https://roadmap.hotosm.org"),
]

SECTIONS = [
    ("Tools and workflows", ("index.md", "projects/")),
    ("Developer guide", ("dev-guide/", "dev-practices.md", "become-a-contributor.md")),
]


def _summary(markdown: str) -> str:
    for block in re.split(r"\n\s*\n", markdown):
        text = block.strip()
        if text.endswith(":") or text.startswith(":::") or "://" in text[:12]:
            continue
        if text and not text.startswith(("#", "|", "!", "<", "```", "-", "*", ">")):
            text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", " ".join(text.split()))
            return text[:160].rsplit(" ", 1)[0] + "…" if len(text) > 160 else text
    return ""


def _order(item):
    # Start with the tools summary
    return (item[0] != "projects/tools-summary.md", item[0])


def _page_url(src: str) -> str:
    path = src.removesuffix(".md")
    if path.split("/")[-1] in ("index", "README"):
        path = path.rpartition("/")[0]
    return f"{SITE_URL}/{path}/" if path else f"{SITE_URL}/"


def _read_pages() -> dict[str, tuple[str, str, str]]:
    pages = {}
    for file in DOCS_DIR.rglob("*.md"):
        src = file.relative_to(DOCS_DIR).as_posix()
        markdown = file.read_text(encoding="utf-8")
        # Prefer H1 over ambiguous nav labels like "Intro"
        h1 = re.search(r"^#\s+(.+)$", markdown, re.M)
        title = h1.group(1).strip() if h1 else file.stem
        pages[src] = (title, _page_url(src), markdown)
    return pages


def main():
    pages = _read_pages()
    out = [INTRO]
    for name, prefixes in SECTIONS:
        out.append(f"\n## {name}\n")
        for src, (title, url, md) in sorted(pages.items(), key=_order):
            if src.startswith(prefixes):
                summary = _summary(md)
                out.append(f"- [{title}]({url})" + (f": {summary}" if summary else ""))
    out.append("\n## Tool documentation\n")
    out += [f"- [{name}]({url})" for name, url in TOOL_DOCS]
    out.append("\n## Optional\n")
    out.append(f"- [All pages as one file]({SITE_URL}/llms-full.txt)")

    (SITE_DIR / "llms.txt").write_text("\n".join(out) + "\n")
    full = [INTRO] + [
        f"\n---\n\nSource: {url}\n\n{md.strip()}\n"
        for src, (title, url, md) in sorted(pages.items(), key=_order)
        if src.startswith(tuple(p for _, ps in SECTIONS for p in ps))
    ]
    (SITE_DIR / "llms-full.txt").write_text("\n".join(full))


if __name__ == "__main__":
    main()
