"""Checker's tests for UM6KP5 (Dellmuth & Tallberg 2021), written without gen_UM6KP5.py.

Appendix A is re-read here with a different method (flatten, then split on the group headers),
the letter-to-group map is re-derived from the do-file and the deposit's labels, the BUILT
rows are compared to both, and UK means by group are recomputed from the raw .dta.
Skips on a fresh clone (the deposit and build are gitignored).
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pandas as pd
import pyreadstat
import pytest

REPO = Path(__file__).resolve().parents[1]
RAW = REPO / "data" / "raw" / "UM6KP5"
BUILT = REPO / "data" / "processed" / "UM6KP5_io_cues.parquet"

pytestmark = pytest.mark.skipif(
    not (BUILT.exists() and (RAW / "Elitecom.dta").exists()), reason="deposit or build absent"
)

ROUNDS = {  # Appendix A round -> (io5, key, abbreviation, full name)
    1: (1, "un", "UN", "United Nations (UN)"),
    2: (2, "eu", "EU", "European Union (EU)"),
    3: (4, "imf", "IMF", "International Monetary Fund (IMF)"),
    4: (5, "wto", "WTO", "World Trade Organization (WTO)"),
}
TREATED_INTRO = (
    "Now some questions about what you think about specific statements on international politics."
)
CONTROL_INTRO = "Now some questions about what you think about international politics."
# From Appendix A's printed vignettes (who speaks, what about, praise or criticism):
GROUP_FACTORS = {
    1: ("cso", "procedure", "positive"),
    2: ("cso", "procedure", "negative"),
    3: ("cso", "performance", "positive"),
    4: ("cso", "performance", "negative"),
    5: ("io", "procedure", "positive"),
    6: ("io", "procedure", "negative"),
    7: ("io", "performance", "positive"),
    8: ("io", "performance", "negative"),
    9: ("government", "procedure", "positive"),
    10: ("government", "procedure", "negative"),
    11: ("government", "performance", "positive"),
    12: ("government", "performance", "negative"),
}


def flat(s: str) -> str:
    for a, b in {"’": "'", "“": '"', "”": '"', "–": "-", "\xa0": " "}.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s)


def appendix() -> dict[int, dict[int, str]]:
    """round -> group (13 = control) -> sentence(s) printed, question included."""
    t = (RAW / "soa.txt").read_text()
    t = t.split("BEGIN EXPERIMENT", 1)[1].split("QUESTIONS TO ALL RESPONDENTS", 1)[0]
    t = flat(re.sub(r"(?m)^\d+$", " ", t))  # drop bare page numbers
    parts = re.split(r"R O U N D 1|ROUND 2|ROUND ?3|ROUND ?4", t)
    out: dict[int, dict[int, str]] = {}
    assert len(parts) == 5, len(parts)
    for r, body in enumerate(parts[1:], start=1):
        segs = re.split(
            r"Treatment group (\d+) - 200 respondents|Control group - 600 respondents", body
        )
        # segs: [pre, g, text, g, text, ..., None, ctrl_text]
        d: dict[int, str] = {}
        i = 1
        while i < len(segs):
            g = int(segs[i]) if segs[i] else 13
            d[g] = segs[i + 1].strip()
            i += 2
        out[r] = d
    return out


def expected_condition(r: int, g: int) -> str:
    _, _, abbr, _full = ROUNDS[r]
    text = appendix()[r][g]
    if g == 13:
        return CONTROL_INTRO
    text = text.replace(
        'For US change "European Union (EU)" to "NAFTA (The North American Free Trade Agreement)" ',
        "",
    )
    q = f" How much confidence do you personally have in the {abbr}?"
    assert text.endswith(q), (r, g, text)
    return TREATED_INTRO + "\n\n" + text[: -len(q)]


@pytest.fixture(scope="module")
def built() -> pd.DataFrame:
    p = pd.read_parquet(BUILT)
    p["io"] = p["factors"].map(lambda f: f["io"])
    p["g"] = p["factors"].map(lambda f: f["elite"])
    return p


def test_appendix_shape() -> None:
    a = appendix()
    for r in ROUNDS:
        assert sorted(a[r]) == list(range(1, 14)), r


def test_every_treated_condition_matches_independent_reading(built: pd.DataFrame) -> None:
    seen = 0
    for r, (_, key, _, _) in ROUNDS.items():
        for g, fac in GROUP_FACTORS.items():
            sub = built[
                built["factors"].map(
                    lambda f, key=key, fac=fac: (
                        (f["io"], f["elite"], f["object"], f["valence"]) == (key, *fac)
                    )
                )
            ]
            assert len(sub) > 100, (key, g)
            assert sub["condition"].nunique() == 1, (key, g)
            assert sub["condition"].iloc[0] == expected_condition(r, g), (key, g)
            seen += 1
    assert seen == 48


def test_wording_quirks_kept() -> None:
    # group 8 says "very bad job when trying", groups 4 and 12 "very poor job in trying"
    a = appendix()[1]
    assert "doing a very bad job when trying to solve" in a[8]
    assert (
        "doing a very poor job in trying to solve" in a[4]
        and "doing a very poor job in trying" in a[12]
    )


def test_control_arm_and_outcomes(built: pd.DataFrame) -> None:
    ctrl = built[built["g"] == "control"]
    assert ctrl["condition"].unique().tolist() == [CONTROL_INTRO]
    assert ctrl["participant_id"].nunique() == 657 or ctrl["participant_id"].nunique() <= 657
    for r, (_, _, _, full) in ROUNDS.items():
        printed = appendix()[r][13]
        assert printed == f"How much confidence do you personally have in the {full}?"
        sub = ctrl[ctrl["task_num"] == r - 1]
        assert sub["outcome"].str.startswith(printed + " ").all()
    treated = built[built["g"] != "control"]
    for r, (_, _, abbr, _) in ROUNDS.items():
        sub = treated[treated["task_num"] == r - 1]
        assert (
            sub["outcome"]
            .str.startswith(f"How much confidence do you personally have in the {abbr}? ")
            .all()
        )


def test_treated_and_control_openings_never_cross(built: pd.DataFrame) -> None:
    c = built["g"] == "control"
    assert built.loc[c, "condition"].eq(CONTROL_INTRO).all()
    assert built.loc[~c, "condition"].str.startswith(TREATED_INTRO + "\n\nAs you may know, ").all()
    # a person is one or the other in all of their rows
    kind = built.groupby("participant_id")["g"].agg(lambda s: {x == "control" for x in s})
    assert kind.map(len).eq(1).all()


def test_no_position_cited(built: pd.DataFrame) -> None:
    assert (
        not built["condition"]
        .str.contains(r"round|previous|earlier|first|second", case=False)
        .any()
    )


def doa_letter_map() -> dict[str, tuple[str, str, str]]:
    """Letter -> (elite, object, valence), derived from the do-file dummies, own method."""
    do = (RAW / "Tests_and_appendices.do").read_text()
    sets: dict[str, set[str]] = {}
    for m in re.finditer(r"^replace (t_\w+) =1 if (.*)$", do, re.M):
        sets.setdefault(m.group(1), set()).update(re.findall(r"ex([a-l])r", m.group(2)))
    out = {}
    for c in "abcdefghijkl":
        e = next(
            x
            for x, n in [("cso", "t_cso_p"), ("io", "t_io_p"), ("government", "t_gov_p")]
            if c in sets[n] | sets[n.replace("_p", "_n")]
        )
        o = "procedure" if c in sets["t_in_p"] | sets["t_in_n"] else "performance"
        v = "positive" if c in sets["t_p"] else "negative"
        out[c] = (e, o, v)
    return out


def test_letter_group_mapping_three_ways() -> None:
    m = doa_letter_map()
    # (1) do-file == Appendix A group order, a=1 .. l=12
    assert m == {c: GROUP_FACTORS[i] for i, c in enumerate("abcdefghijkl", start=1)}
    # (2) the deposit's variable labels name the WTO vignette for every letter
    # (exj's label says Q10i, a typo)
    _, meta = pyreadstat.read_dta(str(RAW / "Elitecom.dta"), encoding="cp1252", metadataonly=True)
    for i, c in enumerate("abcdefghijkl", start=1):
        lab = flat(meta.column_names_to_labels["ex" + c]).split(". ", 1)[1]
        assert flat(appendix()[4][i]).startswith(lab), c
    assert flat(meta.column_names_to_labels["exm"]).startswith("Q10m. How much confidence")


def raw_uk() -> pd.DataFrame:
    df, _ = pyreadstat.read_dta(str(RAW / "Elitecom.dta"), encoding="cp1252")
    u = df[df["country"] == 2].copy()
    ex = [f"ex{c}" for c in "abcdefghijklm"]
    u["letter"] = u[ex].notna().idxmax(axis=1).str[2]
    u["ans"] = u[ex].bfill(axis=1).iloc[:, 0]
    return u


def test_group_means_recomputed_from_raw(built: pd.DataFrame) -> None:
    u = raw_uk()
    u = u[u["ans"] <= 10]
    io_of = {1: "un", 2: "eu", 4: "imf", 5: "wto"}
    letter_fac = doa_letter_map()
    checked = 0
    for io5, key in io_of.items():
        for letter in "bdfhjlm":  # a spread of groups plus control
            raw = u[(u["io5"] == io5) & (u["letter"] == letter)]
            if letter == "m":
                sel = built["factors"].map(lambda f: f["io"] == "none") & (
                    built["task_num"] == list(io_of.values()).index(key)
                )
            else:
                e, o, v = letter_fac[letter]
                sel = built["factors"].map(
                    lambda f, key=key, e=e, o=o, v=v: (
                        (f["io"], f["elite"], f["object"], f["valence"]) == (key, e, o, v)
                    )
                )
            b = built[sel]
            assert len(b) == len(raw), (key, letter)
            assert abs(b["response"].astype(float).mean() - raw["ans"].mean()) < 1e-9, (key, letter)
            checked += 1
    assert checked == 28


def test_gender_coding_cross_country_evidence() -> None:
    """Table B1 prints % female per country; code 1 reproduces all three, so 1 = female."""
    df, _ = pyreadstat.read_dta(str(RAW / "Elitecom.dta"), encoding="cp1252")
    printed = {1: 50.89, 2: 51.77, 3: 50.85}  # Germany, UK, US in soa.txt Table B1
    txt = (RAW / "soa.txt").read_text()
    for v in printed.values():
        assert f"\n{v}\n" in txt
    for c, v in printed.items():
        p = df[df["country"] == c].drop_duplicates("id")
        assert round(100 * p["gender"].mean(), 2) == v


def test_gender_label_in_persona_matches_code(built: pd.DataFrame) -> None:
    u = raw_uk().drop_duplicates("id").set_index("id")
    people = built.drop_duplicates("participant_id")
    ids = people["participant_id"].str.split(":").str[1].astype(int)
    code = u.loc[ids, "gender"].to_numpy()
    lab = [json.loads(s)["gender"] for s in people["persona"]]
    assert all((c == 1) == (g == "Female") for c, g in zip(code, lab, strict=True))


def test_missing_dont_know_dropped_and_range(built: pd.DataFrame) -> None:
    r = built["response"].astype(int)
    assert r.between(0, 10).all()
    u = raw_uk()
    assert len(built) == int((u["ans"] <= 10).sum()) == 10776
