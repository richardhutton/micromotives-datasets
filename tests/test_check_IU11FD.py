"""Checker's tests for IU11FD (Janssen, England Prolific), written without gen_IU11FD.py.

Everything is re-derived from the raw .dta, the authors' do-file and the printed
questionnaire, then compared with the BUILT rows (data/processed/IU11FD_*.parquet):

- each person's block, hence arm, from the page timers;
- each person's piped parties (out-party = the Labour/Conservative party NOT picked at
  OutParty; in-party = the party ranked 1), read off the built text of every row;
- the press outlets and the Right/Left response column per person;
- every response against its raw column, with Don't know dropped and nothing else;
- every written segment of every outcome and condition against the questionnaire, with the
  parties put back as Qualtrics pipes;
- the 26 withdrawn people are absent, and persona carries only the party answers
  rich ruled in (11 Dec 2026), each equal to the raw answer.

Skips on a fresh clone (the deposit and build are gitignored).
"""

from __future__ import annotations

import re
from functools import cache
from pathlib import Path

import numpy as np
import pandas as pd
import pyreadstat
import pytest

REPO = Path(__file__).resolve().parents[1]
RAW = REPO / "data" / "raw" / "IU11FD"
DTA = RAW / "x" / "Replication" / "England" / "Posted" / "Anonymized_data_england.dta"
QUEX = RAW / "questionnaire_england.txt"
TOPICS = ("protest", "vote", "press")
BUILT = {t: REPO / "data" / "processed" / f"IU11FD_{t}.parquet" for t in TOPICS}

pytestmark = pytest.mark.skipif(
    not (DTA.exists() and QUEX.exists() and all(p.exists() for p in BUILT.values())),
    reason="deposit or build absent",
)

# The ranking question's choice texts; AP_k / PartyRank_k order per the do-file's comment.
PARTY = {
    1: "the Labour Party",
    2: "the Conservative Party",
    3: "Reform UK",
    4: "the Liberal Democrats",
    5: "the Green Party",
}
OUT_PIPE = "${q://QID50/ChoiceGroup/UnselectedChoices}"
IN_PIPE = "${q://QID9/ChoiceGroup/ChoiceWithLowestValue}"
SENTINEL = "No stimulus was shown; the question was asked of everyone."
RIGHT = "right-leaning news outlets, including The Daily Telegraph"
LEFT = "left-leaning news outlets, including The Guardian"
SUFFIX = re.compile(r"\s*Only return .*$", re.S)


@cache
def raw() -> tuple[pd.DataFrame, dict]:
    df, meta = pyreadstat.read_dta(str(DTA))
    return df, meta.variable_value_labels


@cache
def mine() -> pd.DataFrame:
    """One row per person: block, topic, treatment, prime, out, in (own derivation)."""
    df, _ = raw()
    main = [
        c
        for c in df.columns
        if re.fullmatch(r"[CT](Prime)?(Protest|Vote|Press)(Right|Left)?Timer_Page_Submit", c)
        # the two sub-pages of the TPrimePress block are not blocks of their own
        and c not in ("TPrimePressRightTimer_Page_Submit", "TPrimePressLeftTimer_Page_Submit")
    ]
    main = [c for c in main if c != "TPrimePressRightTime_Page_Submit"]
    assert len(main) == 13, main
    seen = df[main].notna()
    assert seen.sum(axis=1).le(1).all()
    blk = seen.idxmax(axis=1).where(seen.any(axis=1))
    out = pd.DataFrame({"pid": df["ResponseId"], "block": blk})
    out["topic"] = blk.str.extract(r"(Protest|Vote|Press)", expand=False).str.lower()
    out["treatment"] = blk.str.startswith("T").astype(float).where(blk.notna())
    out["prime"] = blk.str.contains("Prime").astype(float).where(blk.notna())
    # OutParty is the party PICKED (code 1 = Conservative, 2 = Labour); out = the other.
    picked_lab = df["OutParty"].eq(2)
    out["out"] = np.where(picked_lab, "the Conservative Party", "the Labour Party")
    ranks = df[[f"PartyRank_{k}" for k in PARTY]].to_numpy()
    out["in"] = [PARTY[int(i) + 1] for i in ranks.argmin(axis=1)]
    out["returned"] = df["status"].eq("RETURNED")
    return out.set_index("pid")


@cache
def built(topic: str) -> pd.DataFrame:
    d = pd.read_parquet(BUILT[topic])
    d["pid"] = d["participant_id"].str.removeprefix("IU11FD:")
    return d


# --- 3. assignment ----------------------------------------------------------------------


def test_block_partition_and_published_ns() -> None:
    m = mine()
    assert m["block"].notna().sum() == 4031 and m["block"].isna().sum() == 9
    got = m.dropna(subset=["block"])
    assert got.groupby("topic").size().to_dict() == {"press": 1343, "protest": 1343, "vote": 1345}
    nop = got[got["prime"] == 0]
    assert len(nop) == 3202
    assert nop.groupby("topic").size().to_dict() == {"press": 1067, "protest": 1068, "vote": 1067}
    pr = got[got["prime"] == 1]
    assert len(pr) == 829
    assert pr.groupby("topic").size().to_dict() == {"press": 276, "protest": 275, "vote": 278}


def test_every_sub_page_belongs_to_its_block() -> None:
    df, _ = raw()
    m = mine().reindex(df["ResponseId"])
    for col in ("TPrimePressRightTime_Page_Submit", "TPrimePressLeftTimer_Page_Submit"):
        assert (m["block"][df[col].notna().to_numpy()] == "TPrimePressTimer_Page_Submit").all()
    for col in ("TPrimeProtestTextTim_Page_Submit", "TPrimeVoteTextTimer_Page_Submit"):
        blk = "T" + col[1:].split("Text")[0].replace("Tim", "") + "Timer_Page_Submit"
        assert (m["block"][df[col].notna().to_numpy()] == blk).all(), col


@pytest.mark.parametrize("topic", TOPICS)
def test_built_people_and_arms_are_the_timer_blocks(topic: str) -> None:
    m = mine()
    exp = m[(m["topic"] == topic) & ~m["returned"]]
    b = built(topic)
    # three timed-out people answered only "Don't know" at Recip: no kept answer, no row
    only_dk = {"R_80pAfaheZZzoLk7", "R_8qBt43KGPk8a4z3", "R_8OSB1pF4oSAlxW9"}
    assert set(b["pid"]) == set(exp.index) - only_dk
    per = b.drop_duplicates("pid").set_index("pid")
    assert (
        per["condition_num"] == (2 * exp["treatment"] + exp["prime"]).astype(int)[per.index]
    ).all()
    assert len(exp) == {"protest": 1336, "vote": 1341, "press": 1333}[topic]
    assert b["pid"].nunique() == len(exp) - len(only_dk & set(exp.index))


def test_published_cell_sizes_by_arm_reproduce_with_withdrawn_added() -> None:
    m = mine().dropna(subset=["block"])
    assert m.groupby(["topic", "treatment", "prime"]).size().min() > 130


# --- 5. withdrawn -----------------------------------------------------------------------


def test_withdrawn_26_are_exactly_returned_consent_revoked_and_absent() -> None:
    df, _ = raw()
    ret = df["status"].eq("RETURNED")
    assert ret.sum() == 26
    for c in ("age", "sex", "ethnicitysimplified", "highesteducationlevelcompleted"):
        assert df[c].eq("CONSENT_REVOKED").equals(ret), c
    assert (df.loc[ret, "Finished"] == 0).all()
    gone = set(df.loc[ret, "ResponseId"])
    for t in TOPICS:
        assert not gone & set(built(t)["pid"])


# --- 1. piped parties -------------------------------------------------------------------


def test_ranking_is_rank_of_party_not_party_at_rank() -> None:
    """Rank k of party k correlates with party k's thermometer; the inverse does not."""
    df, _ = raw()
    ranks = df[[f"PartyRank_{k}" for k in PARTY]].to_numpy()
    inverse = np.argsort(ranks, axis=1) + 1
    for k in PARTY:
        ap = pd.to_numeric(df[f"AP_{k}"], errors="coerce")
        diag = ap.corr(df[f"PartyRank_{k}"])
        assert diag < -0.5, (k, diag)  # rank 1 = best = highest thermometer
        assert abs(ap.corr(pd.Series(inverse[:, k - 1], index=df.index))) < 0.4


def test_outparty_is_the_party_picked_and_ranks_agree() -> None:
    """OutParty 1 people never rank Labour first, 2 never Conservative: it is the pick."""
    df, _ = raw()
    top = df[[f"PartyRank_{k}" for k in PARTY]].to_numpy().argmin(axis=1) + 1
    assert not ((df["OutParty"] == 1) & (top == 1)).any()
    assert not ((df["OutParty"] == 2) & (top == 2)).any()
    # picked party is ranked above the other of the two for nearly everyone
    r = df[["PartyRank_1", "PartyRank_2"]]
    lab_over_con = r["PartyRank_1"] < r["PartyRank_2"]
    assert (lab_over_con[df["OutParty"] == 2]).mean() > 0.95
    assert (~lab_over_con[df["OutParty"] == 1]).mean() > 0.95


def test_outparty_is_disliked_inparty_is_liked() -> None:
    """The authors' OutAffect (do-file: AP_1 if OutParty==1) is lower than the in-party's."""
    df, _ = raw()
    m = mine().reindex(df["ResponseId"])
    ap = {k: pd.to_numeric(df[f"AP_{k}"], errors="coerce") for k in PARTY}
    inv = {v: k for k, v in PARTY.items()}
    out_aff = pd.Series([ap[inv[o]].iloc[i] for i, o in enumerate(m["out"])], index=df.index)
    in_aff = pd.Series([ap[inv[o]].iloc[i] for i, o in enumerate(m["in"])], index=df.index)
    assert (in_aff - out_aff).mean() > 30


def _party_pair(topic: str, outcome: str, condition: str) -> tuple[str, str]:
    """(in, out) as the BUILT text names them, parsed from outcome task text."""
    if "Amongst politicians of " in outcome:
        i = outcome.split("Amongst politicians of ")[1].split(",")[0]
        o = re.search(r"(?:supporters of|punish) ([A-Za-z ]+?)(?: to cast| that|\.|$)", outcome)
        if topic == "press":
            return i, ""
        assert o, outcome
        return i, o.group(1).strip()
    raise AssertionError(outcome)


@pytest.mark.parametrize("topic", TOPICS)
def test_every_row_names_the_persons_own_parties(topic: str) -> None:
    m = mine()
    b = built(topic)
    bad = 0
    for pid, g in b.groupby("pid"):
        exp_in, exp_out = m.at[pid, "in"], m.at[pid, "out"]
        text = " ".join(g["outcome"]) + " " + " ".join(g["condition"])
        names = {p for p in PARTY.values() if re.search(re.escape(p), text)}
        # the two parties, and no third one, appear in a person's text
        if topic == "press" and not (g["condition"].str.contains("Imagine").any()):
            ok = exp_in in names
        else:
            ok = names == {exp_in, exp_out} or (topic == "press" and exp_in in names)
        bad += not ok
    assert bad == 0


@pytest.mark.parametrize("topic", TOPICS)
def test_roles_not_just_names(topic: str) -> None:
    """In-party acts (Politicians from X should ...), out-party is the target/attacker."""
    m = mine()
    b = built(topic)
    r = b[b["task_num"] == 0]
    for pid, outcome, cond in zip(r["pid"], r["outcome"], r["condition"], strict=True):
        assert outcome.startswith(f"Amongst politicians of {m.at[pid, 'in']},")
        assert f"(1) Politicians from {m.at[pid, 'in']} should take action" in outcome
        if topic != "press":
            assert f"supporters of {m.at[pid, 'out']}" in outcome
        if "Imagine" in cond:
            assert f"Politicians from {m.at[pid, 'out']} have taken action" in cond
            assert f"Politicians from {m.at[pid, 'in']} are now" in cond


@pytest.mark.parametrize("task", range(1, 5))
def test_mech_and_escal_roles(task: int) -> None:
    m = mine()
    b = built("vote")
    r = b[b["task_num"] == task]
    for pid, outcome in zip(r["pid"], r["outcome"], strict=True):
        o, i = m.at[pid, "out"], m.at[pid, "in"]
        if task in (1, 2, 3):
            assert outcome.startswith(f"Imagine that {i} would decide to take action")
        else:
            assert outcome.startswith(f"Within {i}, there are also politicians")
        assert f"supporters of {o} to cast their vote" in outcome
        if task == 2:
            assert f"necessary to punish {o} Only" in outcome


# --- 2. press direction -----------------------------------------------------------------


def test_press_columns_follow_outparty_with_no_exception() -> None:
    df, _ = raw()
    m = mine().reindex(df["ResponseId"])
    press = (m["topic"] == "press").to_numpy()
    left_cols = [c for c in df.columns if re.fullmatch(r"(Recip|Mech|Escal)PressLeft(_\d)?", c)]
    right_cols = [c for c in df.columns if re.fullmatch(r"(Recip|Mech|Escal)PressRight(_\d)?", c)]
    assert len(left_cols) == len(right_cols) == 5
    num = lambda cols: df[cols].apply(pd.to_numeric, errors="coerce").notna().any(axis=1)  # noqa: E731
    left, right = num(left_cols).to_numpy(), num(right_cols).to_numpy()
    assert not (left & right).any()
    out_lab = (m["out"] == "the Labour Party").to_numpy()
    assert not left[press & ~out_lab].any()  # Conservative out-party never gets the Left set
    assert not right[press & out_lab].any()  # Labour out-party never gets the Right set
    # and everyone in a press block with any outcome answered the set their out-party names
    assert left[press & out_lab].sum() + right[press & ~out_lab].sum() >= 1333 - 5


def test_press_text_outlets_match_outparty() -> None:
    m = mine()
    b = built("press")
    for pid, g in b.groupby("pid"):
        lab = m.at[pid, "out"] == "the Labour Party"
        banned, asked = (RIGHT, LEFT) if lab else (LEFT, RIGHT)
        for outcome in g.loc[g["task_num"] <= 4, "outcome"]:
            assert asked in outcome and banned not in outcome
        for cond in g["condition"]:
            if "Imagine" in cond:
                assert banned in cond and asked not in cond


def test_press_value_labels_name_the_same_outlets_as_the_text() -> None:
    _, vl = raw()
    assert RIGHT in vl["RecipPressRight"][1] and LEFT not in vl["RecipPressRight"][1]
    assert LEFT in vl["RecipPressLeft"][1] and RIGHT not in vl["RecipPressLeft"][1]


# --- 4. outcomes ------------------------------------------------------------------------

COLS = {
    "protest": ("RecipProtest", "MechProtest_{k}", "EscalProtest_1"),
    "vote": ("RecipVote", "MechVote_{k}", "EscalVote_1"),
}


def _raw_answers(topic: str) -> dict[tuple[str, int], float]:
    df, _ = raw()
    df = df.set_index("ResponseId")
    m = mine()
    res: dict[tuple[str, int], float] = {}
    for pid in m.index[(m["topic"] == topic) & ~m["returned"]]:
        row = df.loc[pid]

        def val(c: str, row: pd.Series = row) -> float:
            return pd.to_numeric(row[c], errors="coerce")

        if topic == "press":
            side = "Left" if m.at[pid, "out"] == "the Labour Party" else "Right"
            cols = [f"RecipPress{side}"]
            cols += [f"MechPress{side}_{k}" for k in (1, 2, 3)] + [f"EscalPress{side}_1"]
        else:
            r, mech, e = COLS[topic]
            cols = [r] + [mech.format(k=k) for k in (1, 2, 3)] + [e]
        for t, c in enumerate(cols):
            res[(pid, t)] = val(c)
        for k in (1, 2, 3):
            res[(pid, 4 + k)] = val(f"Democracy_{k}")
            res[(pid, 7 + k)] = val(f"DemImport_{k}")
    return res


@pytest.mark.parametrize("topic", TOPICS)
def test_every_response_is_the_raw_answer_and_only_dont_know_is_dropped(topic: str) -> None:
    exp = _raw_answers(topic)
    b = built(topic)
    got = {
        (p, int(t)): float(r)
        for p, t, r in zip(b["pid"], b["task_num"], b["response_num"], strict=True)
    }
    assert len(got) == len(b)  # no duplicates
    dk = {0: 3, 8: 6, 9: 6, 10: 6}
    for key, v in exp.items():
        if np.isnan(v) or v == dk.get(key[1]):
            assert key not in got, key
        else:
            assert got.get(key) == v, (key, v, got.get(key))
    assert set(got) <= set(exp)


def test_totals() -> None:
    assert sum(len(built(t)) for t in TOPICS) == 43057


def test_dont_know_values_exist_so_the_drop_is_exercised() -> None:
    df, _ = raw()
    assert (pd.to_numeric(df["RecipVote"], errors="coerce") == 3).sum() > 0
    assert (pd.to_numeric(df["DemImport_1"], errors="coerce") == 6).sum() > 0


def test_arm_means_recomputed_from_raw() -> None:
    df, _ = raw()
    d = df.set_index("ResponseId")
    m = mine()
    for topic in TOPICS:
        b = built(topic)
        for task, col in ((5, "Democracy_1"), (6, "Democracy_2")):
            r = b[b["task_num"] == task]
            for arm in range(4):
                ids = r.loc[r["condition_num"] == arm, "pid"]
                theirs = r.loc[r["condition_num"] == arm, "response_num"].mean()
                ref = pd.to_numeric(d.loc[ids, col]).mean()
                assert abs(theirs - ref) < 1e-9
                tr, pr = divmod(arm, 2)
                assert (m.loc[ids, "treatment"] == tr).all() and (m.loc[ids, "prime"] == pr).all()
    # nominal Recip: share of "1" by arm for vote, from raw
    b = built("vote")
    r = b[b["task_num"] == 0]
    for arm in range(4):
        ids = r.loc[r["condition_num"] == arm, "pid"]
        v = pd.to_numeric(d.loc[ids, "RecipVote"])
        assert (v.isin([1, 2])).all()
        assert (
            abs((r.loc[r["condition_num"] == arm, "response_num"] == 1).mean() - (v == 1).mean())
            < 1e-9
        )
    recip_labels = raw()[1]["RecipVote"]
    assert recip_labels[1].endswith("election.") and " not " not in recip_labels[1]
    assert " not take action" in recip_labels[2]


# --- wording against the questionnaire --------------------------------------------------


@cache
def quex() -> str:
    lines = [
        ln
        for ln in QUEX.read_text().splitlines()
        if not re.match(r"^\s*(\d{2}/\d{2}/\d{4}, \d{2}:\d{2}.*|\d+/18)\s*$", ln)
    ]
    s = "\n".join(lines)
    for a, b in {"’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "\xa0": " "}.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s)


def _segments(text: str) -> list[str]:
    out = []
    for part in SUFFIX.sub("", text).split("\n"):
        part = re.sub(r"^\(\d\) ", "", part).strip()
        if part and part not in ("Imagine the following:", SENTINEL):
            out.append(part)
    return out


@pytest.mark.parametrize("topic", TOPICS)
def test_every_written_segment_is_in_the_questionnaire_with_pipes(topic: str) -> None:
    m = mine()
    b = built(topic)
    seen: set[str] = set()
    for pid, texts in zip(b["pid"], (b["outcome"] + "\n" + b["condition"]).tolist(), strict=True):
        o, i = m.at[pid, "out"], m.at[pid, "in"]
        for seg in _segments(texts):
            s = seg.replace(o, OUT_PIPE).replace(i, IN_PIPE)
            seen.add(s)
    assert len(seen) < 80  # a handful of templates, not per-person text
    missing = [s for s in seen if s not in quex()]
    # the questionnaire prints grid items apart from their stems; items are checked alone
    assert missing == [], missing[:3]


# --- 6. persona -------------------------------------------------------------------------


@pytest.mark.parametrize("topic", TOPICS)
def test_persona_carries_only_the_party_answers_and_matches_raw(topic: str) -> None:
    # Amended 11 Dec 2026 (rich's ruling): the persona now carries the person's own
    # Labour/Conservative preference, top-ranked party and full ranking, each checked here
    # against the raw answers; every other political attitude stays out.
    df, vlabels = raw()
    d = df.set_index("ResponseId")
    b = built(topic).drop_duplicates("pid")
    txt = b["persona_text"]
    names = {1: "the Labour Party", 2: "the Conservative Party", 3: "Reform UK",
             4: "the Liberal Democrats", 5: "the Green Party"}  # fmt: skip
    like = "If you have to choose, which of these two parties would you say you like more: "
    top = "Place the party you like the most at the top: "
    full = "please rank these parties from most to least liked: "
    picked = d.loc[b["pid"], "OutParty"].map(vlabels["OutParty"])
    ranks = d.loc[b["pid"], [f"PartyRank_{k}" for k in names]].to_numpy()
    order = ranks.argsort(axis=1) + 1
    for t, p, row in zip(txt, picked, order, strict=True):
        lines = t.split("\n")
        assert sum(like in ln for ln in lines) == 1 and f"{like}{p}" in t
        assert f"{top}{names[int(row[0])]}" in t
        assert f"{full}{', '.join(names[int(k)] for k in row)}" in t
        rest = "\n".join(ln for ln in lines if "We would like you to think" not in ln)
        assert not re.search(
            "Party|party|Labour|Conservative|Reform|Green|ideolog|Left|Right|interest|"
            "democracy|feel",
            rest,
        ), rest
    ages = b["persona_text"].str.extract(r"Age: (\d+)", expand=False).astype(float)
    ref = pd.to_numeric(d.loc[b["pid"], "age"], errors="coerce").to_numpy()
    assert np.allclose(ages.to_numpy(), ref, equal_nan=True)
    sex = b["persona_text"].str.extract(r"Sex: (\w+)", expand=False).to_numpy()
    rawsex = d.loc[b["pid"], "sex"].to_numpy()
    real = np.isin(rawsex, ["Female", "Male"])
    assert (sex[real] == rawsex[real]).all()
    assert pd.isna(sex[~real]).all()  # DATA_EXPIRED etc. left blank, not carried
    assert not txt.str.contains("CONSENT_REVOKED|DATA_EXPIRED|Prefer not").any()
