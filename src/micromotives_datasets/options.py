"""The option labels of an unordered outcome, read from the row's own text.

Asked for by micromotives-training, 18 Dec 2026. An unordered outcome's answer is a
number, and in some studies the number means a different option in each condition:
in `osf_ct8ae`'s best-worst sets, 1 is "Universalism" in one set and "Achievement" in
another. Comparing answers between conditions by number is then wrong, so every
`nominal_choice` and `binary_unordered` row carries `options`, the labels in code
order: `options[response - scale_min]` is the label of the response.

The labels are READ from the row's rendered text, never written separately. Every
unordered outcome already enumerates its options in the text the model is shown
(CONVENTIONS, "Outcome types"; `Scale.nominal` requires it), in one of a few fixed
forms the recipes use:

    1 means "Power"; 2 means "Achievement"        (core recipes)
    1 means the applicant listed first above      (35M5CV, osf_64x73)
    1 "Yes" 2 "No"                                (Innovation Panel recipes)
    (1) Theatre; (2) Black Studies                (SocSci210 rebuilds, one per line or inline)
    Options: 1 = Man, 2 = Woman.                  (3muqx, 5hqan)
    The snacks are: 1 Doritos; 2 Galaxy           (k7tw5, image set)

Reading them from that text means the options cannot disagree with the prompt: a
second, declared list could (CLAUDE.md, "Two resolvers answering 'which value applies
here' must agree"). It also follows the text through every per-arm and per-item
override and every per-respondent directive, because it reads the text after all of
them have been applied. A list is returned only when ONE form names every code from
`lo` to `hi` exactly once; anything less returns None, so a text this cannot read
leaves the row without options rather than with a guess. Codes outside the range
(a "(3) Not sure" the melt drops as missing) are allowed and left out.

Where the text names options without codes (`py9q3`: "stays at her job, cuts back to
part-time, or stays home"), `Scale.options` declares them, and `declared_ok` checks
each declared label appears in the row's text, so a declared label cannot be invented.
"""

from __future__ import annotations

import re
from collections.abc import Iterable
from dataclasses import dataclass, field

UNORDERED = frozenset({"nominal_choice", "binary_unordered"})

# Our own answer instructions. Found inside a label, they mean the parser ran past the
# list (k7tw5_study2, verifier 21 Dec 2026), which re-reading the same text with the
# same parser can never catch; QC rule 27 fails it.
OUR_INSTRUCTION = re.compile(r"\b(?:Answer with the number|Only return)\b", re.I)

# The answer instruction Scale.instruction() appends to a nominal outcome. Removed
# before reading, so the last label never runs into it.
_INSTRUCTION = re.compile(r"\s*Only return one of [\d, ]+(?:or -?\d+)?, nothing else\.\s*$")
# Our own line before the instruction: "Answer with the number of the option." in the
# SocSci210 rebuilds (jmtyn, pjneh, qzd3f), "... of the snack you choose." in k7tw5.
_ANSWER_WITH = re.compile(r"\s*Answer with the number of the [^.]*\.\s*$")
# Our clause after a list, saying the order on screen varied or is unknown. Ours, not
# a label: "(5) Rural Sociology (the options were shown in a random order)".
_ORDER_CLAUSE = re.compile(
    r"\s*\((?:the|all|options)\b[^()]*\b(?:order|random(?:ly|ised|ized)?)\b[^()]*\)\s*$", re.I
)


@dataclass(frozen=True)
class _Form:
    """One way the recipes enumerate options: where a code starts, and how the last ends."""

    name: str
    anchor: re.Pattern[str]
    # Trims a label that sits between two anchors (separators after it).
    between: re.Pattern[str]
    # Takes the last label from the text after the last anchor.
    last: re.Pattern[str]


_FORMS = (
    _Form(
        "means_quoted",
        re.compile(r'(?<![\w(])(-?\d+) means "'),
        re.compile(r'^(.*)"\s*(?:[;,]\s*|\.\s*)?(?:and\s+)?$', re.S),
        re.compile(r'^(.*?)"(?=[.;,]?(?:\s|$))', re.S),
    ),
    _Form(
        "means_bare",
        re.compile(r'(?<![\w(])(-?\d+) means (?!")'),
        # '; ' or ', ' between clauses, or ' and ' alone (pr8zu: "1 means ... and 0
        # means ..."). A label that holds 'and' is still one label: the lazy match
        # can only end where nothing but a separator is left before the next code.
        re.compile(r"^(.*?)(?:\s*[;,]\s*(?:and\s+)?|\s+and\s+)$", re.S),
        re.compile(r"^(.*?)\.?\s*$", re.S),
    ),
    _Form(
        "code_quoted",
        re.compile(r'(?<![\w(])(-?\d+) "'),
        re.compile(r'^(.*)"\s*$', re.S),
        re.compile(r'^(.*?)"(?=\s|$)', re.S),
    ),
    _Form(
        "paren",
        re.compile(r"(?<![\w(])\((-?\d+)\)[ \t]*"),
        re.compile(r"^([^\n]*?)\s*[;/,]?\s*$"),
        # A trailing full stop is kept: in a list of one sentence per line every label
        # ends in one, and stripping only the last would make that list inconsistent.
        # h4k2t's "(3) The same." keeps its stop for the same reason (21 Dec 2026).
        re.compile(r"^([^\n]*?)\s*(?:\n|$)", re.S),
    ),
    _Form(
        "equals",
        re.compile(r"(?<![\w(])(-?\d+) = "),
        re.compile(r"^(.*?)\s*,\s*$", re.S),
        re.compile(r"^(.*?)\.?\s*$", re.S),
    ),
    _Form(
        # k7tw5 (image set): "The snacks are: 1 Doritos Tangy Cheese; 2 ...". A code
        # counts only straight after ': ' or '; ', and never one another form owns.
        "numbered",
        re.compile(r'(?:(?<=: )|(?<=; ))(-?\d+) (?!means\b|= |")'),
        re.compile(r"^([^;\n]*?)\s*;\s*$"),
        re.compile(r"^([^;\n]*?)\.?\s*$"),
    ),
)


def _read(text: str, form: _Form, lo: int, hi: int) -> list[str] | None:
    """The labels of codes lo..hi in code order, or None unless each appears once."""
    hits = list(form.anchor.finditer(text))
    if not hits:
        return None
    labels: dict[int, str] = {}
    for i, m in enumerate(hits):
        code = int(m.group(1))
        end = hits[i + 1].start() if i + 1 < len(hits) else len(text)
        chunk = text[m.end() : end]
        rx = form.between if i + 1 < len(hits) else form.last
        got = rx.match(chunk)
        if got is None:
            return None
        label = got.group(1).strip()
        if i + 1 == len(hits):
            label = _ORDER_CLAUSE.sub("", label).strip()
        # An odd number of quote marks means a label with quotes inside it was cut
        # at one of them; refuse rather than return the fragment.
        if not label or code in labels or label.count('"') % 2:
            return None
        labels[code] = label
    want = range(lo, hi + 1)
    if any(c not in labels for c in want):
        return None
    return [labels[c] for c in want]


def read_options(text: str, lo: int, hi: int) -> tuple[str, list[str]] | None:
    """(form, labels) when exactly one form reads every code lo..hi from `text`."""
    body = _ANSWER_WITH.sub("", _INSTRUCTION.sub("", text))
    found = [(f.name, got) for f in _FORMS if (got := _read(body, f, lo, hi)) is not None]
    if len(found) != 1:
        # None, or two forms each reading a full list: ambiguous, so neither is used.
        return None
    return found[0]


def row_options(
    outcome: str,
    condition: str,
    lo: int,
    hi: int,
    declared: list[str] | None = None,
) -> tuple[str, list[str]] | None:
    """(where, labels) for one row of an unordered outcome, or None.

    The outcome text first, where nearly every recipe enumerates its options; then
    the condition text, for the rebuilds that list them with the stimulus and ask
    "Answer with the number of the option" (jmtyn, pjneh, qzd3f). The condition is
    read one paragraph at a time from the end, and the LAST paragraph that reads in
    full is taken: the options sit just before the question is put, and a pjneh
    screen adds one line after them ('On the same page you were also asked: ...').
    A paragraph must name every code exactly once to count, so a stray numbered
    sentence cannot pass for a list. A declared list is used only where neither
    text reads, and must agree with a text that does.
    """
    got = read_options(outcome, lo, hi)
    where = "outcome"
    if got is None:
        where = "condition"
        for para in reversed(re.split(r"\n\s*\n", condition.strip())):
            if (got := read_options(para, lo, hi)) is not None:
                break
    if declared is not None:
        if got is not None and got[1] != declared:
            raise ValueError(
                f"declared options {declared} disagree with the {where} text's {got[1]}"
            )
        return ("declared", list(declared))
    return None if got is None else (f"{where}:{got[0]}", got[1])


def fold(text: str) -> str:
    """Typography only (CONVENTIONS, "Characters"): quotes, dashes, spaces, case."""
    table = str.maketrans(
        {"\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"', "\u2013": "-", "\u2014": "-"}
    )
    return " ".join(text.translate(table).split()).casefold()


def declared_ok(labels: Iterable[str], *texts: str) -> list[str]:
    """Declared labels that appear in none of the row's texts (empty when all do)."""
    hay = " ".join(fold(t) for t in texts)
    return [lab for lab in labels if fold(lab) not in hay]


@dataclass
class OptionsReport:
    """What `check_options` found over a set of rows, per (recipe, task_num)."""

    missing: dict[tuple[str, int], int] = field(default_factory=dict)
    unexpected: dict[tuple[str, int], int] = field(default_factory=dict)
    wrong_length: dict[tuple[str, int], int] = field(default_factory=dict)
    label_sets: dict[tuple[str, int], int] = field(default_factory=dict)
    with_options: set[tuple[str, int]] = field(default_factory=set)
    order_varies: set[tuple[str, int]] = field(default_factory=set)


def check_options(
    rows: Iterable[tuple[str, int, str | None, int | None, list[str] | None]],
) -> OptionsReport:
    """Check (recipe, task_num, outcome_type, n_options, options) tuples.

    The three export checks training asked for: an unordered row has options and no
    other row does; there are n_options of them; and within one outcome every row's
    options are the same SET of labels, so the eval's matching by label is sound.
    Also records which outcomes have options and whose order differs between rows.
    """
    rep = OptionsReport()
    sets: dict[tuple[str, int], set[frozenset[str]]] = {}
    orders: dict[tuple[str, int], set[tuple[str, ...]]] = {}
    for recipe, task, kind, n, opts in rows:
        key = (recipe, int(task))
        has = opts is not None
        if kind in UNORDERED and not has:
            rep.missing[key] = rep.missing.get(key, 0) + 1
            continue
        if kind not in UNORDERED:
            if has:
                rep.unexpected[key] = rep.unexpected.get(key, 0) + 1
            continue
        assert opts is not None
        labels = tuple(opts)
        if n is None or len(labels) != n:
            rep.wrong_length[key] = rep.wrong_length.get(key, 0) + 1
        rep.with_options.add(key)
        sets.setdefault(key, set()).add(frozenset(labels))
        orders.setdefault(key, set()).add(labels)
    for key, found in sets.items():
        if len(found) > 1:
            rep.label_sets[key] = len(found)
    rep.order_varies = {k for k, o in orders.items() if len(o) > 1}
    return rep
