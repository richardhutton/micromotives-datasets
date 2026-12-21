"""The (P, c, o, r) row schema.

One row = one respondent answering one outcome under one randomised condition,
following SocSci210 (arXiv:2509.05830) Figure 1. The four parts are DISTINCT:

    persona    (P) — who the respondent is (demographics → text)
    condition  (c) — the randomised stimulus arm they saw (rendered text)
    outcome    (o) — the question they were asked
    response   (r) — what they answered

`condition` carries the rendered stimulus text; `condition_num` is the arm
index. SocSci210 keeps both — an index for grouping, the text for the prompt.
Do not collapse `outcome` into `condition`.
"""

from __future__ import annotations

from pydantic import BaseModel, Field


class Persona(BaseModel):
    """Respondent demographics. Superset of the SocSci210 16-field struct;
    every field is optional because sources vary in what they collect. Render
    to text with `micromotives_datasets.persona.render`.
    """

    age: int | None = None
    sex: str | None = None
    gender: str | None = None
    education: str | None = None
    income: str | None = None  # household income
    income_personal: str | None = None  # the respondent's own personal income
    ethnicity: str | None = None
    marital_status: str | None = None
    employment: str | None = None
    region: str | None = None
    social_grade: str | None = None
    party_id: str | None = None
    ideology: str | None = None
    religion: str | None = None
    # Text, so a top code can read "6 or more" (27 Nov 2026); a count is its digits.
    household_size: str | None = None
    urban_rural: str | None = None
    housing_type: str | None = None
    housing_ownership: str | None = None
    internet_access: str | None = None
    phone_service: str | None = None
    # Free-form extras a source provides that don't map to a named field above.
    extra: dict[str, str] = Field(default_factory=dict)


class Row(BaseModel):
    """A single (P, c, o, r) training row plus provenance."""

    # --- the tuple ---------------------------------------------------------
    persona: Persona
    condition: str = Field(description="Rendered stimulus text of the arm shown.")
    condition_images: list[str] = Field(
        default_factory=list,
        description="IDs (in data/catalog/images.json) of the pictures this arm showed, "
        "in the order the condition text's `<image>` markers place them. Empty for a "
        "text-only condition. The ID, not the picture, is stored; the training export "
        "resolves it and checks the file's hash.",
    )
    outcome: str = Field(description="The outcome question wording.")
    background: str = Field(
        default="",
        description="One fixed sentence saying who ran the survey, where and when "
        "(Recipe.background.render()); empty when the study has none yet. Kept apart "
        "from `condition`, which holds only what the respondent was shown.",
    )
    response: str = Field(description="The respondent's answer (as text).")

    # --- structure / grouping ---------------------------------------------
    condition_num: int | None = Field(
        default=None, description="Randomised arm index within the experiment."
    )
    task_num: int | None = Field(
        default=None,
        description="Task/item index when a respondent answers several items "
        "(e.g. successive conjoint tasks) in one experiment.",
    )
    response_num: float | None = Field(
        default=None, description="Numeric response, when the answer is a scale/choice code."
    )
    # The answer scale this row's outcome instruction states, as data. Filled from
    # `recipe.scale_for`, the same call that renders the instruction, so the two
    # cannot disagree (QC rule 22 enforces it). A consumer needs these without
    # parsing English: which answers are valid, and whether the codes are ORDERED
    # (an agreement scale) or an UNORDERED choice (1 = people like me, 2 = the
    # government, 3 = both), where distance between codes means nothing.
    scale_min: int | None = Field(default=None, description="Lowest valid answer code.")
    scale_max: int | None = Field(default=None, description="Highest valid answer code.")
    scale_nominal: bool | None = Field(
        default=None,
        description="True when the codes are an unordered choice, not a scale. Every "
        "code from scale_min to scale_max is valid either way.",
    )
    scale_decimals: int = Field(
        default=0,
        description="Decimal places a valid answer may carry: 0 for whole codes (every "
        "study before 27 Nov 2026), 2 for an amount typed in dollars and cents (m7vhz). "
        "From Scale.decimals, the same call that states it in the instruction.",
    )
    outcome_type: str | None = Field(
        default=None,
        description="ordinal_scale | binary_ordered | binary_unordered | nominal_choice | "
        "wide_numeric | decimal_amount, from Scale.outcome_type. The field that says "
        "whether the codes are ordered; scale_min/scale_max stay the valid code range "
        "for every type (rich, 14 Dec 2026).",
    )
    n_options: int | None = Field(
        default=None,
        description="Number of valid answer codes (scale_max - scale_min + 1); empty "
        "for decimal_amount, which has no fixed list of answers.",
    )
    options: list[str] | None = Field(
        default=None,
        description="The option labels of an unordered outcome (nominal_choice or "
        "binary_unordered) in code order, so options[response_num - scale_min] is the "
        "label of the answer; empty for every other outcome type. Read from this row's "
        "own outcome (or condition) text by `options.row_options`, so it follows the "
        "per-condition order a best-worst set or a split ballot showed, and cannot "
        "disagree with the prompt. Asked for by micromotives-training (18 Dec 2026): "
        "in osf_ct8ae option 1 is Universalism in one condition and Achievement in "
        "another, so answers compared by number between conditions are wrong.",
    )
    factors: dict[str, str] = Field(
        default_factory=dict,
        description="The design factor levels this row's arm expressed, e.g. "
        "{privacy_statement: plain, monetary_incentive: unconditional_20}. "
        "CLAUDE.md requires that what varies within a condition be kept as "
        "structured metadata and not only in prompt text; without this a "
        "consumer cannot select the rows where the privacy wording was plain "
        "except by parsing the condition string. Every study here declares "
        "factors and QC rule 5 already checks each one is expressed in the "
        "text, so this carries through what the recipe already knows. Empty "
        "for a source whose arms are not factorial.",
    )

    # --- optional generative target ---------------------------------------
    quote: str | None = Field(
        default=None,
        description="Open-ended response text, when the source has one. Synthetic "
        "quotes MUST be flagged via `synthetic_quote`.",
    )
    synthetic_quote: bool = False

    # --- provenance --------------------------------------------------------
    source: str = Field(
        description="Source adapter: socsci210 | tess | dataverse | innovation_panel | bes"
    )
    study_id: str = Field(description="Stable study identifier (OSF 5-char code, TESS id, SN, …).")
    experiment: str | None = Field(
        default=None,
        description="Sub-experiment within the study, when one deposit yields several "
        "recipes. Part of the row's identity: one deposit's sub-experiments are "
        "answered by the SAME people, so without it a respondent's rows from two "
        "sub-experiments are indistinguishable.",
    )
    participant_id: str | None = Field(
        default=None,
        description="Respondent identifier, namespaced by study. It must be unique "
        "ACROSS studies, not only within one: these rows get merged into a single "
        "corpus, and a bare row index made 23,464 respondents collapse into 4,010 "
        "ids, with 'person 0' existing in all 14 studies as 14 different people.",
    )

    def anchor(self) -> tuple[str, str, str | None, str | None]:
        """(source, study_id, experiment, participant_id) — the row's origin key.

        `experiment` is in here because a deposit's sub-experiments share their
        respondents: `a5v96`'s two vignettes were both shown to all 1,211 people,
        so the key must separate them.
        """
        return (self.source, self.study_id, self.experiment, self.participant_id)
