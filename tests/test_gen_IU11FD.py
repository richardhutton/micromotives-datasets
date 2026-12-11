"""The IU11FD recipes (Janssen, "When they go low, we kick them"; England, Prolific).

The generator reads each person's block from the deposit's page timers and pipes their own
party answers into the text. These tests stop a hand edit drifting from it and check the
facts the rows rest on, reading the deposit, the do-file and the questionnaire here rather
than through the generator wherever that is possible:

- the recipes and coded files are what the generator writes;
- from the BUILT rows, each person's arm is the (treatment, prime) the AUTHORS' do-file
  derives, its `replace` loops parsed out of the do-file itself; swapping two arms breaks it;
- from the BUILT rows, every party a row names is the person's own: the attacked party is
  the one they ranked first and the attacker the one of Labour and the Conservatives they
  did not pick (the ranking read through the do-file's AP_k comment, not the generator);
  the press outlets follow the out-party; a rank-5 mutation breaks it;
- every condition and question, with the parties put back as Qualtrics pipes, is in the
  printed questionnaire;
- from the BUILT rows, each answer equals the deposit's, with exactly the documented drops;
- the answer key: from the BUILT rows plus the 21 withdrawn people read back from the
  deposit, the authors' M1_OLS, M1_mlogit, M16, M8, M10 and M12 to the printed precision,
  and Table B3's age and sex; each figure is also found in its .rtf.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import json
import re
import sys
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pyreadstat
import pytest

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_IU11FD.py"
TOPICS = ("protest", "vote", "press")


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_IU11FD", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_IU11FD"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.DTA.exists(), reason="IU11FD not fetched")

# ---------------------------------------------------------------------------
# Published figures, as printed in England/Tables/*.rtf
# ---------------------------------------------------------------------------

# M1_OLS (no-prime sample, Don't know excluded): topic -> (treatment, constant, N).
M1_OLS = {
    "all": ("0.113", "0.132", 2857),
    "protest": ("0.146", "0.156", 943),
    "vote": ("0.171", "0.095", 969),
    "press": ("0.021", "0.149", 945),
}
# M1_mlogit (no-prime sample): Undemocratic vs Democratic relative-risk ratio for treatment.
M1_RRR = {"all": "2.128", "protest": "2.338", "vote": "3.450", "press": "1.174"}
# M16 (both samples, treatment##prime): Undemocratic RRR for prime ("Yes") and T # Yes.
M16_PRIME = {"all": "0.728", "protest": "0.591", "vote": "0.952", "press": "0.716"}
M16_INTERACTION = {"all": "1.152", "protest": "1.160", "vote": "0.924", "press": "1.417"}
# M8 (OLS, both samples, topics pooled): Mech item -> (treatment, constant, N).
M8 = {1: ("0.425", "1.901", 4005), 2: ("0.406", "1.909", 4005), 3: ("0.543", "2.030", 4002)}
# M10 (OLS): DemSupport (mean of three) and Democracy_1..3 -> (treatment, constant); N 4003.
M10 = {
    "DemSupport": ("-0.011", "4.377"),
    1: ("0.008", "4.503"),
    2: ("-0.031", "4.368"),
    3: ("-0.010", "4.260"),
}
M10_N = 4003
# M12 (OLS, both samples): Escal -> (treatment, constant, N).
M12 = {
    "all": ("0.399", "2.065", 3783),
    "protest": ("0.569", "2.024", 1258),
    "vote": ("0.629", "1.514", 1280),
    "press": ("-0.011", "2.675", 1245),
}
# Table B3: (control, treatment, no prime, prime) means of Age and Sex (1 = male).
B3_AGE = ("43.21", "42.97", "42.97", "43.57")
B3_SEX = ("0.49", "0.49", "0.48", "0.50")


def rtf_numbers(name: str) -> set[str]:
    return set(re.findall(r"-?\d+\.\d+|\d+", (gen.TABLES / f"{name}.rtf").read_text()))


@needs_raw
def test_every_published_figure_is_in_its_table() -> None:
    m1 = rtf_numbers("M1_OLS")
    for coef, const, n in M1_OLS.values():
        assert {coef, const, str(n)} <= m1
    assert set(M1_RRR.values()) <= rtf_numbers("M1_mlogit")
    m16 = rtf_numbers("M16_mlogit_prime_int")
    assert set(M16_PRIME.values()) | set(M16_INTERACTION.values()) <= m16
    m8 = rtf_numbers("M8_mechanisms_RegPoiss")
    for coef, const, n in M8.values():
        assert {coef, const, str(n)} <= m8
    m10 = rtf_numbers("M10_DemSup_regression")
    assert {x for pair in M10.values() for x in pair} | {str(M10_N)} <= m10
    m12 = rtf_numbers("M12_regression_Escal")
    for coef, const, n in M12.values():
        assert {coef, const, str(n)} <= m12
    assert set(B3_AGE) | set(B3_SEX) <= rtf_numbers("TableB3")


# ---------------------------------------------------------------------------
# Generator output and files
# ---------------------------------------------------------------------------


@needs_raw
@pytest.mark.parametrize("topic", TOPICS)
def test_recipe_is_what_the_generator_writes(topic: str) -> None:
    path = gen.recipe_path(topic)
    assert path.read_text() == gen.render(topic)
    load(path)


@needs_raw
@pytest.mark.parametrize("topic", TOPICS)
def test_coded_file_is_what_the_generator_writes(topic: str) -> None:
    gen.check_deposit()
    assert (gen.RAW / gen.data_file(topic)).read_text() == gen.coded(topic).to_csv(index=False)


# ---------------------------------------------------------------------------
# Read here, without the generator
# ---------------------------------------------------------------------------


def deposit() -> pd.DataFrame:
    df, _ = pyreadstat.read_dta(str(gen.DTA))
    return df.set_index("ResponseId")


def dofile_lists() -> dict[tuple[str, int], list[str]]:
    """(treatment|prime, value) -> the timer variables of the do-file's replace loop."""
    text = gen.DOFILE.read_text()
    loops = re.findall(
        r"foreach var of varlist (.*?)\{\s*replace (treatment|prime) = (\d) if !missing",
        text,
        re.S,
    )
    out: dict[tuple[str, int], list[str]] = {}
    for body, var, value in loops:
        names = re.findall(r"\w+_Page_Submit", body)
        assert (var, int(value)) not in out
        out[(var, int(value))] = names
    assert set(out) == {("treatment", 0), ("treatment", 1), ("prime", 0), ("prime", 1)}
    return out


def authors_assignment(df: pd.DataFrame) -> pd.DataFrame:
    """The do-file's 5B and 5C, from the do-file's own variable lists, in its order."""
    lists = dofile_lists()
    out = pd.DataFrame(index=df.index, columns=["treatment", "prime"], dtype=float)
    for var in ("treatment", "prime"):
        for value in (0, 1):
            for timer in lists[(var, value)]:
                out.loc[df[timer].notna(), var] = value
    return out


def ranking_parties() -> dict[int, str]:
    """PartyRank_k / AP_k index -> party, from the do-file's comment on AP_k."""
    text = gen.DOFILE.read_text()
    found = dict(re.findall(r"- ([A-Za-z][A-Za-z ()]+?) \(AP_(\d)\)", text))
    names = {int(k): v for v, k in found.items()}
    return {k: names[k].split(" (")[0] for k in sorted(names)}


# The questionnaire's choice text for each party name the do-file uses.
CHOICE = {
    "Labour": "the Labour Party",
    "Conservative": "the Conservative Party",
    "Reform UK": "Reform UK",
    "Liberal Democrats": "the Liberal Democrats",
    "Green party": "the Green Party",
}


def own_parties(df: pd.DataFrame) -> pd.DataFrame:
    """Each person's piped parties: rank-1 (in) and the Labour/Conservative one not picked."""
    parties = ranking_parties()
    assert parties == {
        1: "Labour",
        2: "Conservative",
        3: "Reform UK",
        4: "Liberal Democrats",
        5: "Green party",
    }
    ranks = df[[f"PartyRank_{k}" for k in parties]].to_numpy()
    first = ranks.argmin(axis=1) + 1
    _, meta = pyreadstat.read_dta(str(gen.DTA), metadataonly=True)
    picked = df["OutParty"].map(meta.variable_value_labels["OutParty"])
    other = {
        "the Conservative Party": "the Labour Party",
        "the Labour Party": "the Conservative Party",
    }
    return pd.DataFrame(
        {
            "in_text": [CHOICE[parties[int(k)]] for k in first],
            "out_text": picked.map(other).to_numpy(),
        },
        index=df.index,
    )


def built(topic: str) -> pd.DataFrame:
    path = REPO / "data" / "processed" / f"IU11FD_{topic}.parquet"
    if not path.exists():
        pytest.skip(f"IU11FD_{topic} not built")
    rows = pd.read_parquet(path)
    rows["rid"] = rows["participant_id"].str.split(":", n=1).str[1]
    rows["treatment"] = rows["factors"].map(lambda f: int(f["transgression"] != "none"))
    rows["prime"] = rows["factors"].map(lambda f: int(f["democracy_information"] == "shown"))
    return rows


def arm_mismatches(rows: pd.DataFrame, df: pd.DataFrame) -> int:
    """Rows whose condition_num or condition text is not the authors' arm for that person."""
    auth = authors_assignment(df).loc[rows["rid"]]
    num = (2 * auth["treatment"] + auth["prime"]).to_numpy()
    bad = int((rows["condition_num"].to_numpy() != num).sum())
    # The text: the scenario sentence iff treatment, a prime paragraph iff prime.
    has_scenario = rows["condition"].str.contains("have taken action to", regex=False)
    has_prime = rows["condition"].str.startswith("In the UK, ")
    bad += int((has_scenario.to_numpy() != (auth["treatment"] == 1).to_numpy()).sum())
    bad += int((has_prime.to_numpy() != (auth["prime"] == 1).to_numpy()).sum())
    return bad


@needs_raw
@pytest.mark.parametrize("topic", TOPICS)
def test_each_arm_is_the_authors_assignment(topic: str) -> None:
    rows, df = built(topic), deposit()
    assert arm_mismatches(rows, df) == 0
    # Mutation: swap the texts of the democracy-only and transgression-only arms.
    swapped = rows.copy()
    a, b = swapped["condition_num"].eq(1), swapped["condition_num"].eq(2)
    texts = swapped.groupby("condition_num")["condition"].first()
    swapped.loc[a, "condition"] = texts[2]
    swapped.loc[b, "condition"] = texts[1]
    assert arm_mismatches(swapped, df) > 0


def party_mismatches(rows: pd.DataFrame, parties: pd.DataFrame) -> int:
    """Rows naming a party (or press outlets) other than the person's own."""
    p = parties.loc[rows["rid"]]
    ins, outs = p["in_text"].to_numpy(), p["out_text"].to_numpy()
    bad = 0
    for cond, outc, task, i, o in zip(
        rows["condition"], rows["outcome"], rows["task_num"], ins, outs, strict=True
    ):
        if "have taken action to" in cond:
            bad += f"Politicians from {o} have taken action" not in cond
            bad += f"Politicians from {i} are now" not in cond
        if task == 0:
            bad += not outc.startswith(f"Amongst politicians of {i}, ")
            bad += f"supporters of {o}" not in outc and "news outlets" not in outc
        if task == 2:
            bad += f"This is necessary to punish {o} " not in outc
        if task == 4:
            bad += not outc.startswith(f"Within {i}, ")
        if "news outlets" in outc:
            asked = "The Guardian" if o == "the Labour Party" else "The Daily Telegraph"
            bad += asked not in outc
            if "have taken action to" in cond:
                banned = "The Daily Telegraph" if o == "the Labour Party" else "The Guardian"
                bad += banned not in cond
    return bad


@needs_raw
@pytest.mark.parametrize("topic", TOPICS)
def test_every_party_named_is_the_persons_own(topic: str) -> None:
    rows, df = built(topic), deposit()
    parties = own_parties(df)
    assert party_mismatches(rows, parties) == 0
    # Mutation: name the person's LEAST liked party as the attacked one.
    ranks = df[[f"PartyRank_{k}" for k in range(1, 6)]].to_numpy()
    worst = [CHOICE[ranking_parties()[int(k)]] for k in ranks.argmax(axis=1) + 1]
    mutated = parties.assign(in_text=worst)
    assert party_mismatches(rows, mutated) > len(rows) // 2


def _quex() -> str:
    page = re.compile(
        r"^\s*(\d{2}/\d{2}/\d{4}, \d{2}:\d{2}\s+Qualtrics Survey Software|\d+/18)\s*$"
    )
    lines = [ln for ln in gen.QUEX_TXT.read_text().splitlines() if not page.match(ln)]
    text = "\n".join(lines).replace("’", "'").replace("‘", "'").replace("​", "")
    return re.sub(r"\s+", " ", text)


def _unpipe(text: str, i: str, o: str) -> str:
    """Put the Qualtrics pipes back where the person's parties were filled in."""
    text = text.replace(f"of {o}", "of OUT").replace(f"punish {o}", "punish OUT")
    text = text.replace(f"from {o} have", "from OUT have")
    text = text.replace(i, "IN").replace("IN", gen.IN_PIPE).replace("OUT", gen.OUT_PIPE)
    return text


@needs_raw
@pytest.mark.parametrize("topic", TOPICS)
def test_every_text_is_in_the_questionnaire(topic: str) -> None:
    rows, df = built(topic), deposit()
    q = _quex()
    parties = own_parties(df)
    seen: set[tuple[str, str]] = set()
    for cond, outc, rid in zip(rows["condition"], rows["outcome"], rows["rid"], strict=True):
        key = (cond, outc)
        if key in seen:
            continue
        seen.add(key)
        i, o = parties.loc[rid, "in_text"], parties.loc[rid, "out_text"]
        if cond != gen.NO_STIMULUS:
            for para in cond.split("\n"):
                assert _unpipe(para, i, o) in q, para
        stem = outc.rsplit(" Only return", 1)[0]
        for line in stem.split("\n"):
            line = re.sub(r"^\(\d\) ", "", line)
            assert _unpipe(line, i, o) in q, line


@needs_raw
@pytest.mark.parametrize("topic", TOPICS)
def test_answers_equal_the_deposit(topic: str) -> None:
    rows, df = built(topic), deposit()
    side_vars = gen.topic_var_sets(topic)
    for task, col in enumerate(["Recip", "Mech_1", "Mech_2", "Mech_3", "Escal", *gen.COMMON]):
        t = rows[rows["task_num"] == task]
        assert t["rid"].is_unique
        if col in gen.COMMON:
            raw = pd.to_numeric(df[col], errors="coerce")
        else:
            raw = pd.concat(
                [pd.to_numeric(df[vs[col]], errors="coerce") for vs in side_vars], axis=1
            ).max(axis=1)
        got = t.set_index("rid")["response_num"].astype(float)
        assert (raw.loc[got.index] == got).all(), col
        # Who has an answer but no row: only the documented non-answers and the withdrawn.
        topic_people = df.index[
            authors_assignment(df).notna().all(axis=1).to_numpy()
            & np.isin(df.index, gen.coded(topic)["pid"])
        ]
        missing = raw.loc[topic_people].drop(got.index).dropna()
        dont_know = {"Recip": {3.0}, **{f"DemImport_{k}": {6.0} for k in (1, 2, 3)}}
        assert set(missing) <= dont_know.get(col, set()), (col, set(missing))


@needs_raw
def test_withdrawn_and_unreached_have_no_rows() -> None:
    df = deposit()
    pids = set().union(*(set(built(t)["rid"]) for t in TOPICS))
    assert not pids & set(df.index[df["status"] == "RETURNED"])
    assert not pids & set(df.index[authors_assignment(df).isna().all(axis=1)])
    assert len(pids) == sum(gen.FINAL_N.values()) - 3  # three assigned people answered nothing


# ---------------------------------------------------------------------------
# The answer key
# ---------------------------------------------------------------------------


def long_answers(include_withdrawn: bool) -> pd.DataFrame:
    """(topic, rid, treatment, prime, task, value) from the BUILT rows (+ the withdrawn)."""
    parts = []
    for topic in TOPICS:
        rows = built(topic)
        parts.append(
            pd.DataFrame(
                {
                    "topic": topic,
                    "rid": rows["rid"],
                    "treatment": rows["treatment"],
                    "prime": rows["prime"],
                    "task": rows["task_num"],
                    "value": rows["response_num"].astype(float),
                }
            )
        )
        if include_withdrawn:
            w = gen.coded(topic, withdrawn=True)
            cols = ["Recip", "Mech_1", "Mech_2", "Mech_3", "Escal", *gen.COMMON]
            for task, col in enumerate(cols):
                v = w[col].astype("Float64")
                keep = v.notna() & ~((task == 0) & v.eq(3)) & ~((task >= 8) & v.eq(6))
                parts.append(
                    pd.DataFrame(
                        {
                            "topic": topic,
                            "rid": w.loc[keep, "pid"],
                            "treatment": w.loc[keep, "treatment"],
                            "prime": w.loc[keep, "prime"],
                            "task": task,
                            "value": v[keep].astype(float),
                        }
                    )
                )
    return pd.concat(parts, ignore_index=True)


def ols(d: pd.DataFrame) -> tuple[float, float, int]:
    """(treatment coefficient, constant, N) of y on a treatment dummy: a difference of means."""
    c = d.loc[d["treatment"] == 0, "value"].mean()
    t = d.loc[d["treatment"] == 1, "value"].mean()
    return t - c, c, len(d)


def odds(d: pd.DataFrame) -> float:
    return float((d["value"] == 1).sum() / (d["value"] == 2).sum())


def f3(x: float) -> str:
    s = f"{x:.3f}"
    return "-0.000" if s == "-0.000" else s


@pytest.fixture(scope="module")
def answers() -> pd.DataFrame:
    if not gen.DTA.exists():
        pytest.skip("IU11FD not fetched")
    return long_answers(include_withdrawn=True)


def _by_topic(d: pd.DataFrame, topic: str) -> pd.DataFrame:
    return d if topic == "all" else d[d["topic"] == topic]


def test_m1_ols_main_question_no_prime(answers: pd.DataFrame) -> None:
    recip = answers[(answers["task"] == 0) & (answers["prime"] == 0)].copy()
    recip["value"] = (recip["value"] == 1).astype(float)  # 1 = take action (undemocratic)
    for topic, (coef, const, n) in M1_OLS.items():
        b, a, got_n = ols(_by_topic(recip, topic))
        assert (f3(b), f3(a), got_n) == (coef, const, n), topic


def test_m1_and_m16_relative_risk_ratios(answers: pd.DataFrame) -> None:
    recip = answers[answers["task"] == 0]
    for topic in M1_RRR:
        d = _by_topic(recip, topic)
        cell = {
            (t, p): odds(d[(d["treatment"] == t) & (d["prime"] == p)])
            for t in (0, 1)
            for p in (0, 1)
        }
        assert f3(cell[1, 0] / cell[0, 0]) == M1_RRR[topic], topic
        assert f3(cell[0, 1] / cell[0, 0]) == M16_PRIME[topic], topic
        inter = (cell[1, 1] / cell[1, 0]) / (cell[0, 1] / cell[0, 0])
        assert f3(inter) == M16_INTERACTION[topic], topic


def test_m8_mechanisms(answers: pd.DataFrame) -> None:
    for k, (coef, const, n) in M8.items():
        b, a, got_n = ols(answers[answers["task"] == k])
        assert (f3(b), f3(a), got_n) == (coef, const, n), k


def test_m10_support_for_democracy(answers: pd.DataFrame) -> None:
    dem = answers[answers["task"].isin([5, 6, 7])]
    for k in (1, 2, 3):
        b, a, n = ols(dem[dem["task"] == 4 + k])
        assert (f3(b), f3(a), n) == (*M10[k], M10_N), k
    wide = dem.pivot_table(index=["rid", "treatment"], columns="task", values="value")
    wide = wide.dropna().mean(axis=1).rename("value").reset_index()
    b, a, n = ols(wide)
    assert (f3(b), f3(a), n) == (*M10["DemSupport"], M10_N)


def test_m12_escalation(answers: pd.DataFrame) -> None:
    escal = answers[answers["task"] == 4]
    for topic, (coef, const, n) in M12.items():
        b, a, got_n = ols(_by_topic(escal, topic))
        assert (f3(b), f3(a), got_n) == (coef, const, n), topic


def test_built_rows_alone_differ_only_by_the_withdrawn(answers: pd.DataFrame) -> None:
    alone = long_answers(include_withdrawn=False)
    withdrawn = answers.merge(
        alone[["rid"]].drop_duplicates(), on="rid", how="left", indicator=True
    )
    withdrawn = withdrawn[withdrawn["_merge"] == "left_only"]
    # The 21 assigned withdrawn all answered Recip; one said Don't know, which builds no row.
    assert withdrawn["rid"].nunique() == 20
    assert len(alone) + len(withdrawn) == len(answers)
    # e.g. M1_OLS pooled: 2,857 published, of which these were withdrawn.
    w = withdrawn[(withdrawn["task"] == 0) & (withdrawn["prime"] == 0)]
    a = alone[(alone["task"] == 0) & (alone["prime"] == 0)]
    assert len(a) + len(w) == M1_OLS["all"][2]


@needs_raw
def test_table_b3_age_and_sex() -> None:
    frames = [gen.coded(t) for t in TOPICS] + [gen.coded(t, withdrawn=True) for t in TOPICS]
    people = pd.concat(frames, ignore_index=True)
    people["male"] = people["sex"].map({"Male": 1.0, "Female": 0.0})
    groups = [
        people["treatment"] == 0,
        people["treatment"] == 1,
        people["prime"] == 0,
        people["prime"] == 1,
    ]
    assert tuple(f"{people.loc[g, 'age'].astype(float).mean():.2f}" for g in groups) == B3_AGE
    assert tuple(f"{people.loc[g, 'male'].mean():.2f}" for g in groups) == B3_SEX
    # And the built persona carries those same ages and sexes.
    for topic in TOPICS:
        rows = built(topic).drop_duplicates("rid").set_index("rid")
        coded = gen.coded(topic).set_index("pid")
        for rid, raw in rows["persona"].items():
            p = json.loads(raw)
            age, sex = coded.loc[rid, "age"], coded.loc[rid, "sex"]
            assert p.get("age") == (None if pd.isna(age) else int(age)), rid
            assert p.get("sex") == (sex if isinstance(sex, str) else None), rid
