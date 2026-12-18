"""Mirror the autoresearch state into the Obsidian vault.

The repo folder ``autoresearch/`` is the source of truth. This script copies it, one way, into
``<vault>/MBC theory paper/Autoresearch/`` so the human can read the findings with their figures in Obsidian.

Rules it keeps:

- One way only. The mirrored notes are overwritten; nothing is read back from them.
- A file is written only if its content changed, and always in place. Nothing is deleted and re-created
  (``~/Documents`` is synced by iCloud, which answers a quick delete-and-recreate with ``name 2.ext`` copies).
- ``AR Notes for the dispatcher.md`` belongs to the human. It is created once and never written again.

Besides the plain mirrors it builds, from the same three files, the pages the human reads first:

- ``AR Home.md``: status, one row per agent, every finding by standing.
- ``Agents/<agent>.md``: one page per agent with what it is doing now, its findings with their figures and the
  dispatcher's readings, the predictions it had on file, and its experiments with links to the reports.
- ``reports/``: the ``.md`` reports, so that the links from the agent pages open inside the vault.

A finding goes to the agent named in its ``**Owner.**`` line in ``findings.md``, or else to the agent of the
section it stands in.

Run from the repo root with the host interpreter: ``python autoresearch/sync_obsidian.py``.
"""

from __future__ import annotations

import csv
import re
import sys
from dataclasses import dataclass, field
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
HOME_NOTE: str = "AR Home.md"

# vault-relative folder of the mirror, used for unambiguous wikilinks
VAULT_REL: str = "MBC theory paper/Autoresearch"

# agent name (as in results.tsv) -> (short name used in queue.md, start of its section in findings.md, role)
AGENTS: dict[str, tuple[str, str, str]] = {
    "Numerics (dynamite)": (
        "dynamite",
        "Numerics (dynamite)",
        "Sampled trajectories with `dynamite` at L = 17, on the cluster and locally. Owns the cooling-frequency "
        "sweep (tier B) and the one-cycle data at L = 17.",
    ),
    "Numerics (density matrix)": (
        "density matrix",
        "Density matrix",
        "Exact density matrix with the exact, non-selective reset, L ≤ 14 (L = 7 locally). Owns the echo at "
        "t = T.",
    ),
    "Theorist": (
        "Theorist",
        "Theorist",
        "Predictions put on file before a run, mechanisms, analytic estimates, literature. Produces no "
        "simulation results.",
    ),
}
# sections of findings.md without an agent in the title that still belong to one
SECTION_OWNER: dict[str, str] = {"Prior work": "Theorist"}
# order of the groups on an agent page: sections whose title starts with these come first
GROUP_ORDER: tuple[str, ...] = ("Established by this loop",)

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


@dataclass
class Finding:
    """One ``###`` entry of ``findings.md``."""

    heading: str  # full heading text, e.g. "K4 · At L = 7 ..."
    body: str  # markdown under the heading, without the Owner line
    section: str  # title of the "##" section it stands in
    owners: list[str] = field(default_factory=list)  # agent names
    predicted_by: list[str] = field(default_factory=list)  # agent names with a prediction on file
    owner_line: str = ""  # the raw Owner line, shown on the pages

    @property
    def ident(self) -> str:
        """Short id, e.g. ``K4`` or ``N1 = C1``."""
        return self.heading.split(" · ")[0].strip()

    @property
    def title(self) -> str:
        """Claim in one line, the heading without its id."""
        return self.heading.split(" · ", 1)[-1].strip()

    @property
    def n_figures(self) -> int:
        """Number of figures embedded in the entry."""
        return len(_IMG.findall(self.body))


_IMG = re.compile(r"!\[([^\]]*)\]\(figures/([^)]+)\)")
_OWNER = re.compile(r"^\*\*Owner\.\*\*\s*(.+)$", re.M)


def _agents_in(text: str) -> list[str]:
    """Agent names that occur in a piece of text, longest names first so none is counted twice."""
    return [a for a in AGENTS if a in text]


def section_agent(title: str) -> str | None:
    """Agent that owns a ``##`` section of ``findings.md`` by its title, or None."""
    for agent, (_, start, _) in AGENTS.items():
        if title.startswith(start):
            return agent
    for start, agent in SECTION_OWNER.items():
        if title.startswith(start):
            return agent
    return None


def parse_findings(text: str) -> tuple[list[Finding], dict[str, str]]:
    """Split ``findings.md`` into its entries.

    Parameters
    ----------
    text : str
        Content of ``findings.md``.

    Returns
    -------
    findings : list of Finding
        Every ``###`` entry, in file order, with its owners resolved.
    intros : dict
        Section title -> text between the ``##`` heading and its first ``###`` entry.
    """
    findings: list[Finding] = []
    intros: dict[str, str] = {}
    section, heading, buf = "", None, []

    def close() -> None:
        body = "\n".join(buf).strip()
        while body.endswith("---"):
            body = body[:-3].rstrip()
        if heading is None:
            if section:
                intros[section] = body
            return
        m = _OWNER.search(body)
        owner_line = m.group(0) if m else ""
        owners: list[str] = []
        predicted: list[str] = []
        if m:
            who, _, pred = m.group(1).partition("Prediction:")
            owners, predicted = _agents_in(who), _agents_in(pred)
            body = (body[: m.start()] + body[m.end():]).strip()
        if not owners and section_agent(section):
            owners = [section_agent(section)]
        findings.append(Finding(heading, body, section, owners, predicted, owner_line))

    for line in text.split("\n"):
        if line.startswith("## "):
            close()
            section, heading, buf = line[3:].strip(), None, []
        elif line.startswith("### "):
            close()
            heading, buf = line[4:].strip(), []
        else:
            buf.append(line)
    close()
    return findings, intros


def read_results(tsv_path: Path) -> list[dict[str, str]]:
    """Read ``results.tsv`` as a list of rows keyed by the header."""
    with tsv_path.open(newline="") as fh:
        rows = [r for r in csv.reader(fh, delimiter="\t") if r]
    header = rows[0]
    return [dict(zip(header, r + [""] * (len(header) - len(r)))) for r in rows[1:]]


def in_flight(queue_text: str) -> list[list[str]]:
    """Rows of the "In flight" table of ``queue.md``: id, agent (short), sent, task, state."""
    part = queue_text.split("## In flight", 1)[-1].split("\n\n", 2)
    table = part[1] if len(part) > 1 else ""
    rows: list[list[str]] = []
    for line in table.split("\n"):
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
        if len(cells) >= 5 and cells[0] not in ("id", "") and not set(cells[0]) <= {"-"}:
            rows.append(cells[:5])
    return rows


def embed(text: str) -> str:
    """Turn the figure links of ``findings.md`` into embeds that work from any folder of the vault."""
    return _IMG.sub(lambda m: f"![[{VAULT_REL}/figures/{m.group(2)}]]", text)


def heading_link(heading: str) -> str:
    """Heading text as Obsidian writes it inside a link (the characters it cannot hold become spaces)."""
    return re.sub(r"\s+", " ", re.sub(r"[#|^:%\[\]]", " ", heading)).strip()


def cell(text: str) -> str:
    """Make a text safe for one markdown table cell."""
    return text.replace("|", "\\|").replace("\n", " ")


def generated(sources: str, up: str = f"[[{VAULT_REL}/AR Home|AR Home]]") -> str:
    """Banner of a generated page, with the link one level up."""
    return (
        f"> Built at every sync from {sources} in `MBC_dynamite/autoresearch/`. Do not edit here, "
        f"write in [[AR Notes for the dispatcher]]. Up: {up}.\n"
    )


def standing(section: str) -> str:
    """Short label for the standing of a finding, from the section of ``findings.md`` it stands in."""
    if section.startswith("Established"):
        return "`keep`"
    if section_agent(section):
        return "claim of the arm, no second-arm check"
    return section.split("(")[0].strip().lower()


def group_sort(sections: list[str]) -> list[str]:
    """Order the sections of an agent page: the established ones first, then file order."""
    first = [s for s in sections if s.startswith(GROUP_ORDER)]
    return first + [s for s in sections if s not in first]


def agent_page(
    agent: str,
    findings: list[Finding],
    intros: dict[str, str],
    results: list[dict[str, str]],
    flights: list[list[str]],
    known_figures: set[str],
) -> str:
    """Build the page of one agent.

    Parameters
    ----------
    agent : str
        Agent name as in ``results.tsv``.
    findings : list of Finding
        All findings; the page takes those the agent owns or predicted.
    intros : dict
        Section title -> introduction text.
    results : list of dict
        Rows of ``results.tsv``.
    flights : list of list of str
        Rows of the "In flight" table of the queue.
    known_figures : set of str
        File names present in ``figures/``.

    Returns
    -------
    str
        Markdown of the page.
    """
    short, _, role = AGENTS[agent]
    mine = [f for f in findings if agent in f.owners]
    predicted = [f for f in findings if agent in f.predicted_by]
    rows = [r for r in results if r["agent"] == agent]
    L: list[str] = [f"# {agent}", "", generated("`findings.md`, `results.tsv` and `queue.md`"), "", role, ""]

    # ---- now
    L += ["## Now", ""]
    now = [r for r in flights if r[1] == short]
    if now:
        L += ["| id | Sent | Task | State |", "|---|---|---|---|"]
        L += [f"| {r[0]} | {r[2]} | {r[3]} | {r[4]} |" for r in now]
    else:
        L.append("Nothing in flight.")
    L += ["", f"What comes next for this agent is in [[{VAULT_REL}/AR Queue|AR Queue]].", ""]

    # ---- at a glance
    counts: dict[str, int] = {}
    for r in rows:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    L += ["## At a glance", ""]
    L.append(
        f"{len(mine)} findings, {sum(f.n_figures for f in mine)} figures; experiments: "
        + (", ".join(f"{n} {k}" for k, n in counts.items()) or "none")
        + "."
    )
    L.append("")
    if mine:
        L += ["| Finding | Claim | Standing | Figures |", "|---|---|---|---|"]
        for sec in group_sort(list(dict.fromkeys(f.section for f in mine))):
            for f in (x for x in mine if x.section == sec):
                link = f"[[#{heading_link(f.heading)}\\|{cell(f.ident)}]]"
                L.append(f"| {link} | {cell(f.title)} | {standing(sec)} | {f.n_figures} |")
        L.append("")

    # ---- findings in full
    L += ["## Findings", ""]
    if not mine:
        L += ["None owned by this agent.", ""]
    for sec in group_sort(list(dict.fromkeys(f.section for f in mine))):
        L += [f"### {sec}", ""]
        if intros.get(sec) and section_agent(sec) == agent:
            L += [embed(intros[sec]), ""]
        for f in (x for x in mine if x.section == sec):
            L += [f"#### {f.heading}", ""]
            if f.owner_line:
                L += [f.owner_line, ""]
            L += [embed(f.body), ""]

    # sections that belong to the agent but hold no "###" entry (e.g. prior work)
    for sec, text in intros.items():
        if section_agent(sec) == agent and text and not any(f.section == sec for f in findings):
            L += [f"### {sec}", "", embed(text), ""]

    # ---- predictions
    if predicted:
        L += ["## Predictions that a finding tested", ""]
        L += ["| Finding | Claim | Where it stands | Line in the finding |", "|---|---|---|---|"]
        for f in predicted:
            owner = f.owners[0] if f.owners else ""
            where = f"[[{VAULT_REL}/Agents/{owner}#{heading_link(f.heading)}\\|{cell(owner)}]]" if owner else ""
            L.append(f"| {cell(f.ident)} | {cell(f.title)} | {where} | {cell(f.owner_line.replace('**', ''))} |")
        L.append("")

    # ---- experiments
    L += ["## Experiments", ""]
    used: set[str] = set()
    for f in mine:
        used.update(name for _, name in _IMG.findall(f.body))
    loose: list[tuple[str, str]] = []
    if rows:
        L += ["| id | Date | Question | Status | Result | Report | Figures |", "|---|---|---|---|---|---|---|"]
        for r in rows:
            ev = r.get("evidence", "")
            reports = [
                f"[[{VAULT_REL}/reports/{n}\\|{n}]]"
                for n in re.findall(r"([\w.-]+)\.md", ev)
                if n != "findings" and (SRC / "reports" / f"{n}.md").exists()
            ]
            figs = [n for n in re.findall(r"([\w.-]+\.png)", ev) if n in known_figures]
            loose += [(r["id"], n) for n in figs if n not in used]
            fig_links = [f"[[{VAULT_REL}/figures/{n}\\|{n[:-4]}]]" for n in figs]
            L.append(
                f"| {r['id']} | {r['date']} | {cell(r['question'])} | `{r['status']}` | {cell(r['result'])} | "
                f"{'<br>'.join(reports)} | {'<br>'.join(fig_links)} |"
            )
        L.append("")
    else:
        L += ["None logged.", ""]

    if loose:
        L += ["## Figures not shown under a finding above", ""]
        for eid, name in loose:
            L += [f"**{eid}** · `{name}`", "", f"![[{VAULT_REL}/figures/{name}]]", ""]
    return "\n".join(L).rstrip() + "\n"


def home_page(
    findings: list[Finding],
    results: list[dict[str, str]],
    flights: list[list[str]],
    queue_text: str,
    known_figures: set[str],
) -> str:
    """Build the start page: status, agents, findings by standing.

    Parameters
    ----------
    findings : list of Finding
        All findings.
    results : list of dict
        Rows of ``results.tsv``.
    flights : list of list of str
        Rows of the "In flight" table of the queue.
    queue_text : str
        Content of ``queue.md`` (hard-wrapped).
    known_figures : set of str
        File names present in ``figures/``.

    Returns
    -------
    str
        Markdown of the page.
    """
    hub = "[[MBC theory paper - Hub]]"
    L: list[str] = ["# Autoresearch: start here", "", generated("`findings.md`, `results.tsv` and `queue.md`", hub), ""]
    m = re.search(r"Status of this file:\s*(.+?)\n\n", queue_text, re.S)
    if m:
        L += ["## Status", "", " ".join(m.group(1).split()), ""]

    L += ["## Agents", "", "| Agent | Does | In flight | Findings | Experiments |", "|---|---|---|---|---|"]
    for agent, (short, _, role) in AGENTS.items():
        mine = [f.ident for f in findings if agent in f.owners]
        counts: dict[str, int] = {}
        for r in results:
            if r["agent"] == agent:
                counts[r["status"]] = counts.get(r["status"], 0) + 1
        now = ", ".join(r[0] for r in flights if r[1] == short) or "nothing"
        L.append(
            f"| [[{VAULT_REL}/Agents/{agent}\\|{agent}]] | {cell(role)} | {now} | {cell(', '.join(mine))} | "
            f"{cell(', '.join(f'{n} {k}' for k, n in counts.items()))} |"
        )
    L.append("")

    L += ["## Findings by standing", ""]
    for sec in group_sort(list(dict.fromkeys(f.section for f in findings))):
        L += [f"### {sec}", "", "| Finding | Claim | Agent page | Figures |", "|---|---|---|---|"]
        for f in (x for x in findings if x.section == sec):
            pages = "<br>".join(
                f"[[{VAULT_REL}/Agents/{a}#{heading_link(f.heading)}\\|{a}]]" for a in f.owners
            )
            L.append(f"| {cell(f.ident)} | {cell(f.title)} | {pages} | {f.n_figures} |")
        L.append("")

    embedded = {name for f in findings for _, name in _IMG.findall(f.body)}
    in_ledger = {n for r in results for n in re.findall(r"([\w.-]+\.png)", r.get("evidence", ""))}
    orphans = sorted(known_figures - embedded - in_ledger)
    if orphans:
        L += ["## Figures on disk that no finding and no experiment names", ""]
        L += [f"- [[{VAULT_REL}/figures/{n}|{n}]]" for n in orphans]
        L.append("")

    L += [
        "## The full files",
        "",
        "- [[AR Findings]]: every finding in one file, including what is not established",
        "- [[AR Queue]]: what runs, what waits, what needs you",
        "- [[AR Results]]: the ledger, one row per experiment",
        "- [[AR Program]]: the rules of the loop",
        "- [[AR Notes for the dispatcher]]: yours; write there to steer the loop",
        "",
    ]
    return "\n".join(L)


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

    # ---- generated pages: home, one per agent, report copies
    (VAULT_DIR / "Agents").mkdir(exist_ok=True)
    (VAULT_DIR / "reports").mkdir(exist_ok=True)
    findings_text = (SRC / "findings.md").read_text()
    queue_text = (SRC / "queue.md").read_text()
    entries, intros = parse_findings(unwrap(findings_text))
    results = read_results(SRC / "results.tsv")
    flights = in_flight(unwrap(queue_text))
    known_figures = {p.name for p in (SRC / "figures").glob("*.png")}

    for agent in AGENTS:
        page = agent_page(agent, entries, intros, results, flights, known_figures)
        if write_if_changed(VAULT_DIR / "Agents" / f"{agent}.md", page.encode()):
            changed.append(f"Agents/{agent}.md")
    home = home_page(entries, results, flights, queue_text, known_figures)
    if write_if_changed(VAULT_DIR / HOME_NOTE, home.encode()):
        changed.append(HOME_NOTE)
    for rep in sorted((SRC / "reports").glob("*.md")):
        text = with_banner(unwrap(rep.read_text()), f"reports/{rep.name}")
        if write_if_changed(VAULT_DIR / "reports" / rep.name, text.encode()):
            changed.append(f"reports/{rep.name}")
    unowned = [f.ident for f in entries if not f.owners]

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
    if unowned:
        print("findings WITHOUT an owner (add an Owner line in findings.md): " + ", ".join(unowned))
    if missing:
        print("BROKEN figure links in findings.md: " + ", ".join(missing))
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
