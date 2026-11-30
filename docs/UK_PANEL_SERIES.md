# A British panel grounded in surveys and experiments

A series in seven parts, started 30 November 2026. rich writes the prose; this skeleton holds
the facts, numbers and sources gathered so far, so every part starts from something checked.
Bullets under each heading are notes for writing, not finished text.

The training design for rich personas (thin persona against rich, the wave-timing rules, the
eval) is in `RICH_PERSONA_SPEC.md`. Part 7 points to it.

---

## Part 1. The starting point: Park's paper

Source: Park, Zou, Kamphorst et al., "AI Simulations Grounded in Rich Self-Reports Increase
Accuracy and Reduce Distortion" (Stanford, Northwestern, University of Washington, Google
DeepMind, Sciences Po). Local copy: `~/Documents/research-papers/ai-sims-agents.pdf`.

- **What they did.** 1,052 US adults; a two-hour voice interview by an AI interviewer, following
  the American Voices Project protocol; the General Social Survey (GSS) core, the 44-item Big
  Five, five economic games for real money, and five published experiments. The same people
  retook everything two weeks later.
- **What they simulated with.** Claude Opus 5.5, given one of: demographics (five attributes), a
  short self-written persona, survey answers, the interview, or survey plus interview. Also
  Qwen3.5-27B fine-tuned on the same inputs.
- **Results on the GSS** (main text pp. 6 to 7; appendix Table S5):

  | Given to the model | GSS accuracy |
  |---|---|
  | Demographics | 60.4% |
  | Persona | 59.7% |
  | Survey | 69.3% |
  | Interview | 69.4% |
  | Survey + interview | 72.8% |
  | Fine-tuned Qwen, survey + interview | 75.2% |
  | Fine-tuned Qwen, demographics only | 62.2% |
  | People's own answers two weeks later | 79.5% |

- **Big Five** (p. 9): survey r = 0.82, survey + interview r = 0.86, retest r = 0.95.
- **Distortions** (Table 1, p. 11): eight measures. Survey alone closed a median 40% of the gap
  to real people, survey + interview 53.5%, the fine-tuned model 69%. Effects inflated 8.2 times
  with demographics, 5.5 with survey, 4.9 with survey + interview.
- **Shorter is nearly as good** (p. 10): a random 20% of the interview scored 67.1%; a
  bullet-point summary 68.7%, against 69.4% for the full transcript.
- **What stayed unsolved** (pp. 11, 14): hyper-rationality in the economic games. No input moved
  the simulations closer to how people really played. Their suggested next step (p. 14): add
  observed behaviour to the self-reports.
- **How the profile goes into the prompt** (appendix section 3, "Simulation Architecture", and
  Fig. S4): tagged blocks, survey answers written as question and answer, the answers being
  predicted withheld (for the Big Five, the whole trait). Experiment stimuli and the person's
  earlier choices appended "at the end of the self-report data, in natural language".
- **Their open questions** (p. 14): English and the US only; other countries and cultures untested.
- **Cost** (p. 14; appendix section 1): $60 a person for the first wave, $30 for the second, a
  $0 to $10 games bonus.

## Part 2. Experiments as the way to the why

- **The problem.** Surveys give the what: who someone is and what they think. They don't show
  what would change their mind or their behaviour.
- **The usual answers, and their limits.** Interviews give the reasons people state.
  Behavioural data shows what people did, the effect without its cause. Simile's own data
  collection chart (survey, interview, behavioural data, customer data) has no row for
  experiments.
- **Experiments get at the why.** Change one thing at random and hold the rest still; the
  difference in responses is caused by that change. Cause and effect, not correlation.
- **Our experiments are the why for our people.** The Innovation Panel experiments were run on
  the same people the survey follows: for each person, their survey history (the what) and
  their response to controlled changes (the experiments).
- **From cause and effect to mechanism.** The experiment shows that a change mattered; the
  profile shows who it mattered for. Who reacts and who doesn't points to why. Other routes:
  varying the design, and measuring the steps in between.
- **A why for each person.** Where people saw several versions (the ageing vignettes: three per
  person), the effect shows within the person, not only across the group.
- **Link to Park.** His open problem is hyper-rationality; his suggested fix is observed
  behaviour (p. 14). Experiments are that behaviour, under controlled conditions.

## Part 3. The Innovation Panel

Source: UK Data Service SN 6849, *Understanding Society: Innovation Panel, Waves 1-17,
2008-2024* (15th edition, April 2026), deposited by ISER, University of Essex. Permission:
`ukds_permission_granted.md`.

- **What it is.** A household panel run alongside Understanding Society (the UK Household
  Longitudinal Study), which grew out of the British Household Panel Survey. ISER uses it to
  test new questions, methods and experiments. Not the BSA.
- **How it works.** Once a year, in person, online or by phone. One person answers a household
  section (about 10 minutes, user guide); every adult (16 and over) does their own interview;
  10 to 15 year olds a short youth questionnaire.
- **Size** (counted from the individual files, 30 Nov 2026):
  - 17 waves, 2008 to 2024
  - 1,756 to 3,061 people interviewed per wave (2,494 in wave 17)
  - 41,086 individual interviews; 8,078 different people
  - median 4 waves each; 1,400 people in 10 or more waves
- **What it asks.** Household and housing, background and identity, education, health and
  wellbeing, caring, partners and children, work, money and benefits, politics, plus each
  wave's experiments. Wave 17 summary: `innovation_panel_questions_w17.md`; every question:
  `innovation_panel_questions_w17_full.md`.
- **The experiments.** 38 built (recipes `recipes/ukds_6849_*.yaml`): 372,831 rows from 6,878
  people. Every one of the 6,878 is in the survey files. Median 7 experiments a person; 5,269 in
  3 or more; most 34. Topics include vignettes (ageing, housework, flexible working), tax and
  pricing, consent wording, numeracy and identity.
- **Linking.** Each person carries a one-way hash of their panel ID, made the same way in every
  build and in `scripts/build_profiles.py`. The raw ID is never stored.

### The experiments by topic

26 experiments in the User Guide, built as 38 (some split by question set or by mode). Numbers
are the User Guide's.

- **Work and the economy:** automation and jobs (9.30, w14); flexible working stigma (9.39,
  w16); spending a £500 or £2,500 windfall (9.34, w15); money now or later, and risk, with one
  in ten paid for real (9.13, w6 and w7)
- **Money and tax:** willingness to pay environmental taxes, ten wordings (9.14, w7); consent to
  link tax records (9.25, w11 and w15)
- **Immigration:** an applicant's right to remain, in the respondent's area or Glasgow (9.26,
  w11); hidden attitudes to migrants, by list count (9.16, w8 and w9)
- **Family and home:** dividing the housework (9.10, w5 and w6); fertility expectations (9.9, w4
  and w5); contact with parents and children (9.23, w10)
- **Ageing and health:** what ageing well means (9.18, w9 and w17); GHQ-12, ReQoL-10 and EQ-5D
  (9.24, w11; 9.31, w14); drinking (9.36, w15); caring (9.47, w17)
- **Identity:** British and national identity (9.38, w15); occupation or profession (9.4, w2);
  sexual identity, by list count (9.17, w8 and w9)
- **Environment:** green taxes (9.14); compound growth framed as sea-level rise (9.42, w16)
- **Privacy and data sharing:** tax records (9.25), Twitter data (9.33, w15), an in-home sensor
  (9.49, w17)
- **Numeracy:** compound growth as savings or sea level (9.42)
- **How questions are asked:** satisfaction layout (9.20, w9) and the order experiments above

Two kinds: experiments about people (what they think and do when something changes:
automation, tax, immigration, ageing, flexible working, windfalls, consent) and experiments
about measurement (does wording, order or layout change the answer). The first kind carries the
why; the second matters most for distortions.

### How the experiments sit against the life interview

The UK life interview (`melange/docs/profiles-and-training/uk-life-interview-design.md`) gives
the why people state, section by section. The experiments mostly add depth on the same ground,
as cause and effect, and extend into a few areas the interview never reaches.

| UK Voices section | Experiments on the same ground | What they add |
|---|---|---|
| 1. Life stories and trajectories | Fertility expectations; family contact and fertility history; occupation or profession | Depth: family plans and identity under different prompts |
| 2. Neighbourhood and belonging | Right to remain (own area or Glasgow); British and national identity; immigration by list count | Depth: belonging and attitudes to others, including views people may not say out loud |
| 3. Daily lives | Housework division; caring; flexible working stigma | Depth: what people judge fair at home and at work |
| 4. Money and finances | Windfall spending; money now or later and risk, for real stakes; environmental tax | Strong depth: the interview gives money 5 minutes; the experiments show money behaviour |
| 5. Health and wellbeing | Successful ageing; GHQ, ReQoL and EQ-5D; alcohol | Depth: what ageing well means, and wellbeing on standard measures |
| 6. Future and wider world | Automation and jobs; green taxes; sea-level framing | Depth: responses to a threatened future, which the interview asks about only in general |

Extension, ground the interview does not cover: privacy and data sharing, numeracy, sexual
identity measured indirectly, and how sensitive people's answers are to wording, order and
layout.

So in a profile the survey waves give the what, the interview (for people who sit one) gives the
why in their own words, and the experiments give the why as cause and effect. Money is the
clearest case: the thinnest part of the interview and the richest part of the experiments.

## Part 4. The profiles

- **Shape.** melange's `PersonRecord` (`melange/lib/interviews/record.ts`), person type 3:
  - facts at a glance, from the latest wave, each with its panel item, wave and wording
  - answers grouped by wave, then topic: question in the questionnaire's wording, answer as its
    label, wave, year
  - experiments: study, wave, what they were shown, the question, their answer
  - no scores (no BSA or BFI-2-S), no transcript
- **Following Park.** Question-and-answer blocks; the answer being predicted is withheld, with
  its whole topic where the topic would give it away.
- **Left out.** Interview admin, contact details, the proxy interview, don't-knows and
  refusals, unticked checklist boxes.
- **Where they go.** Built on the Mac, then bulk-loaded into melange by a script outside the
  web app (`melange/docs/profiles-and-training/uk-life-interview-design.md`, "Person
  profiles"). UKDS approved this use.
- **First step.** Build one profile and check it before building the rest.

## Part 5. A British panel of 1,062

- **Park's method** (main text p. 15; appendix section 1, Tables S1 and S3). A quota sample
  recruited by a survey firm from an opt-in online panel, with quotas on age, gender, region,
  race, Hispanic ethnicity, education and party, against the 2023 American Community Survey.
  Aim 1,000 completing both waves; 1,458 finished the first, 1,052 the second.
- **Ours.** Pick 1,062 from the 6,878 Innovation Panel people with experiments, matched to
  Census 2021, each chosen at most once, hardest-to-fill groups first.
- **Targets** (Census 2021, adults 18 and over, England and Wales; ONS census API, 30 Nov 2026):

  | Dimension | Category | Target | Of 1,062 |
  |---|---|---|---|
  | Age | 18–24 | 10.5% | 112 |
  | | 25–34 | 17.1% | 182 |
  | | 35–44 | 16.4% | 174 |
  | | 45–54 | 16.8% | 178 |
  | | 55–64 | 15.9% | 169 |
  | | 65+ | 23.4% | 249 |
  | Sex | Female | 51.6% | 548 |
  | | Male | 48.4% | 514 |
  | Region | South East | 15.5% | 165 |
  | | London | 14.6% | 155 |
  | | North West | 12.4% | 132 |
  | | East of England | 10.6% | 113 |
  | | West Midlands | 9.9% | 105 |
  | | South West | 9.8% | 104 |
  | | Yorkshire and the Humber | 9.2% | 98 |
  | | East Midlands | 8.2% | 87 |
  | | Wales | 5.3% | 56 |
  | | North East | 4.5% | 48 |
  | Ethnicity | White | 83.9% | 891 |
  | | Asian | 8.6% | 91 |
  | | Black | 3.7% | 39 |
  | | Other | 2.0% | 21 |
  | | Mixed | 1.9% | 20 |
  | Education | Degree or Level 4+ | 34.7% | 369 |
  | | Level 3 (A levels) | 17.3% | 184 |
  | | Level 2 (5+ GCSEs) | 12.3% | 131 |
  | | Level 1 and entry | 9.6% | 102 |
  | | Apprenticeship | 5.4% | 57 |
  | | Other qualifications | 2.8% | 30 |
  | | No qualifications | 17.9% | 190 |
  | Work | In employment | 58.5% | 621 |
  | | Unemployed | 3.3% | 35 |
  | | Economically inactive | 38.2% | 406 |
  | Marital status | Married or civil partnership | 45.9% | 487 |
  | | Never married | 36.1% | 383 |
  | | Divorced | 9.4% | 100 |
  | | Widowed | 6.3% | 67 |
  | | Separated | 2.3% | 24 |

- **Still to decide.** Party (the census doesn't ask; 2024 general election results are one
  source); Scotland (the panel covers it, these targets don't); the achieved column, filled in
  once the 1,062 are picked.
- The census service (`micromotives-service/docs/CENSUS.md`) fits the same census tables, joint
  as well as single, for its own pool.

## Part 6. What you can do with it

- Chat with any of the 1,062, or put an idea to the whole group.
- Run a new experiment on the panel.
- Check the panel against what the same people really did in the experiments they took part in.
  For that, these 1,062 stay out of the stage-2 training rows.
- **Next-wave prediction.** Give the model a person's waves up to year *t*; predict their answers
  in year *t*+1; score against what they said. Their own year-to-year consistency is the ceiling,
  as Park's two-week retest was. "Nothing changes" (last year's answer) is the baseline to beat;
  the people whose answers changed are the real test.

## Part 7. Research areas

1. Rich profiles from surveys: Park's survey-only condition, with British people.
2. Profiles over time: a timeline of waves, not a snapshot.
3. Next-wave prediction: the future, against real answers.
4. Experiments with rich personas: training the model on the panel experiments with each
   person's profile as the persona. Park's fine-tuning result says the gain comes from training
   on rich profiles, not only showing them at the end (75.2% against 62.2%). Design:
   `RICH_PERSONA_SPEC.md`.
5. Behaviour as part of the profile: a person's other experiment answers describe them.
6. Distortions: Park's eight measures, scored on all of the above.
7. US to UK: train on the SocSci210 rebuild, test on British people.
