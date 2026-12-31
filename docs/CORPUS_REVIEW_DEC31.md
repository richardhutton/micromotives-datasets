# Corpus review, 31 December 2026

Both build reviewers (scripts/review_build.py: instrument fidelity and response coding, Claude
Sonnet 5.6) run over the core dataset's recipes to use expiring API credit: about $50 by our
count, 136 recipes one at a time and the rest through the Batch API at half price. Results,
one file per recipe, are in data/catalog/corpus_review_dec31/ (the build-gate records in
build_reviews/ are untouched).

- Core recipes: 393. Reviewed: 333. PASS: 278. FAIL (a high or medium finding): 55.
- Not reviewable automatically: 60 (no instrument file found, or the instrument is over the
  400,000-character limit; most are Innovation Panel recipes, whose wave questionnaires are long).
- Not reviewed for any other reason: 0.

Order agreed with rich (31 Dec): refactor the codebase first with every recipe and built row
unchanged, then work through this list one study at a time (check against the raw files,
fix, rebuild, reviewers, verifier). "Likely real" and "likely reviewer noise" are a first
reading of the findings by the main session, not verdicts; noise is mostly the reviewer not
knowing our conventions (non-answers dropped, sequence signposting removed, standing rulings).

## Flagged (55)

- `35M5CV_sky` (not yet triaged; 1 finding(s), first medium contradiction in instrument fidelity): Conditions 3 and 4
- `9xw67_conjoint` (not yet triaged; 1 finding(s), first medium omission in instrument fidelity): All shown conditions, read with Outcomes 1 and 2
- `9xw67_vignette` (likely real; 3 finding(s), first high contradiction in instrument fidelity): Condition 3; the same phrase also appears in Conditions 1, 2, 4, 5, 6 and 7
- `IU11FD_press` (likely reviewer noise; 1 finding(s), first medium omission in instrument fidelity): Outcomes 1-8 (RecipPress choice questions)
- `IU11FD_protest` (likely reviewer noise; 1 finding(s), first medium omission in instrument fidelity): Outcomes 1–8 (RecipProtest)
- `IU11FD_vote` (likely reviewer noise; 1 finding(s), first medium omission in instrument fidelity): Outcomes 1-8 (RecipVote)
- `POMIFD` (likely real; 2 finding(s), first high contradiction in instrument fidelity): Condition 60 (Building a third runway at Heathrow, Metaphor / Metaphor)
- `RJTVG8` (likely real; 3 finding(s), first medium contradiction in instrument fidelity): Online voting platform value, e.g. conditions 1, 2, 4, 10, 13
- `UDFLIA_scenarios` (not yet triaged; 2 finding(s), first medium added_words in instrument fidelity): Outcome 1
- `VBWUVG_persecution` (not yet triaged; 1 finding(s), first medium contradiction in instrument fidelity): Outcome 4
- `a2nbf` (not yet triaged; 1 finding(s), first medium contradiction in instrument fidelity): OUTCOME 2
- `a42yg` (likely real; 4 finding(s), first high contradiction in instrument fidelity): Conditions 3 and 4, list of values
- `b87sm` (likely real; 2 finding(s), first medium omission in instrument fidelity): All conditions: scenario frame and intro, for respondents without a smartphone
- `d4zua` (likely real; 2 finding(s), first high omission in instrument fidelity): All 32 conditions (both genders, both hours arms, all performance levels), betwe
- `dh3nj` (likely real; 8 finding(s), first high contradiction in instrument fidelity): Outcome 1 (harm, water)
- `jxdu8` (not yet triaged; 3 finding(s), first medium omission in instrument fidelity): Outcomes 1-4 (punitive damages split, both questionnaire versions)
- `liverpool_arcoes_294` (likely real; 3 finding(s), first medium contradiction in instrument fidelity): Conditions 1–15, the 'Season:' line of the Summer option
- `manylabs1_gamblers_fallacy` (not yet triaged; 2 finding(s), first medium contradiction in instrument fidelity): Outcome 1, answer instruction
- `ora_stepup_adult` (likely real; 4 finding(s), first medium omission in instrument fidelity): Conditions 1-24, back-up prescription feature
- `ora_stepup_parent` (likely real; 3 finding(s), first medium omission in instrument fidelity): Conditions 1–12, back-up prescription feature description
- `osf_96awf` (likely real; 2 finding(s), first high contradiction in response coding): task 0 (intention), scale direction
- `osf_euw9d_study1` (likely real; 1 finding(s), first high contradiction in response coding): task 3 and task 4, withdrawal (maintenance) version, lines "1 token" and "2 toke
- `osf_euw9d_study2` (likely real; 1 finding(s), first high contradiction in response coding): task 5, withdrawal (maintenance) version, line "1 token" (conditions 2 and 3, ov
- `osf_g65qu_accuracy` (likely reviewer noise; 1 finding(s), first medium omission in instrument fidelity): Conditions 1-45, intro
- `osf_g65qu_share` (likely reviewer noise; 1 finding(s), first medium omission in instrument fidelity): SharingType intro in all 60 shown conditions (all three arms)
- `osf_huz4q_replication_before` (not yet triaged; 1 finding(s), first medium omission in response coding): tasks 0-10, scale instruction and recipe scale (no max_label)
- `osf_nwxtq_warning_label` (not yet triaged; 2 finding(s), first medium contradiction in instrument fidelity): Conditions 2, 5, 8, 11 (perception_first arms)
- `osf_p8ux4` (not yet triaged; 1 finding(s), first medium omission in response coding): Conditions for the Option 1 / Option 2 arm (30% default), factor descriptions, a
- `osf_stbeq_e2_accusatory` (not yet triaged; 1 finding(s), first medium omission in response coding): tasks 0-14 (all five items in the rich, agriculture and government arms)
- `osf_xj8mu_s1_dynamic_norm` (not yet triaged; 1 finding(s), first high omission in instrument fidelity): Condition 1 (norm: none)
- `osf_xj8mu_s2_dynamic_norm` (not yet triaged; 1 finding(s), first medium omission in instrument fidelity): Condition 1 (norm: none)
- `osf_z637m` (likely reviewer noise; 1 finding(s), first medium omission in instrument fidelity): All conditions shown (instructions before the 20 official trials, A.2.5)
- `py9q3_vignette1` (likely real; 4 finding(s), first high added_words in instrument fidelity): Conditions 1-8, introduction
- `researchbox166_study1c` (likely real; 1 finding(s), first medium contradiction in instrument fidelity): Outcome 1 (purchase question, payment arm)
- `researchbox196_s3` (likely reviewer noise; 1 finding(s), first medium omission in instrument fidelity): Conditions 1 and 2, after the opening sentence
- `researchbox2146_donation` (not yet triaged; 1 finding(s), first medium omission in instrument fidelity): Outcomes 1–19 (all rating items)
- `researchbox231_s1` (likely real; 1 finding(s), first medium added_words in instrument fidelity): Condition 2 (weekly), Monday, September 2 and Tuesday, September 3 balance block
- `researchbox231_study2` (likely real; 1 finding(s), first medium added_words in instrument fidelity): Condition 2 (weekly), Monday, September 2 and Tuesday, September 3 footers
- `researchbox3251_study3` (likely real; 2 finding(s), first medium omission in instrument fidelity): All 8 conditions (CONDITION 1–8)
- `researchbox402_study3` (not yet triaged; 1 finding(s), first medium added_words in instrument fidelity): Outcome 1 (Study 3, page 2 price forecast, all arms)
- `researchbox547_study4` (not yet triaged; 2 finding(s), first high omission in instrument fidelity): Conditions 3 and 4 (unhealthy kids' options), between the kids' menu line and th
- `researchbox783_study3` (not yet triaged; 1 finding(s), first medium contradiction in instrument fidelity): CONDITION 1 and OUTCOME 1
- `researchbox783_study6` (not yet triaged; 1 finding(s), first medium omission in response coding): Conditions for all four outcomes (tasks 0-3): the 4of16 × behind arm
- `researchbox783_supp2` (not yet triaged; 2 finding(s), first high contradiction in instrument fidelity): Conditions 1 and 2, restaurant list (and the end labels of Outcome 1)
- `researchbox809_w5` (not yet triaged; 2 finding(s), first medium contradiction in instrument fidelity): Conditions 1 and 3 (reputation: low)
- `reshare_aberdeen_prp_penalty` (not yet triaged; 3 finding(s), first medium omission in response coding): task 0 (stress), answer instruction
- `s6urt` (not yet triaged; 2 finding(s), first medium omission in instrument fidelity): Outcome 1 (Q4, red meat plans)
- `sd7cf` (not yet triaged; 5 finding(s), first high contradiction in instrument fidelity): Conditions 1, 5 and 9 (position: alone)
- `xk9ch_identity_threat` (not yet triaged; 1 finding(s), first medium omission in instrument fidelity): Conditions 1-4, after the score line
- `xk9ch_vignette1` (not yet triaged; 1 finding(s), first medium omission in instrument fidelity): Conditions 1-8, opening of the vignette introduction (before "We would like to k
- `z358z` (not yet triaged; 1 finding(s), first medium contradiction in instrument fidelity): Conditions 1-4, closing usual-care reminder, as paired with consent Outcomes 1-4
- `zenodo10641548` (not yet triaged; 1 finding(s), first medium omission in instrument fidelity): Outcome 1 (all 12 conditions)
- `zenodo19740275` (not yet triaged; 1 finding(s), first medium omission in instrument fidelity): Conditions 5, 6, 7 (day 1, after 'The day after tomorrow')
- `zenodo6572717` (not yet triaged; 25 finding(s), first high contradiction in instrument fidelity): Condition 1
- `zrwjp` (not yet triaged; 2 finding(s), first medium added_words in instrument fidelity): Conditions 1 and 2

## Not reviewable automatically (60)

`0EIQXL_conjoint`, `1V3H2N`, `3YCVOF`, `8LXNQK_proposals`, `8LXNQK_validation`, `9OOKLP_study1`, `9OOKLP_study2`, `EBSUNP_conjoint`, `IAKUQN_messages`, `LOGVPZ_brexit_satisfaction`, `LOGVPZ_risk_tolerance`, `PZB01G`, `QQM5MC`, `UM6KP5_io_cues`, `bf8p2`, `osf_64x73`, `osf_ct8ae_maxdiff`, `osf_hqnkr`, `osf_nwkp3_protest_story`, `researchbox3520_text`, `reshare_858260_w1`, `reshare_858260_w2`, `reshare_858804`, `t936a_time`, `ukds_6849_alcohol_w15`, `ukds_6849_automation_w14`, `ukds_6849_caring_activity_w17`, `ukds_6849_caring_existing_w17`, `ukds_6849_envtax_w7`, `ukds_6849_eq5d3l_w11`, `ukds_6849_eq5d5l_w11`, `ukds_6849_fertility_w4`, `ukds_6849_fertility_w5`, `ukds_6849_hmrc_consent_w11`, `ukds_6849_hmrc_consent_w11_web`, `ukds_6849_hmrc_consent_w15`, `ukds_6849_identity_w2`, `ukds_6849_immig_vignette_w11`, `ukds_6849_immigsdb_w8`, `ukds_6849_immigsdb_w9`, `ukds_6849_itemcount_w8`, `ukds_6849_itemcount_w9`, `ukds_6849_mpc_direct_w15`, `ukds_6849_mpc_twopart_w15`, `ukds_6849_national_identity_w15`, `ukds_6849_nrp_w10_contact`, `ukds_6849_nrp_w10_fh`, `ukds_6849_numeracy_env_w16`, `ukds_6849_numeracy_fin_w16`, `ukds_6849_polreasoning_w16`, `ukds_6849_satisfaction_w9`, `ukds_6849_sensor_consent_w17_ftf`, `ukds_6849_sensor_consent_w17_web`, `ukds_6849_twitter_consent_w15`, `ukds_6849_vig_ageing_w17`, `ukds_6849_vig_ageing_w9`, `ukds_6849_vig_flexstigma_w16`, `ukds_6849_vig_housework_w5`, `ukds_6849_vig_housework_w6`, `zenodo18547379_maxdiff`
