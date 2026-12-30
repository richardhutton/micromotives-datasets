# Recipe conventions

Rulings that apply to every recipe, so they are decided once rather than per
study. `docs/LEDGER.md` records *what went wrong*; this records *what we decided*.

---

## Characters: typography normalises, words never do

**Normalise to ASCII:** curly apostrophes and quotes (`’ ‘ ” “` → `' "`), en and
em dashes (`– —` → `-`), the ellipsis character (`…` → `...`), and non-breaking
spaces.

**Never normalise:** words, spelling, grammar, capitalisation, or punctuation that
changes a sentence. Source typos are kept word-for-word — `a5v96`'s doubled "make sure
that that he is right", `zaqkm`'s "sticks with himself all day long", `cug34`'s
missing comma in one attribution arm. If in doubt, it stays.

### Why this line and not "preserve the source exactly"

Because **the sources are not internally consistent, so "preserve the source"
does not name a single answer.** Measured on `zaqkm`'s questionnaire: 43 curly
apostrophes, 7 straight, and one bare `David s` with none at all — for the same
word, in the same file. Preserving bytes would put the same possessive into the
corpus three different ways, none of which any respondent would have perceived as
different.

The deeper reason is what the two cases can and cannot carry:

- A **glyph** variant is an artefact of document conversion — which word
  processor wrote the `.doc`, how it was exported to `.txt`. It cannot be part of
  the manipulation, and no respondent could have read one as different from the
  other.
- A **word** variant can be. A typo or an odd phrase carries register and
  authenticity, and in a stimulus that is content. We have no way to know it is
  not load-bearing, so we keep it.

It also matters that this corpus gets **merged across studies**. Arm text that
differs only in apostrophe style would give a model a spurious signal about which
study a row came from.

### Practical note

13 of the first 14 recipes already do this, having straightened quotes without
anyone deciding to. `zaqkm` is the single outlier (114 curly in arm text), so the
sweep is one file — see the open items in `docs/LEDGER.md`.

Keep the normalisation in the recipe, not in `build.py`. The YAML should read the
way the row will read; a transformation hidden in the pipeline would make the
recipe stop being the audit trail.

---

## Arm text: word-for-word for what varies, compressed for what is shared

The oldest rule in the project and the reason the recipes are trustworthy.

- Context identical across every arm goes in `shared_context`, **once**.
- Each arm carries only its own varying remainder, **word-for-word**.
- A declared factor that does not change the text between arms is a **defect**,
  not a cosmetic issue — QC rule 5 tests exactly this, via minimal pairs.

`shared_context` is a **prefix**. Shared material that sits mid-paragraph cannot
be hoisted, and is therefore repeated per arm (`cug34` repeats one sentence 24
times). That is correct: keeping the paragraph as the respondent read it beats
de-duplication.

## A prompt shown twice by chance: keep the first showing

QC rule 24 fails a person who answers the same condition (words and pictures) and outcome
twice, because a row cannot say which answer came first. Where the design itself redraws at
random, as a conjoint that re-draws every profile slot does, the repeat is chance, not a
build error: the recipe declares `repeated_prompts` (keep: first, `dropped`: the exact count,
and the reason), and the melt keeps the showing with the lowest task number. A count other
than the declared one fails the build. First used on `8ctbk` (33) and `9xw67_conjoint` (4),
24 Nov 2026. A repeat the design did NOT intend (xsfev's two identical screens) is still
fixed in the recipe, not declared away.

## Background: who ran the survey, where and when

Ruled 24 Nov 2026 (rich). The condition holds only words the respondent was shown.
Who ran the survey, where the sample lived and when it ran are facts respondents
knew, not stimulus, so they live in `data/catalog/backgrounds.json` (keyed by recipe name; `recipe.load()`
attaches the entry, and a recipe that declares its own is refused) and reach the row as
`Row.background`, never inside `condition` or `shared_context`.

- **One fixed sentence**, rendered by `Background.render()`: "This survey was run by
  YouGov in Great Britain in October 2017." Who, where, month and year, nothing more.
  "About ten months after the referendum" is left to the date, which carries it; any
  wider context an old condition carried is kept in the recipe's `notes`.
- **Every fact sourced** in the entry's `sources` (a file and line, a page, a methods
  report). A fact that cannot be found leaves the whole block out, never guessed.
- **Identical for every version** of a study, so it can never pass for a manipulation.
- **Everywhere or nowhere.** `scripts/export.py` exports the column only when every row
  has one; a partly filled corpus exports none, so a model cannot learn from a line's
  presence. The manifest records how many recipes have one.
- QC rule 25 fails a row whose background differs from the recipe's sentence, and a
  condition that narrates survey background ("You are taking part in an online survey
  run by YouGov ..."). Before the ruling ten Brexit recipes did exactly that.

**Outcome, same day (rich):** the facts could be sourced for the panels (Innovation
Panel, DEL, TESS, the Brexit studies) but most ResearchBox and several other deposits never
state the country or the month, so "every study" cannot be met without guessing. The
export therefore carries no background (rule A: only words respondents saw), and
`backgrounds.json` stays as a sourced record (127 of 231 recipes on 24 Nov 2026), ready
for a later test of whether background helps. Do not export a partial background, and
do not fill a gap from a sibling study or a guess.

## Sequence signposting: a row cannot say where it sat

**Drop any text that cites the row's own position in a sequence** — "Please read
Scenario #5 carefully", "the third of eight questions", "on the previous page".
Do not transcribe it and do not vary it per item.

A row is one `(persona, condition, outcome, response)` tuple. It has no way to
express "this is the fifth of eight screens you have seen", so a numbered
self-reference asserts a sequence the row does not contain. In a within-subject
design it is additionally *wrong* for most rows: `b87sm` hardcoded "Scenario #1"
into `shared_context`, and 13,513 of its 19,282 rows (70.1%) told the respondent
they were reading scenario 1 while rating scenario 2 through 8.

Note what did not catch that. The 72 arms still rendered 72 distinct strings, so
rules 1 and 5 were satisfied; the arm text matched the source byte-for-byte; the
row counts reconciled exactly; QC passed with zero warnings; an independent
exhaustive check of all 19,282 rows' arm assignment found no error. A checker
found it by reading one rendered row and asking what it said. **QC rule 15** now
tests it, on numbered references only — "the following scenario" points inside
the same row and is correct.

This is the same ruling as dropping survey mechanics ("on the following pages
you will see 8 different scenarios"), and for the same reason: both describe the
instrument's structure, which the row format does not reproduce.

## One stem, several labelled answer fields

Where one question screen collects **several numbers under their own field
labels** — `cug34`'s B02 asks how much goes in the shared account *and* the
individual account on one screen — build one outcome per field and append a
single sentence naming which field this row reports: *"Report only the amount
for the Shared Account."*

This is permitted because it disambiguates the **response format**, not the
stimulus: the respondent's decision is already made and fixed, and the sentence
only says which of their two numbers this row carries. It is the same job the
scale instruction does.

Two conditions, both required:
- the field name must be the **source's own label**, quoted, not a paraphrase;
- `notes` must record the added sentence word-for-word and say it was added.

It is narrower than the layout exception above. That one exists because the
source contains *no words at all* for the manipulation; this one is reusing
words the source does contain.

## Source authority

1. **The fielded questionnaire is the only authority on stimulus wording.** Never
   the proposal, never the paper appendix, even when the appendix reprints what
   looks like the stimulus. SocSci210 built at least three studies from the
   proposal using words no respondent saw (ledger #35, #44, and `zaqkm`).
2. **The proposal PDF is a legitimate authority on arm ORDER and factor names** —
   it resolved `a5v96`'s malformed block header decisively. But it can be stale
   even there: `cug34`'s proposal describes 12 cells where 24 were fielded.
3. **A lookup spreadsheet referenced by the questionnaire is part of the
   instrument.** `b87sm`'s questionnaire contains no arm text at all, only
   `[INSERT P_S1]` and "see excel table"; all 72 vignettes are in the `.xlsx`.
4. Where a deposit ships both *simple* and *prog* questionnaires, **derive from
   both and assert equality**. It is free and it catches parser bugs before they
   reach the YAML (ledger #52). Where they genuinely disagree, follow *simple*
   and record the disagreement in `notes`.

## The condition must not name the respondent's own persona category

Distinct from the domain rule, and stricter. The domain rule says a persona
attribute must not sit in the same domain as the outcome — it is about
CORRELATION, and it is why `EFXNLX` drops `eu_referendum_vote` and
`6MRVOM_eu_share` drops `pastvote_EURef`.

This is a different failure. If the condition text names the categories a persona
field distinguishes, the answer is not correlated with the persona, it is
DERIVABLE from the prompt by substitution, and the row stops measuring anything
about people.

The case that established it is `X08IVC` (dropped 2026-10-05). Its cued condition
read:

> "A recent survey has shown that most Leavers agree that immigration should be
> reduced, whereas most Remainers do not agree that immigration should be
> reduced."

and its persona carried `brexit_identity` ∈ {Leaver, Remainer, Neither}. Given
`{persona: Leaver}` and that sentence, a model reaches the expected answer with no
knowledge of British politics, of immigration, or of people. It only has to match
a string.

**What to do when you find one.** Three options, in order of preference:

1. **Remove the persona field.** Correct whenever the study has other persona
   fields, which is the normal case.
2. **Drop the study**, if removing the field leaves no persona at all. `X08IVC`
   had eleven columns and no demographics of any kind, so excluding
   `brexit_identity` left 1,124 rows describing nobody.
3. **Keep it and mark it** in `experiment_manifest.json` as trivially
   predictable. Only defensible for a study whose diagnostic value as a floor
   outweighs the risk, and only if no aggregate score can be reported without the
   mark travelling with it. `X08IVC` was judged not to clear that bar.

**What it does NOT cover** (ruled by rich, 10 Oct 2026, on IP 9.16). A condition
that merely MENTIONS a group the persona can belong to is not this failure. 9.16's
list item "The UK should allow people from Caribbean countries to come and live
here" sits beside a persona ethnicity of "Black, Black British, Caribbean or
African", but it states no attitude for anyone, so nothing can be matched across:
ethnicity there is an ordinary predictor, like age, and stays. The test is whether
the condition says what a persona group THINKS or DOES, so that the answer follows
by substitution. Naming a country, a nationality or an ethnicity is not enough.

A condition may also say what the respondent's group thinks of the STIMULUS when the
outcome is the respondent's own action on it (IMG203, 18 Dec 2026, decided by the
coordinator after the checker's review): "370 Conservative voters believe this statement
is misleading" beside a vote_2019 of Conservative, with the outcome "how likely would you
be to share it?". The group's judgement of the post does not give the person's likelihood
of sharing by substitution; the attribution is the manipulation itself (the "anyone" arm
shows the same counts without it); and party is the study's main moderator. The field
stays. It would not stay if the condition stated the group's answer to the outcome
question itself.

**How to spot it.** Read one rendered condition against the persona fields beside
it, for one row. This is not detectable numerically — the study verified against
all four cells of its authors' published table, on both N and mean, while being
unusable for its intended purpose.

## Never invent stimulus text

If the source does not contain text for something, say so in `notes` and leave it
out. "Cannot determine from source" is a finding, not a failure. Omitting a
paragraph and documenting the omission always beats guessing at it — `z358z`'s
maker did this and was right to.

The one accepted exception is a **layout** manipulation with no words anywhere in
the source (`evnyh` varies whether a scale runs down the page or across it). The
option labels are transcribed word-for-word; the layout gets one clause of plain
description, and `notes` must say explicitly that the clause is description
rather than transcription.

## Scope

- One recipe melts one condition variable, so **one recipe per sub-experiment**,
  named with `experiment:`. Output is keyed `<study_id>_<experiment>`.
- Deliberate scope limits get recorded in `notes` **and**, where a screen would
  otherwise flag them, in `condition.considered_and_rejected` with a reason. A
  recorded reason must be *accurate*, not merely present — a wrong reason is
  worse than none, because it closes the question.

## Narrating what the respondent did

A manipulation delivered across several screens — a writing task, then a passage
to read — has to become ONE condition string, and the join has to be written by
us. That is permitted, under three conditions, all required:

- it narrates **what the respondent did**, never what they were shown;
- it is **true for everyone in that arm**, with no numbers and no sequence
  position (see **Sequence signposting**);
- `notes` records the added words word-for-word and says they were added.

`a42yg` is the worked example: *"You first completed a short writing task, and
then read a passage..."*, then the values list and the writing prompt both
word-for-word, joined by *"You then selected a value and were asked:"*. Every other
word is the instrument's.

This is narrower than it looks. The alternative was either to drop the
self-affirmation factor from the text — which QC rule 5 correctly fails as a
declared factor that does not express — or to present a two-screen task as one
undifferentiated block, which would be less true, not more.

**Repeated measures within one block** (ruled by rich, 10 Oct 2026). When a
respondent answers the same question several times as a block unfolds, and the
ORDER of the screens is what was randomised, each row's condition is everything
shown in that block up to and including its own screen, in that respondent's
order. Later screens are never named. `del_sandbox_jul2020_global_goals` is the
worked example (conditions of 26-370 words), and it is the only way both
randomised orders reach the text. Earlier answers are narrated as asked, never
as given: *"You were asked to rate..."*, not *"You rated..."*, because a
respondent who answered Don't know did not rate anything — the first draft's
"rated" was false for 1,593 rows. The order must be fixed by the assignment;
an order randomised and not recorded cannot be narrated at all.

**Choice sets whose on-screen order was randomised and not recorded** (ruled by
rich, 16 Nov 2026). For MaxDiff and paired choice (pick from items shown together),
the model must learn the FORMAT of the task, and training shuffles the item order
and remaps the answer. So a source qualifies if the on-screen order is recorded per
respondent, or was fixed (shown by the design), or was randomised per respondent.
In the last case the row lists the items in the instrument's own order and adds one
clause of ours, *"(the options were shown in a random order)"*, and the answer is
coded to that list. The row never presents that list as the screen order. Each
item's identity is kept as a structured factor so training can re-order and remap.
This ruling covers choice sets only. It does not reopen screen sequences (the rule
above) or attribute rows within a conjoint profile (ledger 114).

**Extended to feedback sequences** (ruled by rich, 20 Nov 2026, on ResearchBox 482). Where
every outcome follows a run of pages, each showing one random draw (an estimate and how
long an order actually took), and the deposit records which pages a person saw but not in
what order, the row lists those pages word-for-word in the data file's order, without any
position the pages printed, after the clause *"(shown one per page, in a random order; the
order was not recorded)"*, and carries the drawn values as structured metadata as well.

When it cannot be established whether the order was fixed or randomised (ruled by
rich, 16 Nov 2026, on the OSF values best-worst study `osf_ct8ae`, where neither the
export nor the paper says and a screenshot disagrees with the export), the row lists
the items in the data file's order and adds instead *"(the options are listed in
the data file's order; the order on screen was not recorded)"*. That clause is true
whichever was the case, and training shuffles the order regardless.

## Repeated games: a round is built only if its history can be stated

Ruled 28 Dec 2026, on `reshare_854812` (a 20-round lab game with feedback after every
round). A decision in round t of a repeated game was made after everything the person had
seen in rounds 1 to t-1: partners' choices, outcomes, session totals. A row for that round
must state that history as the screens showed it, or it teaches the model a decision taken
cold that was in fact taken with the history in view. So a round is built only when every
earlier screen the person saw can be reconstructed from the deposit and the screenshots.

Practice rounds count. If the deposit does not hold them, no round's history is complete,
and only the FIRST PAID ROUND is built: its unrecorded history is the practice rounds and
nothing else, and one clause of ours can say they happened without stating what happened in
them ("After reading these instructions, you played the practice rounds."). Rounds after it
are left out and the round variable goes in `considered_and_rejected`. The round's own header
("Round 1 of 20") is a sequence position and is dropped like any other.

## A per-respondent fill the deposit does not hold

Ruled by rich, 10 Oct 2026, on IP 9.26's own-place vignette. The screen named the
respondent's own town (a fill from their address, `ff_post_code`), and the deposit
does not contain it. The row keeps the instrument's words on either side and puts
one clause of ours in the fill's place: *"(here the screen named the place where you
live)"*. Three conditions, all required:

- the clause must be true for every row it appears in — 9.26 builds the arm only
  for respondents whose address on record was confirmed (`addrchck` = 1), and the
  comparison arm is restricted the same way so both come from one population;
- it claims no more than the evidence shows — "place", not "town", because nothing
  proves the screen printed a town name rather than a postcode or district;
- `notes` records the clause word-for-word and says it was added.

A fill whose content matters to the outcome and cannot be stated truthfully this way
fails the study instead.

## A per-respondent value the deposit does hold

Ruled by rich, 27 Nov 2026 (ledger 27). Where the screen printed a value that the
deposit records for each respondent, such as their state, a firm's name or a figure,
the row prints that value. The recipe declares it under `value_fills` and places it
in the text as `{{name}}`. A number renders exactly as stored, in a format the
recipe names (`d`, `,d`, `.2f`, `,.2f`), and a format that would round the value
stops the build. A string renders word-for-word, or through a `mapping` written out
in full in the recipe: v6nhw maps each two-letter state code to the name the
questionnaire printed, with "New York state" for New York because the instrument
added "state" there and nowhere else. A value the mapping does not list is
unresolved, never passed through. One string cell holding several values (w7mnc's
`46;80;69;98;65`) is read with `split` and `index`.

A respondent with no value never gets a row with a gap in it. Either the row is
dropped and the recipe declares exactly how many (`dropped`, checked like
`ambiguous_routing`), or the recipe states a `fallback` clause, which must meet
the three conditions of the section above. QC rule 21 fails any row that still
carries a marker or a stray double brace. The older clause "(here the screen named
...)" remains right only where the deposit lacks the value.

## Amounts answered in decimals

Ruled by rich, 27 Nov 2026, on m7vhz's offer prices, typed in dollars and cents.
Where the instrument took a decimal entry, the scale declares `decimals` (2 for
cents). The answer is kept as the respondent gave it, the instruction reads "Only
return a number from 0 to 100, with up to two decimals", and the row's
`scale_decimals` column says the same. Such an outcome takes no `response_recode`,
since an amount is its own answer. An answer with more places than declared, or
outside the range, is dropped and never rounded. Without the declaration a
fractional answer is dropped as before (3ydty), and QC rule 26 fails any row whose
answer carries more places than its scale allows.

## Outcome types

Asked for by rich, 14 Dec 2026. Every row carries `outcome_type` and `n_options`, set
when the experiment is built from the outcome's own scale (`Scale.outcome_type`), so the
label and the instruction come from one source. QC rule 22 fails a row where either is
missing or differs from that scale.

| outcome_type | what it is | n_options |
|---|---|---|
| `ordinal_scale` | a rating scale of 3 to 11 points in order | points |
| `binary_ordered` | two answers with an order, such as yes/no | 2 |
| `binary_unordered` | two answers with no order, such as option A or B | 2 |
| `nominal_choice` | three or more answers with no order | options |
| `wide_numeric` | an ordered scale of 12 points or more, such as 0 to 100 | points |
| `decimal_amount` | an amount that may carry decimals, such as a price | empty |

`scale_min` and `scale_max` keep the lowest and highest valid code for every type,
unordered ones included, because the eval reads them to know which codes exist. Only
`outcome_type` says whether the codes are ordered. A decimal amount keeps them too,
since every such recipe states a range.

**A `decimal_amount` outcome is not exported for training (30 Dec 2026).** Training reads
one in-range whole number per row, and an amount with pence ("2.5") is neither. The export
leaves each such outcome out WHOLE, whole-number answers included, because dropping only the
fractional ones would leave out exactly the people who answered with pence; it never rounds.
Every such outcome is listed in the manifest's `left_out_decimal_amount` (recipe, task_num,
rows, fractional answers), and the export stops if any response it would write is not a
whole number. The rows stay built, so the outcomes can return when training reads
amounts. Found on v21 by micromotives-training (docs/BUG_V21_RESPONSES_NOT_WHOLE_NUMBERS.md):
osf_pa54z_study2 and ukds_7886_wtp in train, researchbox4018 in eval since v18.

A don't-know or prefer-not answer is removed before labelling. The melt drops it as a
declared missing code, as it always has. An option that a source keeps as one of the
answers to an unordered choice ("I am not sure" beside two candidates, in 0EIQXL) is
one of that choice's options. A labelled midpoint of the source's own scale ("Unsure"
between "Definitely would NOT" and "Definitely would") is a point on that scale.

### Option labels on unordered outcomes (18 Dec 2026)

Asked for by micromotives-training. Every `nominal_choice` and `binary_unordered` row
carries `options`, the option labels in code order, so `options[response_num -
scale_min]` is the label of the answer. Every other row leaves it empty. The eval needs
it because a code can name a different option in each condition: in `osf_ct8ae` option
1 is Universalism in one best-worst set and Achievement in another.

The melt reads the labels from the row's own rendered text with `options.row_options`.
Nominal outcomes already enumerate their options there, and a separately declared list
could disagree with the prompt. The text is read after every
per-arm and per-item override, directive and fill, so the labels follow whatever order
that row showed. The parser knows the six forms the recipes use (`1 means "X"`, `1 means
X`, `1 "X"`, `(1) X`, `1 = X` and, in the image set, `: 1 X; 2 Y`) and returns a list only when one form names every code
on the scale exactly once. Anything less leaves the row empty, and QC fails it. The
outcome text is read first, then the condition's paragraphs from the end, for the
rebuilds that list options with the stimulus.

Labels are in code order, which is the order on screen wherever the code is the position
(best-worst sets, choice lists). Where the codes are fixed and the list was shuffled or
printed out of order (`cmxkt`'s "(2) ... (1) ... (3)"), code order is still what makes
the index work.

Where the text names options without codes, `Scale.options` declares them word-for-word
from the fielded instrument. Only `py9q3` needs it (11 outcomes). QC checks that each
declared label appears in the row's text, ignoring typography and case, and that a
declared list agrees with any list the text gives.

QC rule 27 also requires every row of an outcome to offer the same set of labels, since
the eval matches answers by label. Where the design itself varies the options (a
best-worst set drawn per condition, a conjoint naming its profiles, a split ballot that
words the answers differently, a choice set whose size is the manipulation),
`data/catalog/option_sets_vary.json` lists the outcome with the reason, keyed by recipe
name like `backgrounds.json`, so generated recipes stay byte-identical. A listed outcome
that offers only one set fails, because that declaration has never been tested. No
outcome may spell one option two ways that differ only in typography or case, listed or
not. The export runs the same checks over the merged rows.

## Arms keyed on a blank

Ruled by rich, 27 Nov 2026, on t8xq7, whose frame-order variables are recorded for
arms 5-8 and empty for arms 1-4. `raw_values` may give `null` for a variable,
meaning the cell is blank, alone or in a list beside codes. A blank matches only an
arm that declares `null` for that variable, so a recipe declaring none behaves as
it always has: a blank assignment cell gets no arm. Every key, nulls included, is
still checked for uniqueness across arms.

## A script error on screen

Ruled by rich, 10 Oct 2026, on DEL wave 4 cost of living (ledger 156). If every
respondent in an arm saw the same error, keep the arm. Render the erroneous words
word-for-word, add one clause saying what the screen actually showed, and state in
`notes` that the arm is not a clean contrast. If the error reached only some
respondents and the rows cannot tell which, those rows' condition is unverifiable;
exclude them with a declared count (ledger 150).

## Real-effort output is a response (28 Dec 2026)

Decided while building `reshare_aberdeen_prp`, where students did ten minutes of mental
arithmetic under piece rate or fixed pay. What a person produces in a paid task is something
they did, under the condition, in answer to an instruction, and it is the outcome incentive pay
exists to move, so it is a row. The outcome is the instruction that started the task, word for
word, and where the task screen labelled its own counter ("Number of correct answers:"), that
label after it, so the row says what is counted without words of ours. The scale runs from 0 to
the most the task allowed; a count outside it stops the build. The abeler_truthtelling outcome
(the instruction, then what the person did) is the precedent. Not rows: by-products of the same
work counted another way (wrong answers), and anything measured on the body (cortisol, heart
rate), which nobody answered. Feedback the task showed during or after the work (a running
score, a rank, "you have reached the target", the payoff) depends on the person's own output and
stays out of the condition, under the rule against narrating a person's own answers.

## Attention and recall checks are not outcomes

**Do not build post-stimulus recall or attention checks as outcomes.** "Thinking
back to the policy you were shown, how much of your pay was covered?" is a check
on whether the respondent read the screen, not a measure of how they behave.

They are genuine answers from real people, so excluding them is a judgement
about what this dataset is for, not about data quality. The reason: the answer is
recoverable from the condition text alone, so a model would score highly on them
while learning nothing about behaviour — and any evaluation that included them
would read better than it deserves. A dataset whose headline number is inflated
by comprehension items is worse than a smaller honest one.

Record the exclusion and its row cost in `notes`. `yv2ta` cost 8,092 rows across
its two recipes.

## A source with no stimulus

Some sources measure a response with no manipulation at all — a panel question
asked of everyone, with nothing randomised. CLAUDE.md requires that such a row
"say so explicitly with a consistent sentinel", and until a source needs one
every maker would invent a different spelling. So it is fixed here, before it
is needed:

    condition: "No stimulus was shown; the question was asked of everyone."

One arm, `condition_num: 0`, that exact string, and `factors: {}`. Not an empty
string and not a dash: a reader of the corpus must be able to tell "nothing was
shown" from "something was shown and we failed to record it", and an empty field
cannot carry that difference.

None of the 20 sources built so far needs this — every one has a manipulation.
It is written down because the first one that does will be written by an agent
that has not had this conversation.

## A study with no assignment column

Most instruments record which condition a respondent met in a column. Some do
not: they route people to separate blocks of variables and the only record is
that the blocks a person never saw carry a "not asked" code. `QQM5MC` is the
first here — four conditions as `Q1A/Q2A/Q3A` .. `Q2D/Q3D`, no `Exp_Group`
anywhere in the file, and the authors reconstruct it with a `reshape long`.

Declare `condition.not_asked_code` and a `witness_var` per arm. Three rules go
with it, and none of them is optional:

**Read the routing, never the response.** The witness is the code meaning "this
person was never shown this variable", which is the instrument's own account of
what it asked. It is not "they left it blank" and not "they answered". A file
that cannot tell those apart cannot use this mechanism — check first. `QQM5MC`
codes 9999 "Not Asked" and 9998 "Skipped" separately, which is what makes it
readable.

**A blank witness is a not-asked witness.** An absent cell is no evidence a
person saw a condition, and inventing one from a gap is the error the whole
mechanism exists to avoid.

**A respondent routed to two conditions has none.** Do not pick the first, and
do not pick by any rule — a row carries exactly one condition and we cannot know
which of the two they met, so drop the respondent. Declare how many
(`ambiguous_routing`) and why (`ambiguous_routing_reason`). The melt fails when
the number it finds differs in either direction, so the discard can never grow
quietly and a stale declaration cannot stand. `QQM5MC` has exactly one such
respondent in 3,267, and the published analysis counts them twice.

## Verifying a study SocSci210 does not contain

`mmds crosscheck` has nothing to compare a non-TESS study to, so
`comparable_to_socsci210: false` leaves it with no numeric answer key at all.
Use the published paper's own table instead — and prefer a table to a figure
whenever both carry the same numbers, because a drawn bar resolves to about 0.1
and that is looser than any useful tolerance.

A saturated regression is the best case: when every condition is crossed with
every level of a moderator, the printed coefficients ARE the cell means, and
summing the terms a cell switches on recovers each to the precision printed.
`scripts/verify_QQM5MC.py` is the pattern — one script per study, transcribing
the table as data, reading the BUILT parquet rather than the deposit. Reading
the deposit would prove only that the paper is reproducible; reading the melted
rows proves the condition mapping, the outcome mapping, the response recode and
the persona all survived the melt, which are four things a recipe can get wrong
silently.

Where our number legitimately differs from the published one, assert the
difference rather than widening the tolerance to swallow it. `QQM5MC`'s N is
exactly two below the paper's because we drop a doubly-routed respondent the
authors count twice, so the script checks for `published - 2` and says why.

## Split files are named for what they hold out

rich, 29 Oct 2026. Our split files keep SocSci210's JSON formats but not its names,
where "participant" names a split of studies and "task" an outcome:

| Ours | SocSci210 | Holds out |
|---|---|---|
| `studies_mapping.json` | `participant_mapping.json` | whole studies |
| `condition_mapping.json` | `condition_mapping.json` (same) | 25% of conditions per experiment |
| `outcome_mapping.json` | `task_mapping.json` | 25% of outcomes per experiment |

Code written for SocSci210's files runs on ours after a rename. Exports from v2 on are
named by split (`exports/v2/studies/`); v1's `participant` folders stay as made.

## Unseen studies (the held-out test split)

rich, 12 Oct 2026. `data/catalog/splits/studies_mapping.json`, made by
`scripts/make_splits.py` and checked by `tests/test_splits.py`. Same format as
SocSci210's `participant_mapping.json`: `{"seen": [study], "unseen": [study]}`.
`study_of_recipe.json` maps every recipe to its study.

- **A study is held out whole.** TESS and Dataverse: the study id, as SocSci210.
  DEL: the survey file (`del:panel_w4`), because one survey's experiments were answered
  by the same people in one sitting. Innovation Panel: the IP experiment number
  (`ukds_6849:9.10`), so an experiment fielded in two waves stays on one side.
- **TESS studies shared with SocSci210 keep SocSci210's side** (6 unseen, 18 seen), so
  our model and Socrates are compared on studies neither trained on.
- **The rest: 20% of each source's studies, drawn from a fixed seed** (SocSci210 held
  out 40 of 210, 19%, and does not say how it chose them).
- First draw: 70 studies, 56 seen, 14 unseen; 21.8% of rows unseen. Innovation Panel's
  unseen share is 38% of its rows, because 9.13 (time and risk, the largest
  experiment) was drawn. A study split weighs studies, not rows; recorded, not corrected.
- **Excluded for now (rich, 12 Oct 2026): IP 9.13 and 9.31, on neither side.**
  9.13 (time and risk) is 91 items per person, 109,770 rows and one condition, so no
  experimental contrast; 9.31 (ReQoL + GHQ) is 28 items per person. Both outweigh
  whole studies elsewhere. Listed with reasons in `excluded.json` (`EXCLUDED` in the
  script). They are removed after the draw, so excluding them moved no other study;
  a test checks that. Now 68 studies: 55 seen, 13 unseen.
- The split changes only by a new ruling here. Never redraw to improve a result.

## Hidden conditions and outcomes (condition_mapping.json, outcome_mapping.json)

rich, 12 Oct 2026. SocSci210's second and third tests: can the model predict a condition,
or a question, it never trained on? Made by `scripts/make_splits.py`, checked by
`tests/test_splits.py`.

- **The rule: no text in eval appears in train.** The test checks it on the text itself.
- Separate tests from the study split, over every experiment whichever side its study is
  on (SocSci210 does the same), except the excluded studies. Keyed by experiment.
- The unit hidden is a randomised condition (`condition_num`) or an outcome (`task_num`),
  joined with any other number that shares its text. A question asked about five profiles
  in turn is five task numbers and one wording, so one unit; a sequence of messages can
  show one text under several condition numbers. Hiding a number alone would leave its
  text in training (first draw: 39% of outcome_mapping's eval rows, 0.7% of
  condition_mapping's, found before use and fixed the same day).
- Only experiments with 4 or more units; a quarter of them (rounded half up, at least
  one) hidden whole, drawn from a seed of the experiment's own name ("task:" added for
  outcomes), so no experiment's draw moves another.
- Rows are numbered within the experiment in (person, condition, outcome) order.
- Conditions: 68 experiments, 640,093 rows, 159,051 eval. Outcomes: 30 experiments,
  375,096 rows, 94,030 eval.

## Persona bands that straddle the canonical edges

Ruled 26 Oct 2026 (rich), on the first image experiment, `k7tw5` (IMG02).

Harmonising may only merge (CLAUDE.md, Decisions). For CATEGORIES that is done by
mapping a label into a coarser canonical value, and where a source label spans two
canonical values it goes to the existing merged value (education: "Below degree
level (not further distinguished)").

For income BANDS the literal rule (canonical edges = the intersection of every
scheme's edges) would let one new survey coarsen every existing UK study's income.
`k7tw5` has 15 bands such as £17,500 to £24,999 against YouGov's £15,000 to £19,999
and £20,000 to £24,999; intersecting would merge every UK row below £25,000 into one
band and force a rebuild of about 60 studies. So:

- a source band that sits inside one existing canonical band maps to it (a merge);
- a source band that STRADDLES an existing edge keeps its own label as a canonical
  value of its own, as "£100,000 and over (not further distinguished)" did first;
- no existing scheme is coarsened by a new one.

The cost, stated: the UK canonical income list is no longer a partition. A
respondent earning £6,000 reads "£5,000 to £9,999 per year" if their survey used
YouGov's bands and "£4,500 to £6,499 per year" if it used k7tw5's. Each label is
true to what that respondent was asked; neither claims a precision the source did
not record. Anything comparing income ACROSS sources must use band intervals, not
label equality.

## Household size top codes

Ruled 27 Nov 2026 (rich). When a panel stores "six or more" as code 6, as NORC
AmeriSpeak's HHSIZE does, the recipe rewrites the code to "6 or more"
(`persona_label_rewrite: HHSIZE: {6: "6 or more"}`). Rendering it as "6" would say
the person lives with exactly six people, and declaring it missing throws a real
answer away. `household_size` is therefore text: a count reads as its digits, a
label of the form "<n> or more" is kept, and any other label is still dropped. Before
rewriting, show for each deposit that the code is a top code, from its own value
labels or by checking the respondents coded 6 against the household member counts.
KnowledgePanel's PPHHSIZE is a true count and is left alone.

## Image conditions

Ruled 26 Oct 2026. An image experiment is built exactly like a text one (CLAUDE.md,
Decisions). The condition text says what surrounded the picture and quotes any
words printed on it word-for-word; `<image>` marks where the picture sits, and the
row cites it by ID (`data/catalog/images.json`). Where the deposit holds only part
of what was shown (k7tw5: the label, not the chocolate bar beside it), the text
says what else was there and the image is the part we have; it never stands in for
the whole. A factor expressed only by the picture (k7tw5's `photo`) is legitimate:
QC rules 1 and 5 compare words AND images. Held-out splits must key on
`condition_num` or the image ID, never the condition string, which is shared by
the photographs of one wording.

## Domain (rich, 17 Dec 2026)

Every experiment has one `domain`: its topic, what the condition and outcome are about (design
is `kind`). domain IS the experiment's category, so `data/catalog/experiment_domains.json` is
generated by `scripts/experiment_domains.py` from the manifest's category, TESS's own category
(tess_uk_foundation_sources.csv, joined on study_id) and the image list's category; never edit
it by hand. Two categories are merged so every domain covers at least five studies:
political identity/polarisation and cross-national both go to political preferences/policy.
Six values remain. Keys are `text:<recipe>` and `image:<IMG id>`, as experiment_kinds.json;
basis is `read` (manifest, image list) or `tess`. The export copies domain onto every row,
exits on a missing or unlisted value or a recipe with two, records the file's sha256, and
reports studies and rows per domain for train, eval and eval_small. The confidence model reads
the file by recipe until the next export (v18 held, rich 17 Dec 2026).

## Population (rich, 18 Dec 2026)

Every experiment has one `population`, the place its respondents lived, read from the source.
The topic is `domain`'s business, and whether the content suits the UK is a separate check, so
neither comes into it. There are three values. `UK` is a sample in the United Kingdom, and a
GB-only sample counts. `US` is a sample in the United States. `General` is anywhere else, or
one experiment whose sample spans several countries (the Many Labs sites, a cross-national
panel). A recipe that holds one country's subset of a multi-country study, such as the UK
sample of PMV0TG, takes that country. The evidence is kept by hand in
`data/catalog/population_evidence.json`. It holds blanket rules for sources that guarantee
the country (TESS is US, the Innovation Panel and DEL are UK) and then the per-study and
per-recipe reads, each with a basis quoting where the country is stated.
`scripts/experiment_populations.py` applies it and writes
`data/catalog/experiment_populations.json`, keyed as experiment_kinds.json, which is never
edited by hand. A recipe's backgrounds.json `where` decides when nothing else is recorded, and
stops the script whenever it names a different country from the one recorded. When the source
does not say, the population is null, the basis starts "unknown:" and the key is listed under
"unknown". We record that as found and leave it there; a Prolific or MTurk sample with no
stated country stays unknown however American its prices. The export copies population onto
every exported row and writes a recorded unknown as `Unknown`, so the unknowns are visible in
the data and never block an export (51 ResearchBox experiments on 18 Dec 2026). It exits on a
recipe absent from the file or with a value outside the list, reports studies and rows per
population for train, eval and eval_small, and records the file's sha256.

## Attribute definitions read before a choice task (18 Dec 2026)

Where respondents read what each attribute means before a run of choice questions, those
definitions are shared context and go in the condition word-for-word: without them the screen's
values do not mean what they meant to respondents (`ora_stepup`: "14 days" of disruption is the
time "if you don't have antibiotics"). One narrating line of ours introduces them, in the style
of "Narrating what the respondent did". Keep only definitional text; leave out the lists of
levels, diagrams, and survey mechanics or signposts ("In each situation ...", "As described
before ...").
