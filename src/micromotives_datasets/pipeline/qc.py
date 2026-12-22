"""Structural checks on built rows. No oracle required.

These run on EVERY study, including the ~120 with no SocSci210 counterpart to
check against. Each rule exists because we saw the corresponding failure in a
real dataset — see docs/verification/.
"""

from __future__ import annotations

import itertools
import re
from collections import Counter
from dataclasses import dataclass, field
from decimal import Decimal
from typing import Any

from .. import images as images_mod
from ..recipe import Recipe
from ..schema import Row

# Panel non-answer labels and scripting boilerplate, as they actually appear in
# value labels. See rule 12.
#
# The apostrophe is a CHARACTER CLASS, not a literal. `QQM5MC` spells "Don't
# know" and "Can't remember" with a curly apostrophe (U+2019), which `don'?t`
# silently failed to match — a corpus audit's first run reported both as suspect
# non-answers for exactly that reason. Measured against all 301 persona values in
# `data/catalog/persona_snapshot.json`, widening it this way changes NOTHING that
# is already built: it closes a blind spot rather than altering a verdict.
#
# Widened to "unknown", "dummy" and "prefer not" after a corpus-wide audit of
# every declared missing-code (`scripts/persona_missing_audit.py`). Those three
# are non-answers by any reading, and leaving them out had two costs: the audit
# reported four permanent false positives, which teaches a reader to skim it; and
# rule 12 stayed silent on 618 respondents across `b87sm`, `bf8p2` and `zaqkm`
# whose panel code -1 "Unknown" rendered into a persona as "Ideology: Unknown"
# and "Party identification: Unknown" — exactly what this rule exists to catch.
# Those three recipes now declare it, so the widening leaves no new warning.
#
# "not applicable" was added last, and it is the only term here found by the
# judge rather than by us: `scripts/recipe_prep.py` now prints every label where
# Jev and this regex disagree, and on its first run it reported exactly one —
# `work_responsibilty` = "Not applicable", which Jev called a non-answer at 0.79
# and this list missed. Nothing in the built corpus changes; it closes a hole.
#
# Not widened by guesswork beyond that. A term matching too much deletes real
# answers silently: "na" as a substring swallows "National", "Finance" and
# "Native American". "n/a" did exactly that inside "Asian/Asian British", so it
# must stand alone as a word (xsfev, 2 Nov 2026: 175 people flagged).
_NON_ANSWER = re.compile(
    r"please specify|refused|missing|not asked|skipped|don['\u2019]?t know"
    r"|no answer|unknown|dummy|prefer not|can['\u2019]?t remember|(?<!\w)n/a(?!\w)|invalid"
    r"|not applicable",
    re.I,
)


def reads_as_a_non_answer(label: str) -> bool:
    """Does this value label carry an answer, or the absence of one?

    Rule 12's judgement, exposed so nothing has to keep a second copy of it.
    `scripts/persona_missing_audit.py` asks exactly this about a code a recipe
    proposes to DROP, where rule 12 asks it about a label that survived into a
    row — the same question from either side of the melt, and the sort of pair
    that drifts apart when each side owns its own list.

    A keyword list decides this badly at the edges, which is why
    `jev.label_is_a_non_answer` exists for authoring time and this stays a
    backstop. It must never be widened by guesswork: a term that matches too much
    deletes real answers silently, and "na" as a substring swallows "National",
    "Finance" and "Native American".
    """
    return bool(_NON_ANSWER.search(label))


# A frowning emoticon, set aside by rule 18 before it counts brackets.
_FROWN = re.compile(r"[:;]-?\(+")


@dataclass
class QCReport:
    study_id: str
    n_rows: int = 0
    n_participants: int = 0
    rows_per_condition: dict[int, int] = field(default_factory=dict)
    rows_per_task: dict[int, int] = field(default_factory=dict)
    response_distribution: dict[int, int] = field(default_factory=dict)
    failures: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    # A rule that declined to run, and why. Distinct from a warning: nothing is
    # wrong, but a check a reader would assume had run did not, and silently
    # skipping it would let a real defect hide behind an unexamined PASS.
    notes: list[str] = field(default_factory=list)

    @property
    def passed(self) -> bool:
        return not self.failures

    def render(self) -> str:
        conds = dict(sorted(self.rows_per_condition.items()))
        tasks = dict(sorted(self.rows_per_task.items()))
        lines = [
            f"QC — {self.study_id}",
            f"  rows          {self.n_rows:,}",
            f"  participants  {self.n_participants:,}",
            f"  conditions    {len(conds)}  {conds}",
            f"  tasks         {len(tasks)}  {tasks}",
            f"  responses     {dict(sorted(self.response_distribution.items()))}",
        ]
        for f_ in self.failures:
            lines.append(f"  FAIL  {f_}")
        for w in self.warnings:
            lines.append(f"  warn  {w}")
        for n in self.notes:
            lines.append(f"  note  {n}")
        lines.append(f"  => {'PASS' if self.passed else 'FAIL'}")
        return "\n".join(lines)


def check(rows: list[Row], recipe: Recipe) -> QCReport:
    rep = QCReport(study_id=recipe.study_id)
    if not rows:
        rep.failures.append("no rows produced")
        return rep

    rep.n_rows = len(rows)
    rep.n_participants = len({r.participant_id for r in rows})
    rep.rows_per_condition = dict(
        Counter(r.condition_num for r in rows if r.condition_num is not None)
    )
    rep.rows_per_task = dict(Counter(r.task_num for r in rows if r.task_num is not None))
    rep.response_distribution = dict(
        Counter(int(r.response_num) for r in rows if r.response_num is not None)
    )

    # --- Rule 1: distinct conditions must produce distinct text -------------
    # Two conditions rendering the same string means a manipulation was lost.
    # This is the failure we found in SocSci210's `sd7cf`, where 12 conditions
    # collapsed into 3 distinct stimulus strings.
    # Compared PER ITEM, because a manipulation is lost only when two arms show
    # the same thing in answer to the SAME question. Comparing across all of a
    # study's items conflates that with a legitimate case: an outcome measured
    # before the arms have diverged, where identical text is the truth.
    #
    # `sh4px` asks four mood items BETWEEN its two writing tasks, so at those
    # items nothing distinguishes an arm yet; its maker excluded all four rather
    # than narrate a treatment the respondent had not reached, costing 4 of 10
    # fielded items. `a2nbf` has the same shape at Q1/Q2.
    #
    # The exemption is not automatic. Both cells must DECLARE a
    # `condition_text` override for that item, so a maker states that the two
    # are deliberately identical there and a reader can argue with it. An
    # undeclared collision still fails — which is the `sd7cf` defect this rule
    # exists for, where 12 conditions collapsed into 3 distinct strings.
    declared_same = {
        (task, arm.condition_num)
        for arm in recipe.condition.arms
        for task, item in arm.items.items()
        if item.condition_text is not None
    }
    # What a respondent saw is the text AND any pictures. `k7tw5` shows three
    # different photographs under the same words ("Excess calories cause obesity
    # which causes bowel cancer"), so comparing text alone would call three real
    # arms one; the image IDs are part of the key.
    by_item: dict[int, dict[int, set[str]]] = {}
    for r in rows:
        if r.condition_num is None or r.task_num is None:
            continue
        seen_as = r.condition + "".join(f"\x00{i}" for i in r.condition_images)
        by_item.setdefault(r.task_num, {}).setdefault(r.condition_num, set()).add(seen_as)
    for task, per_condition in sorted(by_item.items()):
        seen: dict[str, int] = {}
        for cond, texts in sorted(per_condition.items()):
            for t in texts:
                if t in seen and seen[t] != cond:
                    if (task, cond) in declared_same and (task, seen[t]) in declared_same:
                        continue
                    rep.failures.append(
                        f"conditions {seen[t]} and {cond} render identical text on task "
                        f"{task} — a manipulation has been lost. If they are genuinely "
                        "identical there (an item measured before the arms diverge), "
                        "declare `condition_text` on both"
                    )
                seen[t] = cond

    # --- Rule 2: every declared arm must appear -----------------------------
    declared = {a.condition_num for a in recipe.condition.arms}
    produced = set(rep.rows_per_condition)
    template = recipe.condition.template
    if template is not None and template.sparse:
        # A drawn design leaves most cells empty by arithmetic; what must still
        # occur is every LEVEL of every dimension (ConditionTemplate.sparse).
        levels_seen: dict[str, set[str]] = {}
        for r in rows:
            for dim, level in (r.factors or {}).items():
                levels_seen.setdefault(dim, set()).add(level)
        for dim, d in template.dimensions.items():
            declared_levels = {lv.level for lv in d.levels.values()}
            if absent := declared_levels - levels_seen.get(dim, set()):
                rep.warnings.append(f"sparse design: {dim} levels with no rows: {sorted(absent)}")
    elif missing := declared - produced:
        rep.warnings.append(f"declared arms with no rows: {sorted(missing)}")
    if extra := produced - declared:
        rep.failures.append(f"rows in undeclared arms: {sorted(extra)}")

    # --- Rule 3: every declared outcome must appear -------------------------
    declared_tasks = {o.task_num for o in recipe.outcomes}
    if missing_t := declared_tasks - set(rep.rows_per_task):
        rep.warnings.append(f"declared outcomes with no rows: {sorted(missing_t)}")

    # --- Rule 10: every arm must be measured about as thoroughly -------------
    # Found on `9263n`, where six of seven items are asked with a different
    # variable per branch (`Q3A` for the experiential arms, `Q3B` for the
    # material ones). Declaring only the A variants halved the corpus and left
    # arms 2 and 3 with one item out of seven — and QC passed, silently.
    #
    # Counting per OUTCOME would warn on every legitimately branched item (12 of
    # 14 here), which trains us to ignore the column. Counting per ARM is silent
    # when branching is symmetric and loud when it is not.
    #
    # The rule only has purchase on a BETWEEN-SUBJECTS design, where every
    # respondent in an arm is asked every item, so uneven coverage can only mean
    # a missing variable. Where an outcome carries its own `condition_var` the
    # arm varies within respondent, and coverage is then set by how often each
    # arm happened to be DRAWN — which the rule cannot distinguish from a defect.
    #
    # Measured on the first conjoint built here, `8ctbk`: 1,146 profiles crossed
    # with 10 task slots, so a profile drawn 4 times cannot span more than 4 of
    # the 10 and the rule fired on nearly every arm. The two obvious repairs both
    # fail — counting per (participant, arm) silences `8ctbk` but then fires on
    # `b87sm`, where slot 1 legitimately carries 3 items and slots 2-8 carry 1,
    # and loosening the 0.5 threshold gives up the `9263n` defect it exists for.
    # So it is skipped, and says so: a rule that cannot tell design from defect
    # on a class of design should decline, not guess.
    within_subject = any(
        recipe.condition_vars_for(o) != recipe.condition.variables for o in recipe.outcomes
    )
    if within_subject:
        rep.notes.append(
            "rule 10 (per-arm outcome coverage) skipped: this design assigns arms "
            "per item, so coverage reflects how often each arm was drawn rather "
            "than whether an outcome variable is missing"
        )
    else:
        tasks_per_arm: dict[int, set[int]] = {}
        for r in rows:
            if r.condition_num is not None and r.task_num is not None:
                tasks_per_arm.setdefault(r.condition_num, set()).add(r.task_num)
        if len(tasks_per_arm) > 1:
            widest = max(len(t) for t in tasks_per_arm.values())
            thin = {
                cond: len(t) for cond, t in sorted(tasks_per_arm.items()) if len(t) < 0.5 * widest
            }
            if thin:
                rep.warnings.append(
                    f"arms measured on far fewer outcomes than their peers: {thin} "
                    f"against {widest} — if the design is branched this is expected, "
                    "otherwise an outcome variable for those arms is missing"
                )

    # --- Rule 4: responses inside the declared scale ------------------------
    # A recode can be declared at study, outcome, arm or item level, so the
    # allowed set is the union of all of them. Item-level maps were once left
    # out, so a legitimate item code (j38gd's "No opinion" = 5, offered only in
    # its filter arm) failed while the per-row range check passed it (27 Nov 2026).
    # An amount answered in decimals (Scale.decimals) has no recode: it is its own
    # value, so it is checked against its range by rule 13 and its places by rule
    # 26, and left out here.
    allowed: set[int] = set()
    for _label, recode in _all_recodes(recipe):
        allowed |= set(recode.values())
    coded = {
        int(r.response_num) for r in rows if r.response_num is not None and not r.scale_decimals
    }
    if bad := coded - allowed:
        rep.failures.append(f"responses outside declared scale: {sorted(bad)}")

    # --- Rule 5: each factor must actually vary in the rendered text --------
    # Guards against a factor being declared but never expressed — the failure
    # mode behind SocSci210's inverted/dropped factors.
    #
    # Compare MINIMAL PAIRS: two arms differing in this factor and nothing else
    # must render different text. Anything looser is vacuous. The first version
    # of this rule failed only when *every* arm rendered identically, which
    # rule 1 already catches — so it passed a factor provably absent from all
    # arm text, and contributed nothing on the first eight studies.
    for factor in recipe.condition.factors:
        levels = {a.factors.get(factor) for a in recipe.condition.arms}
        if len(levels) < 2:
            rep.warnings.append(f"factor {factor!r} has fewer than 2 levels")
            continue
        others = [o for o in recipe.condition.factors if o != factor]
        # A minimal pair is two conditions agreeing on every OTHER factor, which
        # is a GROUP BY rather than a search. Bucketing on the all-but-`factor`
        # key gives exactly the same pairs as comparing every combination, at
        # sum(m^2) over buckets instead of n^2 — and when conditions are nearly
        # all distinct, as in a conjoint, every bucket is a singleton and the
        # work vanishes. Measured identical to the quadratic form on all 30
        # recipes in the corpus (samples for the two large conjoints); EFXNLX at
        # 1,200 conditions went 3.975s to 0.034s, and its full QC pass had been
        # taking 562 of its 564 seconds in this rule alone. A nine-minute check
        # is a check people stop running.
        buckets: dict[tuple[Any, ...], list[Any]] = {}
        for arm in recipe.condition.arms:
            buckets.setdefault(tuple(arm.factors.get(o) for o in others), []).append(arm)
        pairs = [
            (a, b)
            for group in buckets.values()
            if len(group) > 1
            for a, b in itertools.combinations(group, 2)
            if a.factors.get(factor) != b.factors.get(factor)
        ]
        # No minimal pair means the factor is nested rather than crossed — e.g.
        # "did the doctor heed the computer?" is undefined in the arms with no
        # computer. That is a legitimate augmented factorial, not a defect, so
        # say the test could not run rather than passing it silently.
        template = recipe.condition.template
        if template is not None and factor in template.dimensions:
            # A template's text is a pure function of its cell, so minimal pairs
            # need not be found among the drawn arms: they can be RENDERED. Take
            # one drawn cell, move only this factor to each of its levels, and
            # require ALL levels to render pairwise-distinct text. DEL wave 4's aid
            # conjoint (16 factors, 11,982 screens, all distinct) has no drawn
            # minimal pair for any factor. All pairs, not each level against the
            # base cell's: the first version compared with the base only, so two
            # NON-base levels rendering alike passed (found by the independent
            # checker, 16 Nov 2026). Replaces the drawn-pair test for template
            # factors, since rendering covers every pair the draw could contain.
            rv = recipe.condition.arms[0].raw_values or {}
            # A template arm is generated with one code per variable, never a list.
            base = {
                n: d.levels[int(rv[d.var])]  # type: ignore[arg-type]
                for n, d in template.dimensions.items()
            }
            rendered = [
                (lv.level, template.render(template.text, base | {factor: lv}).split())
                for lv in template.dimensions[factor].levels.values()
            ]
            alike = [(a, b) for (a, ta), (b, tb) in itertools.combinations(rendered, 2) if ta == tb]
            if alike:
                rep.failures.append(
                    f"factor {factor!r} renders the same template text for levels "
                    f"{alike} — declared but not expressed"
                )
            continue
        if not pairs:
            rep.warnings.append(
                f"factor {factor!r} is nested, not crossed — no minimal pair exists, "
                "so its effect on the text could not be tested"
            )
            continue

        # split() so reflowing a YAML block does not read as a difference. A
        # factor may be expressed by the picture rather than the words: `k7tw5`'s
        # `photo` is three photographs under one wording, so a pair counts as the
        # same only when its words AND its images match.
        # Or by the QUESTION: a wording experiment shows every version the same
        # condition and words the outcome differently per arm (a2nbf: "before a
        # baby is born" / "in the fetus during pregnancy"). Before 22 Dec 2026 this
        # rule read the arm text only, so such a build passed only by adding a
        # sentence of ours that described the version, which the corpus audit
        # caught. A pair is the same only when its words, its images AND every
        # outcome's rendered question match.
        def _questions(arm: Any) -> list[list[str]]:
            return [recipe.outcome_text_for(o, arm).split() for o in recipe.outcomes]

        same = [
            (a.label, b.label)
            for a, b in pairs
            if a.text.split() == b.text.split()
            and a.images == b.images
            and _questions(a) == _questions(b)
        ]
        if same:
            rep.failures.append(
                f"factor {factor!r} does not change the arm text for {same} "
                "— declared but not expressed"
            )

    # --- Rule 13: the response must fit the scale the ROW'S OWN TEXT states --
    # Rule 4 checks the union of all declared recodes, which is structurally
    # blind to the rendered instruction. `evnyh` emitted "return an integer from
    # 1 to 5" on 16,824 rows whose responses ran 0-7 — direction inverted on top
    # — and QC passed with zero warnings, because every one of those values IS in
    # some declared recode.
    #
    # Resolved through `recipe.scale_for`, the same call the melt uses, so this
    # rule and the rendering can never drift apart.
    by_cond = {a.condition_num: a for a in recipe.condition.arms}
    by_task = {o.task_num: o for o in recipe.outcomes}
    outside: Counter[tuple[int, int]] = Counter()
    # --- Rule 22 (same loop): the row's scale COLUMNS must be that same scale --
    # Training reads scale_min/scale_max/scale_nominal instead of parsing the
    # instruction text, so a row whose columns disagree with its own instruction
    # would be validated and scored against a scale the model was never told.
    unstated = 0
    mismatched: Counter[tuple[int, int]] = Counter()
    overplaced: Counter[tuple[int, int]] = Counter()
    for r in rows:
        if (
            r.scale_min is None
            or r.scale_max is None
            or r.scale_nominal is None
            or r.outcome_type is None
        ):
            unstated += 1
        r_arm = by_cond.get(r.condition_num) if r.condition_num is not None else None
        r_out = by_task.get(r.task_num) if r.task_num is not None else None
        if r_arm is None or r_out is None or r.response_num is None:
            continue
        scale = recipe.scale_for(r_out, r_arm)
        if not scale.min <= r.response_num <= scale.max:
            outside[(r.condition_num, r.task_num)] += 1  # type: ignore[index]
        if (
            r.scale_min,
            r.scale_max,
            r.scale_nominal,
            r.scale_decimals,
            r.outcome_type,
            r.n_options,
        ) != (
            scale.min,
            scale.max,
            scale.nominal,
            scale.decimals,
            scale.outcome_type,
            scale.n_options,
        ):
            mismatched[(r.condition_num, r.task_num)] += 1  # type: ignore[index]
        # --- Rule 26 (same loop): the answer carries no more places than allowed --
        # A whole-number scale must hold a whole number; the melt drops 10.5 rather
        # than round it (3ydty), and this is the check that it did. A decimal scale
        # (m7vhz's dollars and cents) may carry up to its declared places and no more.
        if _places(r.response_num) > scale.decimals:
            overplaced[(r.condition_num, r.task_num)] += 1  # type: ignore[index]
    if unstated:
        rep.failures.append(
            f"{unstated} row(s) carry no scale_min/scale_max/scale_nominal — a consumer "
            "would have to parse the answer instruction to know the valid answers"
        )
    if mismatched:
        rep.failures.append(
            "scale columns disagree with the scale the row's own outcome text states, "
            f"per (condition, task): {dict(sorted(mismatched.items()))}"
        )
    if overplaced:
        rep.failures.append(
            "rule 26: responses with more decimal places than their scale allows, per "
            f"(condition, task): {dict(sorted(overplaced.items()))} — a whole-number scale "
            "must hold whole numbers, and a decimal one no more places than it declares"
        )
    if outside:
        rep.failures.append(
            "responses outside the scale their own outcome text states, per "
            f"(condition, task): {dict(sorted(outside.items()))} — the rendered answer "
            "instruction contradicts the response it is attached to"
        )

    # --- Rule 14: persona values must be in the canonical vocabulary --------
    # The crosswalk passes an unmapped label through unchanged rather than
    # blanking it, because silently thinning the corpus as new schemes arrive is
    # the exact failure this whole layer exists to prevent. So the loudness has
    # to live here: a sixth ethnicity scheme, or a new income banding, shows up
    # as a warning naming the values rather than as quietly divergent personas.
    from .._persona_vocab import unmapped_values

    if stray := unmapped_values(rows):
        shown = "; ".join(f"{f}: {sorted(v)[:3]}" for f, v in sorted(stray.items()))
        rep.warnings.append(
            f"persona values outside the canonical vocabulary — {shown} "
            "— re-run scripts/persona_harmonise.py for those fields, or the corpus "
            "will describe the same person two ways"
        )

    # --- Rule 12: no persona field may render a non-answer label ------------
    # Found by sweeping built rows across the whole corpus: 5 of 14 recipes were
    # putting panel boilerplate into persona text, and `b87sm` shipped 93 rows of
    # `religion: "SKIPPED ON WEB"` with a 335-line notes block that never
    # mentioned persona. Nothing caught it because nothing looked.
    #
    # Two distinct causes, which is why there are two escape hatches. A sentinel
    # ("Refused", "SKIPPED ON WEB") carries no answer and belongs in
    # `persona_missing`. But `cug34`'s 685 rows read "Other Christian religion,
    # please specify" — a real answer wearing an interviewer instruction, which
    # dropping would discard; that belongs in `persona_label_rewrite`.
    dirty: Counter[str] = Counter()
    for r in rows:
        for pfield, value in r.persona.model_dump().items():
            if pfield == "extra" or not isinstance(value, str):
                continue
            if m := _NON_ANSWER.search(value):
                dirty[f"{pfield}={m.group(0)!r}"] += 1
    if dirty:
        worst = ", ".join(f"{k} x{v}" for k, v in dirty.most_common(4))
        rep.warnings.append(
            f"persona fields carrying a non-answer label: {worst} "
            "— use `persona_missing` for sentinels that carry no answer, or "
            "`persona_label_rewrite` where the code is a real answer with a dirty label"
        )

    # --- Rule 6: no empty condition text ------------------------------------
    if any(not r.condition.strip() for r in rows):
        rep.failures.append("empty condition text on some rows")

    # --- Rules 7-8: banded recodes must behave like a quantity --------------
    # SocSci210 converted "1-4 minutes" and "1-3 hours" both to 1, under a
    # stimulus reading "hours saved" — a 60x error that made the two bands
    # indistinguishable. Both checks below catch that class without needing a
    # questionnaire, a model, or an oracle.
    for label, recode, nominal in _all_recodes_with_kind(recipe):
        values = [recode[k] for k in sorted(recode)]

        # 7 (nominal): an unordered choice may be relabelled in any order
        # (option-order experiments), so direction means nothing; rule 8 below
        # still forbids two options merging, and every value must land on the
        # item's own scale.
        if nominal is not None:
            lo, hi = nominal
            off_scale = sorted(v for v in values if not lo <= v <= hi)
            if off_scale:
                rep.failures.append(
                    f"{label} recode on an unordered choice sends answers off its "
                    f"{lo}-{hi} scale: {off_scale}"
                )
        # 7: otherwise monotonic in EITHER direction. Increasing is the normal
        # case; decreasing is a legitimately reverse-coded scale (very common).
        # What is never legitimate is a mixed direction — values climbing,
        # dropping back, then climbing again, which is what a unit switch looks
        # like (0,1,5,10,20,40 minutes then 1,4,7 hours).
        elif values != sorted(values) and values != sorted(values, reverse=True):
            rep.failures.append(
                f"{label} recode changes direction: {values} — band order and value order "
                "only partly agree, which usually means a unit switch or a parsing error"
            )

        # 8: injective — two distinct bands must not collapse onto one value.
        dupes = {v for v in values if values.count(v) > 1}
        if dupes:
            collisions = {v: [k for k in sorted(recode) if recode[k] == v] for v in sorted(dupes)}
            rep.failures.append(
                f"{label} recode maps distinct bands to the same value: {collisions} "
                "— a distinction in the source has been lost"
            )

    # --- Rule 15: no row may cite its own position in a sequence ------------
    # `b87sm` carried "Please read Scenario #1 carefully." in `shared_context`,
    # so 13,513 of its 19,282 rows (70.1%) told the respondent they were reading
    # scenario 1 while rating scenario 2 through 8. Nothing existing could see
    # it: the 72 arms still rendered 72 distinct strings (rules 1 and 5
    # satisfied), the arm text matched the source byte-for-byte, the row counts
    # reconciled exactly, and QC passed with no warnings. It was visible only by
    # reading a row and asking what it said.
    #
    # The general fault is not the wrong number, it is citing a position at all.
    # A row is one (persona, condition, outcome, response) tuple with no way to
    # express "this is the fifth of eight screens you have seen", so a numbered
    # self-reference asserts a sequence the row cannot represent — and in a
    # within-subject design it is additionally wrong for most rows.
    #
    # Numbered references only. Measured across all 14 built studies this
    # pattern has zero matches once `b87sm` is fixed, while a pattern that also
    # caught "the following scenario" would fire on two studies where the phrase
    # is a forward reference inside the same row and perfectly correct.
    signposts: Counter[str] = Counter()
    for r in rows:
        for text in (r.condition, r.outcome):
            for m in _SIGNPOST.finditer(str(text)):
                signposts[" ".join(m.group(0).split())] += 1
    if signposts:
        rep.warnings.append(
            f"row text cites a position in a sequence: {dict(signposts)} — a row cannot "
            "say which of several screens it was, and in a within-subject design the "
            "number is wrong for most rows. Drop the signpost, or record why it belongs"
        )

    # --- Rule 16: the deposit's licence must be recorded --------------------
    # CLAUDE.md's definition of done asks for "source, licence and provenance
    # recorded". Source and provenance were recorded richly from the first
    # study — adapter, study id, line citations into the instrument — and
    # licence was recorded in ZERO of fourteen, which nothing noticed because
    # nothing asked. An unrecorded licence is the one provenance gap that can
    # make a built row unpublishable, and it is cheapest to answer while the
    # deposit page is still open.
    if not (recipe.licence or "").strip():
        rep.warnings.append(
            "no licence recorded for this deposit — see `Recipe.licence`. Write what "
            "the deposit itself states, including 'none stated' where it states none"
        )

    # --- Rule 17: no row may mention the experiment's own construction ------
    # `es4xw` shipped 32,228 rows (100% of the study) whose condition said four
    # faces "are the same in every version of this photograph" and that the other
    # two are, "in this version", both Black men. A participant was assigned to
    # one condition and could not know versions existed.
    #
    # This is a SIBLING of rule 15, not a widening of it. Rule 15's own comment
    # records that it was deliberately held to numbered references because a
    # pattern also catching "the following scenario" fired falsely on two studies
    # where the phrase is a correct forward reference inside the same row. That
    # measurement still holds, so the narrow rule stays narrow and this one takes
    # the separable class: words about the study's variants and apparatus.
    #
    # Measured over all 27 built experiments: the only match is `5hqan`'s ", in the
    # same position regardless of condition", on all 6,411 rows.
    #
    # A draft also matched "this part of the survey", which I recorded as a second
    # genuine hit without reading the sentence. Read, it is fine: "This part of the
    # survey asked you about sex and gender" names a SECTION, not an arm, asserts
    # nothing a participant could not know, and reveals no variants. Counting a
    # match is not the same as finding a defect, and that branch is gone.
    #
    # Against `es4xw`'s shipped text it fires twice; against its fix, not at all;
    # against `b87sm`'s "Scenario #1", not at all, which is right — that one is
    # rule 15's.
    construction: Counter[str] = Counter()
    for r in rows:
        for text in (r.condition, r.outcome):
            for m in _CONSTRUCTION.finditer(str(text)):
                construction[" ".join(m.group(0).split()).lower()] += 1
    # A phrase that WAS on screen (yxc92: the debrief, read before the follow-up,
    # says "we randomly assigned participants to either the training condition ...
    # or the control condition") is the recipe's to declare, with its reason. The
    # declaration covers that phrase only, and one that matches nothing warns: an
    # unexercised declaration is where a wrong one survives.
    on_screen = recipe.condition.on_screen_construction
    for phrase in sorted(on_screen):
        if phrase in construction:
            rep.notes.append(
                f"rule 17: {phrase!r} on {construction.pop(phrase)} rows, declared on "
                f"screen: {on_screen[phrase]}"
            )
        else:
            rep.warnings.append(
                f"rule 17: on_screen_construction declares {phrase!r}, which no row contains"
            )
    if construction:
        rep.warnings.append(
            f"row text refers to the experiment's own construction: {dict(construction)} "
            "— a participant saw one condition and knew nothing of the others, so this "
            "tells them something they could not have known. Drop it, or record why it "
            "was genuinely on screen"
        )

    # --- Rule 18: no row may render text that is cut off --------------------
    # Two shipped instances, both found by sweeping the corpus rather than by
    # anything in the pipeline:
    #
    #   * Seven studies rendered religion as "Protestant (Baptist, Methodist,
    #     Non-denominational, Lutheran, Presbyterian, Pent" — SPSS truncates a
    #     value label at 120 characters, and two deposits truncate at 80, so a
    #     length test alone would have missed two of the seven. ~27,900 rows.
    #     a42yg's REL1 had the identical fault, was fixed in that one recipe, and
    #     the corpus was never swept — the fifth time this project has fixed a
    #     defect locally and left its siblings standing.
    #
    #   * `8ctbk` rendered a conjoint attribute whose level is "BLANK" as a bare
    #     "4. -" on 5,682 of 17,464 rows (32.5%), telling participants they read a
    #     six-line profile whose fourth line was a hyphen.
    #
    # An unbalanced opening bracket is the precise signal for the first, because
    # a truncated label almost always severs a parenthetical. Measured: 5,714
    # distinct persona values across 7 studies, every one a real truncation, and
    # zero matches in any condition or outcome text.
    #
    # A frowning emoticon is not a parenthetical: a real tweet in osf_9ntgf reads
    # "for children ;((", word-for-word on screen. ":(" and ";(" (with an optional
    # nose, any number of brackets) are set aside before counting, and nothing else.
    cut: Counter[str] = Counter()
    for r in rows:
        for where, text in (("condition", r.condition), ("outcome", r.outcome)):
            text = _FROWN.sub("", text)
            if text.count("(") > text.count(")"):
                cut[f"{where}: unclosed bracket, text looks truncated"] += 1
        # Persona is a structured object here, not rendered text, so check its
        # own string fields — the same traversal rule 12 uses. That is also the
        # more precise place to look: it names the field that is truncated
        # ("religion") instead of reporting that something in a long rendered
        # paragraph was.
        for pfield, value in r.persona.model_dump().items():
            if pfield == "extra" or not isinstance(value, str):
                continue
            if value.count("(") > value.count(")"):
                cut[f"persona.{pfield}: unclosed bracket, label looks truncated"] += 1
    if cut:
        rep.warnings.append(
            f"row text appears cut off — {dict(cut)} — recover the full wording from the "
            "questionnaire, or drop the line. A value label truncated by SPSS is still "
            "wrong when it reaches a built row"
        )

    # --- Rule 19: a panel source must identify its respondents ---------------
    # In a panel the same person answers in several waves, and each wave is its
    # own file. `Recipe.participant_id_var` exists so one person keeps one id
    # across all of them; without it the melt falls back to the ROW INDEX and the
    # same person in two waves becomes two unrelated participants.
    #
    # That link is most of why the Innovation Panel is worth its licence. Roughly
    # the same 2,500 people answer experiment after experiment from 2008 to 2024,
    # so this corpus can ask whether behaviour in one experiment predicts
    # behaviour in another — a question SocSci210 cannot pose at all, because its
    # 210 studies are 210 separate samples of different people.
    #
    # A FAILURE rather than a warning, because the loss is silent and total.
    # Nothing downstream looks wrong: row counts are right, conditions are right,
    # every other rule passes, and the link is simply gone. The id must also not
    # be the archive's own person identifier — SN 6849 stores a hash of `pidp`,
    # never `pidp` itself, which links to the whole of Understanding Society.
    if recipe.source == "innovation_panel" and recipe.participant_id_var is None:
        rep.failures.append(
            "a panel source must declare `participant_id_var`. Without it every "
            "respondent is keyed by row index, so the same person in two waves "
            "becomes two unrelated participants, and the wave-on-wave link is lost "
            "with nothing else looking wrong"
        )

    # --- Rule 20: a persona age must be an adult's age ----------------------
    # Every source here samples adults (the Innovation Panel from 16). DEL's wave 3
    # panel stores age as a code (1 = "18"), and the build rendered the code: every
    # row 17 years too young, 1,735 adults shown as minors, with every other rule
    # passing. An impossible age is a decoding defect, so it FAILS. The ceiling is
    # the recorded human lifespan, not plausibility: 35M5CV_lodger (115) and POMIFD
    # (118, 119) carry four such ages as YouGov recorded them, which are the
    # source's values rather than our decoding, and are kept (ledger 145).
    # A declared teen panel lowers the floor (min_respondent_age, ruled 27 Nov 2026);
    # nothing else may.
    floor = recipe.min_respondent_age
    ages = [r.persona.age for r in rows if r.persona.age is not None]
    if bad_ages := sorted({a for a in ages if a < floor or a > 120}):
        rep.failures.append(
            f"persona ages outside {floor}-120: {bad_ages[:10]} — age is probably a code; "
            "read it through its value labels"
        )

    # --- Rule 21: no bracketed placeholder or unresolved fill in a row ---------
    # Recipes write a per-cell outcome's fallback as "[the ... question, in the
    # cell's own wording]", and questionnaires write fills as "[her/him]". Either
    # reaching a row means an override never applied: 9.34 shipped 1,259 rows of
    # its placeholder with every other rule passing, and deleting one arm's item
    # override still did so after the validator learned the first route (ledger
    # 146). Measured before writing: none of the 72 built files has a "[...]" in
    # any condition or outcome, so a bracket pair is always a defect here.
    #
    # A value fill's marker (`{{state}}`) is the same defect in a new spelling: the
    # melt writes every one in or drops the row, so a marker or a stray double brace
    # in a row means some path rendered text without filling it (27 Nov 2026).
    placeholder = re.compile(r"\[[^\]]*\]|\{\{[^{}]*\}\}|\{\{|\}\}")
    for part in ("condition", "outcome"):
        hits = {m.group(0) for r in rows for m in placeholder.finditer(getattr(r, part))}
        if hits:
            n = sum(1 for r in rows if placeholder.search(getattr(r, part)))
            rep.failures.append(
                f"{n} row(s) carry a bracketed placeholder or unresolved fill in the "
                f"{part}: {sorted(hits)[:3]} — an override or fill did not apply"
            )

    # --- Rule 23: every image a row cites is catalogued, intact and placed -----
    # A row stores an image's ID, not the picture (images.py). Three ways that
    # silently trains on the wrong thing, all checked here: an ID with no
    # catalogue entry, a file that is missing or no longer matches its recorded
    # hash, and a condition whose `<image>` markers do not match its IDs one for
    # one, which would put a picture in the wrong place or drop it.
    cited = {i for r in rows for i in r.condition_images}
    if cited:
        catalog = images_mod.load()
        for image_id in sorted(cited):
            rep.failures.extend(images_mod.problems(image_id, catalog))
    misplaced = sum(
        1 for r in rows if r.condition.count(images_mod.IMAGE_MARKER) != len(r.condition_images)
    )
    if misplaced:
        rep.failures.append(
            f"{misplaced} row(s) whose condition has a different number of "
            f"{images_mod.IMAGE_MARKER} markers from its image IDs"
        )

    # --- Rule 24: no participant answers the same prompt twice --------------
    # Two rows from one person with the same condition (words AND pictures) and
    # the same outcome are one question asked twice, and the row format cannot
    # say which answer came first. Found on `xsfev`, whose no-label arm saw the
    # "unlabelled" and "labelled" snack choices as the same screen: 471 people
    # carried the identical prompt twice and 55 answered it differently, so the
    # model was taught both answers to one question. Every count reconciled.
    # The same outcome under a different condition, or a different outcome under
    # the same condition, is ordinary and passes.
    # A row with no participant id cannot be grouped; rule 19 is about those.
    prompts: Counter[tuple[str, str, tuple[str, ...], str]] = Counter(
        (r.participant_id, r.condition, tuple(r.condition_images), r.outcome)
        for r in rows
        if r.participant_id is not None
    )
    repeated = {k: n for k, n in prompts.items() if n > 1}
    if repeated:
        people = len({k[0] for k in repeated})
        extra_rows = sum(n - 1 for n in repeated.values())
        rep.failures.append(
            f"{people} participant(s) answer the same condition and outcome more than "
            f"once ({extra_rows} repeated row(s)) — a row cannot say which answer came "
            "first; drop the repeat or make the outcome say what differed"
        )

    # --- Rule 25: background lives in its own field, one fixed sentence ------
    # Ruled 24 Nov 2026: who ran the survey, where and when are facts respondents
    # knew, not words they were shown, so they never sit in the condition. Ten
    # Brexit recipes had carried them in `shared_context` ("You are taking part in
    # an online survey run by YouGov UK on 30-31 October 2017."), which a
    # spot-check then had to treat as a special case. Two checks: the background
    # is the recipe's one rendered sentence on every row (so it can never differ
    # between versions), and no condition carries a sentence that reads as one.
    expected = recipe.background.render() if recipe.background else ""
    off = sum(1 for r in rows if r.background != expected)
    if off:
        rep.failures.append(
            f"rule 25: {off} row(s) carry a background other than the recipe's own "
            f"{expected!r}; it must be one sentence, identical for every version"
        )
    if expected and not _BACKGROUND_FORM.fullmatch(expected):
        rep.failures.append(f"rule 25: background {expected!r} is not the fixed form")
    framed = sorted(
        {m.group(0) for r in rows for m in [_BACKGROUND_IN_CONDITION.search(r.condition)] if m}
    )
    if framed:
        rep.failures.append(
            f"rule 25: condition text carries survey background ({framed[0]!r}); move who "
            "ran it, where and when into `background`"
        )

    _check_options(rows, recipe, rep)
    return rep


def _check_options(rows: list[Row], recipe: Recipe, rep: QCReport) -> None:
    """Rule 27: an unordered outcome's `options` (micromotives-training, 18 Dec 2026).

    The eval compares choices between conditions by LABEL, because a code can mean a
    different option in each condition (osf_ct8ae's best-worst sets). So:
      - an unordered row carries options and no other row does;
      - there are n_options of them, and they are exactly what the row's own text
        reads as (`row_options`), so the column cannot drift from the prompt;
      - a declared label (Scale.options) appears in the row's text, so it cannot be
        invented;
      - within one outcome every row offers the same SET of labels, unless the
        catalogue says the sets vary by design (Recipe.option_sets_vary), and a
        declaration that varies nothing fails too, since it has never been tested;
      - no outcome spells one option two ways that differ only in typography.
    """
    from ..options import OUR_INSTRUCTION, UNORDERED, declared_ok, fold, row_options

    by_cond = {a.condition_num: a for a in recipe.condition.arms}
    by_task = {o.task_num: o for o in recipe.outcomes}
    missing: Counter[int | None] = Counter()
    unexpected: Counter[int | None] = Counter()
    wrong: Counter[int | None] = Counter()
    leaked: Counter[int | None] = Counter()
    invented: dict[int | None, set[str]] = {}
    sets: dict[int | None, set[frozenset[str]]] = {}
    cache: dict[tuple[str, str, int, int, tuple[str, ...] | None], list[str] | None] = {}
    for r in rows:
        unordered = r.outcome_type in UNORDERED
        if not unordered:
            if r.options is not None:
                unexpected[r.task_num] += 1
            continue
        if r.options is None:
            missing[r.task_num] += 1
            continue
        arm = by_cond.get(r.condition_num) if r.condition_num is not None else None
        out = by_task.get(r.task_num) if r.task_num is not None else None
        scale = recipe.scale_for(out, arm) if arm is not None and out is not None else None
        if scale is None or r.scale_min is None or r.scale_max is None:
            wrong[r.task_num] += 1
            continue
        declared = None if scale.options is None else tuple(scale.options)
        key = (r.outcome, r.condition, r.scale_min, r.scale_max, declared)
        if key not in cache:
            try:
                got = row_options(*key[:4], None if declared is None else list(declared))
            except ValueError:
                got = None
            cache[key] = None if got is None else got[1]
        if r.options != cache[key] or len(r.options) != r.n_options:
            wrong[r.task_num] += 1
        if declared is not None and (lost := declared_ok(declared, r.outcome, r.condition)):
            invented.setdefault(r.task_num, set()).update(lost)
        if any(OUR_INSTRUCTION.search(lab) for lab in r.options):
            leaked[r.task_num] += 1
        sets.setdefault(r.task_num, set()).add(frozenset(r.options))
    if leaked:
        rep.failures.append(
            "rule 27: our answer instruction inside a label, per task: "
            f"{dict(sorted(leaked.items(), key=lambda kv: str(kv[0])))}; the parser ran "
            "past the end of the list"
        )
    if missing:
        rep.failures.append(
            "rule 27: unordered rows with no options, per task: "
            f"{dict(sorted(missing.items()))} — the row's text enumerates no list this can "
            "read; declare Scale.options from the fielded instrument, never a guess"
        )
    if unexpected:
        rep.failures.append(
            f"rule 27: options on rows that are not unordered, per task: {dict(unexpected)}"
        )
    if wrong:
        rep.failures.append(
            "rule 27: options that are not the row's own text's list, or not n_options "
            f"long, per task: {dict(sorted(wrong.items()))}"
        )
    if invented:
        rep.failures.append(
            "rule 27: declared options that appear nowhere in the row's text, per task: "
            f"{ {t: sorted(v) for t, v in invented.items()} }"
        )
    vary = recipe.option_sets_vary
    undeclared = sorted(str(t) for t, s in sets.items() if len(s) > 1 and t not in vary)
    if undeclared:
        rep.failures.append(
            f"rule 27: tasks {undeclared} offer different option sets in different rows; "
            "the eval matches answers by label, so either a label is spelled two ways or "
            "the design varies the options, which data/catalog/option_sets_vary.json "
            "must then say"
        )
    idle = sorted(t for t in vary if len(sets.get(t, ())) < 2)
    if idle:
        rep.failures.append(
            f"rule 27: option_sets_vary lists tasks {idle}, whose rows all offer one set"
        )
    for task, found in sorted(sets.items(), key=lambda kv: str(kv[0])):
        spellings: dict[str, set[str]] = {}
        for labels in found:
            for label in labels:
                spellings.setdefault(fold(label), set()).add(label)
        if drift := sorted(sorted(v) for v in spellings.values() if len(v) > 1):
            rep.failures.append(
                f"rule 27: task {task} spells one option more than one way: {drift[:3]}"
            )


# The one form Background.render() produces. Checked so a hand edit to a row or a
# second renderer cannot drift from it.
_BACKGROUND_FORM = re.compile(r"This survey was run by [^.]+ in [^.]+ in [^.]+\.")

# Survey background narrated as if shown: the ten Brexit recipes' own phrasings,
# matched on words. Deliberately narrow: "Imagine you are taking part in a
# trial" or "a survey found that 40% ..." are stimuli and must pass.
_BACKGROUND_IN_CONDITION = re.compile(
    r"\byou\s+are\s+taking\s+part\s+in\s+(?:an?\s+(?:online\s+)?survey|the\s+[^.]{0,60}"
    r"\b(?:wave|panel|part)\b)"
    r"|\bthis\s+survey\s+was\s+run\s+by\b",
    re.I,
)


# Text about the experiment's own apparatus: its variants, its arms, its sections.
# Deliberately NOT a general "version" match. An early draft included
# `versions? of th(is|e)`, which fired on "the latest version of the
# questionnaire" — a legitimate stimulus — and was redundant anyway, since
# es4xw's "every version of this photograph" is caught by the quantifier branch
# below. Each alternative here names the study's own construction.
_CONSTRUCTION = re.compile(
    r"\b(?:in|for)\s+this\s+(?:version|condition|arm|variant|scenario\s+group)\b"
    r"|\b(?:every|each|another|the\s+other)\s+(?:version|condition|arm|variant)\b"
    r"|\bregardless\s+of\s+(?:condition|version|arm|which\s+version)\b"
    r"|\brandomly\s+assigned\b|\bexperimental\s+condition\b",
    re.I,
)


# A numbered self-reference, e.g. "Scenario #1", "Question 3", "part 2". NOT
# "the following scenario", which points inside the same row and is correct.
_SIGNPOST = re.compile(
    r"\b(?:scenario|vignette|item|question|situation|statement|part|page|screen|section)"
    r"\s+(?:#\s*)?\d+\b",
    re.I,
)


def _places(value: float) -> int:
    """Decimal places in a stored answer, read from its shortest repr (12.5 -> 1)."""
    exponent = Decimal(repr(float(value))).normalize().as_tuple().exponent
    return -exponent if isinstance(exponent, int) and exponent < 0 else 0


def _all_recodes(recipe: Recipe) -> list[tuple[str, dict[int, int]]]:
    """Every declared recode, labelled by where it came from."""
    return [(label, recode) for label, recode, _ in _all_recodes_with_kind(recipe)]


def _all_recodes_with_kind(
    recipe: Recipe,
) -> list[tuple[str, dict[int, int], tuple[int, int] | None]]:
    """Every declared recode, with the scale bounds when it applies to an UNORDERED choice.

    Item-level maps were once left out, so nothing checked them: `pjneh` numbers
    its options in on-screen order with a per-arm permutation on each item, and
    its correctness rested on a hand check alone (26 Nov 2026). A recode whose
    every outcome is nominal may legitimately reorder (option-order
    experiments), but only one-to-one and onto its own scale.
    """
    by_task = {o.task_num: o for o in recipe.outcomes}

    def bounds(outcomes: list[Any]) -> tuple[int, int] | None:
        if not outcomes or not all(o.scale.nominal for o in outcomes):
            return None
        return min(o.scale.min for o in outcomes), max(o.scale.max for o in outcomes)

    every = bounds(list(recipe.outcomes))
    out: list[tuple[str, dict[int, int], tuple[int, int] | None]] = [
        ("study", recipe.response_recode, every)
    ]
    for outcome in recipe.outcomes:
        if outcome.response_recode:
            out.append(
                (
                    f"outcome task_num={outcome.task_num}",
                    outcome.response_recode,
                    bounds([outcome]),
                )
            )
    for arm in recipe.condition.arms:
        if arm.response_recode:
            out.append((f"arm {arm.label}", arm.response_recode, every))
        for task, item in arm.items.items():
            if item.response_recode:
                o = by_task.get(task)
                out.append(
                    (
                        f"arm {arm.label} item {task}",
                        item.response_recode,
                        bounds([o] if o is not None else []),
                    )
                )
    return out
