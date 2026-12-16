"""Mirror the autoresearch state into the Obsidian vault.

The repo folder ``autoresearch/`` is the source of truth. This script copies it, one way, into
``<vault>/MBC theory paper/Autoresearch/`` so the human can read the findings with their figures in Obsidian.

Rules it keeps:

- One way only. The mirrored notes are overwritten; nothing is read back from them.
- A file is written only if its content changed, and always in place. Nothing is deleted and re-created
  (``~/Documents`` is synced by iCloud, which answers a quick delete-and-recreate with ``name 2.ext`` copies).
- ``AR Notes for the dispatcher.md`` belongs to the human. It is created once and never written again.

Run from the repo root with the host interpreter: ``python autoresearch/sync_obsidian.py``.
"""

from __future__ import annotations

import csv
import sys
from datetime import datetime
from pathlib import Path

SRC: Path = Path(__file__).resolve().parent
VAULT_DIR: Path = Path.home() / "Documents" / "Obsidian Vault" / "MBC theory paper" / "Autoresearch"

# repo file -> note name in the vault
NOTES: dict[str, str] = {
    "findings.md": "AR Findings.md",
    "queue.md": "AR Queue.md",
    "program.md": "AR Program.md",
}
RESULTS_NOTE: str = "AR Results.md"
HUMAN_NOTE: str = "AR Notes for the dispatcher.md"

HUMAN_NOTE_TEXT: str = """# Notes for the dispatcher

This note is yours. The dispatcher reads it at every loop step and never writes to it.

Write here what you doubt, what you want checked, and what you want run next. Name the finding (N1, D2, ...)
or the queue rank you mean.

"""


def banner(repo_name: str) -> str:
    """Return the line that marks a note as a mirror.

    Parameters
    ----------
    repo_name : str
        File name inside ``autoresearch/`` that the note mirrors.

    Returns
    -------
    str
        One markdown paragraph, ending with a blank line.
    """
    return (
        f"> Mirror of `MBC_dynamite/autoresearch/{repo_name}`. Overwritten at every sync: do not edit here, "
        f"write in [[AR Notes for the dispatcher]].\n\n"
    )


def with_banner(text: str, repo_name: str) -> str:
    """Insert the mirror banner after the first heading of a markdown text.

    Parameters
    ----------
    text : str
        Markdown source.
    repo_name : str
        File name the banner should point to.

    Returns
    -------
    str
        The text with the banner as its second block.
    """
    head, sep, rest = text.partition("\n")
    if head.startswith("# "):
        return head + sep + "\n" + banner(repo_name) + rest.lstrip("\n")
    return banner(repo_name) + text


_BLOCK_STARTS: tuple[str, ...] = ("#", "|", "- ", "* ", ">", "![", "```", "---", "*")


def unwrap(text: str) -> str:
    """Join hard-wrapped paragraph lines into one line per paragraph.

    Obsidian shows a single newline as a line break by default, so the 115-column wrapping of the repo files
    would look ragged there. Tables, headings, lists, quotes, images, rules and code blocks start a new line;
    an indented or plain line after a paragraph or list line is joined to it.

    Parameters
    ----------
    text : str
        Markdown source, hard-wrapped.

    Returns
    -------
    str
        The same markdown with each paragraph and each list item on one line.
    """
    out: list[str] = []
    in_code = False
    for line in text.split("\n"):
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code = not in_code
            out.append(line)
            continue
        if in_code or not stripped or not out:
            out.append(line)
            continue
        prev = out[-1].strip()
        numbered = stripped.split(". ", 1)[0].isdigit()
        starts_block = stripped.startswith(_BLOCK_STARTS) or numbered
        prev_closed = (not prev) or prev.startswith(("#", "|", "![", "```", "---")) or (
            prev.startswith("*") and prev.endswith("*") and not prev.startswith("**")
        )
        if starts_block or prev_closed:
            out.append(line)
        else:
            out[-1] = out[-1].rstrip() + " " + stripped
    return "\n".join(out)


def results_table(tsv_path: Path) -> str:
    """Render ``results.tsv`` as a markdown table.

    Parameters
    ----------
    tsv_path : Path
        The ledger, tab-separated with a header row.

    Returns
    -------
    str
        A markdown note with one table row per experiment.
    """
    with tsv_path.open(newline="") as fh:
        rows: list[list[str]] = [r for r in csv.reader(fh, delimiter="\t") if r]
    header, body = rows[0], rows[1:]
    lines: list[str] = ["# Results", "", banner("results.tsv").rstrip("\n"), ""]
    lines.append("| " + " | ".join(header) + " |")
    lines.append("|" + "---|" * len(header))
    for r in body:
        cells = [c.replace("|", "\\|") for c in r] + [""] * (len(header) - len(r))
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"


def write_if_changed(path: Path, data: bytes) -> bool:
    """Write ``data`` to ``path`` in place, only if it differs.

    Parameters
    ----------
    path : Path
        Destination file.
    data : bytes
        New content.

    Returns
    -------
    bool
        True if the file was written.
    """
    if path.exists() and path.read_bytes() == data:
        return False
    with path.open("wb") as fh:  # in place: no delete, no rename
        fh.write(data)
    return True


def main() -> int:
    """Run one sync and print what changed.

    Returns
    -------
    int
        Process exit code, 0 on success.
    """
    if not VAULT_DIR.parent.is_dir():
        print(f"vault folder not found: {VAULT_DIR.parent}")
        return 1
    (VAULT_DIR / "figures").mkdir(parents=True, exist_ok=True)

    changed: list[str] = []
    for repo_name, note_name in NOTES.items():
        text = (SRC / repo_name).read_text()
        if write_if_changed(VAULT_DIR / note_name, with_banner(unwrap(text), repo_name).encode()):
            changed.append(note_name)

    if write_if_changed(VAULT_DIR / RESULTS_NOTE, results_table(SRC / "results.tsv").encode()):
        changed.append(RESULTS_NOTE)

    for fig in sorted((SRC / "figures").glob("*.png")):
        if write_if_changed(VAULT_DIR / "figures" / fig.name, fig.read_bytes()):
            changed.append(f"figures/{fig.name}")

    human = VAULT_DIR / HUMAN_NOTE
    if not human.exists():
        human.write_text(HUMAN_NOTE_TEXT)
        changed.append(HUMAN_NOTE + " (created)")

    # figures referenced by the findings but absent on disk
    findings = (SRC / "findings.md").read_text()
    missing = [
        part.split(")")[0]
        for part in findings.split("](figures/")[1:]
        if not (SRC / "figures" / part.split(")")[0]).exists()
    ]

    stamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    print(f"[{stamp}] synced to {VAULT_DIR}")
    print("changed: " + (", ".join(changed) if changed else "nothing"))
    if missing:
        print("BROKEN figure links in findings.md: " + ", ".join(missing))
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
