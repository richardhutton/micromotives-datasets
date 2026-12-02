# Voice dataset: spec

Written by rich, 2 December 2026.

## Purpose

Build one master persona → text dataset from two sources, to train a single voice model on how UK people talk and explain their views in their own words:

- **Spoken BNC2014**: everyday conversation, for how people sound.
- **British Election Study Internet Panel**: written answers to opinion questions, for how people explain a view.

One file, one schema, one training run.

## Inputs

**BNC2014**
- Spoken BNC2014 XML download, from corpora.lancs.ac.uk/bnc2014/signup.php. Each file is one conversation, with speaker IDs on every turn and a speaker metadata table (age, gender, region, social class, dialect).

**BES**
- `BES Combined Wave 1-25 open ended response data` (the "Strings" file): respondent id, wave, question id, verbatim text.
- `BES 2014-2023 Combined Internet Panel, waves 1-25` (the main file): respondent id, wave, demographics and attitudes.
- Both from britishelectionstudy.com after free registration, or UK Data Service study 8202.

## Step 1: Select text

**BNC2014**
- One row per speaker turn, or per run of consecutive turns by the same speaker.
- Drop turns under 8 words, and turns that are only backchannel ("yeah", "mm", "okay").
- Record the conversation's topic tag from the recording metadata where present.
- Keep the transcript as is, including fillers, false starts and dialect spellings. Strip the XML markup only.

**BES**
- Keep every open-ended question that asks for an opinion or reason. Start with "most important issue facing the country" (every wave) and the EU referendum "what matters most" question (wave 7). Log every other open-ended question found and flag it for review.
- Drop rows where the text is empty, under three words, "don't know", "none", or a single category word with no reasoning ("immigration", "the NHS"). Keep anything with a clause of reasoning.
- Keep the raw text. Do not correct spelling, grammar or punctuation.

## Step 2: Build the persona

One persona schema for both sources. Fields a source lacks stay blank. Never fill a blank in.

| Field | BNC2014 source | BES source (check codebook) | Notes |
|---|---|---|---|
| age | speaker age | age | Exact age where given; always add a 10-year band |
| age_band | derived | derived | 18-24, 25-34, … 65+ |
| gender | speaker gender | gender | |
| region | speaker region / dialect area | gor | Map both to one list of UK regions |
| class | speaker social class | ns_sec | Map both to one class scheme; record the original value too |
| education | blank | education / p_education | Highest qualification |
| income_band | blank | p_gross_household | Band, not amount |
| party | blank | partyId | At that wave |
| eu_ref_vote | blank | euRefVote | Where asked |
| work | blank | p_work_stat | |

For BES, join on respondent id and wave, so the persona is as the person was when they wrote.

## Step 3: Make the bland text

For every row, generate a plain version of the text with a model: same meaning, neutral standard English, no dialect, slang, filler or false starts. Store it in the row.

Example:
- text: "Cost of living. Everything's gone up and wages haven't, can't make ends meet on what I get."
- bland: "The cost of living. Prices have risen but wages have not, and I cannot cover my expenses on my income."

Rule for the blanding model: change the voice, keep every point. Add nothing, drop nothing.

## Step 4: Output rows

One JSON line per text, same schema for both sources:

```json
{"source":"bes","speaker_id":"...","wave":12,"register":"written",
 "context":"What is the single most important issue facing the country?",
 "persona":{"age":58,"age_band":"55-64","gender":"female","region":"Yorkshire and the Humber",
            "class":"routine","education":"GCSE or equivalent","income_band":"£20,000 to £24,999",
            "party":"Labour","eu_ref_vote":"leave","work":"retired"},
 "text":"Cost of living. Everything's gone up and wages haven't, can't make ends meet on what I get.",
 "bland":"The cost of living. Prices have risen but wages have not, and I cannot cover my expenses on my income."}
```

```json
{"source":"bnc","speaker_id":"S0192","wave":null,"register":"spoken",
 "context":"conversation about work",
 "persona":{"age":34,"age_band":"25-34","gender":"male","region":"North East","class":"intermediate",
            "education":null,"income_band":null,"party":null,"eu_ref_vote":null,"work":null},
 "text":"...","bland":"..."}
```

- `register` is `spoken` for BNC, `written` for BES.
- `context` is the question for BES and the topic tag for BNC (or `conversation` if none).

## Step 5: Balance and splits

- Cap each BNC speaker at 200 rows and each BES respondent at 15 rows, sampled at random, so no individual dominates.
- Sample so the two sources end up roughly equal by row count.
- Hold out 5% of speakers from each source, by person not by row, as the evaluation set. All of a held-out person's rows go to eval.
- Shuffle the training set.

## Step 6: Training examples

Each row produces two training examples. The prompt is masked out of the loss; the model is trained only on the target.

**Generate**
```
Prompt:  [persona line] / [register], [context] / Task: write
Target:  text
```

**Restyle**
```
Prompt:  [persona line] / [register], [context] / Task: restyle / Plain: [bland]
Target:  text
```

The persona line is built from the persona fields in a fixed order, skipping blanks, with one template used for every row and at inference.

## Step 7: Checks and report

- Rows in, rows dropped by each rule, rows out, per source.
- Persona distributions in the output against each source's full population.
- Text length (words) by source and, for BES, by wave.
- A sample of 20 text/bland pairs per source, for review of whether the bland version kept the meaning.
- 20 random training examples printed, 10 per task.

## Out of scope

- The BES issue categories; the model learns from the words.
- Any correction or cleaning of the original text beyond stripping markup.
