# Innovation Panel, wave 17: every question, by topic

Source: UK Data Service SN 6849, *Understanding Society: Innovation Panel, Waves 1-17, 2008-2024* (15th edition, April 2026), deposited by ISER, University of Essex. Taken from the wave 17 adult questionnaire (computer-assisted interview). Question wording is word-for-word from the questionnaire; `{...}` marks text the interview program fills in. The youth paper questionnaire (ages 10 to 15) is not included.

1691 questions in 65 modules.

## Contents

- Household and housing (153 questions)
- Background and identity (142 questions)
- Education (66 questions)
- Young adults (57 questions)
- Health and wellbeing (74 questions)
- Caring for others (32 questions)
- Partners, children and parenting (432 questions)
- Work (220 questions)
- Money and benefits (59 questions)
- Politics and elections (13 questions)
- This wave's special modules (49 questions)
- Interview admin (321 questions)
- Proxy interview (answered about someone else) (73 questions)

## Household and housing

### Module: household (153 questions)

- **HLIENG** (Interview conducted in English)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Yes Yes · 2 No
- **HLITRANS** (Translated language)
  This year it is possible to do your Understanding Society interview in the following languages. Would you like to do your interview in one of these languages? Delete
  *Answers:* 0 English English · 9 Welsh
- **HLITRANSCONF** (Confirm translated language;)
  You have selected that you wish to do your Understanding Society survey in {chosen translated language} . If this is correct, please click to continue. If you wish to change your language, please go back and do so.
  *Answers:* 1 Continue Continue
- **HLIWHO** (Who translated?)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Verian/Natcen Accredited Bilingual Interviewer · 2 Agency Translator · 3 Someone else
- **INTHHOLD** (Intro household interview)
  This interview is completely voluntary, if we should come to any question that you don't want to answer, just let me know and we'll go on to the next question.
  *Answers:* 1 Continue Continue
- **IVH** (PNO of person answering HH questions)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 Non-household member · 1 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 1} · 2 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 2} · 3 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 3} · 4 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 4} · 5 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 5} · 6 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 6} · 7 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 7} · 8 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 8} · 9 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno =9} · 10 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = Person number 10 10} · 11 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = Person number 11 11} · 12 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = Person number 12 12} · 13 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = Person number 13 13} · 14 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = Person number 14 14} · 15 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = Person number 15 15} · 16 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = Person number 16 16}
- **HHENDTIMEA** (First end time household interview)
  (No question wording: the interviewer enters it or the program computes it.)
- **HSROOMCHK** (House room check)
  When we interviewed you on [ff_Idate] , you said you had [ff_HsBeds] bedroom(s), excluding any you may sublet and [ff_HsRooms] other rooms, excluding kitchens and bathrooms. Is that still the case?
  *Answers:* 1 Yes Yes · 2 No
- **HSBEDS** (Number of bedrooms)
  I would like to ask you a few questions about your household's accommodation. {if (HHGRID.OrigAdd = 2) | (ff_HsBeds = DK|REF|MIS) | (ff_HsRooms = DK|REF|MIS)} How many bedrooms are there here excluding any bedrooms you may let or sublet? Interviewer IF BEDSIT OR STUDIO FLAT/APARTMENT, CODE 0 AT HSBEDS AND 1 AT HSROOMS Instruction: Help: Exclude any rooms currently or usually sublet to persons outside the household but include any rooms solely occupied by lodgers within households. You should already know if lodgers are present, if necessary check 'Does this include the rooms occupied by....?'. Exclude conservatories.
- **HSROOMS** (Number of other rooms in accommodation)
  And how many other rooms do you have in your accommodation, excluding kitchens and bathrooms? Interviewer 'OTHER ROOMS' ARE LIVING ROOMS, DINING ROOMS, STUDIES AND PLAYROOMS, BUT NOT Instruction: CONSERVATORIES UNLESS USED AS A LIVING ROOM ALL YEAR ROUND Help: Exclude any rooms currently or usually sublet to persons outside the household but include any rooms solely occupied by lodgers within households. You should already know if lodgers are present, if necessary check 'Does this include the rooms occupied by....?'. Exclude conservatories.
- **HSOWNDCHK** (Housing tenure check)
  And is this accommodation still [ff_HsOwnd] ? Interviewer IF MORTGAGE PAID OFF SINCE LAST INTERVIEW, ANSWER NO HERE Instruction:
  *Answers:* 1 Yes Yes · 2 No
- **HSOWND** (House owned or rented)
  Does your household own this accommodation outright, is it being bought with a mortgage, is it rented or does it come rent-free?
  *Answers:* 1 Owned outright · 2 Owned/being bought on mortgage · 3 Shared ownership (part-owned part- rented) · 4 Rented · 5 Rent free · 97 Other Help: bought. The occupier may never become the sole owner of the property but will receive a cash sum on leaving the scheme. Where accommodation is owned or part-owned by ex-spouse or separated spouse treat as 'owned' (code 1). Do not count as rent-free cases where a rent would normally be paid but the whole amount is rebated (or paid direct to the landlord by the DWP through benefit payments). Code people who live in rent free accommodation owned by relatives as 'rent free'. If rent is paid for them by a relative or charity this should be recorded as a regular receipt in the finance grids.
- **HSOWR1** (PNO of person(s) owning accommodation)
  In whose name is this (house/flat/room) owned? Interviewer IF OWNER IS NOT IN THE HOUSEHOLD CODE NON-HOUSEHOLD MEMBER Instruction: CODE ALL THAT APPLY
  *Answers:* 0 Non-household member · 1 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 1] · 2 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 2] · 3 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 3] · 4 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 4] · 5 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 5] · 6 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 6] · 7 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 7] · 8 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 8] · 9 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 9] · 10 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 10] · 11 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 11] · 12 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 12] · 13 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 13] · 14 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 14] · 15 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 15] · 16 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 16] Help:
- **HSVAL** (Value of property: home owners)
  About how much would you expect to get for your home if you sold it today? Interviewer IF RANGE GIVEN WRITE IN LOWEST FIGURE Instruction: WRITE IN AMOUNT IN £
- **MGYNOT** (How home came to be owned outright)
  How did you come to own this property outright? Have you... Interviewer READ OUT Instruction:
  *Answers:* 1 Bought it for cash · 2 Paid off a mortgage or loan · 3 Inherited or been given all or a share of the property · 4 Or something else?
- **HSYRBUY** (Year became owner: home owners)
  In what year did you buy or first become the owner of this property? Help: Accept estimate if exact year not known. If accommodation was previously rented by household members who then purchased as sitting tenants record year bought outright or first started paying mortgage.
- **HELPBUY** (Help with buying property)
  Many people get help from friends and family in raising the money to buy a property. Which, if any, of the following types of assistance from friends or family did you get to help you finance the purchase of this property? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Financial gift or loan · 2 Inheritance · 3 Help getting a mortgage (e.g. co-signing or mortgage guarantor, family linked mortgage) · 97 Other financial help · 96 None of the above Help: conveyancing costs, surveyor and valuation fees, mortgage fees, etc. Please exclude any help related to moving expenses, e.g. removal costs.
- **HELPBUYO** (Help with buying other property: Other)
  What other financial help was that? Interviewer WRITE IN Instruction:
- **HELPBUYWHO** (Provider of help with buying property)
  From whom did you receive this assistance? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Spouse or partner (including ex- partner) · 2 Parent / parent-in-law · 3 Grandparent(s) · 4 Great-grandparent(s) · 5 Uncle / aunt · 6 Great uncle / great aunt · 7 Brother / sister · 8 Son / daughter · 9 Other relative · 10 Non-relative(s)
- **HSCOST** (Original purchase price of property)
  How much did you pay for the property? Interviewer IF PAID NOTHING/INHERITED CODE 0 Instruction: WRITE IN AMOUNT IN £ Page 156 of 1038 Help: We need here the total purchase price of the property including any payment for the land, fixtures and fittings, garages etc. If respondent purchased with others, record total cost rather than respondent's share.
- **HSYR04** (Year mortgage began)
  In what year did you first start paying a mortgage on this house/flat?
- **MGOLD** (Amount borrowed at purchase: mortgagee)
  How much did you borrow originally when you bought the property or took out your mortgage, that is excluding any later additions to the mortgage? Interviewer ENTER TO NEAREST £ Instruction:
- **MGLIFE** (Years left to pay: mortgage)
  How many years has the mortgage still to run?
- **MGEXTRA** (Taken out additional mortgage on home)
  Have you taken out any additional mortgage or loan on this house/flat since [ff_Idate] {if HHGRID.OrigAdd = 1} / becoming the owner of the property {if HHGRID.OrigAdd = 2} ?
  *Answers:* 1 Yes Yes · 2 No
- **MGNEW** (Amount of additional mortgage on home)
  How much in total is this additional mortgage or loan? Interviewer ENTER TO NEAREST £ Instruction:
- **MGXTY** (What extra loan was used for)
  What was this additional mortgage, loan or drawdown used for? Interviewer READ OUT AND CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Home extension · 2 Home improvements or repairs · 3 Car purchases · 4 Other consumer goods · 5 Emergencies, loss of income or subsistence goods · 6 Consolidation · 97 Other
- **MGNUM** (number of mortgages)
  How many mortgages or loans do you currently have outstanding on this property (including any additional mortgages or loans you may have taken out)? Interviewer ENTER NUMBER Instruction:
- **MGTYPE** (Type of mortgage)
  Is your first/next {if MGNUM > 1} mortgage or loan ... Interviewer READ OUT Instruction:
  *Answers:* 1 A repayment mortgage or loan · 2 An endowment mortgage · 3 Part repayment and part endowment · 4 Interest only · 5 Part interest only and part repayment · 6 Flexible mortgage · 97 Or some other type of mortgage or loan Help: Do not count as endowment policies mortgages with a 'mortgage protection policy' which is life insurance only. A repayment mortgage is a straightforward loan where the borrower(s) repay capital and interest together.
- **MGINTPD** (Pays interest on mortgage)
  Do you pay interest on your {if MGNUM = 1} / this {if MGNUM > 1} mortgage or loan?
  *Answers:* 1 Yes Yes · 2 No
- **MGINTTYPE** (Type of mortgage interest)
  What type of interest rate is being paid on the {if MgNum = 1} / this first/next {if MgNum > 1} mortgage or loan? Interviewer READ OUT Instruction:
  *Answers:* 1 Fixed · 2 Capped · 3 Discounted · 4 Base rate tracker Base rate tracker · 5 Variable · 97 Other
- **MGINTTYPEO** (Type of mortgage interest:other)
  What other type of interest rate is that? Interviewer WRITE IN OTHER MORTGAGE INTEREST TYPE Instruction:
- **MGINTRATE** (Mortgage interest rate)
  What is the interest rate on your {if MGNUM = 1 / this first/next {if MGNUM > 1} mortgage or loan at present? Interviewer WRITE IN PERCENTAGE Instruction:
- **HSTOTMG** (Total amount secured against property)
  Could I just check, approximately how much is the total amount secured against this property, including your mortgage and any other loans secured on the property? If possible, please check your annual mortgage statement for each loan or mortgage secured on the property. Interviewer WRITE AMOUNT IN £ Instruction: Help: The total amount secured is the sum of all current outstanding balances of any mortgages or loans borrowed against the property.
- **XPMG** (Last total monthly mortgage payment)
  How much was your last total monthly instalment on all mortgages or loans for this property? Interviewer ENTER TOTAL MORTGAGE PAYMENT FOR ALL MORTGAGES INCLUDING EXISTING AND NEW Instruction: MORTGAGES. INCLUDE LIFE INSURANCE PAYMENTS IF PAID WITH MORTGAGE. IF ENDOWMENT MORTGAGE, INCLUDE BOTH PREMIUMS AND INTEREST. IF DON'T KNOW, PROBE FOR APPROXIMATE AMOUNT. WRITE IN AMOUNT IN £
- **HSJB** (Accommodation with present job: renter)
  Does the accommodation go with the present job of anyone in the household?
  *Answers:* 1 Yes Yes · 2 No
- **RENTP** (Who rents accommodation)
  In whose name is this (house/flat/room) rented?
  *Answers:* 0 Non-household member · 1 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 1] · 2 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 2] · 3 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 3] · 4 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 4] · 5 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 5] · 6 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 6] · 7 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 7] · 8 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 8] · 9 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 9] · 10 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 10] · 11 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 11] · 12 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 12] · 13 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 13] · 14 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 14] · 15 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 15] · 16 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 16] Help: tenancy in the names of all members of the household, or if it is just one or two person's names, with the others paying their share of the rent to the legal tenants. If rent-free, give number of individuals responsible for the rent-free occupancy by virtue of job or family position.
- **RENTLL** (Landlord of rented accommodation)
  Who is the accommodation rented from or provided by?
  *Answers:* 1 [Local Authority/Council] {if region = England/Scotland/Wales} / [Northern Ireland Housing Executive] {if region = Northern Ireland} · 2 New Town Commission or Corporation · 3 Property Company · 4 [Scottish Homes/Communities Scotland/ Scottish Special Housing Association] {if region = Scotland} · 5 Other Housing association, cooperation or charitable trust · 6 Employer (ORGANISATION) · 7 Other organisation · 8 Relative · 9 Employer (INDIVIDUAL) · 10 Other individual Help: "Employer (ORGANISATION)" or "Employer (INDIVIDUAL)" as appropriate. People in tied accommodation whose employer is a Local Authority or New Town should also be coded "Employer (ORGANISATION)"
- **RENT** (Net amount of last rent payment)
  How much was the last rent payment, including any services or water charges but after any rebates? Interviewer IF 100% RENT REBATE CODE 0 Instruction: IF DON'T KNOW, PROBE FOR APPROXIMATE AMOUNT WRITE IN AMOUNT IN £ Help: If normal amount paid includes payment for hot water or heating, try to get the amount paid forent only. Where it is not possible to get a separate rent amount, record whole amount paid and code extra items included at RentInc.
- **RENTWC** (Weeks covered by last rental payment)
  What period did this cover?
  *Answers:* 1 One week · 2 Two weeks · 3 Three weeks · 4 Four weeks · 5 Calendar month · 7 Two calendar months · 8 Eight times a year · 9 Nine times a year · 10 Ten times a year · 13 Three months/13 weeks · 26 Six months/26 weeks · 52 One year/12 months/52 weeks · 90 Less than one week · 95 One off/lump sum · 96 None of these
- **RENTINC** (Rent includes payment for selected items)
  Did your last rent include any payments for any of the following things? Interviewer READ OUT AND CODE ALL THAT APPLY Instruction:
  *Answers:* 1 [Water and/or sewerage charges {If REGION = GB}] · 2 Heating or lighting or hot water · 3 [Council Tax {If REGION = GB}] / [Rates {if REGION = NI}] · 96 None of these
- **RENTHB** (Receives rent rebate or rent allowance)
  Was any Housing Benefit such as a rent rebate or rent allowance deducted from the last rent payment?
  *Answers:* 1 Yes Yes · 2 No Help: accommodation they will receive a rent rebate i.e. pay a reduced rent. But if the respondent is renting privately then a rent allowance will be paid either directly to the recipient or to the recipient's landlord.
- **RENTG** (Gross rent including Housing Benefit)
  So what would the last rent payment have been if Housing Benefit had not been deducted from it? Interviewer IF DON'T KNOW, PROBE FOR APPROXIMATE AMOUNT Instruction: WRITE IN AMOUNT IN £
- **RENTGWC** (Weeks covered by gross rent)
  What period would that cover?
  *Answers:* 1 One week · 2 Two weeks · 3 Three weeks · 4 Four weeks · 5 Calendar month · 7 Two calendar months · 8 Eight times a year · 9 Nine times a year · 10 Ten times a year · 13 Three months/13 weeks · 26 Six months/26 weeks · 52 One year/12 months/52 weeks · 90 Less than one week · 95 One off/lump sum · 96 None of these
- **HLIVED** (Resident for last 12 months)
  Have you lived at this address since before [DAY] [MONTH] [YEAR - 1] ?
  *Answers:* 1 Yes Yes · 2 No
- **HMOVEDD** (Date of move: day)
  On what date did you move to this address? Interviewer ENTER DAY Instruction:
- **HMOVEDM** (Date of move: month)
  Month
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **HMOVEDY** (Date of move: year)
  Year
- **FUELHAVE** (Types of fuel in accommodation)
  Which of the following types of domestic fuel do you have in your accommodation? Interviewer READ OUT AND CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Electricity · 2 Gas, including Calor Gas · 3 Oil · 4 Other fuel, including solid fuel · 96 Or none of these? Help:
- **FUELDUEL** (Separate or combined gas and electricity bill)
  Do you pay your gas and electric as one bill or separately?
  *Answers:* 1 One bill · 2 Separately Separately
- **XPDUELY**
  In the last year, since 1st [interview month] [interview year - 1] , how much has your household spent on gas and electricity combined? Interviewer ENTER 0 IF NOTHING SPENT Instruction: WRITE IN AMOUNT IN £ Help: If respondent(s) have moved home and have different sources of fuel in their current residence as compared to their prior residence, then please enter the amount spent in their current residence.
- **DUELPAY**
  How do you pay for your gas and electricity?
  *Answers:* 1 A fixed amount each month by standing order · 2 A monthly bill (by direct debit or other means) · 3 A quarterly bill (by direct debit or other means) · 9 An annual bill (by direct debit or other means) · 4 A pre-payment (key/card or token) meter · 5 It's included in the rent · 6 Frequent cash payments (i.e more frequent than once a month) · 7 Fuel Direct scheme or direct from benefits · 8 Staywarm scheme · 97 Other Help: You tell your bank or building society to let an organisation take money from your account. The organisation can collect however much you owe them and so often vary from time to time. Sometimes fuel or electricity companies will agree with you to take a fixed amount regularly by direct debit though they are free to alter this amount. You will be notified in advance how much will be taken from your account. Standing orders give the bank an instruction to pay an exact amount to another account regularly. You determine the amount regularly paid.
- **XPELECY** (Amount spent on electricity)
  In the last year, since 1st [interview month] [interview year - 1] , how much has your household spent on electricity? Enter '0' if nothing spent. {if WEB} Interviewer ENTER 0 IF NOTHING SPENT Instruction: WRITE IN AMOUNT IN £ Help: If respondent(s) have moved home and have different sources of fuel in their current residence as compared to their prior residence, then please enter the amount spent in their current residence.
- **ELECPAY** (Method of payment for electricity)
  How do you pay for your electricity?
  *Answers:* 1 A fixed amount each month by standing order A fixed amount each month by standing order · 2 A monthly bill (by direct debit or other means) · 3 A quarterly bill (by direct debit or other means) · 9 An annual bill (by direct debit or other means) An annual bill (by direct debit or other means) · 4 A pre-payment (key/card or token) meter · 5 It's included in the rent · 6 Frequent cash payments (i.e more frequent than once a month) · 7 Fuel Direct scheme or direct from benefits · 8 Staywarm scheme · 97 Other Help: tell your bank or building society to let an organisation take money from your account. The organisation can collect however much you owe them and so often vary from time to time. Sometimes fuel or electricity companies will agree with you to take a fixed amount regularly by direct debit though they are free to alter this amount. You will be notified in advance how much will be taken from your account. Standing orders give the bank an instruction to pay an exact amount to another account regularly. You determine the amount regularly paid.
- **XPGASY** (Amount spent on gas)
  In the last year, since 1st [interview month] [interview year - 1] , how much has your household spent on gas, including Calor Gas? Enter '0' if nothing spent. {if WEB} Interviewer ENTER 0 IF NOTHING SPENT Instruction: WRITE IN AMOUNT IN £ Help: If respondent(s) have moved home and have different sources of fuel in their current residence as compared to their prior residence, then please enter the amount spent in their current residence.
- **GASPAY** (Method of payment for gas)
  How do you pay for your gas?
  *Answers:* 1 A fixed amount each month by standing order A fixed amount each month by standing order · 2 A monthly bill (by direct debit or other means) · 3 A quarterly bill (by direct debit or other means) · 9 An annual bill (by direct debit or other means) An annual bill (by direct debit or other means) · 4 A pre-payment (key/card or token) meter · 5 It's included in the rent · 6 Frequent cash payments (i.e more frequent than once a month) · 7 Fuel Direct scheme or direct from benefits · 8 Staywarm scheme · 97 Other Help: tell your bank or building society to let an organisation take money from your account. The organisation can collect however much you owe them and so often vary from time to time. Sometimes fuel or electricity companies will agree with you to take a fixed amount regularly by direct debit though they are free to alter this amount. You will be notified in advance how much will be taken from your account. Standing orders give the bank an instruction to pay an exact amount to another account regularly. You determine the amount regularly paid.
- **XPOILY** (Amount spent on oil)
  In the last year, since 1st [interview month] [interview year - 1] , how much has your household spent on oil? Enter '0' if nothing spent. {If WEB} Interviewer ENTER 0 IF NOTHING SPENT. Instruction: WRITE IN AMOUNT IN £ Help: If respondent(s) have moved home and have different sources of fuel in their current residence as compared to their prior residence, then please enter the amount spent in their current residence.
- **XPSFLY** (Amount spent on other fuel)
  In the last year, since 1st [interview month] [interview year - 1] , how much has your household spent on other fuel, including solid fuel? Enter '0' if nothing spent. {If WEB} Interviewer ENTER 0 IF NOTHING SPENT Instruction: WRITE IN AMOUNT IN £ Help: If respondent(s) have moved home and have different sources of fuel in their current residence as compared to their prior residence, then please enter the amount spent in their current residence.
- **HEAT** (Household heating)
  What types of heating does your (part of the) accommodation have? By central heating we mean a central system that generates heat for multiple rooms. Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Gas central heating · 2 Heat pump · 3 Electric central heating (excluding heat pump) · 4 Electric storage heaters · 5 Electric radiators (other than storage heaters) · 6 Oil central heating · 7 Biomass boiler · 8 District or community heating · 9 Fireplace or wood burner · 10 Portable electric heater(s) · 11 Other central heating · 12 Other standalone heating for rooms Help: only one room, treat it as centrally heated if the heating comes from a source that heats any other rooms or areas in the house/block.
- **HEATCONT** (Heating controls)
  Thinking about the main source of heating in your home, which of the following controls does it have? Interviewer READ OUT Instruction: CODE ALL THAT APPLY
  *Answers:* 1 A timer · 2 A temperature setting · 3 A 'smart' device including an app on a smartphone · 4 The heating can only be controlled manually by a switch · 96 None of these
- **HWTAPS** (Hot water taps)
  What is the main way in which water from your hot water taps is heated? Interviewer READ OUT Instruction: CODE ONE ONLY
  *Answers:* 1 Gas boiler · 2 Heat pump · 3 Electric heater (excluding heat pump) · 4 Solar water heating · 97 Other · 5 Not applicable Help:
- **HWSHOWER** (Hot water shower)
  And what is the main way in which water from your shower, if you have one, is heated? Interviewer READ OUT Instruction: CODE ONE ONLY
  *Answers:* 1 Gas boiler · 2 Heat pump · 3 Electric heater (excluding heat pump) · 4 Solar water heating · 97 Other · 5 Not applicable Help:
- **WARMROOM** (Living room warm in winter)
  For the next question please just answer yes or no. During the cold winter weather, can you normally keep comfortably warm in your living room? Interviewer CODE "CAN'T AFFORD IT" AS 'NO' Instruction:
  *Answers:* 1 Yes Yes · 2 No
- **FUELEFFORT** (Effort to reduce energy use)
  How much effort, if any, would you say your household makes to limit or reduce the amount of gas or electricity used? Interviewer READ OUT Instruction:
  *Answers:* 1 A great deal of effort · 2 Some effort · 3 A little effort · 4 No effort at all
- **METEROWN** (Household energy meters)
  Do the energy meters (gas/electricity) cover only your accommodation, or are they shared with other households?
  *Answers:* 1 Meter(s) cover respondent's accommodation only · 2 Meter(s) shared with neighbours
- **SMETINTRO** (Intro smart meter data linkage)
  There is a lot of interest in how we use gas and electricity – and how much it is costing us. Researchers want to see how much energy we use, and how the type of housing we have affects what we use. Other researchers are interested in how changes in energy prices affect how much we use, and whether they impact the cost of living.
  *Answers:* 1 Continue Continue
- **SMETCONSLINK1**
  We would like to add information on whether your home has a “smart meter”, and how much energy you use, to the answers you have given in this study. If you agree: - We will send your name and address to researchers at University College London (UCL) and they will check whether a smart meter has been fitted at your address and registered on the national smart meter system. The researchers at UCL are accredited under the Smart Energy Code which governs access to smart meter data in Great Britain. We will also send UCL the date you moved into your home, to ensure they do not collect data from before you lived there. {if HLIVED = 2} - Your name will only be used as a record of consent so that your smart meter data can be collected. We will not send UCL any other information about who lives at your address, or any of your answers to this study. - We will add the information of whether your home has a smart meter to the answers you have given in this study. - If there is a smart meter at your address, UCL will securely access the following data remotely from your smart meter(s): - Half-hourly electricity and gas (if available) consumption readings (and any historic readings dating back to the time you moved into your home up to a maximum of 12 months) {if HLIVED = 2} up to 12 months) {if HLIVED = 1} . - Information about your energy tariff. - Information about what devices are connected to your smart meter(s), such as an in-home display. - Any smart meter data UCL is able to access will be passed back to Understanding Society and connected to the answers you have given in this study. - We will make the combined anonymous data available for academic and policy research purposes only. - Access to the data will be restricted and controlled, to make sure that researchers use the information responsibly and safely. - This will not affect your energy bills or the way you deal with your energy supplier in any way. Please read this leaflet on “Smart Meter Data Linkage” for further information. Do you give permission for us to pass your name and address and the date that you moved in {if HLIVED = 2} to UCL to get information about whether your home has a smart meter and if so to get information from it? Interviewer PLEASE HAND LEAFLET SMART METER DATA LINKAGE TO RESPONDENT AND ALLOW Instruction: RESPONDENT TIME TO READ IT AND ASK QUESTIONS.
  *Answers:* 1 Yes Yes · 2 No
- **SMETCONSLINK2**
  We would like to add information on whether your home has a “smart meter”, and how much energy you use, to the answers you have given in this study. If you agree, we will send your name and address to researchers at University College London (UCL) and they will check whether a smart meter has been fitted at your address and registered on the national smart meter system. The researchers at UCL are accredited under the Smart Energy Code which governs access to smart meter data in Great Britain. We will also send UCL the date you moved into your home, to ensure they do not collect data from before you lived there. {if HLIVED = 2} Your name will only be used as a record of consent so that your smart meter data can be collected. We will NOT send UCL any other information about who lives at your address, or any of your answers to this study. We will add the information of whether your home has a smart meter to the answers you have given in this study. If there is a smart meter at your address, UCL will securely access the following data remotely from your smart meter(s): Half-hourly electricity and gas (if available) consumption readings (and any historic readings dating back to the time you moved into your home up to a maximum of 12 months). {if HLIVED = 2} up to 12 months). {if HLIVED = 1}; Information about your energy tariff; Information about what devices are connected to your smart meter(s), such as an in-home display. Any smart meter data UCL is able to access will be passed back to Understanding Society and connected to the answers you have given in this study. We will make the combined anonymous data available for academic and policy research purposes only. Access to the data will be restricted and controlled, to make sure that researchers use the information responsibly and safely. This will not affect your energy bills or the way you deal with your energy supplier in any way. Please read this leaflet on “Smart Meter Data Linkage” for further information. Do you give permission for us to pass your name and address and the date you moved in {if HLIVED = 2} to UCL to get information about whether your home has a smart meter and if so to get information from it? Interviewer PLEASE HAND LEAFLET SMART METER DATA LINKAGE TO RESPONDENT AND ALLOW Instruction: RESPONDENT TIME TO READ IT AND ASK QUESTIONS.
  *Answers:* 1 Yes Yes · 2 No
- **SMETCONSLINK3**
  We would like to add information on whether your home has a “smart meter”, and how much energy you use, to the answers you have given in this study. If you agree: - We will send your name and address to researchers at University College London (UCL) and they will check whether a smart meter has been fitted at your address and registered on the national smart meter system. We will also send UCL the date you moved into your home, to ensure they do not collect data from before you lived there. {if HLIVED = 2} - If there is a smart meter at your address, UCL will securely access the following data remotely from your smart meter(s): - Half-hourly electricity and gas (if available) consumption readings (and any historic readings dating back to the time you moved into your home up to a maximum of 12 months). {if HLIVED = 2} up to 12 months). {if HLIVED = 1} - Information about your energy tariff. - Information about what devices are connected to your smart meter(s), such as an in-home display. - Information on whether your home has a smart meter and any smart meter data UCL is able to access will be passed back to Understanding Society and connected to the answers you have given in this study. Please read this leaflet on “Smart Meter Data Linkage” for further information. Do you give permission for us to pass your name and address and the date you moved in {if HLIVED = 2} to UCL to get information about whether your home has a smart meter and if so to get information from it? Interviewer PLEASE HAND LEAFLET SMART METER DATA LINKAGE TO RESPONDENT AND ALLOW Instruction: RESPONDENT TIME TO READ IT AND ASK QUESTIONS.
  *Answers:* 1 Yes Yes · 2 No Help: smart meter data in Great Britain. Your name will only be used as a record of consent so that your smart meter data can be collected. We will not send UCL any other information about who lives at your address, or any of your answers to this study. We will make the combined anonymous data available for academic and policy research purposes only. Access to the data will be restricted and controlled, to make sure that researchers use the information responsibly and safely. This will not affect your energy bills or the way you deal with your energy supplier in any way.
- **SMETCONS** (Consent to check for smart meter)
  Thank you for telling us that you do not want us to access your smart meter data. It would still be helpful for researchers to know which households have a smart meter, even if we cannot access the data from the meters. Do you give permission for us to pass your address to UCL, with the sole purpose of checking whether your address has a smart meter installed? No information from the meter will be collected.
  *Answers:* 1 Yes Yes · 2 No
- **ENVSENSINTRO** (Intro indoor environment sensor)
  We know the conditions in our homes can be different according to where we live, even in different homes in the same street. The air can contain different levels of certain gases (such as carbon dioxide) and microscopic particles. These variations in air quality, as well as things like air temperature, humidity, noise levels and light levels, may affect our physical health, and how we feel – and might affect different people in different ways.
  *Answers:* 1 Continue Continue
- **ENVSENSCONS1**
  To understand how conditions inside people’s homes vary, we would like to invite some households to place a sensor in their home for a period of time. The sensor will record things about indoor conditions such as air temperature, humidity, noise levels (but not actual sounds), light levels, and the presence of certain gases and microscopic particles in the air. Information collected by these sensors would be linked to the answers you have given in this study. The sensor will be in your home for up to 6 months {if ff_esensdurw17 = 1} up to 12 months {if ff_esensdurw17 = 2} up to a year {if ff_esensdurw17 = 3} up to 24 months {if ff_esensdurw17 = 4} up to 2 years {if ff_esensdurw17 = 5}, and the team will contact you to arrange its return when it is time to do so. A personalised report giving a summary comparing the conditions in your home to the average home will be sent to you once we have analysed the data. {if ff_esensfbw17 = 1} Once you have returned the sensor, you will receive £20 as a thank you. If you agree: - We will send your name, address, telephone number, and – if you have provided it – email address to researchers at the University of Glasgow, who are partnering with Understanding Society to collect these data using sensors. - The University of Glasgow researchers will send you a sensor with simple instructions on how to use it. - The sensor will just need to be plugged in and left in a room until it is time to return it. You will not need to do anything with it until it is time to send it back. - When it is time to return the sensor, the University of Glasgow will contact you to arrange returning it via a courier service that they will pay for. - You will be asked to complete a short questionnaire about where the sensor was located while it was in your home and your experiences with this task. - Data from the sensor will be passed back to Understanding Society and connected to the answers you have given in this study. - We will make the combined anonymous data available for academic and policy research purposes only. - Access to the data will be restricted and controlled, to make sure that researchers use the information responsibly and safely. The number of sensors available for this study is limited, so not everyone who agrees to have a sensor will be sent one. It may also be that those who are happy to help with this part of the research may have to wait until later in the year for a sensor to be available. Please read this leaflet on “In-Home Sensors” for further information. Do you give permission for us to pass your name, address, telephone number, and email address to the University of Glasgow so they can send you a sensor to place in your home for up to 6 months {if ff_esensdurw17 = 1} up to 12 months {if ff_esensdurw17 = 2} up to a year {if ff_esensdurw17 = 3} up to 24 months {if ff_esensdurw17 = 4} up to 2 years {if ff_esensdurw17 = 5} ? Interviewer PLEASE HAND LEAFLET IN-HOME SENSORS TO RESPONDENT AND ALLOW RESPONDENT Instruction: TIME TO READ IT AND ASK QUESTIONS.
  *Answers:* 1 Yes Yes · 2 No
- **ENVSENSCONS2**
  To understand how conditions inside people’s homes vary, we would like to invite some households to place a sensor in their home for a period of time. The sensor will record things about indoor conditions such as air temperature, humidity, noise levels (but not actual sounds), light levels, and the presence of certain gases and microscopic particles in the air. Information collected by these sensors would be linked to the answers you have given in this study. The sensor will be in your home for up to 6 months {if ff_esensdurw17 = 1} up to 12 months {if ff_esensdurw17 = 2} up to a year {if ff_esensdurw17 = 3} up to 24 months {if ff_esensdurw17 = 4} up to 2 years {if ff_esensdurw17 = 5}, and the team will contact you to arrange its return when it is time to do so. A personalised report giving a summary comparing the conditions in your home to the average home will be sent to you once we have analysed the data. {if ff_esensfbw17 = 1} Once you have returned the sensor, you will receive £20 as a thank you. If you agree, we will send your name, address, telephone number, and – if you have provided it – email address to researchers at the University of Glasgow, who are partnering with Understanding Society to collect this data using sensors. The number of sensors available for this study is limited, so not everyone who agrees to have a sensor will be sent one. It may also be that those who are happy to help with this part of the research may have to wait until later in the year for a sensor to be available. Please read this leaflet on “In-Home Sensors” for further information. Do you give permission for us to pass your name, address telephone number, and email address to the University of Glasgow so they can send you a sensor to place in your home for up to 6 months {if ff_esensdurw17 = 1} up to 12 months {if ff_esensdurw17 = 2} up to a year {if ff_esensdurw17 = 3} up to 24 months {if ff_esensdurw17 = 4} up to 2 years {if ff_esensdurw17 = 5}? Interviewer PLEASE HAND LEAFLET IN-HOME SENSORS TO RESPONDENT AND ALLOW RESPONDENT Instruction: TIME TO READ IT AND ASK QUESTIONS.
  *Answers:* 1 Yes Yes · 2 No Help: - The University of Glasgow researchers will send you a sensor with simple instructions on how to use it. - The sensor will just need to be plugged in and left in a room until it is time to return it. You will not need to do anything with it until it is time to send it back. - When it is time to return the sensor, the University of Glasgow will contact you to arrange returning it via a courier service that they will pay for. - You will be asked to complete a short questionnaire about where the sensor was located while it was in your home and your experiences with this task. - Data from the sensor will be passed back to Understanding Society and connected to the answers you have given in this study. - We will make the combined anonymous data available for academic and policy research purposes only. - Access to the data will be restricted and controlled, to make sure that researchers use the information responsibly and safely.
- **ESENSDEBRY**
  Thank you for agreeing to have a sensor in your home. We are interested in how you made this decision. Which factors were important to you? Interviewer READ OUT Instruction: CODE ALL THAT APPLY
  *Answers:* 1 It seems easy · 2 You trust the organisations involved · 3 You normally agree to these sorts of You normally agree to these sorts of requests requests · 4 You want to receive the £20 'thank you' You want to receive the £20 'thank you' payment payment · 5 You want to contribute to research · 6 You thought the subject sounded You thought the subject sounded interesting interesting · 7 You want to get the feedback report to learn about You want to get the feedback report to indoor conditions in your own home {if ff_esensfbw17 = 1} · 8 You hope you might learn something about the indoor conditions in your own home {if ff_esensfbw17 = 2} · 97 Other
- **ESENSDEBRYOTH** (Other reason for consenting)
  What other reason is that? Interviewer TYPE IN Instruction:
- **ESENSDEBRN**
  Thank you for letting us know you would not like a sensor in your home. We are interested in how you made this decision. Which factors were important to you? Interviewer READ OUT Instruction: CODE ALL THAT APPLY
  *Answers:* 1 It seems too difficult · 2 You are not interested · 3 You do not want to share information about the indoor conditions in your home · 4 You are worried about your contact details being passed to the people who send out the sensors · 5 You are not clear what the benefit would be for researchers having data from this sensor · 6 There does not seem to be any benefit for you · 7 The £20 'thank you' payment is too little · 97 Other
- **ESENSDEBRNOTH** (Reason did not consent)
  What other reason is that? Interviewer TYPE IN Instruction:
- **SMETCHK1**
  Earlier, we asked you about smart meters you might have in your home. We want to ask a few questions to see what you remember about it. Please do not go back to check what we said. {if GRIDVARIABLES.MODETYPE = 3} You will not be affected if you do not know the answers to these questions, it will just help us understand whether the earlier question was clear and help us improve the survey in the future. We are interested in your answers to these questions regardless of whether you said yes or no to the earlier question. How often would the smart meter data be collected? Interviewer READ OUT Instruction: CODE ONE ONLY
  *Answers:* 1 Every half- hour · 2 Every hour · 3 Every 4 hours
- **SMETCHK2**
  Which time period would the data collected from the smart meter cover? Interviewer READ OUT Instruction: CODE ONE ONLY
  *Answers:* 1 Information on past energy use (before today) only · 2 Information on future energy use (going forward from today) only · 3 Information on energy use both in the past and in the future
- **SMETCHK3**
  Which information would the data collected from the smart meter include? Interviewer READ OUT Instruction: CODE ONE ONLY
  *Answers:* 1 Energy tariff and devices connected to your smart meter (e.g., in-home displays) · 2 Devices connected to your smart meter (e.g., in-home displays) only · 3 Energy tariff only
- **SMETCHK4** (Smart meter consent knowledge check, source)
  From where would the smart meter data be collected? Interviewer READ OUT Instruction: CODE ONE ONLY
  *Answers:* 1 From a central national database of data from all smart meters · 2 From your energy supplier’s database of smart meter data · 3 Directly from the smart meter
- **SMETCONF**
  Thank you for answering those questions. In case you are wondering, the actual answers are: - The data would be collected every half hour, - The data would cover both the past and future, - It would include information about your energy tariff and devices like in-home displays connected to your smart meter, - It would be securely accessed from your smart meter, remotely without any disruption to its normal operation.
  *Answers:* 1 Continue Continue
- **HSCTAX** (Council tax band of accommodation)
  Could you please tell me which Council Tax band this accommodation is in? The bands run from Band A to Band H. {if HHGRID.region = 1|3} / The bands run from Band A to Band I. {if HHGRID.region = 2} Interviewer THIS MUST BE THE BAND SET BY THE COUNCIL, DO NOT ACCEPT INFORMANT'S OWN Instruction: ESTIMATE OF VALUE OF PROPERTY.
  *Answers:* 1 ENGLAND BANDS: A up to £40,000 · 2 B £40,001 - £52,000 · 3 C £52,001 - £68,000 · 4 D £68,001 - £88,000 · 5 E £88,001 - £120,000 · 6 F £120,001 - £160,000 · 7 G £160,001 - £320,000 · 8 H £320,001+ · 9 Household accommodation not valued separately/included in rent · 1 SCOTLAND BANDS: A up to £27,000 · 2 B £27,001 - £35,000 · 3 C £35,001 - £45,000 · 4 D £45,001 - £58,000 · 5 E £58,001 - £80,000 · 6 F £80,001 - £106,000 · 7 G £106,001 - £212,000 · 8 H £212,001+ · 9 Household accommodation not valued separately/included in rent · 1 WALES BANDS: A up to £44,000 · 2 B £44,001 - £65,000 · 3 C £65,001 - £91,000 · 4 D £91,001 - £123,000 · 5 E £123,001 - £162,000 · 6 F £162,001 - £223,000 · 7 G £223,001 - £324,000 · 8 H £324,001 - £424,000 · 10 I £424,001+ · 9 Household accommodation not valued separately/included in rent Help: house. Please ask them to check their Council Tax bill if possible. Many renters may not know the band if it is included in their rent. Code these as 'Don't know'. If the household accommodation is not valued separately e.g. a granny flat or a bedsit, code 'Household accommodation not valued separately/included in rent'.
- **XPHSDB** (Problems paying for housing)
  Many people find it hard to keep up with their housing payments. In the last twelve months, have you ever found yourself behind with your rent/mortgage?
  *Answers:* 1 Yes Yes · 2 No Help: current accommodation. If a mortgage has only recently been taken out refer to previous housing situation.
- **MGHOL** (Applied for a mortgage holiday)
  In the past 12 months, have you applied to your bank or lender for a mortgage holiday?
  *Answers:* 1 Yes Yes · 2 No
- **MGHOLN** (Number of mortgage holiday applications)
  How many times have you applied?
- **MGHOLM** (Month applied for mortgage holiday)
  Please tell us the month and year you asked for this {if MgHolN = 1} / your first {if MgHolN > 1 & first time through loop} / your second {if MgHolN > 1 & second time through loop} your third {if MgHolN > 1 & third time through loop} mortgage holiday.
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **MGHOLY4** (Year applied for mortgage holiday)
  (No question wording: the interviewer enters it or the program computes it.)
- **MGHOLOUT**
  What was the outcome of this application? Interviewer READ OUT Instruction:
  *Answers:* 1 The application was granted · 2 The application is under review · 3 The application was declined
- **MGHOLEND** (Mortgage holiday ended)
  Has this mortgage holiday ended?
  *Answers:* 1 Yes, it has ended · 2 No, still in mortgage holiday
- **XPHSDCT** (Problems paying Council Tax)
  In the last twelve months, have you ever found yourself behind with paying your Council Tax?
  *Answers:* 1 Yes Yes · 2 No
- **XPHSDBA** (Problems paying bills)
  Sometimes people are not able to pay every household bill when it falls due. May we ask, are you up to date with all your household bills such as electricity, gas, water rates, telephone and other bills or are you behind with any of them?
  *Answers:* 1 Up to date with all bills · 2 Behind with some bills · 3 Behind with all bills
- **HHEARNDOWN** (Household earning less than 12 months ago)
  Is your household earning less now than it was 12 months ago?
  *Answers:* 1 Yes Yes · 2 No
- **INOUTFLOWS** (Earnings loss)
  Which, if any, of these things have you done to deal with the loss of income? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Reduced spending · 12 Reduced usage of utilities (electricity/gas/water) · 2 Used savings · 9 Accessed pension or reduced pension contribution · 11 Re-mortgaged or switched to a cheaper mortgage deal · 3 New borrowing from bank (including personal New borrowing from bank (including personal loan) or credit card · 4 New borrowing from family and friends · 5 Found new work/increased hours · 6 Another member of my household found new work or increased hours · 10 New or increased welfare benefits · 97 Dealt with earnings loss in another way · 96 None of these
- **HS2OWND** (Other property owned)
  Other than your current home, do you or any members of your household own any of these types of property? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Second homes in the UK, including time-share and holiday homes · 2 Buy-to-let property in the UK (residential property which is let for profit) · 3 Other buildings, such as shop, warehouse or garage in the UK · 4 Land in the UK · 5 Land or property overseas (including time- share) · 97 Other land or real estate · 96 None of the above Help:
- **HS2VALO** (Value of second property/properties)
  Approximately how much do you think all that property is worth in total? Interviewer WRITE IN TO NEAREST £ Instruction:
- **HS2VALA** (Value of second property is not known)
  Would it amount to £50,000 or more?
  *Answers:* 1 Yes Yes · 2 No
- **HS2VALB** (Over 100,000 of second property value)
  Would it amount to £100,000 or more?
  *Answers:* 1 Yes Yes · 2 No
- **HS2VALC** (Over 250,000 of second property value)
  Would it amount to £250,000 or more?
  *Answers:* 1 Yes Yes · 2 No
- **HS2VALD** (Over 10,000 of second property value)
  Would it amount to £10,000 or more?
  *Answers:* 1 Yes Yes · 2 No
- **MGTOT** (Total amount of loans on all property)
  Could I just check, approximately how much is the total amount of your outstanding loans on all the property, excluding your current home? Interviewer WRITE IN TO NEAREST £ Instruction: IF NONE CODE 0
- **CDUSEADP** (Consumer durables in accommodation)
  Thinking about your current home, {if HS2OWND = 1|2|3|4|5|97} Could you please tell me which of the following items you have in your (part of the) accommodation. Just tell me the numbers that apply. Interviewer IF COMBINED TV/DVD/BLU-RAY CODE 1 & 2 Instruction: CODE ALL THAT APPLY
  *Answers:* 1 Television set · 2 DVD/Blu-Ray player · 50 Combined fridge-freezer · 51 Separate fridge · 52 Separate freezer / deep freeze · 15 Combined clothes washer-dryer · 6 Washing machine · 7 Tumble dryer · 8 Dish washer · 9 Microwave oven · 16 Electric oven · 17 Gas oven · 18 Electric hob · 19 Gas hob · 20 Air fryer · 10 Home computer / PC / laptop (not games console) · 14 Games console · 12 Landline telephone · 13 Mobile telephone (anyone in household) · 21 Air conditioning unit · 22 Cooling fan · 96 Or none of the above? Help: * Include items made available by the landlord for personal use by household members. * Include second hand purchases. * Exclude any items which are broken and will not be repaired. * Include hire-purchase and credit sales but not rentals with a future option to purchase. * Exclude gifts or loans to household members from persons outside the household, but include gifts between household members.
- **CDTV** (Has TV set in the accommodation)
  May I just check, how do you get television on the main set in your home?
  *Answers:* 1 Satellite dish · 2 Cable TV · 3 Freeview / Freesat / Other free digital service · 4 Through a telephone line connection / broadband · 5 Other
- **HHPC** (Types of computer in household)
  Does your household have any of the following types of computer in your (part of the) accommodation... Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Desktop computer · 2 Laptop computer · 3 Netbook computer · 4 Tablet computer · 5 Other · 96 None of the above? Help: * Include items made available by the landlord for personal use by household members. * Include second hand purchases. * Include devices even if only used for games, excluding games consoles. * Include computers used for business purposes by self-employed people, but not those provided by employers for work at home. * Exclude any items which are broken and will not be repaired. * Include hire-purchase and credit sales but not rentals with a future option to purchase. * Exclude gifts or loans to household members from persons outside the household, but include gifts between household members.
- **PCNET** (Has access to the internet from home)
  Does your household have access to the internet from home?
  *Answers:* 1 Yes Yes · 2 No
- **NETHOW** (How household accesses the internet from home)
  How does your household access the internet from home? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Home computer / Laptop / Netbook / Tablet computer · 2 Digital television · 3 Mobile phone · 4 Games console · 5 Other
- **HOMEWIFI** (Has WiFi access at home)
  Do you have WiFi access at home?
  *Answers:* 1 Yes Yes · 2 No
- **DESKSPACE** (Desk space in accommodation)
  Thinking about everyone in your household who is currently working/studying from home or homeschooling, does everyone have a quiet space at a desk or table to work at when they need it?
  *Answers:* 1 Yes · 2 No · 3 No one working from home or homeschooling
- **GARDEN** (Outdoor space at accommodation)
  Does your current accommodation have outdoor space that you can use? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Private garden · 2 Shared garden · 3 Balcony · 4 Rooftop garden or terrace · 97 Other outdoor space · 96 No garden or outdoor space
- **CONINTRO** (Food consumption intro)
  The next questions are about how much your household has spent in the last four weeks on food eaten at home and food bought outside the home. Please include expenditure for all household members even if you are not sure of the exact amounts other people spend.
  *Answers:* 1 Continue Continue
- **XPFOOD1_G3** (Amount spent on food from supermarket)
  About how much has your household spent in total on food and groceries in the last four weeks from a supermarket or other food shop or market? Please do not include alcohol but do include non-food items such as paper products, home cleaning supplies and pet foods. Interviewer DO NOT INCLUDE MEALS OR SNACKS PURCHASED AND EATEN OUTSIDE THE HOME Instruction: IF DON'T KNOW ASK FOR ESTIMATE ENTER 0 IF NOTHING SPENT WRITE IN AMOUNT IN £
- **XPFDOUT_G3**
  And about how much have you and other members of your household {if HHGRID.hhsize greater than 1} spent in total on meals, snacks or non-alcoholic drinks purchased outside the home in the last four weeks? Please include items bought from takeaways, restaurants, sandwich shops, work or school canteens but do not include alcohol. Interviewer INCLUDE TAKEAWAYS DELIVERED TO THE HOME Instruction: IF DON'T KNOW ASK FOR ESTIMATE ENTER 0 IF NOTHING SPENT WRITE IN AMOUNT IN £
- **XPALTOB_G3** (Amount spent on alcohol)
  About how much have you [and other members of your household {if HHGRID.hhsize greater than 1} spent in total on alcohol in the last four weeks? Please include alcohol purchased from a supermarket or off licence and from pubs, restaurants or other venues. Interviewer IF DON'T KNOW ASK FOR ESTIMATE Instruction: ENTER 0 IF NOTHING SPENT WRITE IN AMOUNT IN £
- **MATDEPA** (Material deprivation: holiday)
  Next we have some questions about the sorts of things that some families/people have but which many people have difficulty finding the money for. For each of the following things please tell me the number from the showcard which best explains whether you (and your family/partner) have it or not. Do you (and your family/partner) have... A holiday away from home for at least one week a year, whilst not staying with relatives at their home? Interviewer PRIORITY ORDER OF CODES IS 2: Cannot afford, 3: Doesn't need, 1: (all) have Instruction: ON ALL ITEMS THIS IS THE RESPONDENT'S OWN INTERPRETATION
  *Answers:* 1 I/We have this · 2 I/We would like to have this but cannot afford this at the moment · 3 I/We do not want/need this at the moment · 4 Does not apply
- **MATDEPI** (Material deprivation: money for self)
  A small amount of money to spend each week on yourself (not on your family)? Interviewer PRIORITY ORDER OF CODES IS 2: Cannot afford, 3: Doesn't need, 1: (all) have Instruction: ON ALL ITEMS THIS IS THE RESPONDENT'S OWN INTERPRETATION
  *Answers:* 1 I/We have this · 2 I/We would like to have this but cannot afford this at the moment · 3 I/We do not want/need this at the moment · 4 Does not apply
- **MATDEPJ** (Material deprivation: keep up with bills)
  Keep up with bills and regular debt repayments? Interviewer PRIORITY ORDER OF CODES IS 2: Cannot afford, 3: Doesn't need, 1: (all) have Instruction: ON ALL ITEMS THIS IS THE RESPONDENT'S OWN INTERPRETATION
  *Answers:* 1 I/We have this · 2 I/We would like to have this but cannot afford this at the moment · 3 I/We do not want/need this at the moment · 4 Does not apply
- **MATDEPD** (Material deprivation: house)
  Enough money to keep your house in a decent state of repair? Interviewer PRIORITY ORDER OF CODES IS 2: Cannot afford, 3: Doesn't need, 1: (all) have Instruction: ON ALL ITEMS THIS IS THE RESPONDENT'S OWN INTERPRETATION
  *Answers:* 1 I/We have this · 2 I/We would like to have this but cannot afford this at the moment · 3 I/We do not want/need this at the moment · 4 Does not apply
- **MATDEPE** (Material deprivation: contents insurance)
  Household contents insurance? Interviewer PRIORITY ORDER OF CODES IS 2: Cannot afford, 3: Doesn't need, 1: (all) have Instruction: ON ALL ITEMS THIS IS THE RESPONDENT'S OWN INTERPRETATION
  *Answers:* 1 I/We have this · 2 I/We would like to have this but cannot afford this at the moment · 3 I/We do not want/need this at the moment · 4 Does not apply
- **MATDEPF** (Material deprivation: savings)
  Enough money to make regular savings of £10 a month or more for rainy days or retirement? Interviewer PRIORITY ORDER OF CODES IS 2: Cannot afford, 3: Doesn't need, 1: (all) have Instruction: ON ALL ITEMS THIS IS THE RESPONDENT'S OWN INTERPRETATION
  *Answers:* 1 I/We have this · 2 I/We would like to have this but cannot afford this at the moment · 3 I/We do not want/need this at the moment · 4 Does not apply
- **MATDEPG** (Material deprivation: furniture)
  Enough money to replace any worn out furniture? Interviewer PRIORITY ORDER OF CODES IS 2: Cannot afford, 3: Doesn't need, 1: (all) have Instruction: ON ALL ITEMS THIS IS THE RESPONDENT'S OWN INTERPRETATION
  *Answers:* 1 I/We have this · 2 I/We would like to have this but cannot afford this at the moment · 3 I/We do not want/need this at the moment · 4 Does not apply
- **MATDEPH** (Material deprivation: electrical goods)
  Enough money to replace or repair major electrical goods such as a refrigerator or a washing machine, when broken? Interviewer PRIORITY ORDER OF CODES IS 2: Cannot afford, 3: Doesn't need, 1: (all) have Instruction: ON ALL ITEMS THIS IS THE RESPONDENT'S OWN INTERPRETATION
  *Answers:* 1 I/We have this · 2 I/We would like to have this but cannot afford this at the moment · 3 I/We do not want/need this at the moment · 4 Does not apply
- **CDEPHAVE1** (Family holiday)
  The next questions are about any children normally resident in this household. Does the child {if GRIDVARIABLES.NKIDS015 = 1} / Do the children {if GRIDVARIABLES.NKIDS015 greater than 1} have... A family holiday away from home for at least one week a year? Interviewer PRIORITY ORDER OF CODES IS 2: Cannot afford, 3: Doesn't need, 1: (all) have Instruction: ON ALL ITEMS THIS IS THE RESPONDENT'S OWN INTERPRETATION
  *Answers:* 1 Child(ren) has/have this · 2 Child(ren) would like to have this but we cannot afford this at the moment · 3 Child(ren) do not want/need this at the moment · 4 Does not apply
- **CDEPHAVE3** (Leisure equipment)
  Leisure equipment such as sports equipment or a bicycle? Interviewer PRIORITY ORDER OF CODES IS 2: Cannot afford, 3: Doesn't need, 1: (all) have Instruction: ON ALL ITEMS THIS IS THE RESPONDENT'S OWN INTERPRETATION
  *Answers:* 1 Child(ren) has/have this · 2 Child(ren) would like to have this but we cannot afford this at the moment · 3 Child(ren) do not want/need this at the moment · 4 Does not apply
- **CDEPHAVE4** (Celebrations on special occasions)
  Celebrations on special occasions such as birthdays, Christmas or other religious festivals? Interviewer PRIORITY ORDER OF CODES IS 2: Cannot afford, 3: Doesn't need, 1: (all) have Instruction: ON ALL ITEMS THIS IS THE RESPONDENT'S OWN INTERPRETATION
  *Answers:* 1 Child(ren) has/have this · 2 Child(ren) would like to have this but we cannot afford this at the moment · 3 Child(ren) do not want/need this at the moment · 4 Does not apply
- **CDEPHAVE2** (Own bedrooms)
  And are there enough bedrooms for every child of 10 or over of a different sex to have their own bedroom? Interviewer PRIORITY ORDER OF CODES IS 2: Cannot afford, 3: Doesn't need, 1: (all) have Instruction: ON ALL ITEMS THIS IS THE RESPONDENT'S OWN INTERPRETATION
  *Answers:* 1 Child(ren) has/have this · 2 Child(ren) would like to have this but we cannot afford this at the moment · 3 Child(ren) do not want/need this at the moment · 4 Does not apply
- **CDEPDO4** (Regular organised activity)
  I now want to ask some questions about whether or not the children can afford to do a number of different activities. Please choose the answer from this card. Does the child {if GRIDVARIABLES.NKIDS015 = 1} / Do the children {if GRIDVARIABLES.NKIDS015 greater than 1} ... Attend at least one regular organised activity a week outside school, such as sport or a youth group? Interviewer PRIORITY ORDER OF CODES IS 2: Cannot afford, 3: Doesn't need, 1: (all) have Instruction: ON ALL ITEMS THIS IS THE RESPONDENT'S OWN INTERPRETATION
  *Answers:* 1 Child(ren) does/do this · 2 Child(ren) would like to do this but we cannot afford this at the moment · 3 Child(ren) do not want/need to do this at the moment · 4 Does not apply
- **CDEPDO2** (Do a hobby/leisure activity)
  Do a hobby or leisure activity? Interviewer PRIORITY ORDER OF CODES IS 2: Cannot afford, 3: Doesn't need, 1: (all) have Instruction: ON ALL ITEMS THIS IS THE RESPONDENT'S OWN INTERPRETATION
  *Answers:* 1 Child(ren) does/do this · 2 Child(ren) would like to do this but we cannot afford this at the moment · 3 Child(ren) do not want/need to do this at the moment · 4 Does not apply
- **CDEPDO3** (Have friends over)
  Have friends around for tea or a snack once a fortnight? Interviewer PRIORITY ORDER OF CODES IS 2: Cannot afford, 3: Doesn't need, 1: (all) have Instruction: ON ALL ITEMS THIS IS THE RESPONDENT'S OWN INTERPRETATION
  *Answers:* 1 Child(ren) does/do this · 2 Child(ren) would like to do this but we cannot afford this at the moment · 3 Child(ren) do not want/need to do this at the moment · 4 Does not apply
- **CDEPDO5** (Eat fruit and veg every day)
  Eat fresh fruit and/or vegetables every day? Interviewer PRIORITY ORDER OF CODES IS 2: Cannot afford, 3: Doesn't need, 1: (all) have Instruction: ON ALL ITEMS THIS IS THE RESPONDENT'S OWN INTERPRETATION
  *Answers:* 1 Child(ren) does/do this · 2 Child(ren) would like to do this but we cannot afford this at the moment · 3 Child(ren) do not want/need to do this at the moment · 4 Does not apply
- **CDEPDO6** (Have a warm winter coat)
  Have a warm winter coat? Interviewer PRIORITY ORDER OF CODES IS 2: Cannot afford, 3: Doesn't need, 1: (all) have Instruction: ON ALL ITEMS THIS IS THE RESPONDENT'S OWN INTERPRETATION
  *Answers:* 1 Child(ren) does/do this · 2 Child(ren) would like to do this but we cannot afford this at the moment · 3 Child(ren) do not want/need to do this at the moment · 4 Does not apply
- **CPLAY** (Toddler attends social group)
  Does the child {if GRIDVARIABLES.NKIDS015 = 1} / Do the children {if GRIDVARIABLES.NKIDS015 greater than 1} go to a toddler group, nursery or playgroup at least once a week? Interviewer PRIORITY ORDER OF CODES IS 2: Cannot afford, 3: Doesn't need, 1: (all) have Instruction: THIS IS THE RESPONDENT'S OWN INTERPRETATION
  *Answers:* 1 Child(ren) does/do this · 2 Child(ren) would like to do this but we cannot afford this at the moment · 3 Child(ren) do not want/need this at the moment · 4 Does not apply/Child(ren) at primary school
- **CDEPTRP** (Child goes on school trips)
  Does the child {if GRIDVARIABLES.NKIDS015 = 1} / Do the children {if GRIDVARIABLES.NKIDS015 greater than 1} go on school trips? Interviewer PRIORITY ORDER OF CODES IS 2: Cannot afford, 3: Doesn't need, 1: (all) have Instruction: THIS IS THE RESPONDENT'S OWN INTERPRETATION
  *Answers:* 1 Child(ren) does/do this · 2 Child(ren) would like to do this but we cannot afford this at the moment · 3 Child(ren) do not want/need this at the moment · 4 Does not apply/Child(ren) not at school
- **CDELPLY** (Space outdoors to play)
  For the next question just answer yes or no. Does the child {if GRIDVARIABLES.NKIDS015 = 1} / Do the children {if GRIDVARIABLES.NKIDS015 greater than 1} have an outdoor space or facilities where they can play safely?
  *Answers:* 1 Yes Yes · 2 No
- **PDEPA** (One filling meal a day)
  I am going to read out a list of questions related to the standards of living of people of pensionable age. These are standard questions asked of every household in the study. For each one, please answer yes or no. Do all the people living here of pensionable age {if HHGRID.hhsize greater than 1} / Do you {if HHGRID.hhsize = 1} eat at least one filling meal a day? Interviewer IF ANSWERS 'NO', PROBE TO FIND OUT WHY. Instruction: CODE ALL THAT APPLY
  *Answers:* 1 Yes · 2 No, do not have the money for this · 3 No, this is not a priority on current income · 4 No, health/disability prevents this · 5 No, it is too much trouble/too tiring · 6 No, there is no one to do this with or provide help · 7 No, this is not something wanted · 8 No, it is not relevant · 97 SPONTANEOUS: No, other
- **PDEPB** (Go out socially)
  ( Do all the people living here of pensionable age {if HHGRID.hhsize greater than 1} / Do you {if HHGRID.hhsize = 1} ) Go out socially, either alone or with other people, at least once a month? Interviewer IF ANSWERS 'NO', PROBE TO FIND OUT WHY. Instruction: CODE ALL THAT APPLY
  *Answers:* 1 Yes · 2 No, do not have the money for this · 3 No, this is not a priority on current income · 4 No, health/disability prevents this · 5 No, it is too much trouble/too tiring · 6 No, there is no one to do this with or provide help · 7 No, this is not something wanted · 8 No, it is not relevant · 97 SPONTANEOUS: No, other
- **PDEPC** (See friends/family)
  ( Do all the people living here of pensionable age {if HHGRID.hhsize greater than 1} / Do you {if HHGRID.hhsize = 1} ) See friends or family at least once a month? Interviewer IF ANSWERS 'NO', PROBE TO FIND OUT WHY. Instruction: CODE ALL THAT APPLY
  *Answers:* 1 Yes · 2 No, do not have the money for this · 3 No, this is not a priority on current income · 4 No, health/disability prevents this · 5 No, it is too much trouble/too tiring · 6 No, there is no one to do this with or provide help · 7 No, this is not something wanted · 8 No, it is not relevant · 97 SPONTANEOUS: No, other
- **PDEPD** (Holiday away from home)
  ( Do all the people living here of pensionable age {if HHGRID.hhsize greater than 1} / Do you {if HHGRID.hhsize = 1} ) Take a holiday away from home for a week or more at least once a year? Interviewer IF ANSWERS 'NO', PROBE TO FIND OUT WHY. Instruction: CODE ALL THAT APPLY
  *Answers:* 1 Yes · 2 No, do not have the money for this · 3 No, this is not a priority on current income · 4 No, health/disability prevents this · 5 No, it is too much trouble/too tiring · 6 No, there is no one to do this with or provide help · 7 No, this is not something wanted · 8 No, it is not relevant · 97 SPONTANEOUS: No, other
- **PDEPE** (Repair cooker when broken)
  Would the cooker be able to be replaced if it broke down? Interviewer IF ANSWERS 'NO', PROBE TO FIND OUT WHY. Instruction: CODE ALL THAT APPLY
  *Answers:* 1 Yes · 2 No, do not have the money for this · 3 No, this is not a priority on current income · 4 No, health/disability prevents this · 5 No, it is too much trouble/too tiring · 6 No, there is no one to do this with or provide help · 7 No, this is not something wanted · 8 No, it is not relevant · 97 SPONTANEOUS: No, other
- **PDEPF** (Home good state of repair)
  Is your home kept in a good state of repair? Interviewer IF ANSWERS 'NO', PROBE TO FIND OUT WHY. Instruction: CODE ALL THAT APPLY
  *Answers:* 1 Yes · 2 No, do not have the money for this · 3 No, this is not a priority on current income · 4 No, health/disability prevents this · 5 No, it is too much trouble/too tiring · 6 No, there is no one to do this with or provide help · 7 No, this is not something wanted · 8 No, it is not relevant · 97 SPONTANEOUS: No, other
- **PDEPG** (Services in working order)
  Are your heating, electrics, plumbing and drains kept in good working order? Interviewer IF ANSWERS 'NO', PROBE TO FIND OUT WHY. Instruction: CODE ALL THAT APPLY
  *Answers:* 1 Yes · 2 No, do not have the money for this · 3 No, this is not a priority on current income · 4 No, health/disability prevents this · 5 No, it is too much trouble/too tiring · 6 No, there is no one to do this with or provide help · 7 No, this is not something wanted · 8 No, it is not relevant · 97 SPONTANEOUS: No, other
- **PDEPHALL** (Damp-free home)
  Do you have a damp-free home? Interviewer IF ANSWERS 'NO', PROBE TO FIND OUT WHY. Instruction: CODE ALL THAT APPLY
  *Answers:* 1 Yes · 2 No, do not have the money for this · 3 No, this is not a priority on current income · 4 No, health/disability prevents this · 5 No, it is too much trouble/too tiring · 6 No, there is no one to do this with or provide help · 7 No, this is not something wanted · 8 No, it is not relevant · 97 SPONTANEOUS: No, other
- **PDEPI** (Home kept warm)
  Is your home kept adequately warm? Interviewer IF ANSWERS 'NO', PROBE TO FIND OUT WHY. Instruction: CODE ALL THAT APPLY
  *Answers:* 1 Yes · 2 No, do not have the money for this · 3 No, this is not a priority on current income · 4 No, health/disability prevents this · 5 No, it is too much trouble/too tiring · 6 No, there is no one to do this with or provide help · 7 No, this is not something wanted · 8 No, it is not relevant · 97 SPONTANEOUS: No, other
- **PDEPK** (Has a telephone)
  ( Do all the people living here of pensionable age {if HHGRID.hhsize greater than 1} / Do you {if HHGRID.hhsize = 1} ) have a telephone to use, whenever one is needed? Interviewer IF ANSWERS 'NO', PROBE TO FIND OUT WHY. Instruction: CODE ALL THAT APPLY
  *Answers:* 1 Yes · 2 No, do not have the money for this · 3 No, this is not a priority on current income · 4 No, health/disability prevents this · 5 No, it is too much trouble/too tiring · 6 No, there is no one to do this with or provide help · 7 No, this is not something wanted · 8 No, it is not relevant · 97 SPONTANEOUS: No, other
- **PDEPL** (Access to car/taxi)
  ( Do all the people living here of pensionable age {if HHGRID.hhsize greater than 1} / Do you {if HHGRID.hhsize = 1} ) have access to a car or taxi whenever one is needed? Interviewer IF ANSWERS 'NO', PROBE TO FIND OUT WHY. Instruction: CODE ALL THAT APPLY
  *Answers:* 1 Yes · 2 No, do not have the money for this · 3 No, this is not a priority on current income · 4 No, health/disability prevents this · 5 No, it is too much trouble/too tiring · 6 No, there is no one to do this with or provide help · 7 No, this is not something wanted · 8 No, it is not relevant · 97 SPONTANEOUS: No, other
- **PDEPM** (Hair cut regularly)
  ( Do all the people living here of pensionable age {if HHGRID.hhsize greater than 1} / Do you {if HHGRID.hhsize = 1} ) have your hair done or cut regularly? Interviewer IF ANSWERS 'NO', PROBE TO FIND OUT WHY. Instruction: CODE ALL THAT APPLY
  *Answers:* 1 Yes · 2 No, do not have the money for this · 3 No, this is not a priority on current income · 4 No, health/disability prevents this · 5 No, it is too much trouble/too tiring · 6 No, there is no one to do this with or provide help · 7 No, this is not something wanted · 8 No, it is not relevant · 97 SPONTANEOUS: No, other
- **PDEPN** (Has warm waterproof coat)
  ( Do all the people living here of pensionable age {if HHGRID.hhsize greater than 1} / Do you {if HHGRID.hhsize = 1} ) have a warm waterproof coat? Interviewer IF ANSWERS 'NO', PROBE TO FIND OUT WHY. Instruction: CODE ALL THAT APPLY
  *Answers:* 1 Yes · 2 No, do not have the money for this · 3 No, this is not a priority on current income · 4 No, health/disability prevents this · 5 No, it is too much trouble/too tiring · 6 No, there is no one to do this with or provide help · 7 No, this is not something wanted · 8 No, it is not relevant · 97 SPONTANEOUS: No, other
- **PDEPO** (Able to pay unexpected expense)
  Would all of the people living here of pensionable age { if HHGRID.hhsize greater than 1} / Would you {if HHGRID.hhsize = 1} be able to pay an unexpected expense of £200? Interviewer IF ANSWERS 'NO', PROBE TO FIND OUT WHY. Instruction: CODE ALL THAT APPLY
  *Answers:* 1 Yes · 2 No, do not have the money for this · 3 No, this is not a priority on current income · 4 No, health/disability prevents this · 5 No, it is too much trouble/too tiring · 6 No, there is no one to do this with or provide help · 7 No, this is not something wanted · 8 No, it is not relevant · 97 SPONTANEOUS: No, other
- **PDEPOH** (How pay unexpected expense)
  How would the people living here of pensionable age {if HHGRID.hhsize greater than 1} / How would you {if HHGRID.hhsize = 1} pay for this unexpected expense of £200? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Use income but would need to cut back on essentials · 2 Use income and would not need to cut back on essentials · 3 Use savings · 4 Use a form of credit (e.g. credit card or take out a loan) · 5 Get the money from friends or family as a gift or loan · 97 SPONTANEOUS: Other
- **FOODBANK** (Food banks usage)
  How often has your household used a food bank, or similar service, in the last 12 months? Interviewer CODE ONE ONLY Instruction:
  *Answers:* 1 Not at all · 2 At least weekly · 3 About once or twice a month · 4 Less than once a month
- **FOODBANKNO** (Why not used food banks)
  Why was that? Interviewer CODE ONE ONLY Instruction:
  *Answers:* 1 Have not needed to use a food bank · 2 Have not wanted to use a food bank · 3 Have not been able to use or access a food bank
- **NCARS** (Number of cars/vans in household)
  How many cars or vans in total does your household own or have continuous use of? Interviewer INCLUDE COMPANY VEHICLES IF AVAILABLE FOR PRIVATE USE Instruction: EXCLUDE VEHICLES SOLELY FOR CARRIAGE OF GOODS ENTER NUMBER ENTER 0 IF NO CARS/VANS Help: Include vehicles on long term hire and company vehicles if for private use. Exclude those hired from time to time and if used solely in the course of work and vehicles currently unfit for use if there is no intention to repair
- **CARVAL** (Value vehicle(s) less amount outstanding)
  If you sold your vehicle(s) approximately how much would you expect to get at current prices minus anything you still owe on it/them? Interviewer EXCLUDE COMPANY VEHICLES Instruction: ENTER TO NEAREST £
- **HHQURECOMPLETE**
  We will next ask you some questions about you and your experiences. There might be a slight delay whilst your answers are saving. Please be patient.
- **HHENDTIMEB** (Second end time household interview)
  (No question wording: the interviewer enters it or the program computes it.)

## Background and identity

### Module: demographics (52 questions)

- **CHKRESP** (Confirm respondent's details)
  I need to check I have the correct details for you. You are [TITLE] [NAME] [SURNAME], born on [DOB]. Is that correct? Interviewer IF YOU HAVE GOT THE WRONG PERSON, PLEASE GO BACK TO EREPS AND SELECT THE Instruction: CORRECT RESPONDENT. IF ANY DETAILS ARE INCORRECT (E.G. NAME SPELT WRONG, DOB NOT QUITE CORRECT) PLEASE CODE THIS BELOW AND YOU WILL AMEND THE DETAILS AT THE FOLLOWING SCREEN.
  *Answers:* 1 All correct · 5 No, title is wrong · 2 No, name is wrong · 3 No, date of birth is wrong
- **DCTITLE** (Correct title)
  What title do you use?
  *Answers:* 1 Mr · 2 Master · 3 Mrs · 4 Ms · 5 Miss · 7 Mx · 6 Other title Other title
- **DCTITLEX** (Correct other title)
  What title do you use? Interviewer ENTER TITLE Instruction:
- **DCNAME** (Correct first name)
  What is your correct {if HHGRID.NAMEPERM <> 1} first name, or given name? (Details collected previously: [TITLE] [NAME] [SURNAME], [DOB]) {if NAMEPERM <> 1} Interviewer ENTER CORRECT FIRST NAME Instruction:
- **DCSNAME** (Correct surname)
  What is your correct {if HHGRID.NAMEPERM <> 1} surname, or family name? Interviewer ENTER CORRECT SURNAME Instruction:
- **DCDOBD** (Correct DOB day)
  What is your date of birth? (Details collected previously: [TITLE] [NAME] [SURNAME], [DOB]) {if NAMEPERM <> 1} Interviewer ENTER DAY OF MONTH Instruction:
- **DCDOBM** (Correct DOB month)
  Interviewer Instruction
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **DCDOBY** (Correct DOB year)
  Interviewer Instruction
- **DCDOBU16** (Respondent aged under 16)
  Thank you for your help, unfortunately this questionnaire is for those aged 16 or above. We would like you to complete a questionnaire though and so we will get one to you shortly. {if GRIDVARIABLES.Modetype = 1 & corrected date-of-birth indicates that the person is 10-15 years old} / We look forward to you taking part when you are 16! {if GRIDVARIABLES.Modetype = 2 & corrected date-of-birth indicates that the person is < 16 years old}
- **BIRTHSEX** (Sex at birth)
  At birth, were you described as...
  *Answers:* 1 Male · 2 Female · 3 Intersex · 4 I prefer not to say
- **GENDERSELF** (Gender self-identified)
  Which of the following describes how you think of yourself?
  *Answers:* 1 Male · 2 Female · 3 In another way (please specify)
- **GENDERSELFO** (Gender self-identified: Other)
  (No question wording: the interviewer enters it or the program computes it.)
- **PSEX** (Definitive sex variable in the person record)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Male · 2 Female Female
- **PBIRTHD** (Definitive DOB day variable in the person record)
  (No question wording: the interviewer enters it or the program computes it.)
- **PBIRTHM**
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **PBIRTHY** (Definitive DOB year variable in the person record)
  (No question wording: the interviewer enters it or the program computes it.)
- **PDVAGE** (Definitive age variable in the person record)
  (No question wording: the interviewer enters it or the program computes it.)
- **PCTITLE** (Definitive title variable in the person record)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Mr · 2 Master · 3 Mrs · 4 Ms · 5 Miss · 7 Mx · 6 Other title Other title
- **PCTITLEX**
  (No question wording: the interviewer enters it or the program computes it.)
- **MVEVER** (Lived at address whole life)
  Have you personally lived at this address your whole life?
  *Answers:* 1 Yes Yes · 2 No
- **MVMNTH** (Month moved to current address)
  When did you personally move to this address? Interviewer ENTER MONTH Instruction:
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **MVYR** (Year moved to current address)
  Year Delete
- **LKMOVE** (Prefers to move house)
  If you could choose, would you stay here in your present home or would you prefer to move somewhere else?
  *Answers:* 1 Stay here · 2 Prefer to move
- **XPMOVE** (Expects to move in next year)
  Even though you may not want to move, do you expect you will move in the coming year {if LKMOVE = 1} Do you expect you will move in the coming year {if LKMOVE <> 1}?
  *Answers:* 1 Yes Yes · 2 No
- **XPMOVY1** (Reasons for prospective move)
  Why do you expect to move in the coming year? Interviewer READ OUT AND CODE ALL THAT APPLY. Instruction:
  *Answers:* 1 Family related reasons · 2 Education related reasons · 3 Employment related reasons Employment related reasons · 4 Housing related reasons · 5 Area related reasons · 97 Other reason
- **XPMVFAM** (Prospective move for family reasons)
  What family related reason is that? Interviewer PROBE AS NECESSARY. CODE ONE ONLY. Instruction:
  *Answers:* 1 Marry/move in with partner · 2 Separate/divorce/split up from spouse/partner · 3 Move in with family/move back with family (not spouse/partner) · 4 Move away from family (not spouse/partner) · 5 Move in with friends · 6 Move to be closer to family/friends · 7 Move with spouse/partner due to their relocation · 97 Other family related reason
- **XPMVEDU** (Prospective move for education reasons)
  What education related reason is that? Interviewer PROBE AS NECESSARY. CODE ONE ONLY. Instruction:
  *Answers:* 1 Move to term-time accommodation/college or university · 2 Leave education/course will end · 97 Other education related reason
- **XPMVEMP**
  What employment related reason is that? Interviewer PROBE AS NECESSARY. CODE ONE ONLY. Instruction:
  *Answers:* 1 Employer plans to move job to another workplace · 2 A different job with the same employer which means moving workplace · 3 Move to start a new job with a new employer · 4 Move to be nearer work but won’t move workplace · 5 Move to start own business · 6 Plan to relocate own business · 7 Expect salary to increase so could afford to Expect salary to increase so could afford to move home · 8 Move to look for work · 9 Retirement (self or spouse) · 97 Other employment related reason
- **XPMVHOU** (Prospective move for housing reasons)
  What housing related reason is that? Interviewer PROBE AS NECESSARY. CODE ONE ONLY. Instruction:
  *Answers:* 1 Want somewhere bigger · 2 Want somewhere smaller/cheaper · 3 Want own accommodation or to form a household · 4 Want to buy somewhere · 5 Health reasons (e.g. house too damp, house not healthy) · 6 Want bungalow/no stairs/ground floor flat · 7 Need care in sheltered accommodation/care/nursing home · 8 Dislike current house/flat · 9 Want better accommodation · 10 Want more privacy/current accommodation overcrowded · 11 Want a change · 12 Expect eviction from rented accommodation/repossession/other forced moves · 13 Council offer of new accommodation · 14 Want somewhere with more garden/outdoor space · 15 Want somewhere with more home office space · 97 Other housing related reason
- **XPMVARE** (Prospective move for area reasons)
  What area related reason is that? Interviewer PROBE AS NECESSARY. CODE ONE ONLY. Instruction:
  *Answers:* 1 Dislike absence of facilities/isolation · 2 Want to move to a more rural environment · 3 Dislike traffic (including noise or danger from traffic) · 4 Dislike crime, vandalism, etc/area unsafe · 5 Noise (other than traffic) · 6 Unfriendly area/dislike neighbours · 7 Want to move to specific place · 8 Dislike area · 97 Other area related reason
- **XPMVOTH** (Prospective move for other reasons)
  What other reason is that? Interviewer WRITE IN Instruction:
- **XPABR** (Moving in UK or abroad)
  Do you plan to move within the UK or abroad?
  *Answers:* 1 UK · 2 Abroad Abroad
- **XPMVWHN** (Date of expected move known)
  Do you know when you might be likely to move?
  *Answers:* 1 Yes Yes · 2 No
- **XPMVMNTH** (Month of expected move)
  When might you be likely to move? Interviewer ENTER MONTH OR SEASON IF MONTH IS NOT KNOWN Instruction:
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December · 13 Spring · 14 Summer · 15 Autumn · 16 Winter
- **XPMVYR** (Year of expected move)
  Interviewer Instruction
- **XPMVWHR** (Location of expected move known)
  Do you know where within the UK {if Xpabr = 1} abroad {if Xpabr = 2} you might be moving to?
  *Answers:* 1 Yes Yes · 2 No
- **XPCNT** (Country moving to)
  Which country do you plan to move to? Interviewer START TYPING THE COUNTRY NAME AND THEN SELECT THE ANSWER FROM THE DROP Instruction: DOWN MENU. WHEN YOU HAVE SELECTED THE CORRECT ANSWER PRESS CONTINUE TO CARRY ON. IF YOU ARE UNABLE TO FIND THE COUNTRY NAME IN THE DROP DOWN MENU SELECT 'NOT LISTED'.
- **XPCNTO** (Country name not found)
  Sorry, we don't seem to have the name of the country. What is the name of the country you are planning to move to?
- **XPMVADD1** (Address of expected move)
  Where might you move to? Interviewer ENTER FIRST LINE OF ADDRESS - HOUSE NUMBER OR NAME AND DETAILS OF ROAD(S) Instruction:
- **XPMVTOWN** (Town of expected move)
  (Where might you move to?) Interviewer ENTER POSTAL TOWN Instruction:
- **XPMVPCODE** (Postcode of expected move)
  (Where might you move to?) Interviewer ENTER POST CODE Instruction:
- **XPMVAREA** (Area of expected move)
  (Where might you move to?) Interviewer PROBE FOR AREA LIKELY TO MOVE TO. Instruction: IF HOUSE AND ROAD NOT KNOWN, PROBE FOR VILLAGE, TOWN, COUNTY, REGION.
- **ALLJBSTAT** (All economic activities)
  Which of the following describes your current employment situation? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Self employed · 2 In paid employment (full or part-time) · 13 Temporarily laid off/short time working · 3 Unemployed · 4 Retired · 5 On maternity leave · 14 On shared parental leave · 15 On adoption leave · 6 Looking after family or home · 7 Full-time student · 8 Long-term sick or disabled · 9 On a government training scheme · 10 Unpaid worker in family business · 11 Working in an apprenticeship · 97 Doing something else
- **JBSTAT** (Most important economic activity)
  And of these, which one best describes your current employment situation? Interviewer READ OUT Instruction: CODE ONE ONLY
  *Answers:* 1 Self employed · 2 In paid employment (full or part-time) · 13 Temporarily laid off/short time working · 3 Unemployed · 4 Retired · 5 On maternity leave · 14 On shared parental leave · 15 On adoption leave · 6 Looking after family or home · 7 Full-time student · 8 Long-term sick or disabled · 9 On a government training scheme · 10 Unpaid worker in family business · 11 Working in an apprenticeship · 97 Doing something else Help:
- **MLSTATCHK** (Present legal marital status check)
  We have your legal marital status as [MARSTAT]. Is this correct?
  *Answers:* 1 Yes Yes · 2 No
- **MLSTAT** (Present legal marital status)
  What is your current legal marital status?
  *Answers:* 1 Single and never married or never in a legally recognised Civil Partnership · 2 Married · 3 A Civil Partner in a legally recognised Civil Partnership · 4 Separated but legally married · 5 Divorced · 6 Widowed · 7 SPONTANEOUS: Separated from Civil Partner · 8 SPONTANEOUS: A former Civil Partner, the Civil Partnership legally dissolved · 9 SPONTANEOUS: A surviving Civil Partner (partner having died) Help: on the Household Grid. If legally married but cohabiting, code as married here and cohabiting on the Household Grid. A 'Civil Partnership' is the legal equivalent of marriage for same-sex couples
- **CARUSE** (Has use of car or van)
  Do you normally have access to a car or van that you can use whenever you want to?
  *Answers:* 1 Yes Yes · 2 No
- **DRIVE** (Respondent has driving licence)
  Do you have a full UK driving licence?
  *Answers:* 1 Yes Yes · 2 No
- **MOBUSE** (Has mobile phone)
  Do you personally have a mobile phone?
  *Answers:* 1 Yes Yes · 2 No
- **SMARTMOB** (Has a smartphone)
  Is your mobile a smartphone?
  *Answers:* 1 Yes Yes · 2 No Help: sending text messages. Most smartphones have the capability to display photos, play videos, check and send e-mail, surf the Web and can run simple computer programmes or applications known as "apps".
- **MOBCOMP** (Has a tablet or iPad)
  Do you have a tablet computer or iPad? Interviewer EXCLUDE PCs OR LAPTOPS Instruction:
  *Answers:* 1 Yes Yes · 2 No
- **NETPUSENEW** (Frequency of using the internet new)
  How often do you use the internet for your personal use?
  *Answers:* 1 Almost all of the time · 2 Several times a day · 3 Once or twice a day · 4 Several times a week · 5 Several times a month · 6 Once a month · 7 Less than once a month · 8 Never use · 9 No access at home, at work or elsewhere

### Module: initialconditions (50 questions)

- **UKBORN** (Born in UK)
  Were you born in the UK, that is in England, Scotland, Wales or Northern Ireland?
  *Answers:* 1 Yes, England · 2 Yes, Scotland · 3 Yes, Wales · 4 Yes, Northern Ireland · 5 Not born in the UK
- **PLBORNC** (Country of birth)
  In which country were you born?
  *Answers:* 5 Republic of Ireland · 6 France · 7 Germany · 8 Italy · 9 Spain · 10 Poland · 32 Ukraine · 11 Cyprus · 12 Turkey · 13 Australia · 14 New Zealand · 15 Canada · 16 U.S.A. · 30 China · 31 Hong Kong · 18 India · 19 Pakistan · 20 Bangladesh · 21 Sri Lanka · 22 Kenya · 23 Ghana · 24 Nigeria · 25 Uganda · 26 South Africa · 27 Jamaica · 97 Other country
- **PLBOTH** ('Other' country of birth)
  Please type in other country. Delete
- **PLBORNUK** (UK County of birth)
  In which UK county were you born? Interviewer START TYPING THE COUNTY NAME AND THEN SELECT THE ANSWER FROM THE DROP Instruction: DOWN MENU. WHEN YOU HAVE SELECTED THE CORRECT ANSWER PRESS CONTINUE TO CARRY ON. IF UNABLE TO CODE SELECT 'NOT LISTED'. Help: Note historical changes to boundaries and names mean some counties may no longer exist. Please use name of county of birth as recorded on birth certificate
- **PLBORNUKO** (Uncoded UK county of birth)
  Sorry we don't seem to have the details of the UK county in which you were born. What is the name of the UK county you were born in?
- **YR2UK4** (Year came to Britain)
  In what year did you first come to this country to live, even if you have spent time abroad since? Help: Definition of 'living in UK' is 3 months or more or a stay with an indefinite period of duration e.g. someone may have arrived in last week with an intention to settle indefinitely
- **MREASON** (Reason for migration)
  There are different reasons for moving to the UK. Why did you move? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 For work (e.g. wanted to work and earn money in the UK, to do an internship or were sent here by employer) · 2 Joined partner or spouse already living in the UK · 3 Joined other family members already living in the UK · 4 Moved together with family members · 5 Education (e.g. wanted to study here or take language classes etc.) · 6 Political (did not feel safe in the country of birth) · 7 Simply wanted to live in another country / in the UK · 97 Other
- **MREASONO** (Other reason for migration)
  What other reason is that? Delete
- **CITZN** (Citizenship)
  Are you a UK citizen, a citizen of your country of birth or a citizen of another country? If you have citizenship of more than one country please tell me all of them. Interviewer CITIZENSHIP MEANS YOU ARE ENTITLED TO HOLD A PASSPORT ISSUED BY THAT COUNTRY Instruction: CODE ALL THAT APPLY
  *Answers:* 1 UK citizen · 2 Citizen of country of birth · 3 Citizen of other country Help: have nationality without being a citizen (i.e. be legally subject to a state and entitled to its protection without having rights of political participation in it). Thus, you can have a citizenship from one country and be a national of another country
- **CITZNO1** (Citizenship of other country 1)
  What is your present citizenship? If you have dual citizenship please tell me both. Interviewer WRITE IN FIRST CITIZENSHIP. Instruction:
- **CITZNO2** (Citizenship of other country 2)
  What is your present citizenship? If you have dual citizenship please tell me both. Interviewer WRITE IN SECOND CITIZENSHIP. Instruction:
- **HIGHEDUK** (Highest qualification gained in UK)
  Did you obtain your highest educational or school qualification in the UK? Interviewer IF RESPONDENT HAS TWO EQUALLY HIGH QUALIFICATIONS FROM THE UK AND ANOTHER Instruction: COUNTRY, CODE 'YES' HERE
  *Answers:* 1 Yes Yes · 2 No
- **QFHIGHOTH**
  Can you tell me the highest educational or school qualification you have obtained? Interviewer PRIORITY FROM 1 = HIGHEST TO 10 = LOWEST Instruction: CODE ONE ONLY
  *Answers:* 1 PhD or equivalent doctoral level qualification · 2 Masters or equivalent higher degree level qualification · 3 Postgraduate academic below-Masters level qualification (e.g. Certificate or Diploma) · 4 Bachelors or equivalent first degree qualification · 5 Post-secondary academic below-degree level qualification (up to 1 year) · 6 Post-secondary academic below-degree level qualification (2 and more years) · 7 Post-secondary vocational training (up to 1 year) · 8 Post-secondary vocational training (2 and more years) · 9 Completed secondary school · 10 Completed primary school · 96 None of the above
- **CNTRYQUAL** (Country gained qualification)
  In which country did you obtain this educational or school qualification?
  *Answers:* 5 Republic of Ireland · 6 France · 7 Germany · 8 Italy · 9 Spain · 10 Poland · 32 Ukraine · 11 Cyprus · 12 Turkey · 13 Australia · 14 New Zealand · 15 Canada · 16 U.S.A. · 30 China · 31 Hong Kong · 18 India · 19 Pakistan · 20 Bangladesh · 21 Sri Lanka · 22 Kenya · 23 Ghana · 24 Nigeria · 25 Uganda · 26 South Africa · 27 Jamaica · 97 Other country
- **QFHIGH** (Highest qualification)
  Can you tell me the highest educational or school qualification you have obtained? Interviewer CODE ONE ONLY Instruction:
  *Answers:* 1 University Higher Degree (e.g. MSc, PhD) · 19 PGCE or equivalent · 20 First degree level qualification (e.g. BA, BSc) · 21 Foundation degree · 3 Diploma in higher education · 22 Teaching qualification for secondary/further education (excluding PGCE) · 23 Teaching qualification for primary education (excluding PGCE) · 5 Nursing or other medical qualification not yet mentioned · 24 Access to Higher Education (HE) Diploma · 6 A Level · 11 Certificate of sixth year studies · 25 Advanced Higher · 26 Scottish Baccalaureate · 7 Welsh Baccalaureate · 8 International Baccalaureate · 10 Higher Grade · 9 AS Level · 12 GCSE/O Level · 13 CSE · 14 Credit Standard Grade / Ordinary (O) Grade (National 5 / Intermediate 2) · 17 General Standard Grade (National 4 / Intermediate 1) · 18 Foundation Standard Grade (National 3 / Access 3) · 15 Other school (inc. school leaving exam certificate or matriculation) · 96 None of the above Help: as degree.
- **HIGHDEGR** (Which higher degree)
  Which higher degree qualification do you have?
  *Answers:* 1 Doctorate (or equivalent) · 2 Masters (or equivalent) · 3 Some other postgraduate degree or professional qualification
- **ALEVEL** (How many A Levels or equivalent)
  How many A Levels (or equivalent) do you have?
  *Answers:* 1 One · 2 Two · 3 Three or more
- **HIGHER** (Highest qualification is a Higher)
  How many Highers (or equivalent) do you have?
  *Answers:* 1 One · 2 Two · 3 Three or more
- **NAT5EQUIV**
  How many Ordinary Grades A-C or Credit Standard Grades/Intermediate 2/National 5 (or equivalent) do you have? Interviewer ENTER NUMBER Instruction:
- **CSE1** (Number of CSE Grade 1)
  How many CSE grades 1 did you get? Interviewer ENTER NUMBER Instruction:
- **GCSECHK**
  Do you have any CSE, O Level or GCSE qualifications?
  *Answers:* 1 Yes Yes · 2 No
- **GCSEATOCEQ**
  How many CSE grades 1 / O Level grades A-C / GCSE grades A*-C / GCSE grades 9-4 or equivalent did you get? Interviewer ENTER NUMBER Instruction: Page 298 of 1038
- **MEGCSE**
  Did these include Maths and/or English?
  *Answers:* 1 Yes - Maths · 2 Yes - English · 3 Yes - both · 4 No - neither
- **QFVOCUK** (Vocational qualifications gained in UK)
  Did you obtain any vocational qualifications in the UK?
  *Answers:* 1 Yes Yes · 2 No
- **QFVOC** (Vocational qualifications)
  And which of the following vocational or other qualifications do you have, if any? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Youth training certificate · 2 Key Skills · 3 Basic skills · 4 Entry level qualifications (Wales) · 5 Modern apprenticeship/trade apprenticeship/degree apprenticeship · 6 RSA/OCR/Clerical and commercial qualifications (e.g. typing/shorthand/book- keeping/commerce) · 7 City and Guilds Certificate · 8 GNVQ/GSVQ · 16 NVQ/SVQ · 11 HNC/HND · 12 ONC/OND · 13 BTEC/BEC/TEC/EdExcel/LQL · 14 SCOTVEC, SCOTEC or SCOTBEC · 15 Other vocational, technical or professional qualification · 96 None of the above
- **APPRENT** (Apprenticeship)
  What level apprenticeship qualifications do you have? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Traditional apprenticeship · 2 Intermediate/Level 2/Foundation Modern · 3 Advanced/Level 3/Advanced Modern · 4 Higher/Level 4 or 5 · 5 Degree/Level 6 · 6 Degree/Level 7
- **RSAOCR** (RSA/OCR level)
  What level RSA/OCR qualifications do you have? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 RSA certificate (including Stage I,II & III) / OCR Level 1 · 2 Diploma / OCR Level 2 · 3 Advanced diploma or advanced certificate / Advanced diploma or advanced certificate / OCR Level 3 · 4 Higher diploma / OCR Level 4
- **CITYGLD** (City and Guilds level)
  What level City and Guilds qualifications do you have? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Part 1 / Foundation · 2 Part 2 / Craft / Intermediate · 3 Part 3 / Advanced Craft / Final · 4 Part 4 / Career Extension / Full Technological Certificate
- **GNSVQ** (GNVQ/GSVQ level)
  What level GNVQ/GSVQ qualifications do you have? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Foundation · 2 Intermediate Intermediate · 3 Advanced
- **NSVQ** (NVQ/SVQ level)
  What level NVQ/SVQ qualifications do you have? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Level 1 · 2 Level 2 · 3 Level 3 · 4 Level 4 · 5 Level 5 · 6 Other NVQ/SVQ qualification
- **BTEC** (BTEC/BEC/TEC/EdExcel/LQL level)
  What level BTEC/BEC/TEC/EdExcel/LQL qualifications do you have? Interviewer CODE ALL THAT APPLY Instruction: Page 304 of 1038
  *Answers:* 1 First certificate or general certificate (below level 2) · 2 First diploma or general diploma (level 2) · 3 National Certificate or National Diploma level (level 3) · 4 Higher level (level 4 or higher)
- **SCOTVEC** (SCOTVEC/SCOTEC/SCOTBEC level)
  What level SCOTVEC/SCOTEC/SCOTBEC qualifications do you have? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Modules towards a National Certificate · 2 First certificate or general certificate (below level 2) · 3 First diploma or general diploma (level 2) · 4 Full National Certificate (level 3) · 5 Higher level (level 4)
- **QFVOCNONUK**
  Did you obtain any vocational qualifications outside the UK?
  *Answers:* 1 Yes Yes · 2 No
- **SCHOOL_CAWI** (Age left school (web))
  Use drop down list of response options. Text How old were you when you left school? Please do not include any attendance at technical college. Options 2 Never went to school 3 Still at school 10 Age 10 11 Age 11 12 Age 12 13 Age 13 14 Age 14 15 Age 15 16 Age 16 17 Age 17 18 Age 18 19 Age 19 20 Age 20
- **SCHOOL** (Never went to/still at school)
  How old were you when you left school? Interviewer DO NOT INCLUDE TECHNICAL COLLEGE Instruction:
  *Answers:* 1 Write in age · 2 Never went to school · 3 Still at school
- **SCEND** (School leaving age)
  (No question wording: the interviewer enters it or the program computes it.)
- **SCHLLOC** (Place of school)
  And where was your school... Interviewer READ OUT Instruction: IF MORE THAN ONE SCHOOL ATTENDED, CODE THE LOCATION OF THE MOST RECENT.
  *Answers:* 1 England · 2 Scotland · 3 Wales · 4 Northern Ireland · 5 Or outside the UK?
- **SCHCODE** (School code)
  What is/was the name of your school? Interviewer BEGIN TYPING THE NAME OF THE SCHOOL AND THEN SELECT THE ANSWER FROM THE Instruction: DROP DOWN MENU. WHEN YOU HAVE SELECTED THE CORRECT ANSWER PRESS CONTINUE TO CARRY ON. IF YOU ARE UNABLE TO FIND THE SCHOOL IN THE DROP DOWN MENU, SELECT 'NOT LISTED'. IF ASKED WHY SCHOOL NAME IS WANTED: HELP Help: We are interested in linking publicly available information on schools such as positions in league tables and class sizes to understand the effect on people's education. The name of the school you provide here will remain confidential
- **SCHOK** (School details correct)
  Are the details reported below correct? [SCHNAME]
  *Answers:* 1 Yes Yes · 2 No
- **SCHNAME** (School name)
  `Sorry, we don't seem to have the details of your school. What is/was the name of your school, its address and postcode, or as much detail as you know? {if SCHCODE = 999997} / What are the correct details of your school? {if SCHOK = 2} Interviewer IF ASKED WHY SCHOOL NAME IS WANTED SEE HELP Instruction: Help: We are interested in linking publicly available information on schools such as positions in league tables and class sizes to understand the effect on people's education. The name of the school you provide here will remain confidential
- **FENOW_CAWI** (Age left further education (web))
  Use drop down list of response options. Age should range from 16 to 80. Text And how old were you when you left college or university, or when you finished or stopped your course? Options 2 Never went to college or university 3 Currently at college or university 16 Age 16 17 Age 17 18 Age 18 19 Age 19 20 Age 20 .... 80 Age 80
- **FENOW** (Still in further education)
  And how old were you when you left college or university, or when you finished or stopped your course? Interviewer IF RETURNED TO COLLEGE OR UNIVERSITY AS A MATURE STUDENT AND COURSE NOT Instruction: FINISHED, SELECT "AT COLLEGE/UNIVERSITY"
  *Answers:* 1 Write in age · 2 Never went to college or university · 3 At college/university
- **FEEND** (Further education leaving age)
  (No question wording: the interviewer enters it or the program computes it.)
- **HEINST** (Higher education degree institution code)
  From which higher education institution did you receive your first {if loop = 1} / next {if loop greater than 1} degree(s)? Interviewer TYPE IN ANY PART OF INSTITUTION NAME. TYPE IN MORE DETAIL TO NARROW DOWN THE Instruction: SELECTION. IF UNABLE TO CODE SELECT 'NOT LISTED'. IF ASKED WHY INSTITUTION NAME IS WANTED, SEE HELP SCREEN Help: Basic information about the institutions people attend is highly useful for researchers doing a wide variety of analyses, for example we can learn which universities/institutions do well for their students.
- **INSTOK**
  Are the details reported below correct? [HEINST]
  *Answers:* 1 Yes Yes · 2 No
- **HEUKPRN**
  (No question wording: the interviewer enters it or the program computes it.)
- **HEINSTID**
  (No question wording: the interviewer enters it or the program computes it.)
- **HEINST1_OTHER** (Institution name 1)
  Sorry we don't seem to have the details of the institution you attended. What is/was the name of the institution, its address and postcode, or as much detail as you know? Interviewer IF ASKED WHY INSTITUTION NAME IS WANTED SEE HELP Instruction: Help: Basic information about the institutions people attend is highly useful for researchers doing a wide variety of analyses, for example we can learn which universities/institutions do well for their students.
- **HEINAME** (Institution name 2)
  What are the correct details of the institution you attended? Interviewer IF ASKED WHY INSTITUTION NAME IS WANTED SEE HELP Instruction: Help: Basic information about the institutions people attend is highly useful for researchers doing a wide variety of analyses, for example we can learn which universities/institutions do well for their students.
- **ANYMORE** (Other Higher education institution)
  Did you receive a degree from another institution you have not told me about yet?
  *Answers:* 1 Yes Yes · 2 No

### Module: familybackground (12 questions)

- **PAJU** (Father not working when resp. aged 14)
  Thinking back to when you were 14 years old, was your father working at that time?
  *Answers:* 1 Father working · 2 Father not working · 3 Father deceased · 4 Father not living with respondent so don't know Help: step or adopted father or guardian. If you were in institutional care (e.g. an orphanage or council home) still tell us about your father's occupations if he was alive, otherwise code appropriately if your father was deceased.
- **PASOC00**
  What job was your father doing at that time? Interviewer PROBE FOR JOB TITLE AND WORK DONE Instruction:
- **PACOB** (Country father born in)
  In which country was your father born?
  *Answers:* 1 England · 2 Scotland · 3 Wales · 4 Northern Ireland · 5 Republic of Ireland · 6 France · 7 Germany · 8 Italy · 9 Spain · 10 Poland · 32 Ukraine · 11 Cyprus · 12 Turkey · 13 Australia · 14 New Zealand · 15 Canada · 16 U.S.A. · 30 China · 31 Hong Kong · 18 India · 19 Pakistan · 20 Bangladesh · 21 Sri Lanka · 22 Kenya · 23 Ghana · 24 Nigeria · 25 Uganda · 26 South Africa · 27 Jamaica · 97 Other country
- **PACOBO** (Country father born in (other))
  Please write in the other country Delete
- **PAYRUK** (Father ever lived in UK)
  Has your father ever lived in the UK?
  *Answers:* 1 Father lived in UK · 2 Father never lived in UK
- **PAEDQF** (Father's educational qualifications)
  Which of these best describes the type of qualifications your father gained?
  *Answers:* 1 He did not go to school He did not go to school at all at all · 2 He left school with no He left school with no qualifications or certificates certificates · 3 He left school with some He left school with some qualifications or certificates certificates · 4 He gained further qualifications or certificates after leaving school (e.g. an apprenticeship, nursing or teaching qualification, City and Guilds certificates) · 5 He gained a university He gained a university degree or higher degree degree or higher degree · 97 Other
- **MAJU** (Mother not working when resp. aged 14)
  And was your mother working when you were 14?
  *Answers:* 1 Mother working · 2 Mother not working · 3 Mother deceased · 4 Mother not living with respondent so don't know Help: e.g. step or adopted mother or guardian. If you were in institutional care (e.g. an orphanage or council home) still tell us about your mother's occupations if she was alive, otherwise code appropriately if your mother was deceased.
- **MASOC00**
  What job was your mother doing at that time? Interviewer PROBE FOR JOB TITLE AND WORK DONE Instruction:
- **MACOB** (Country mother born in)
  In which country was your mother born?
  *Answers:* 1 England · 2 Scotland · 3 Wales · 4 Northern Ireland · 5 Republic of Ireland · 6 France · 7 Germany · 8 Italy · 9 Spain · 10 Poland · 32 Ukraine · 11 Cyprus · 12 Turkey · 13 Australia · 14 New Zealand · 15 Canada · 16 U.S.A. · 30 China · 31 Hong Kong · 18 India · 19 Pakistan · 20 Bangladesh · 21 Sri Lanka · 22 Kenya · 23 Ghana · 24 Nigeria · 25 Uganda · 26 South Africa · 27 Jamaica · 97 Other country
- **MACOBO** (Country mother born in (other))
  Please write in the other country Delete
- **MAYRUK** (Mother ever lived in UK)
  Has your mother ever lived in the UK?
  *Answers:* 1 Mother lived in UK · 2 Mother never lived in UK
- **MAEDQF** (Mother's educational qualifications)
  Which of these best describes the type of qualifications your mother gained?
  *Answers:* 1 She did not go to school She did not go to school at all at all · 2 She left school with no She left school with no qualifications or certificates certificates · 3 She left school with She left school with some qualifications or certificates certificates · 4 She gained further qualifications or certificates after leaving school (e.g. an apprenticeship, nursing or teaching qualification, City and Guilds certificates) · 5 She gained a university She gained a university degree or higher degree degree or higher degree · 97 Other

### Module: ethnicityandnationalidentity (10 questions)

- **NATID** (National identity)
  What do you consider your national identity to be? You may choose as many or as few as apply. Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 English · 2 Welsh · 3 Scottish · 4 Northern Irish · 5 British · 6 Irish · 97 Other Help:
- **NATIDO**
  What other national identity is that? Interviewer WRITE IN Instruction:
- **RACEL** (Ethnic group)
  What is your ethnic group? Interviewer CODE ONE ONLY Instruction:
  *Answers:* 1 British/English/Scottish/Welsh/Northern Irish · 2 Irish · 3 Gypsy or Irish Traveller · 18 Roma · 4 Any other White background · 5 White and Black Caribbean · 6 White and Black African · 7 White and Asian · 8 Any other mixed background · 9 Indian · 10 Pakistani · 11 Bangladeshi · 12 Chinese · 13 Any other Asian background · 14 Caribbean · 15 African · 16 Any other Black background · 17 Arab · 97 Any other ethnic group Help:
- **RACELO**
  What other ethnic group is that? Interviewer WRITE IN Instruction:
- **RACELT** (Ethnic group TI)
  And to which of these ethnic groups do you consider you belong...
- **RACELWT** (White ethnic group TI)
  Do you consider yourself to be...
- **RACELMT** (Mixed ethnic group TI)
  Do you consider yourself to be...
- **RACELAT** (Asian ethnic group TI)
  Do you consider yourself to be...
- **RACELBT** (Black ethnic group TI)
  Do you consider yourself to be...
- **RACELOT**
  What ethnic group is that?

### Module: religion (6 questions)

- **OPRLG** (Whether belong to a religion)
  Do you regard yourself as belonging to any particular religion?
  *Answers:* 1 Yes Yes · 2 No
- **OPRLG0** (Religion brought up in: E/S/W)
  Which religion were you brought up in?
  *Answers:* 1 No religion · 2 Church of England/Anglican · 3 Roman Catholic · 4 Church of Scotland · 5 Free Church or Free Presbyterian Church of Scotland · 6 Episcopalian · 7 Methodist · 8 Baptist · 9 Congregational/United Reform/URC · 17 Church in Wales · 10 Other Christian · 11 Christian (no denomination specified) · 12 Muslim/Islam · 13 Hindu · 14 Jewish · 15 Sikh · 16 Buddhist · 97 Other
- **OPRLG1** (Religion: E/S/W)
  Which religion do you regard yourself as belonging to?
  *Answers:* 2 Church of England/Anglican · 3 Roman Catholic · 4 Church of Scotland · 5 Free Church or Free Presbyterian Church of Scotland · 6 Episcopalian · 7 Methodist · 8 Baptist · 9 Congregational/United Reform/URC · 17 Church in Wales · 10 Other Christian · 11 Christian (no denomination specified) · 12 Muslim/Islam · 13 Hindu · 14 Jewish · 15 Sikh · 16 Buddhist · 97 Other
- **OPRLG2** (Attendance at religious services)
  How often, if at all, do you attend religious services or meetings? Interviewer PROBE AS NECESSARY Instruction:
  *Answers:* 1 Once a week or more · 2 Less often but at least once a month · 3 Less often but at least once a year · 4 Never or practically never · 5 Only at weddings, funerals etc.
- **PRAYFREQ** (Frequency of prayer)
  Apart from when you are at religious services, how often, if at all, do you pray?
  *Answers:* 1 Every day · 2 More than once a week · 3 Once a week · 4 At least once a month · 5 Only on special holy days · 6 Less often · 7 Never
- **OPRLG3** (Religion makes a difference to life)
  How much difference would you say religious beliefs make to your life? Would you say they make... Interviewer READ OUT Instruction:
  *Answers:* 1 A great difference · 2 Some difference · 3 A little difference · 4 Or no difference? No difference

### Module: annualresidentialhistory (12 questions)

- **CALINTRO** (Annual events intro)
  The next questions ask about changes that may have happened to you since we last interviewed you on [ff_intdate] .
  *Answers:* 1 Continue Continue
- **ADCTS**
  Can I just check, have you yourself lived at this address continuously since the last time we interviewed you, that is since [ff_IntDate] ?
  *Answers:* 1 Yes Yes · 2 No
- **MOVY1** (Reason for move)
  Thinking about the reasons why you haven't lived continuously at this address since we last interviewed you, did you move from this address for {if HHGRID.NewPer = 4 & AdCts = 2} / Last time we interviewed you, you were living at a different address. Did you move from that address for... {if ELSE} Interviewer READ OUT Instruction: CODE ALL THAT APPLY
  *Answers:* 1 Family related reasons · 2 Education related reasons · 3 Employer related reasons · 4 Housing related reasons · 5 Area related reasons · 6 Or did you have to move for some other reason?
- **FAMILY** (Moved for family reasons)
  What family related reason was that? Interviewer PROBE AS NECESSARY Instruction: CODE ONE ONLY
  *Answers:* 1 Married/moved in with partner · 2 Separated/divorced/split up from spouse/partner · 3 Moved in with family/moved back with family (other than code 1) · 4 Moved away from family (other than code Moved away from family (other than code 2) · 5 Moved in with friends · 6 Moved to be closer to family/friends · 7 Moved with spouse/partner due to their relocation · 8 None of the above/Other reason
- **EDUCATION**
  What education related reason was that? Interviewer PROBE AS NECESSARY Instruction: CODE ONE ONLY
  *Answers:* 1 Moved to term-time accommodation/college or university · 2 Left education/ended course · 3 None of the above/Other reason
- **MEMPLOY**
  What employment related reason was that? Interviewer PROBE AS NECESSARY Instruction: CODE ONE ONLY
  *Answers:* 1 Employer moved job to another workplace · 2 Got a different job with the same employer which meant moving workplace · 3 Moved to start a new job with a new employer · 4 Moved to be nearer work but didn't move workplace · 5 Moved to start own business · 6 Decided to relocate own business · 7 Salary increased so could afford to move home · 8 Moved to look for work · 9 Retirement (self or spouse) · 10 None of the above/Other reason
- **HOUSING** (Moved for housing reasons)
  What housing related reason was that? Interviewer PROBE AS NECESSARY Instruction: CODE ONE ONLY
  *Answers:* 1 Wanted somewhere bigger · 2 Wanted somewhere smaller/cheaper · 3 Wanted own accommodation or to form a household · 4 To buy somewhere · 5 Health reasons (e.g. house too damp, house not healthy) · 6 Wanted bungalow/no stairs/ground floor flat · 7 Needed care in sheltered accommodation/care/nursing home · 8 Disliked previous house/flat · 9 Wanted better accommodation · 10 Wanted more privacy/previous accommodation overcrowded · 11 Wanted a change · 12 Evicted from rented accommodation/repossessed/other forced moves · 13 Council offered new accommodation · 15 Wanted somewhere with more garden/outdoor space · 16 Wanted somewhere with more home office space · 14 None of the above/Other reason
- **AREA** (Moved for area related reasons)
  What area related reason was that? Interviewer PROBE AS NECESSARY Instruction: CODE ONE ONLY
  *Answers:* 1 Disliked absence of facilities/isolation · 2 Wanted to move to a more rural environment · 3 Disliked traffic (including noise or danger from traffic) · 4 Disliked crime, vandalism, etc/area unsafe · 5 Noise (other than traffic) · 6 Unfriendly area/Disliked neighbours · 7 Wanted to move to specific place · 8 Disliked area · 9 None of the above/Other reason
- **MOVEOTH** (Moved for other reasons)
  What other reason was that? Interviewer WRITE IN Instruction:
- **MOVDIR** (Moved direct or multiple moves)
  Did you move directly from that address into this address or did you live somewhere else in between?
  *Answers:* 1 Moved direct to this address · 2 Lived somewhere else in between
- **PLNOWM**
  What month and year did you move to this address? Interviewer ENTER MONTH Instruction:
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **PLNOWY4**
  use drop down list of response options.

## Education

### Module: educationalaspirations (7 questions)

- **EDTYPE**
  Are you... Interviewer READ OUT Instruction:
  *Answers:* 1 At School · 2 At Sixth Form College · 3 At Further Education (FE) College · 4 At Higher Education (HE) College At Higher Education (HE) College · 5 or at University?
- **EDASP**
  What are the highest level exams you would like to gain before you leave 'school {if EDTYPE = 1}' 'college {if EDTYPE = 2|3}'? Interviewer READ OUT Instruction:
  *Answers:* 1 GCSE/Standards/GNVQ Foundation/GNVQ Intermediate/NVQ1/NVQ2 · 2 AS Levels/AVCE Part · 3 A Levels/Highers/NVQ3/AVCE Single/AVCE Double · 97 Other qualifications
- **LVSCHDO** (Want to do after school/college)
  What would you most like to do when you have completed this exam or qualification?
  *Answers:* 1 Get a full-time job · 2 Stay at school or sixth-form college · 3 Go to/stay in further education college · 4 Go to university or higher education institution · 5 Get a job and study (at the same time) · 6 Get an apprenticeship · 7 Do some other type of training · 97 Do something else
- **AHVWELL**
  How important do you think it is for you to do well in these exams or other qualifications?
  *Answers:* 1 Very important · 2 Important · 3 Not very important · 4 Not at all important
- **HEDLIK**
  How likely is it that you will seek higher education at a college or university, even if you take a gap year? Is it... Interviewer READ OUT Instruction:
  *Answers:* 1 Very likely · 2 Fairly likely · 3 Not very likely · 4 Or not at all likely? · 5 SPONTANEOUS: Depends SPONTANEOUS: Depends
- **HEDNT**
  What is the main reason you might not go to college or university? Interviewer READ OUT Instruction:
  *Answers:* 1 Having school qualifications is enough · 2 Have decided on a specific career · 3 Want to work and earn money · 4 Cost of education too high · 5 Depends on grades · 6 Not academic enough · 7 Just don't want to go · 8 Want to travel · 9 Undecided about it · 10 Health reasons · 97 Other reason
- **HEDNTO**
  What reason is that? Interviewer WRITE IN Instruction:

### Module: annualeducationhistory (54 questions)

- **CONTFT** (Continuous FT education)
  Last time we interviewed you, you were in full-time education. Have you been in continuous full-time education since [ff_IntDate] ? Being on holiday from school or between school and University counts as being in full-time education even if you had a job at that time.
  *Answers:* 1 Yes Yes · 2 No
- **FTENDM**
  Can you tell me the month and year you finished that period of full-time education? Interviewer ENTER MONTH Instruction:
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **FTENDY4**
  Use drop down list of response options
- **FTEDANY** (Any FT education)
  Have you had any periods of full-time education since [ff_IntDate]? {if ff_JBSTAT not equal to 7} Have you had any other periods of full-time education since then? {if ContFT = 2}
  *Answers:* 1 Yes Yes · 2 No
- **NEWUNI** (New university/college student)
  Was this as a student at a college or university?
  *Answers:* 1 Yes Yes · 2 No
- **FTEDSTARTM**
  Can you tell me the month and year you started that/your next period of full-time education? Interviewer ENTER MONTH Instruction:
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **FTEDSTARTY4**
  Use drop down list of response options
- **FTEDEND** (FT education period ended)
  Has that period of full-time education ended?
  *Answers:* 1 Yes, ended · 2 No, not ended
- **FT2ENDM**
  Can you tell me the month and year you finished that period of full-time education? Interviewer ENTER MONTH Instruction:
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **FT2ENDY4**
  use drop down list of response options.
- **FTEDMOR**
  Have you had any other periods of full-time education since then?
  *Answers:* 1 Yes Yes · 2 No
- **FTQUALS** (Qualifications from FT education)
  Have you gained any formal qualifications from your full-time education since [ff_IntDate] ?
  *Answers:* 1 Yes · 2 No · 3 Waiting for results
- **QUALNEW** (New qualifications gained)
  What qualifications have you gained? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 University Higher Degree (e.g. MSc, PhD) · 35 PGCE · 36 First degree level qualification (e.g. BA, BSc) · 37 Foundation degree · 3 Diploma in higher education · 38 Teaching qualification for secondary/further education (excluding PGCE) · 39 Teaching qualification for primary education (excluding PGCE) · 5 Nursing or other medical qualification not yet mentioned · 6 Other higher degree · 40 Access to Higher Education (HE) Diploma · 7 A Level · 8 Welsh Baccalaureate · 9 International Baccalaureate · 10 AS Level · 41 Scottish Baccalaureate · 42 Advanced Higher · 12 Higher Grade · 13 GCSE · 14 (intentionally left blank) · 15 Credit Standard Grade (National 5 / Intermediate 2) · 32 General Standard Grade (National 4 / Intermediate 1) · 33 Foundation Standard Grade (National 3 / Access 3) · 16 Other school (inc. school leaving exam certificate or matriculation) · 17 Youth training certificate · 18 Key Skills · 19 Basic skills · 20 Entry level qualifications (Wales) · 21 Modern apprenticeship/trade apprenticeship/degree apprenticeship · 22 RSA/OCR/Clerical and commercial qualifications (e.g. typing/shorthand/book- qualifications (e.g. typing/shorthand/book- keeping/commerce) · 23 City and Guilds Certificate · 24 GNVQ/GSVQ · 43 NVQ/SVQ · 27 HNC/HND · 28 ONC/OND · 29 BTEC/BEC/TEC/EdExcel/LQL · 30 SCOTVEC, SCOTEC or SCOTBEC · 31 Other vocational, technical or professional qualification
- **NHIGHDEGR**
  Which higher degree qualification did you get?
  *Answers:* 1 Doctorate (or equivalent) · 2 Masters (or equivalent) · 3 Some other postgraduate degree or professional qualification
- **NALEVEL**
  How many A Levels (or equivalent) did you get?
- **NHIGHER**
  How many Highers (or equivalent) did you get?
- **NNAT5EQUIV**
  How many Credit Standard Grades/Intermediate 2/National 5 (or equivalent) did you get?
- **NGCSE5**
  How many GCSE grades A*-C / GCSE grades 9-4 did you get?
- **NMEGCSE**
  Did these include Maths and/or English?
  *Answers:* 1 Yes - Maths · 2 Yes - English · 3 Yes - both {if NGCSE5 > 1} · 4 No - neither
- **NAPPRENT**
  What level of apprenticeship qualification did you get? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Intermediate/Level 2/Foundation Modern · 2 Advanced/Level 3/Advanced Modern · 3 Higher/Level 4 or 5 · 4 Degree/Level 6 · 5 Degree/Level 7
- **NRSAOCR**
  What level RSA/OCR qualifications did you get? Interviewer CODE ALL THAT APPLY Instruction: Page 653 of 1038
  *Answers:* 1 RSA certificate (including Stage I,II & III) / OCR Level 1 · 2 Diploma / OCR Level 2 · 3 Advanced diploma or advanced certificate / OCR Level 3 · 4 Higher diploma / OCR Level 4
- **NCITYGLD**
  What level City and Guilds qualifications did you get? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Part 1 / Foundation · 2 Part 2 / Craft / Intermediate · 3 Part 3 / Advanced Craft / Final · 4 Part 4 / Career Extension / Full Technological Certificate
- **NGNSVQ**
  What level GNVQ/GSVQ qualifications did you get? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Foundation · 2 Intermediate Intermediate · 3 Advanced
- **NNSVQ**
  What level NVQ/SVQ qualifications did you get? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Level 1 · 2 Level 2 · 3 Level 3 · 4 Level 4 · 5 Level 5 · 6 Other NVQ/SVQ qualification
- **NBTEC**
  What level BTEC/BEC/TEC/EdExcel/LQL qualifications did you get? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 First certificate or general certificate (below level 2) · 2 First diploma or general diploma (level 2) · 3 National Certificate or National Diploma National Certificate or National Diploma level (level 3) · 4 Higher level (level 4 or higher)
- **NSCOTVEC**
  What level SCOTVEC/SCOTEC/SCOTBEC qualifications did you get? Page 657 of 1038 Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Modules towards a National Certificate · 2 First certificate or general certificate (below level 2) · 3 First diploma or general diploma (level 2) · 4 Full National Certificate(level 3) · 5 Higher level (level 4)
- **TRAINANY** (Training since last interview)
  In the last 12 months, that is since [interview month] [interview year - 1] , have you done any (other) training schemes or courses, even if they are not finished yet? Please include any part-time or evening courses, training provided by an employer, day release schemes, apprenticeships and government training schemes.
  *Answers:* 1 Yes Yes · 2 No
- **TRAINN** (Number of training periods)
  How many training schemes or courses have you been on?
- **TRWHO** (Training provider)
  Thinking about your [first/second/third] training scheme or course, was this provided by your employer either on or off the job, was it a government training scheme, a college or university degree or diploma, or was it some other type of training scheme or course? Please tell me about the three longest training schemes or courses you have been on including any that are not finished yet {if TrainN greater than 3}
  *Answers:* 1 Provided by employer · 2 Government training scheme · 3 College/University degree or diploma course · 4 Other type of training scheme or course
- **TRAINDAYS**
  During the last 12 months, on how many days did you attend that training course? Interviewer COUNT PART DAYS AS WHOLE DAYS. IF RESPONDENT ANSWERS IN WEEKS, Instruction: CONVERT ANSWER TO DAYS (MULTIPLY BY 5 AND CONFIRM WITH RESPONDENT). TYPE IN NUMBER OF DAYS
- **TRAINHRS**
  On average and not including breaks, lunch or travel time, how many hours [each/that] day did you spend on that course? Interviewer TYPE IN NUMBER OF HOURS Instruction:
- **TRAINEND** (Training ended)
  Has that training scheme or course ended?
  *Answers:* 1 Yes Yes · 2 No
- **TRAINPURP** (Purpose of training)
  For which, if any, of these reasons have you done this training? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 To help you get started in your job · 2 To improve your skills in your current job · 3 To maintain professional status and/or meet occupational standards · 4 To prepare you for a job you might do in the future · 5 To help you get a promotion · 6 Health and Safety Training · 7 For hobbies or leisure
- **TRAINQUAL**
  Did you gain any qualifications from that training scheme or course?
  *Answers:* 1 Yes · 2 No · 3 Waiting for results
- **TRQUAL**
  What qualifications did you gain from any of your training schemes or courses? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 University Higher Degree (e.g. MSc, PhD) · 35 PGCE · 36 First degree level qualification (e.g. BA, BSc) · 37 Foundation degree · 3 Diploma in higher education · 38 Teaching qualification for secondary/further education (excluding PGCE) · 39 Teaching qualification for primary education (excluding PGCE) · 5 Nursing or other medical qualification not yet mentioned · 6 Other higher degree · 40 Access to Higher Education (HE) Diploma · 7 A Level · 8 Welsh Baccalaureate · 9 International Baccalaureate · 10 AS Level · 41 Scottish Baccalaureate · 42 Advanced Higher · 12 Higher Grade · 13 GCSE · 14 (intentionally left blank) · 15 Credit Standard Grade (National 5 / Intermediate 2) · 32 General Standard Grade (National 4 / Intermediate 1) · 33 Foundation Standard Grade (National 3 Foundation Standard Grade (National 3 / Access 3) · 16 Other school (inc. school leaving exam certificate or matriculation) · 17 Youth training certificate · 18 Key Skills · 19 Basic skills · 20 Entry level qualifications (Wales) · 21 Modern apprenticeship/trade apprenticeship/degree apprenticeship · 22 RSA/OCR/Clerical and commercial qualifications (e.g. typing/shorthand/book- keeping/commerce) · 23 City and Guilds Certificate · 24 GNVQ/GSVQ · 43 NVQ/SVQ · 27 HNC/HND · 28 ONC/OND · 29 BTEC/BEC/TEC/EdExcel/LQL · 30 SCOTVEC, SCOTEC or SCOTBEC · 34 First Aid and other Health & Safety Certificates · 31 Other vocational, technical or professional qualification
- **TRHIGHDEGR**
  Which higher degree qualification did you get?
  *Answers:* 1 Doctorate (or equivalent) · 2 Masters (or equivalent) · 3 Some other postgraduate degree or professional qualification
- **TRALEVEL**
  How many A Levels (or equivalent) did you get?
- **TRHIGHER**
  How many Highers (or equivalent) did you get?
- **TRNAT5EQUV**
  How many Credit Standard Grades/Intermediate 2/National 5 (or equivalent) did you get?
- **TRGCSE5**
  How many GCSE grades A*-C/GCSE grades 9-4 did you get?
- **TRMEGCSE**
  Did these include Maths and/or English?
  *Answers:* 1 Yes - Maths · 2 Yes - English · 3 Yes - both {if TRGCSE5 > 1} · 4 No - neither
- **TRAPPRENT**
  What level of apprenticeship qualification did you get? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Intermediate/Level 2/Foundation Modern · 2 Advanced/Level 3/Advanced Modern · 3 Higher/Level 4 or 5 · 4 Degree/Level 6 · 5 Degree/Level 7
- **TRRSAOCR**
  What level RSA/OCR qualifications did you get? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 RSA certificate (including Stage I,II & III) / OCR Level 1 · 2 Diploma / OCR Level 2 · 3 Advanced diploma or advanced certificate / OCR Level 3 · 4 Higher diploma / OCR Level 4
- **TRCITYGLD**
  What level City and Guilds qualifications did you get? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Part 1 / Foundation · 2 Part 2 / Craft / Intermediate · 3 Part 3 / Advanced Craft / Final · 4 Part 4 / Career Extension / Full Technological Certificate
- **TRGNSVQ**
  What level GNVQ/GSVQ qualifications did you get? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Foundation · 2 Intermediate Intermediate · 3 Advanced
- **TRNSVQL**
  What level NVQ/SVQ qualifications did you get? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Level 1 · 2 Level 2 · 3 Level 3 · 4 Level 4 · 5 Level 5 · 6 Other NVQ/SVQ qualification
- **TRBTEC**
  What level BTEC/BEC/TEC/EdExcel/LQL qualifications did you get? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 First certificate or general certificate (below level 2) · 2 First diploma or general diploma (level 2) · 3 National Certificate or National Diploma level (level 3) · 4 Higher level (level 4 or higher)
- **TRSCOTVEC**
  What level SCOTVEC/SCOTEC/SCOTBEC qualifications did you get? Interviewer CODE ALL THAT APPLY Instruction: Page 671 of 1038
  *Answers:* 1 Modules towards a National Certificate · 2 First certificate or general certificate (below level 2) · 3 First diploma or general diploma (level 2) · 4 Full National Certificate(level 3) · 5 Higher level (level 4)
- **HEINSTNEW**
  From which higher education institution did you receive your degree? Interviewer TYPE IN ANY PART OF INSTITUTION NAME. TYPE IN MORE DETAIL TO NARROW DOWN THE Instruction: SELECTION. IF UNABLE TO CODE SELECT 'NOT LISTED'. IF ASKED WHY INSTITUTION NAME IS WANTED, SEE HELP SCREEN Help: Basic information about the institutions people attend is highly useful for researchers doing a wide variety of analyses, for example we can learn which universities/institutions do well for their students.
- **INSTOKNEW**
  Are the details reported below correct? [HEINSTNEW]
  *Answers:* 1 Yes Yes · 2 No
- **HEUKPRNNEW**
  (No question wording: the interviewer enters it or the program computes it.)
- **HEINSTIDNEW**
  (No question wording: the interviewer enters it or the program computes it.)
- **HEINST1_OTHERNEW**
  Sorry we don't seem to have the details of the institution you attended. What is/was the name of the institution, its address and postcode, or as much detail as you know? Interviewer IF ASKED WHY INSTITUTION NAME IS WANTED SEE HELP Instruction: Help: Basic information about the institutions people attend is highly useful for researchers doing a wide variety of analyses, for example we can learn which universities/institutions do well for their students.
- **HEINAMENEW** (Institution name 2)
  What are the correct details of the institution you attended? Interviewer IF ASKED WHY INSTITUTION NAME IS WANTED SEE HELP Instruction: Help: Basic information about the institutions people attend is highly useful for researchers doing a wide variety of analyses, for example we can learn which universities/institutions do well for their students.

### Module: studentloans (5 questions)

- **OLDSTUD** (College or university since 1990)
  Have you been a student at college or university at any time since 1990?
  *Answers:* 1 Yes Yes · 2 No
- **SLREPAY** (Student Loan Company repayments last year)
  In the last 12 months, have you made any repayments of a loan to the Student Loans Company? Interviewer THIS INCLUDES DEDUCTIONS FROM PAY. Instruction:
  *Answers:* 1 Yes · 2 No · 3 I do not have an outstanding Student Loan Help: once the borrower starts earning over a certain amount, and have their interest rates kept in line with the RPI which means that in real terms students pay back no more than they borrow. Do not include repayment of other loans taken out while a student.
- **SLREPAYAMT** (Last repayment amount)
  How much did you pay last time?
- **SLREPPD** (Repayment period)
  How long did that cover?
  *Answers:* 1 One week · 2 Four weeks · 3 Calendar month · 4 One year/12 months/52 weeks · 97 Other
- **SLREPPDO** (Other repayment period)
  What other period did that cover?
  *Answers:* 1 Two weeks · 2 Three weeks · 3 Two calendar months · 4 Eight times a year · 5 Nine times a year · 6 Ten times a year · 7 Three months/13 weeks · 8 Six months/26 weeks · 9 Less than once a week · 10 One off/lump sum · 96 None of these

## Young adults

### Module: youngadults (22 questions)

- **FUTUREINT** (Future questions intro)
  The next questions are about what you want to do in the future.
  *Answers:* 1 Continue Continue
- **LVHM** (Age you think when you leave home?)
  At what age would you like to leave home? Interviewer WRITE IN AGE Instruction:
- **YASOC00** (Office code (SOC2000): job like when left)
  What job would you like to do once you leave school, finish your training or finish full-time education? Interviewer WRITE IN JOB TITLE AND DESCRIBE FULLY THE SORT OF WORK Instruction:
- **OCIMPA** (Occupation: Important: Job Security)
  Different things can be important when deciding what type of occupation you want to follow. Please can you tell me how important each of the following aspects are for you. When thinking about an occupation, how important is.... Future job security?
  *Answers:* 1 Very important · 2 Important · 3 Not important · 4 Not at all important
- **OCIMPB** (Occupation: Important: High income)
  (When thinking about the occupation you want to follow, how important is...) Having a job with a high income?
  *Answers:* 1 Very important · 2 Important · 3 Not important · 4 Not at all important
- **OCIMPE** (Occupation: Important: Lot leisure time)
  (When thinking about the occupation you want to follow, how important is...) Finding an occupation that leaves you with a lot of time for leisure?
  *Answers:* 1 Very important · 2 Important · 3 Not important · 4 Not at all important
- **OCIMPF** (Occupation: Important: Interesting job)
  (When thinking about the occupation you want to follow, how important is...) Finding an occupation which interests you?
  *Answers:* 1 Very important · 2 Important · 3 Not important · 4 Not at all important
- **OCIMPI** (Occupation: Important: Contribute to soc.)
  (When thinking about the occupation you want to follow, how important is...) Finding an occupation which makes a contribution to society?
  *Answers:* 1 Very important · 2 Important · 3 Not important · 4 Not at all important
- **OCIMPK** (Occupation: Important: Time for family)
  (When thinking about the occupation you want to follow, how important is...) Finding an occupation which leaves you with enough time for family life?
  *Answers:* 1 Very important · 2 Important · 3 Not important · 4 Not at all important
- **OCIMPL** (Occupation: Important: Job help others)
  (When thinking about the occupation you want to follow, how important is...) Finding an occupation in which you can help others?
  *Answers:* 1 Very important · 2 Important · 3 Not important · 4 Not at all important
- **FUTRA** (Likelihood: Gain training/uni place)
  On a scale from 0% to 100%, where 0% means 'No chance will happen' and 100% means 'Totally likely to happen', please tell me how likely it is that the following events will happen in your life in the future. If any of the following events have already happened, just let me know. How likely is it that you will... Gain training or a University place in your preferred field?
- **FUTRB** (Likelihood: Successfully finish studies)
  (And, how likely is it that you will...) Successfully finish your training or University studies? Interviewer ENTER 0-100 Instruction:
- **FUTRC** (Likelihood: Find a suitable job)
  (And, how likely is it that you will...) Find a job in your field? Interviewer ENTER 0-100 Instruction:
- **FUTRD** (Likelihood: Be successful)
  (And, how likely is it that you will...) Be successful and get ahead? Interviewer ENTER 0-100 Instruction:
- **FUTRE** (Likelihood: Become long-term unemployed)
  (And, how likely is it that you will...) Become long-term unemployed? Interviewer ENTER 0-100 Instruction:
- **FUTRF** (Likelihood: Kept back in job)
  (And, how likely is it that you will...) Be kept back in your job due to family reasons. e.g. raising children? Interviewer ENTER 0-100 Instruction:
- **FUTRG** (Likelihood: Be self-employed)
  (And, how likely is it that you will...) Be self-employed? Interviewer ENTER 0-100 Instruction:
- **FUTRH** (Likelihood: Working abroad)
  (And, how likely is it that you will...) Work abroad at some time? Interviewer ENTER 0-100 Instruction:
- **FUTRI** (Likelihood: Marry at some time)
  (And, how likely is it that you will...) Marry (or form a civil partnership) at some time? Interviewer ENTER 0-100 Instruction:
- **FUTRJ** (Likelihood: Cohabit)
  (And, how likely is it that you will...) Live together unmarried with a partner? Interviewer ENTER 0-100 Instruction:
- **FUTRK** (Likelihood: Have a child)
  (And, how likely is it that you will...) Have a child? Interviewer ENTER 0-100 Instruction:
- **FUTRL** (Likelihood: Have several children)
  (And, how likely is it that you will...) Have several children? Interviewer ENTER 0-100 Instruction:

### Module: scyoungadults (35 questions)

- **WHORUPRO** (Important who you are: Occupation)
  We'd like to know how important various things are to your sense of who you are. Please think about each of the following and select the answer that indicates whether you think it is important, not very important or not at all important to your sense of who you are. Your occupation
  *Answers:* 1 Very important to my sense of who I am · 2 Fairly important to my sense of who I am · 3 Not very important to my sense of who I am · 4 Not at all important to my sense of who I am · 5 Doesn't apply
- **WHORUEDU** (Important who you are: Education)
  Your level of education
  *Answers:* 1 Very important to my sense of who I am · 2 Fairly important to my sense of who I am · 3 Not very important to my sense of who I am · 4 Not at all important to my sense of who I am · 5 Doesn't apply
- **WHORURAC**
  Your ethnic or racial background
  *Answers:* 1 Very important to my sense of who I am · 2 Fairly important to my sense of who I am · 3 Not very important to my sense of who I am · 4 Not at all important to my sense of who I am · 5 Doesn't apply
- **WHORUPOL** (Important who you are: Political beliefs)
  Your political beliefs
  *Answers:* 1 Very important to my sense of who I am · 2 Fairly important to my sense of who I am · 3 Not very important to my sense of who I am · 4 Not at all important to my sense of who I am · 5 Doesn't apply
- **WHORUFAM** (Important who you are: Family)
  Your family
  *Answers:* 1 Very important to my sense of who I am · 2 Fairly important to my sense of who I am · 3 Not very important to my sense of who I am · 4 Not at all important to my sense of who I am · 5 Doesn't apply
- **WHORUSEX** (Important who you are: Gender)
  Your gender
  *Answers:* 1 Very important to my sense of who I am · 2 Fairly important to my sense of who I am · 3 Not very important to my sense of who I am · 4 Not at all important to my sense of who I am · 5 Doesn't apply
- **WHORUAGE** (Important who you are: Age/life stage)
  Your age and life stage
  *Answers:* 1 Very important to my sense of who I am · 2 Fairly important to my sense of who I am · 3 Not very important to my sense of who I am · 4 Not at all important to my sense of who I am · 5 Doesn't apply
- **YPNPAL** (How many close friends)
  How many close friends would you say you have? Please enter the number.
- **YPVIRFND**
  These days, it is possible to make new friends via the internet. Do you have any close friends that you have never met in person?
  *Answers:* 1 Yes Yes · 2 No
- **YPFNDMEET**
  In a typical week, how often do you get together with friends in person (outside of school, college, university or work)?
  *Answers:* 1 Every day or almost every day · 2 Several times a week · 3 About once a week · 4 Less often
- **YPFNDONL** (Frequency socialise online with friends)
  In a typical week, how often do you get together with friends online (including on your mobile phone, on social media, or through online gaming)?
  *Answers:* 1 Every day or almost every day · 2 Several times a week · 3 About once a week · 4 Less often
- **YPSOCWEB** (Belong to social website)
  Do you belong to any social networking web-sites?
  *Answers:* 1 Yes Yes · 2 No
- **YPNETCHT**
  On a normal week day, that is Monday to Friday, how many hours do you spend chatting or interacting with friends through social media, gaming websites or apps?
  *Answers:* 1 None · 2 Less than an hour · 3 1-3 hours · 4 4-6 hours · 5 7 or more hours
- **YPNETCHTW**
  On a weekend, that is on a Saturday or Sunday, how many hours do you spend chatting or interacting with friends through social media, gaming websites or apps?
  *Answers:* 1 None · 2 Less than an hour · 3 1-3 hours · 4 4-6 hours · 5 7 or more hours
- **EATLIVU**
  The next few questions are about you and your family. In the past 7 days how many times have you eaten an evening meal together with the rest of your family who live with you?
  *Answers:* 1 None · 2 1-2 times · 3 3-5 times · 4 6-7 times
- **FAMSUP**
  Do you feel supported by your family, that is the people who live with you?
  *Answers:* 1 I feel supported by my family in most or all of the things I do · 2 I feel supported by my family in some of the things I do · 3 I do not feel supported by my family in the things I do
- **UPSET**
  Suppose you felt upset or worried about something and you wanted to talk about it. Who would you turn to first within your family? Please select one answer only.
  *Answers:* 1 Mum · 7 Step-mum · 2 Dad · 8 Step-dad · 3 A brother or sister · 9 A step-brother or step-sister · 4 Another relative living with you · 5 Another relative not living with you · 6 No-one within my family
- **LATE** (Past month: times out after 9.00 pm?)
  Some young people who still live at home keep their parents informed about where they are. In the past month, how many times have you stayed out after 9.00pm at night without your parents knowing where you were? Page 883 of 1038
  *Answers:* 1 Never · 2 1 - 2 times · 3 3 - 9 times · 4 10 or more times
- **YPESTA** (I feel I have a number good qualities)
  Please say whether you strongly agree, agree, disagree, or strongly disagree, that the following statements apply to yourself. I feel I have a number of good qualities
  *Answers:* 1 Strongly agree · 2 Agree · 3 Disagree · 4 Strongly disagree
- **YPESTI** (I don't have much to be proud of)
  I feel that I do not have much to be proud of
  *Answers:* 1 Strongly agree · 2 Agree · 3 Disagree · 4 Strongly disagree
- **YPESTB** (I certainly feel useless at times)
  I certainly feel useless at times
  *Answers:* 1 Strongly agree · 2 Agree · 3 Disagree · 4 Strongly disagree
- **YPESTJ** (I am as able as most people)
  I am able to do things as well as most other people
  *Answers:* 1 Strongly agree · 2 Agree · 3 Disagree · 4 Strongly disagree
- **YPESTC** (I am a likeable person)
  I am a likeable person
  *Answers:* 1 Strongly agree · 2 Agree · 3 Disagree · 4 Strongly disagree
- **YPESTK** (I can usually solve my own problems)
  I can usually solve my own problems
  *Answers:* 1 Strongly agree · 2 Agree · 3 Disagree · 4 Strongly disagree
- **YPESTE** (I am inclined to feel I am a failure)
  All in all, I am inclined to feel I am a failure
  *Answers:* 1 Strongly agree · 2 Agree · 3 Disagree · 4 Strongly disagree
- **YPESTF** (At times I feel I am no good at all)
  At times I feel I am no good at all
  *Answers:* 1 Strongly agree · 2 Agree · 3 Disagree · 4 Strongly disagree
- **YAJBSRV** (Used career advice)
  Thinking about any information, advice or guidance which you may have received over the past 12 months about making decisions for your future job or career, have you used or spoken to any of the following... Please select all that apply.
  *Answers:* 1 Friends and/or relatives · 9 Teacher, lecturer or tutor · 10 School or college careers advisor · 3 Local Connexions Service/Local Careers Service · 4 Apprenticeships website · 11 The National Career Service · 12 Find a Job Service · 8 Job Centre Plus · 7 Anyone else · 96 None of the above
- **EVRALC** (Ever had an alcoholic drink)
  Have you ever had an alcoholic drink? That is a whole drink, not just a sip.
  *Answers:* 1 Yes Yes · 2 No
- **DKLM** (Past month: how many alcoholic drinks?)
  How many times in the last four weeks have you had an alcoholic drink?
  *Answers:* 1 Most days · 2 Once or twice a week · 3 2 or 3 times · 4 Once only · 5 Never
- **FIVEALCDR**
  Thinking back over the last four weeks, how many times (if any) have you had five or more drinks on one occasion? (A 'drink' is one pint/bottle/can of beer or cider, 2 alcopops, one small glass of wine, a single measure of spirits).
  *Answers:* 1 None · 2 Once · 3 Twice · 4 Three to five times · 5 Six to nine times · 6 Ten times or more
- **DRNK4W**
  On how many occasions during the last 4 weeks (if any) have you been intoxicated or drunk from drinking alcohol, for example staggered when walking, not being able to speak properly, throwing up or not remembering what happened?
  *Answers:* 1 0 · 2 1-2 · 3 3-5 · 4 6-9 · 5 10-19 · 6 20-39 · 7 40 or more
- **DRGSOL** (Last year: Glue/solvent sniffing)
  In the last 12 months, that is since 1/ [interview month] / [interview year - 1] , have you tried any of the following...? Glue/solvent sniffing?
  *Answers:* 1 Yes Yes · 2 No
- **DRGMJ** (Last year: Cannabis)
  (Since 1/ [interview month] / [interview year - 1] , have you tried...) Cannabis (also known as marijuana, dope, hash or skunk)?
  *Answers:* 1 Yes Yes · 2 No
- **DRGOTH** (Last year: Other drugs)
  (Since 1/ [interview month] / [interview year - 1] , have you tried...) Any other illegal drug (including ecstasy, cocaine, speed)?
  *Answers:* 1 Yes Yes · 2 No
- **FRDRG** (Frequency of drug use)
  Since 1/ [interview month] / [interview year - 1] , how many times have you used or taken any illegal drugs?
  *Answers:* 1 Never · 2 Once or twice · 3 Three or four times · 4 Five to ten times · 5 More than ten times

## Health and wellbeing

### Module: disability (4 questions)

- **INTHEALTH** (Health module intro)
  Next, we have some questions about your health.
  *Answers:* 1 Continue Continue
- **HEALTH** (Long-standing illness or disability)
  Do you have any long-standing physical or mental impairment, illness or disability? By 'long-standing' I mean anything that has troubled you over a period of at least 12 months or that is likely to trouble you over a period of at least 12 months.
  *Answers:* 1 Yes Yes · 2 No Help:
- **DISDIF** (Type of impairment or disability)
  'Even though you don't have any long-standing health problems, do {if HEALTH = 2}' 'Do {if HEALTH <> 2}' you have any health problems or disabilities that mean you have substantial difficulties with any of the following areas of your life? Interviewer PROBE FOR ANY OTHERS Instruction: CODE ALL THAT APPLY
  *Answers:* 1 Mobility (moving around at home and Mobility (moving around at home and walking) walking) · 2 Lifting, carrying or moving objects · 3 Manual dexterity (using your hands to carry out everyday tasks) · 4 Continence (bladder and bowel control) · 5 Hearing (apart from using a standard Hearing (apart from using a standard hearing aid) hearing aid) · 6 Sight (apart from wearing standard Sight (apart from wearing standard glasses) glasses) · 7 Communication or speech problems · 8 Memory or ability to concentrate, learn or Memory or ability to concentrate, learn or understand understand · 9 Recognising when you are in physical Recognising when you are in physical danger danger · 10 Your physical co-ordination (e.g. balance) · 11 Difficulties with own personal care (e.g. getting Difficulties with own personal care dressed, taking a bath or shower) · 12 Other health problem or disability · 96 None of these
- **DISSEV** (Severity of impairment or disability)
  How much difficulty do you have with '[DisDif]'? Would you say... Interviewer READ OUT Instruction:
  *Answers:* 1 Some difficulty · 2 A lot of difficulty · 3 Unable to do this?

### Module: annualhealthconditions (21 questions)

- **FHGYCONDEVER**
  Has a doctor or other health professional ever told you that you have any of these period problems or gynaecological problems? Please just tell me the numbers that apply. Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Ovarian cancer · 2 Uterine/endometrial cancer · 3 Cervical cancer · 4 Endometriosis · 5 A pelvic infection · 6 Ovarian cyst(s) · 7 A prolapse · 8 Fibroids · 97 Other period problem or gynaecological problem · 96 None of these
- **FHGYCONDAEVER**
  What age were you when you were first told you had [FHGYCONDEVER] ? Interviewer ENTER AGE Instruction:
- **FHGYCONDSEVER**
  Do you still have FHGYCONDEVER ?
  *Answers:* 1 Yes Yes · 2 No
- **MHCONDN**
  Since [ff_IntDate] has a doctor or other health professional newly diagnosed you as having any of these conditions? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 8 A phobia · 9 Panic attacks · 6 Post-traumatic stress disorder · 19 Generalised anxiety disorder · 10 Attention deficit hyperactivity disorder (ADHD) or Attention deficit disorder (ADD) · 4 Bipolar disorder (or 'manic depression') · 2 Depression · 11 Post-natal depression · 12 Dementia (including Alzheimer’s) · 5 An eating disorder · 13 Nervous breakdown · 14 A personality disorder · 3 Psychosis or schizophrenia · 15 Obsessive compulsive disorder (OCD) · 16 Seasonal affective disorder · 17 Alcohol or drug dependence · 18 Any other anxiety disorder · 97 Any other emotional, nervous or psychiatric problem or condition · 96 None of these
- **MHCONDNOANX** (Anxiety disorder: other)
  What other anxiety disorder has a doctor or other health professional told you that you had? Interviewer WRITE IN Instruction:
- **MHCONDNO**
  What other emotional, nervous or psychiatric problem or condition has a doctor or other health professional told you that you had? Interviewer WRITE IN Instruction:
- **HCONDNEW**
  And since [ff_IntDate] has a doctor or other health professional newly diagnosed you as having any of the following conditions? Please just tell me the numbers that apply. Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Asthma · 2 Arthritis · 3 Congestive heart failure · 4 Coronary heart disease · 5 Angina · 6 Heart attack or myocardial infarction · 7 Stroke · 8 Emphysema · 11 Chronic bronchitis · 21 COPD (Chronic Obstructive Pulmonary Disease) · 28 Cystic Fibrosis · 10 Hypothyroidism or an under-active thyroid · 12 Any kind of liver condition · 13 Cancer or malignancy · 14 Diabetes · 15 Epilepsy · 16 High blood pressure/hypertension · 19 Multiple Sclerosis · 20 HIV · 23 Chronic kidney disease · 24 Conditions affecting the brain and nerves, such as Parkinson's disease, motor neurone disease, a learning disability or cerebral palsy · 29 Problems with your spleen · 26 Sickle cell disease · 27 Very overweight (a BMI of 40 or above) · 97 Other long standing/chronic condition · 96 None of these
- **HCONDNEWO**
  What other long standing/chronic health conditions has a doctor or other health professional told you that you had? Interviewer WRITE IN OTHER HEALTH CONDITION(S) Instruction:
- **ARTHTYPN** (Type of arthritis)
  What type of arthritis was that?
  *Answers:* 1 Osteoarthritis · 2 Rheumatoid arthritis · 3 Other type of arthritis · 4 More than one of the above · 5 Don't know
- **CANCERTYPN** (Type of cancer)
  What type of cancer or malignancy was that? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Bowel/colorectal · 2 Lung · 3 Breast · 4 Prostate {if demographics.PSEX=1 · 5 Liver · 6 Skin cancer or melanoma · 8 Blood or bone marrow cancer, such as leukaemia · 7 Other
- **DIABETESTYPN** (Type of diabetes)
  What type of diabetes was that?
  *Answers:* 1 Type 1 diabetes · 2 Type 2 diabetes · 3 Gestational diabetes / during pregnancy · 4 Other type of diabetes · 5 More than one of the above · 6 Don't know
- **BRAINNERVTYPN**
  What type of brain or nerve condition was that? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Parkinson's disease · 2 Motor Neurone disease · 4 A learning disability · 5 Cerebral palsy · 6 Other
- **SPLEENOUTN** (Spleen removed)
  Since [ff_IntDate] , have you had your spleen removed?
  *Answers:* 1 Yes Yes · 2 No
- **HCONDNCODE** (Health condition)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Asthma · 3 Congestive heart failure · 4 Coronary heart disease · 5 Angina · 6 Heart attack or myocardial infarction · 7 Stroke · 8 Emphysema · 10 Hypothyroidism or an under-active thyroid · 11 Chronic bronchitis · 12 Any kind of liver condition · 15 Epilepsy · 16 High blood pressure/hypertension · 19 Multiple Sclerosis · 20 H.I.V. · 21 COPD (Chronic Obstructive Pulmonary Disease) · 23 Osteoarthritis · 24 Rheumatoid arthritis · 25 Other arthritis · 26 Bowel/colorectal cancer · 27 Lung cancer · 28 Breast cancer · 29 Prostate cancer · 30 Liver cancer · 31 Skin cancer or melanoma · 32 Other cancer · 33 Type 1 diabetes · 34 Type 2 diabetes · 35 Gestational diabetes/during pregnancy · 36 Other diabetes · 38 Depression · 39 Psychosis or schizophrenia · 40 Bipolar disorder or manic depression · 41 An eating disorder · 42 Post-traumatic stress disorder · 66 A phobia · 67 Panic attacks · 68 Attention deficit hyperactivity disorder (ADHD) or Attention deficit disorder (ADD) · 69 Post-natal depression · 70 Dementia (including Alzheimer’s) · 71 Nervous breakdown · ... (60 options)
- **HCONDNS**
  Are you still {if HCONDNCODE=88} Do you still have {if HCONDNCODE<>88} [HCONDNCODE] ?
  *Answers:* 1 Yes Yes · 2 No
- **HOSPC**
  Thinking of being {if HCondncode = 88} your {if HCondncode <> 88} [HCondncode] , have you been in hospital or clinic as an in-patient overnight or longer since [ff_IntDate] because of this health condition?
  *Answers:* 1 Yes Yes · 2 No
- **HOSPDC**
  How many days have you spent in hospital or clinic as an in-patient since [ff_IntDate] because of your {if HCondncode <> 88} being {if HCondncode = 88} [HCONDNCODE] ? Interviewer ENTER NUMBER OF DAYS Instruction:
- **SPLEENOUTP**
  According to our records you have previously mentioned that you have been diagnosed with problems with your spleen in the past. Since [ff_IntDate] , have you had your spleen removed?
- **HCONDP**
  According to our records you have previously mentioned that you have been diagnosed with [ff_prevhcondstil] in the past. {if if ff_prevhcondstil86 <> 1 | ff_prevhcondstil88 <> 1} Are you still {if ff_prevhcondstil = 88} Do you still have {if ff_prevhcondstil <> 88} [ff_prevhcondstil] ?
  *Answers:* 1 Yes Yes · 2 No
- **HOSPCP**
  Thinking of your {if ff_prevhcondstil <>88} Thinking of being {if ff_prevhcondstil = 88} [ff_prevhcondstil] , have you been in hospital or clinic as an inpatient overnight or longer since [ff_IntDate] because of this health condition?
  *Answers:* 1 Yes Yes · 2 No
- **HOSPDCP**
  How many days have you spent in hospital or clinic as an in-patient since [ff_IntDate] because of being {if ff_prevhcondstil = 88} because of your {if ff_prevhcondstil <>88} [ff_prevhcondstil] ? Interviewer ENTER NUMBER OF DAYS Instruction:

### Module: healthconditionsall (15 questions)

- **FHGYCOND**
  Has a doctor or other health professional ever told you that you have any of these period problems or gynaecological problems? Please just tell me the numbers that apply. Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Ovarian cancer · 2 Uterine/endometrial cancer · 3 Cervical cancer · 4 Endometriosis · 5 A pelvic infection · 6 Ovarian cyst(s) · 7 A prolapse · 8 Fibroids · 97 Other period problem or gynaecological problem · 96 None of these
- **FHGYCONDO**
  What other period problems or gynaecological problems has a doctor or other health professional told you that you had? Interviewer WRITE IN Instruction:
- **MHCOND**
  Has a doctor or other health professional ever told you that you have any of these conditions? Please just tell me the numbers that apply. Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 8 A phobia · 9 Panic attacks · 6 Post-traumatic stress disorder · 19 Generalised anxiety disorder · 10 Attention deficit hyperactivity disorder (ADHD) or Attention deficit disorder (ADD) · 4 Bipolar disorder (or 'manic depression') · 2 Depression · 11 Post-natal depression · 12 Dementia (including Alzheimer’s) · 5 An eating disorder · 13 Nervous breakdown · 14 A personality disorder · 3 Psychosis or schizophrenia · 15 Obsessive compulsive disorder (OCD) · 16 Seasonal affective disorder · 17 Alcohol or drug dependence · 18 Any other anxiety disorder · 97 Any other emotional, nervous or psychiatric problem or condition · 96 None of these
- **MHCONDOANX**
  What other anxiety disorder has a doctor or health professional told you that you had? Interviewer WRITE IN Instruction:
- **MHCONDO** (Mental health conditions: Other)
  What other emotional, nervous or psychiatric problem or condition has a doctor or other health professional told you that you had? Interviewer WRITE IN Instruction:
- **HCOND** (Diagnosed health conditions)
  And has a doctor or other health professional ever told you that you have any of these conditions? Please just tell me the numbers that apply. Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Asthma · 2 Arthritis · 3 Congestive heart failure · 4 Coronary heart disease · 5 Angina · 6 Heart attack or myocardial infarction · 7 Stroke · 8 Emphysema · 11 Chronic bronchitis · 21 COPD (Chronic Obstructive Pulmonary Disease) · 28 Cystic Fibrosis · 10 Hypothyroidism or an under-active thyroid · 12 Any kind of liver condition · 13 Cancer or malignancy · 14 Diabetes · 15 Epilepsy · 16 High blood pressure/hypertension · 19 Multiple Sclerosis · 20 H.I.V. · 23 Chronic kidney disease · 24 Conditions affecting the brain and nerves, such as Parkinson's disease, motor neurone disease, a learning disability or cerebral palsy · 29 Problems with your spleen · 26 Sickle cell disease · 27 Very overweight (a BMI of 40 or above) · 18 Other long standing/chronic condition · 96 None of these
- **HCONDO** (Has other health condition)
  What other health conditions has a doctor or other health professional told you that you had? Interviewer WRITE IN OTHER HEALTH CONDITION(S) Instruction:
- **ARTHTYP** (Type of arthritis)
  What type of arthritis was that?
  *Answers:* 1 Osteoarthritis · 2 Rheumatoid arthritis · 3 Other type of arthritis · 4 More than one of the above · 5 Don't know
- **CANCERTYP** (Type of cancer)
  What type of cancer or malignancy was that? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Bowel/colorectal · 2 Lung · 3 Breast · 4 Prostate {if demographics.PSEX = 1} · 5 Liver · 6 Skin cancer or melanoma · 8 Blood or bone marrow cancer, such as leukaemia · 9 Cervical {if demographics.PSEX = 2} · 10 Uterine/endometrial {if demographics.PSEX = 2} · 11 Ovarian {if demographics.PSEX = 2} · 7 Other
- **DIABETESTYP** (Type of diabetes)
  What type of diabetes was that?
  *Answers:* 1 Type 1 diabetes · 2 Type 2 diabetes · 3 Gestational diabetes / during pregnancy · 4 Other type of diabetes · 5 More than one of the above · 6 Don't know
- **BRAINNERVTYP**
  What type of brain or nerve condition was that? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Parkinson's disease · 2 Motor Neurone disease · 4 A learning disability · 5 Cerebral palsy · 6 Other
- **SPLEENOUT** (Spleen removed)
  Have you had your spleen removed?
  *Answers:* 1 Yes; Yes; · 2 No;
- **HCONDCODE** (Health condition)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Asthma · 3 Congestive heart failure · 4 Coronary heart disease · 5 Angina · 6 Heart attack or myocardial infarction · 7 Stroke · 8 Emphysema · 10 Hypothyroidism or an under-active thyroid · 11 Chronic bronchitis · 12 Any kind of liver condition · 15 Epilepsy · 16 High blood pressure/hypertension · 19 Multiple sclerosis · 20 H.I.V. · 21 COPD (Chronic Obstructive Pulmonary Disease) · 23 Osteoarthritis · 24 Rheumatoid arthritis · 25 Other arthritis · 26 Bowel/colorectal cancer · 27 Lung cancer · 28 Breast cancer · 29 Prostate cancer · 30 Liver cancer · 31 Skin cancer or melanoma · 32 Other cancer · 33 Type 1 diabetes · 34 Type 2 diabetes · 35 Gestational diabetes/during pregnancy · 36 Other diabetes · 38 Depression · 39 Psychosis or schizophrenia · 40 Bipolar disorder or manic depression · 41 An eating disorder · 42 Post-traumatic stress disorder · 66 A phobia · 67 Panic attacks · 68 Attention deficit hyperactivity disorder (ADHD) or Attention deficit disorder (ADD) · 69 Post-natal depression · 70 Dementia (including Alzheimer's) · 71 Nervous breakdown · ... (69 options)
- **HCONDA** (Age told had health condition)
  What age were you when you were first told you had a {if HCondcode = (6|7)} were {if HCondcode = 88} had {if HCondcode <> (6|7|88)} [HCondcode] ? Interviewer ENTER AGE Instruction:
- **HCONDS** (Still have health condition)
  Are you still {if HCondcode = 88} Do you still have {if HCondcode <> 88} [HCondCode] ?
  *Answers:* 1 Yes; Yes; · 2 No;

### Module: healthserviceuse (5 questions)

- **HL2GP** (Visited GP in last 12 months)
  In the last 12 months, approximately how many times have you talked to, or visited a GP or family doctor about your own health? Please do not include any visits to a hospital.
  *Answers:* 0 None · 1 One or two · 2 Three to five · 3 Six to ten · 4 More than ten
- **HL2HOP** (Hosp or clinic out-patient last 12 months)
  And in the last 12 months, approximately how many times have you attended a hospital or clinic as an out- patient or day patient? Please do not include any visits to accident and emergency.
  *Answers:* 0 None · 1 One or two · 2 Three to five · 3 Six to ten · 4 More than ten
- **HOSP** (Hosp or clinic in-patient last 12 months)
  In the last 12 months, have you been in a hospital or clinic as an in-patient overnight or longer? Please include any stays for childbirth. {if (DEMOGRAPHICS.Psex = 2) & DEMOGRAPHICS.PDVAge > 15 & DEMOGRAPHICS.PDVAge < 50)}
  *Answers:* 1 Yes Yes · 2 No
- **HOSPD** (In-patient number of days)
  In the last 12 months, in all, how many days have you spent in a hospital or clinic as an in-patient?
- **HOSPCH** (In-patient childbirth)
  Was any of this for childbirth?
  *Answers:* 1 Yes, all of it · 2 Yes, some of it · 3 No

### Module: scasf12 (12 questions)

- **SCSF1** (General health)
  In general, would you say your health is...
  *Answers:* 1 Excellent · 2 Very good Very good · 3 Good · 4 Fair · 5 Poor
- **SCSF2A** (Health limits moderate activities)
  The following questions are about activities you might do during a typical day. Does your health now limit you in these activities? If so, how much? Moderate activities, such as moving a table, pushing a vacuum cleaner, bowling or playing golf
  *Answers:* 1 Yes, limited a lot · 2 Yes, limited a little · 3 No, not limited at all
- **SCSF2B** (Health limits several flights of stairs)
  Climbing several flights of stairs
  *Answers:* 1 Yes, limited a lot · 2 Yes, limited a little · 3 No, not limited at all
- **SCSF3A** (Last 4 weeks: Physical health limits amount of work)
  During the past 4 weeks, how much of the time have you had any of the following problems with your work or other regular daily activities as a result of your physical health? Accomplished less than you would like
  *Answers:* 1 All of the time · 2 Most of the time · 3 Some of the time · 4 A little of the time · 5 None of the time
- **SCSF3B** (Last 4 weeks: Physical health limits kind of work)
  Were limited in the kind of work or other activities
  *Answers:* 1 All of the time · 2 Most of the time · 3 Some of the time · 4 A little of the time · 5 None of the time
- **SCSF4A** (Last 4 weeks: Mental health meant accomplished less)
  During the past 4 weeks, how much of the time have you had any of the following problems with your work or other regular daily activities as a result of any emotional problems (such as feeling depressed or anxious)? Accomplished less than you would like
  *Answers:* 1 All of the time · 2 Most of the time · 3 Some of the time · 4 A little of the time · 5 None of the time
- **SCSF4B**
  Did work or other activities less carefully than usual
  *Answers:* 1 All of the time · 2 Most of the time · 3 Some of the time · 4 A little of the time · 5 None of the time
- **SCSF5** (Last 4 weeks: Pain interfered with work)
  During the past 4 weeks, how much did pain interfere with your normal work (including both work outside the home and housework)?
  *Answers:* 1 Not at all · 2 A little bit · 3 Moderately Moderately · 4 Quite a bit · 5 Extremely
- **SCSF6A** (Last 4 weeks: Felt calm and peaceful)
  These questions are about how you feel and how things have been with you during the past 4 weeks. For each question, please give the one answer that comes closest to the way you have been feeling. How much of the time during the past 4 weeks... Have you felt calm and peaceful?
  *Answers:* 1 All of the time · 2 Most of the time · 3 Some of the time · 4 A little of the time · 5 None of the time
- **SCSF6B** (Last 4 weeks: Had a lot of energy)
  Did you have a lot of energy?
  *Answers:* 1 All of the time · 2 Most of the time · 3 Some of the time · 4 A little of the time · 5 None of the time
- **SCSF6C** (Last 4 weeks: Felt downhearted and depressed)
  Have you felt downhearted and depressed?
  *Answers:* 1 All of the time · 2 Most of the time · 3 Some of the time · 4 A little of the time · 5 None of the time
- **SCSF7**
  During the past 4 weeks, how much of the time has your physical health or emotional problems interfered with your social activities (like visiting friends, relatives)?
  *Answers:* 1 All of the time · 2 Most of the time · 3 Some of the time · 4 A little of the time · 5 None of the time

### Module: scaghq (12 questions)

- **SCGHQA** (GHQ: concentration)
  The next questions are about how you have been feeling over the last few weeks. Have you recently been able to concentrate on whatever you're doing?
  *Answers:* 1 Better than usual · 2 Same as usual · 3 Less than usual · 4 Much less than usual
- **SCGHQB** (GHQ: loss of sleep)
  Have you recently lost much sleep over worry?
  *Answers:* 1 Not at all · 2 No more than usual · 3 Rather more than usual · 4 Much more than usual
- **SCGHQC** (GHQ: playing a useful role)
  Have you recently felt that you were playing a useful part in things?
  *Answers:* 1 More so than usual · 2 Same as usual · 3 Less so than usual · 4 Much less than usual
- **SCGHQD** (GHQ: capable of making decisions)
  Have you recently felt capable of making decisions about things?
  *Answers:* 1 More so than usual · 2 Same as usual · 3 Less so than usual Less so than usual · 4 Much less capable Much less capable
- **SCGHQE** (GHQ: constantly under strain)
  Have you recently felt constantly under strain?
  *Answers:* 1 Not at all · 2 No more than usual · 3 Rather more than usual · 4 Much more than usual
- **SCGHQF** (GHQ: problem overcoming difficulties)
  Have you recently felt you couldn't overcome your difficulties?
  *Answers:* 1 Not at all · 2 No more than usual · 3 Rather more than usual · 4 Much more than usual
- **SCGHQG** (GHQ: enjoy day-to-day activities)
  Have you recently been able to enjoy your normal day-to-day activities?
  *Answers:* 1 More so than usual · 2 Same as usual · 3 Less so than usual · 4 Much less than usual
- **SCGHQH** (GHQ: ability to face problems)
  Have you recently been able to face up to problems?
  *Answers:* 1 More so than usual · 2 Same as usual · 3 Less able than usual · 4 Much less able
- **SCGHQI** (GHQ: unhappy or depressed)
  Have you recently been feeling unhappy or depressed?
  *Answers:* 1 Not at all · 2 No more than usual · 3 Rather more than usual · 4 Much more than usual
- **SCGHQJ** (GHQ: losing confidence)
  Have you recently been losing confidence in yourself?
  *Answers:* 1 Not at all · 2 No more than usual · 3 Rather more than usual · 4 Much more than usual
- **SCGHQK** (GHQ: believe worthless)
  Have you recently been thinking of yourself as a worthless person?
  *Answers:* 1 Not at all · 2 No more than usual · 3 Rather more than usual · 4 Much more than usual
- **SCGHQL** (GHQ: general happiness)
  Have you recently been feeling reasonably happy, all things considered?
  *Answers:* 1 More so than usual · 2 About the same as usual · 3 Less so than usual · 4 Much less than usual

### Module: scasatisfaction (5 questions)

- **SCLFSAT1** (Satisfaction with health)
  Here are some questions about how you feel about your life. Please choose the number which you feel best describes how dissatisfied or satisfied you are with the following aspects of your current situation. Your health.
  *Answers:* 1 Completely dissatisfied · 2 Mostly dissatisfied · 3 Somewhat dissatisfied · 4 Neither satisfied nor dissatisfied · 5 Somewhat satisfied · 6 Mostly satisfied · 7 Completely satisfied
- **SCLFSAT2** (Satisfaction with income)
  The income of your household.
  *Answers:* 1 Completely dissatisfied · 2 Mostly dissatisfied · 3 Somewhat dissatisfied · 4 Neither satisfied nor dissatisfied · 5 Somewhat satisfied · 6 Mostly satisfied · 7 Completely satisfied
- **SCLFSAT3** (Satisfaction with: house/flat)
  Your house/flat.
  *Answers:* 1 Completely dissatisfied · 2 Mostly dissatisfied · 3 Somewhat dissatisfied · 4 Neither satisfied nor dissatisfied · 5 Somewhat satisfied · 6 Mostly satisfied · 7 Completely satisfied
- **SCLFSAT7** (Satisfaction with amount of leisure time)
  The amount of leisure time you have.
  *Answers:* 1 Completely dissatisfied · 2 Mostly dissatisfied · 3 Somewhat dissatisfied · 4 Neither satisfied nor dissatisfied · 5 Somewhat satisfied · 6 Mostly satisfied · 7 Completely satisfied
- **SCLFSATO** (Satisfaction with life overall)
  Your life overall.
  *Answers:* 1 Completely dissatisfied · 2 Mostly dissatisfied · 3 Somewhat dissatisfied · 4 Neither satisfied nor dissatisfied · 5 Somewhat satisfied · 6 Mostly satisfied · 7 Completely satisfied

## Caring for others

### Module: caringearly (16 questions)

- **AIDHHEAR** (Cares for someone in household)
  Is there anyone living with you who is sick, disabled or elderly whom you look after or give special help to (for example, a sick, disabled or elderly relative, husband, wife or friend etc)?
  *Answers:* 1 Yes Yes · 2 No Help: have been looking after this person for a long time or because they view it as a natural obligation to look after a close relative, or because they think it normal to provide special care for the elderly. In some cases you may already know of someone in the household who is infirm or disabled. If you have reason to believe that someone within the household is receiving regular care because of age, infirmity or disability but this is not reported by the respondent you should ask 'And what about (NAME OF PERSON)? Do you look after them at all?' If the respondent does not agree, code answer given.
- **AIDHUAEAR** (PNO of (person) cared for)
  Who do you look after? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 1] · 2 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 2] · 3 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 3] · 4 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 4] · 5 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 5] · 6 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 6] · 7 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 7] · 8 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 8] · 9 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 9] · 10 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 10] · 11 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 11] · 12 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 12] · 13 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 13] · 14 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 14] · 15 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 15] · 16 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 16]
- **AIDXHHEAR** (Non-residents cared for)
  Do you provide some regular service or help for any sick, disabled or elderly person not living with you? Interviewer EXCLUDE HELP PROVIDED IN COURSE OF EMPLOYMENT Instruction:
  *Answers:* 1 Yes Yes · 2 No Help: they provide care unpaid outside working hours. Exclude work in drop-in centres, luncheon clubs or meals on wheels. Include any service provided including visiting, sitting with them, keeping company, taking out, checking whether or not they are alright, helping with bills etc, as well as help with housework, cooking and personal care (e.g. washing or dressing). Include only one-to -one caring so that if, for instance, someone helps with meals-on-wheels or driving people to hospital this, in itself, does not count since they may be seeing different people each day. If, on the other hand they are paired off with one specific elderly/disabled person, this would count. Include here cases where person cared for is in the same building as respondent but lives separately (e.g. a 'granny flat' or annexe). Some respondents will be caring for people as a voluntary worker rather than as a friend or relative. If caring for two parents living together, count each separately.
- **NAIDXHHEAR** (Number of non-residents cared for)
  How many people do you care for?
- **AIDHU1EAR** (Caring: relation to 1st non-res dependent)
  Who is the first person that you look after or help? (What is their relationship to you?) Interviewer CODE RELATIONSHIP OF FIRST PERSON MENTIONED TO RESPONDENT Instruction:
  *Answers:* 1 Parent/parent-in-law · 2 Grandparent · 3 Aunt/uncle · 4 Other relative · 5 Friend or neighbour · 6 Client(s) of voluntary organisation · 7 Partner/spouse · 8 Former partner/spouse · 97 Other
- **AIDHU2EAR**
  Who is the second person that you look after or help? (What is their relationship to you?) Interviewer CODE RELATIONSHIP OF SECOND PERSON MENTIONED TO RESPONDENT Instruction:
  *Answers:* 1 Parent/parent-in-law · 2 Grandparent · 3 Aunt/uncle · 4 Other relative · 5 Friend or neighbour · 6 Client(s) of voluntary organisation · 7 Partner/spouse · 8 Former partner/spouse · 97 Other
- **AIDHRSEAR** (Hours per week spent caring)
  Now thinking about everyone who you look after or provide help for, both those living with you and not living with you - in total, how many hours do you spend each week looking after or helping them? Interviewer IF IT VARIES PROBE WHETHER USUALLY UNDER OR OVER 20 HOURS A WEEK Instruction: INCLUDE CARE BOTH INSIDE AND OUTSIDE HOUSEHOLD
  *Answers:* 1 0 - 4 hours per week · 2 5 - 9 hours per week · 3 10 - 19 hours per week · 4 20 - 34 hours per week · 5 35 - 49 hours per week · 6 50 - 99 hours per week · 7 100 or more hours per week/continuous care · 8 Varies under 20 hours · 9 Varies 20 hours or more · 97 Other Help: total time spent on both together should be entered. Include any travelling time or time spent sleeping at dependant's house if dependant is outside carer's household. If continuous care is given use code 7
- **AIDEFTEAR** (Caring prevents paid employment)
  Thinking about everyone who lives with you that you look after or provide help for - does this extra work looking after [NAME(S)] prevent you from doing a paid job or as much paid work as you might like to do? Would you say you are... Interviewer READ OUT Instruction:
  *Answers:* 1 Unable to work at all · 2 Unable to do as much paid work as you might · 3 Or this doesn't prevent you from working?
- **CASCHEAR** (Misses school to care for someone)
  How often do you have to miss school {if EDUCATIONALASPIRATIONS.EDTYPE = 1} / sixth form college {if EDUCATIONALASPIRATIONS.EDTYPE = 2} / further education college {if EDUCATIONALASPIRATIONS.EDTYPE = 3} to look after {NAME(S)} ? Interviewer READ OUT Instruction:
  *Answers:* 1 Never · 2 Once a week or more often · 3 Once or twice a month
- **ABCARHHEAR** (Activity-based caring: household activities)
  Now think about anyone - either living with you or not living with you - who is sick, disabled or elderly whom you look after or give special help to. Typically, how many hours do you spend on the following care activities for them each week? Household activities (such as cooking, cleaning, laundry) Interviewer ENTER NUMBER OF HOURS Instruction: ROUND UP TO NEAREST HOUR IF NONE ENTER 0 Help: Do not include anything as part of paid employment. Occasionally a person may not think of the care they provide as special because they either may have been looking after this person for a long time or because they view it as a natural obligation to look after a close relative, or because they think it normal to provide special care for the elderly. However, this type of caring should be included here. Exclude any care given in the course of employment (e.g. as a social worker or home help) but include if you provide care unpaid outside working hours. Include time spent sleeping at this person's house as 'other caring task'. Exclude work in drop-in centres, luncheon clubs or meals on wheels.
- **ABCARPEREAR** (Activity-based caring: personal care)
  Personal care (such as dressing, washing, medication) Interviewer ENTER NUMBER OF HOURS Instruction: ROUND UP TO NEAREST HOUR IF NONE ENTER 0 Help: Do not include anything as part of paid employment. Occasionally a person may not think of the care they provide as special because they either may have been looking after this person for a long time or because they view it as a natural obligation to look after a close relative, or because they think it normal to provide special care for the elderly. However, this type of caring should be included here. Exclude any care given in the course of employment (e.g. as a social worker or home help) but include if you provide care unpaid outside working hours. Include time spent sleeping at this person's house as 'other caring task'. Exclude work in drop-in centres, luncheon clubs or meals on wheels.
- **ABCARPRACEAR**
  Providing practical support (help getting around, finances, appointments) Interviewer ENTER NUMBER OF HOURS Instruction: ROUND UP TO NEAREST HOUR IF NONE ENTER 0 Help: Do not include anything as part of paid employment. Occasionally a person may not think of the care they provide as special because they either may have been looking after this person for a long time or because they view it as a natural obligation to look after a close relative, or because they think it normal to provide special care for the elderly. However, this type of caring should be included here. Exclude any care given in the course of employment (e.g. as a social worker or home help) but include if you provide care unpaid outside working hours. Include time spent sleeping at this person's house as 'other caring task'. Exclude work in drop-in centres, luncheon clubs or meals on wheels.
- **ABCARSUPEAR**
  Providing social and emotional support Interviewer ENTER NUMBER OF HOURS Instruction: ROUND UP TO NEAREST HOUR IF NONE ENTER 0 Help: Do not include anything as part of paid employment. Occasionally a person may not think of the care they provide as special because they either may have been looking after this person for a long time or because they view it as a natural obligation to look after a close relative, or because they think it normal to provide special care for the elderly. However, this type of caring should be included here. Exclude any care given in the course of employment (e.g. as a social worker or home help) but include if you provide care unpaid outside working hours. Include time spent sleeping at this person's house as 'other caring task'. Exclude work in drop-in centres, luncheon clubs or meals on wheels.
- **ABCARTRAVEAR** (Activity-based caring: travel)
  Travelling to and from their home Interviewer ENTER NUMBER OF HOURS Instruction: ROUND UP TO NEAREST HOUR IF NONE ENTER 0 Help: Do not include anything as part of paid employment. Occasionally a person may not think of the care they provide as special because they either may have been looking after this person for a long time or because they view it as a natural obligation to look after a close relative, or because they think it normal to provide special care for the elderly. However, this type of caring should be included here. Exclude any care given in the course of employment (e.g. as a social worker or home help) but include if you provide care unpaid outside working hours. Include time spent sleeping at this person's house as 'other caring task'. Exclude work in drop-in centres, luncheon clubs or meals on wheels.
- **ABCAROTHEAR** (Activity-based caring: other caring tasks)
  Any other caring tasks Interviewer ENTER NUMBER OF HOURS Instruction: ROUND UP TO NEAREST HOUR IF NONE ENTER 0 Help: Do not include anything as part of paid employment. Occasionally a person may not think of the care they provide as special because they either may have been looking after this person for a long time or because they view it as a natural obligation to look after a close relative, or because they think it normal to provide special care for the elderly. However, this type of caring should be included here. Exclude any care given in the course of employment (e.g. as a social worker or home help) but include if you provide care unpaid outside working hours. Include time spent sleeping at this person's house as 'other caring task'. Exclude work in drop-in centres, luncheon clubs or meals on wheels.
- **ABCARTOTALEAR** (Activity-based caring: total hours)
  (No question wording: the interviewer enters it or the program computes it.)

### Module: caringlate (16 questions)

- **AIDHHLAT** (Cares for someone in household)
  Is there anyone living with you who is sick, disabled or elderly whom you look after or give special help to (for example, a sick, disabled or elderly relative, husband, wife or friend etc)?
  *Answers:* 1 Yes Yes · 2 No Help: have been looking after this person for a long time or because they view it as a natural obligation to look after a close relative, or because they think it normal to provide special care for the elderly. In some cases you may already know of someone in the household who is infirm or disabled. If you have reason to believe that someone within the household is receiving regular care because of age, infirmity or disability but this is not reported by the respondent you should ask 'And what about (NAME OF PERSON)? Do you look after them at all?' If the respondent does not agree, code answer given.
- **AIDHUALAT** (PNO of (person) cared for)
  Who do you look after? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 1] · 2 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 2] · 3 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 3] · 4 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 4] · 5 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 5] · 6 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 6] · 7 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 7] · 8 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 8] · 9 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 9] · 10 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 10] · 11 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 11] · 12 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 12] · 13 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 13] · 14 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 14] · 15 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 15] · 16 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 16]
- **AIDXHHLAT** (Non-residents cared for)
  Do you provide some regular service or help for any sick, disabled or elderly person not living with you? Interviewer EXCLUDE HELP PROVIDED IN COURSE OF EMPLOYMENT Instruction:
  *Answers:* 1 Yes Yes · 2 No Help: they provide care unpaid outside working hours. Exclude work in drop-in centres, luncheon clubs or meals on wheels. Include any service provided including visiting, sitting with them, keeping company, taking out, checking whether or not they are alright, helping with bills etc, as well as help with housework, cooking and personal care (e.g. washing or dressing). Include only one-to -one caring so that if, for instance, someone helps with meals-on-wheels or driving people to hospital this, in itself, does not count since they may be seeing different people each day. If, on the other hand they are paired off with one specific elderly/disabled person, this would count. Include here cases where person cared for is in the same building as respondent but lives separately (e.g. a 'granny flat' or annexe). Some respondents will be caring for people as a voluntary worker rather than as a friend or relative. If caring for two parents living together, count each separately.
- **NAIDXHHLAT** (Number of non-residents cared for)
  How many people do you care for?
- **AIDHU1LAT** (Caring: relation to 1st non-res dependent)
  Who is the first person that you look after or help? (What is their relationship to you?) Interviewer CODE RELATIONSHIP OF FIRST PERSON MENTIONED TO RESPONDENT Instruction:
  *Answers:* 1 Parent/parent-in-law · 2 Grandparent · 3 Aunt/uncle · 4 Other relative · 5 Friend or neighbour · 6 Client(s) of voluntary organisation · 7 Partner/spouse · 8 Former partner/spouse · 97 Other
- **AIDHU2LAT**
  Who is the second person that you look after or help? (What is their relationship to you?) Interviewer CODE RELATIONSHIP OF SECOND PERSON MENTIONED TO RESPONDENT Instruction: Page 961 of 1038
  *Answers:* 1 Parent/parent-in-law · 2 Grandparent · 3 Aunt/uncle · 4 Other relative · 5 Friend or neighbour · 6 Client(s) of voluntary organisation · 7 Partner/spouse · 8 Former partner/spouse · 97 Other
- **AIDHRSLAT** (Hours per week spent caring)
  Now thinking about everyone who you look after or provide help for, both those living with you and not living with you - in total, how many hours do you spend each week looking after or helping them? Interviewer IF IT VARIES PROBE WHETHER USUALLY UNDER OR OVER 20 HOURS A WEEK Instruction: INCLUDE CARE BOTH INSIDE AND OUTSIDE HOUSEHOLD
  *Answers:* 1 0 - 4 hours per week · 2 5 - 9 hours per week · 3 10 - 19 hours per week · 4 20 - 34 hours per week · 5 35 - 49 hours per week · 6 50 - 99 hours per week · 7 100 or more hours per week/continuous care · 8 Varies under 20 hours · 9 Varies 20 hours or more · 97 Other Help: total time spent on both together should be entered. Include any travelling time or time spent sleeping at dependant's house if dependant is outside carer's household. If continuous care is given use code 7
- **AIDEFTLAT** (Caring prevents paid employment)
  Thinking about everyone who lives with you that you look after or provide help for - does this extra work looking after [NAME(S)] prevent you from doing a paid job or as much paid work as you might like to do? Would you say you are... Interviewer READ OUT Instruction:
  *Answers:* 1 Unable to work at all · 2 Unable to do as much paid work as you might · 3 Or this doesn't prevent you from working?
- **CASCHLAT** (Misses school to care for someone)
  How often do you have to miss school {if EDUCATIONALASPIRATIONS.EDTYPE = 1} / sixth form college {if EDUCATIONALASPIRATIONS.EDTYPE = 2} / further education college {if EDUCATIONALASPIRATIONS.EDTYPE = 3} to look after {NAME(S)} ? Interviewer READ OUT Instruction:
  *Answers:* 1 Never · 2 Once a week or more often · 3 Once or twice a month
- **ABCARHHLAT** (Activity-based caring: household activities)
  Now think about anyone - either living with you or not living with you - who is sick, disabled or elderly whom you look after or give special help to. Typically, how many hours do you spend on the following care activities for them each week? Household activities (such as cooking, cleaning, laundry) Interviewer ENTER NUMBER OF HOURS Instruction: ROUND UP TO NEAREST HOUR IF NONE ENTER 0 Help: Do not include anything as part of paid employment. Occasionally a person may not think of the care they provide as special because they either may have been looking after this person for a long time or because they view it as a natural obligation to look after a close relative, or because they think it normal to provide special care for the elderly. However, this type of caring should be included here. Exclude any care given in the course of employment (e.g. as a social worker or home help) but include if you provide care unpaid outside working hours. Include time spent sleeping at this person's house as 'other caring task'. Exclude work in drop-in centres, luncheon clubs or meals on wheels.
- **ABCARPERLAT** (Activity-based caring: personal care)
  Personal care (such as dressing, washing, medication) Interviewer ENTER NUMBER OF HOURS Instruction: ROUND UP TO NEAREST HOUR IF NONE ENTER 0 Help: Do not include anything as part of paid employment. Occasionally a person may not think of the care they provide as special because they either may have been looking after this person for a long time or because they view it as a natural obligation to look after a close relative, or because they think it normal to provide special care for the elderly. However, this type of caring should be included here. Exclude any care given in the course of employment (e.g. as a social worker or home help) but include if you provide care unpaid outside working hours. Include time spent sleeping at this person's house as 'other caring task'. Exclude work in drop-in centres, luncheon clubs or meals on wheels.
- **ABCARPRACLAT**
  Providing practical support (help getting around, finances, appointments) Interviewer ENTER NUMBER OF HOURS Instruction: ROUND UP TO NEAREST HOUR IF NONE ENTER 0 Help: Do not include anything as part of paid employment. Occasionally a person may not think of the care they provide as special because they either may have been looking after this person for a long time or because they view it as a natural obligation to look after a close relative, or because they think it normal to provide special care for the elderly. However, this type of caring should be included here. Exclude any care given in the course of employment (e.g. as a social worker or home help) but include if you provide care unpaid outside working hours. Include time spent sleeping at this person's house as 'other caring task'. Exclude work in drop-in centres, luncheon clubs or meals on wheels.
- **ABCARSUPLAT**
  Providing social and emotional support Interviewer ENTER NUMBER OF HOURS Instruction: ROUND UP TO NEAREST HOUR IF NONE ENTER 0 Help: Do not include anything as part of paid employment. Occasionally a person may not think of the care they provide as special because they either may have been looking after this person for a long time or because they view it as a natural obligation to look after a close relative, or because they think it normal to provide special care for the elderly. However, this type of caring should be included here. Exclude any care given in the course of employment (e.g. as a social worker or home help) but include if you provide care unpaid outside working hours. Include time spent sleeping at this person's house as 'other caring task'. Exclude work in drop-in centres, luncheon clubs or meals on wheels.
- **ABCARTRAVLAT** (Activity-based caring: travel)
  Travelling to and from their home Interviewer ENTER NUMBER OF HOURS Instruction: ROUND UP TO NEAREST HOUR IF NONE ENTER 0 Help: Do not include anything as part of paid employment. Occasionally a person may not think of the care they provide as special because they either may have been looking after this person for a long time or because they view it as a natural obligation to look after a close relative, or because they think it normal to provide special care for the elderly. However, this type of caring should be included here. Exclude any care given in the course of employment (e.g. as a social worker or home help) but include if you provide care unpaid outside working hours. Include time spent sleeping at this person's house as 'other caring task'. Exclude work in drop-in centres, luncheon clubs or meals on wheels.
- **ABCAROTHLAT** (Activity-based caring: other caring tasks)
  Any other caring tasks Interviewer ENTER NUMBER OF HOURS Instruction: ROUND UP TO NEAREST HOUR IF NONE ENTER 0 Help: Do not include anything as part of paid employment.
- **ABCARTOTALLAT** (Activity-based caring: total hours)
  (No question wording: the interviewer enters it or the program computes it.)

## Partners, children and parenting

### Module: annualpartnershiphistory (21 questions)

- **RELUP**
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Married/civil partnership partner resident {if ff_spid is current spouse} · 2 Cohab partner resident {if ff_ppid is current partner} · 3 Married/civil partnership partner not resident {if ff_spid is not current resident} · 4 Cohab partner not resident {if ff_ppid is not current resident} · 5 Married/civil partner/cohab partner deceased {if ff_spid or ff_ppid is deceased} · 6 Not in marriage/cohabitation last wave {if no ff_spid or no ff_ppid}
- **MSTATSAM**
  When we last interviewed you, your legal marital status was [ff_marstat] . Has your legal marital status changed at all since [ff_intdate] ?
  *Answers:* 1 Yes · 2 No · 3 Marital status on record is incorrect
- **LWWRONG**
  Can you tell me what your legal marital status was last time we interviewed you on [ff_IntDate] ?
  *Answers:* 1 Single and never married or never in a legally recognised Civil Partnership · 2 Married · 3 Civil Partner A Civil Partner in a legally recognised Civil Partnership (legal) · 4 Separated legally Separated but legally married marr · 5 Divorced · 6 Widowed · 7 Sep from Civil SPONTANEOUS: Separated from Civil Partner Partner · 8 SPONTANEOUS: A former Civil Partner, the Civil Partnership legally dissolved · 9 Surviving Civil SPONTANEOUS: A surviving Civil Partner (partner having died) Partner
- **MSTATSAMN**
  Has your legal marital status changed at all since [ff_IntDate] ?
  *Answers:* 1 Yes Yes · 2 No
- **MSTATCH**
  What did your legal marital status become with this change? Were you...
  *Answers:* 1 Single and never married or never in a legally recognised Civil Partnership · 2 Married · 3 Civil Partner A Civil Partner in a legally recognised Civil Partnership (legal) · 4 Separated legally Separated but legally married marr · 5 Divorced · 6 Widowed · 7 Sep from Civil SPONTANEOUS: Separated from Civil Partner Partner · 8 SPONTANEOUS: A former Civil Partner, the Civil Partnership legally dissolved · 9 SPONTANEOUS: A surviving Civil Partner (partner having died)
- **STATCM**
  Can you tell me the month and year of that change to your legal marital status? Interviewer ENTER MONTH Instruction:
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **STATCY4**
  use drop down list of response options.
- **DIVCHK**
  You say you became divorced {if MStatCh = 5} your civil partnership was dissolved {if MStatCh = 8} . Is the date you have given me the date your divorce {if MStatCh = 5} dissolved partnership {if MStatCh = 8} became final or the date you separated and stopped living with your husband/wife/partner?
  *Answers:* 1 Date became final · 2 Date stopped living together
- **DIVFIN** (Divorce final check)
  Is your divorce {if MStatCh = 5} dissolved civil partnership {if MStatCh = 8} legally final?
  *Answers:* 1 Yes Yes · 2 No
- **DVM**
  In what month and year did your divorce or annulment {if MStatCh = 5} dissolved civil partnership {if MStatCh = 8} become final? Interviewer ENTER MONTH Instruction:
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **DVY4**
  use drop down list of response options.
- **CMLSTAT**
  And has your legal marital status changed again since then?
  *Answers:* 1 Yes Yes · 2 No
- **CURRMSTAT** (Current legal marital status)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Single and never married or never in a legally recognised Civil Partnership · 2 Married · 3 A Civil Partner in a legally recognised Civil Partnership · 4 Separated but legally married · 5 Divorced · 6 Widowed · 7 Separated from Civil Partner · 8 A former Civil Partner, the Civil Partnership legally dissolved · 9 A surviving Civil Partner (your partner having died)
- **COHAB**
  Since we interviewed you on [ff_IntDate] have you had any periods of cohabitation lasting three months or more? Please include your current husband/wife/partner. {if currently married or cohabiting and spouse/partner is resident}
  *Answers:* 1 Yes Yes · 2 No
- **COHABN**
  How many periods of cohabitation lasting three months or more have you had since [ff_IntDate] , including periods of cohabitation with your current husband/wife/partner {if currently married or cohabiting and spouse/partner is resident} ? Interviewer TYPE IN NUMBER Instruction:
- **LMCBM**
  Can you tell me the month and year you started [this/your first/your next] period of cohabitation? Interviewer ENTER MONTH Instruction:
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **LMCBY4**
  use drop down list of response options.
- **CURRPART**
  Can I just check, is this your current husband/wife {if HHGRID.MARSTAT = 2 & HHGRID.LIVESP = 1} partner {if HHGRID.MARSTAT = 3 | HHGRID.LIVEWITH = 1 | HHGRID.MARSTAT = 2 & HHGRID.LIVESP <> 1} ?
  *Answers:* 1 Yes Yes · 2 No
- **CURRPARTLAT**
  When we last interviewed you on [ff_intdate] , you told us you had a spouse/partner that you were in a relationship with but didn't live with. Can we also just check, was/is this the same person as your current husband/wife {if HHGRID.MARSTAT = 2 & HHGRID.LIVESP = 1} partner {if HHGRID.MARSTAT = 3 | HHGRID.LIVEWITH = 1 | HHGRID.MARSTAT = 2 & HHGRID.LIVESP <> 1} ?
  *Answers:* 1 Yes Yes · 2 No
- **LMSPM** (Month ended ML spell)
  In what month and year did you stop living with that partner? Interviewer ENTER MONTH Instruction:
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **LMSPY4** (Year ended ML spell)
  Use drop down list of response options

### Module: partnershiphistory (16 questions)

- **PARTINT** (Partnership intro)
  We are interested in some important events that there may have been in your life, such as marriage and the birth of children.
  *Answers:* 1 Continue Continue
- **LCOHNPI** (Ever cohabited without marrying)
  As you know, some couples choose to live together without actually ever getting married. Apart from your current husband/wife/partner, have {if HHGRID.LIVESP = 1 | HHGRID.LIVEWITH = 1} Have you ever lived with someone as a couple without being married? Interviewer DO NOT INCLUDE CURRENT PARTNER/SPOUSE Instruction:
  *Answers:* 1 Yes Yes · 2 No
- **COH1BM** (Month first began cohabiting)
  In what month and year did you first live with someone as a couple? Interviewer ENTER MONTH Instruction:
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **COH1BY** (Year first began cohabiting)
  Use drop down list for year
- **COH1MR** (Went on to marry first cohabitee)
  Did you go on to marry the person you lived with at the time?
  *Answers:* 1 Yes Yes · 2 No
- **STILLCOH** (Still cohabiting with first)
  Are you still living as a couple with this partner?
  *Answers:* 1 Yes Yes · 2 No
- **COH1EM** (Month first cohabitation ended)
  In what month and year did you stop living as a couple with this partner? Interviewer ENTER MONTH Instruction:
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **COH1EY** (Year first cohabitation ended)
  Use drop down list for year
- **CURRCOH** (Currently cohabiting)
  Are you currently living as a couple with a partner without being married?
  *Answers:* 1 Yes Yes · 2 No
- **CURRCOHBM**
  In what month and year did you begin living with your current partner as a couple? Interviewer ENTER MONTH Instruction:
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **CURRCOHBY**
  Use drop down list for year
- **NMAR** (Number of times resp married)
  Altogether, how many times have you been married or in a civil partnership? Interviewer IF CURRENTLY MARRIED INCLUDE CURRENT MARRIAGE Instruction:
- **LMAR1M** (Month of first marriage)
  In what month and year did you marry or form a civil partnership for the first time {if NMAR greater than 1} ? Interviewer ENTER MONTH Instruction:
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **LMAR1Y** (Year of first marriage)
  Use drop down list for year
- **CURRMARBM** (Month current marriage started)
  In what month and year did you marry or form a civil partnership with your current partner? Interviewer ENTER MONTH Instruction:
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **CURMARRBY** (Year Current cohabitation started)
  Use drop down list for year

### Module: currentpregnancies (13 questions)

- **PREG0CP** (Currently pregnant)
  Are you currently pregnant?
  *Answers:* 1 Yes Yes · 2 No
- **PREGDUEDMCP** (Pregnancy due day mother)
  What is the expected due date for your baby? Interviewer ENTER DAY Instruction: Page 460 of 1038
- **PREGDUEMMCP**
  Use drop down list of response options Delete Interviewer instructions
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **PREGDUEYMCP** (Pregnancy due year mother)
  Use drop down list of response options. Delete
- **PARTPREGCP** (Partner pregnant)
  Is your partner currently pregnant , or is anyone you have had a sexual relationship with currently pregnant by you {if DEMOGRAPHICS.PSEX = 1} ?
  *Answers:* 1 Yes Yes · 2 No
- **PREGDUEDFCP** (Pregnancy due day father)
  What is the expected due date for this baby? Interviewer ENTER DAY Instruction:
- **PREGDUEMFCP** (Pregnancy due month father)
  Use drop down list of response options Delete Interviewer instruction
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **PREGDUEYFCP** (Pregnancy due year father)
  Use drop down list of response options. Delete Interviewer instruction
- **PREGFERTCP** (Used fertility treatment)
  Did you/your partner receive any form of fertility treatment before becoming pregnant?
  *Answers:* 1 Yes Yes · 2 No
- **PREGFTCP** (Fertility treatment type received)
  Which of these types of fertility treatments did you/your partner receive? You can just say the numbers of the answers that apply to you. Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 In vitro fertilisation treatment · 2 Medication · 3 Sperm donation · 4 Egg donation · 5 Artificial insemination · 6 Other treatment · 96 None of these
- **PREGSPDCP** (Sperm donation)
  To preserve the confidentiality of your answer to the next question, the question is printed on the card for you to read yourself. Please just tell me the answer.
  *Answers:* 1 Yes Yes · 2 No
- **RELTOPWCFCP** (Relationship to child's father)
  Which of these best describes your relationship to your unborn baby's father/mother?
  *Answers:* 1 Currently in relationship/married but not living together · 2 Previously married, now separated/divorced · 3 Previously lived together, now separated · 4 Previously in a relationship but didn't live together · 5 Never in a relationship/just friends · 6 Sperm donation · 7 Deceased
- **BREASTFEED** (Currently breastfeeding)
  Are you currently breastfeeding?
  *Answers:* 1 Yes Yes · 2 No

### Module: annualfertilityhistory (71 questions)

- **PREG** (Has had a pregnancy)
  The next questions are about any other children you may have. Aside from your current pregnancy, since {if CURRENTPREGNANCIES.PREG0CP = 1} Since {if CURRENTPREGNANCIES.PREG0CP = 2} [ff_IntDate] have you been pregnant at all, even if this did not result in a live birth?
  *Answers:* 1 Pregnant at last interview · 2 Yes, has had pregnancy · 3 No pregnancies
- **PARTHADPREG**
  The next questions are about any other children you may have. Aside from their current pregnancy, since {if CURRENTPREGNANCIES.PARTPREGCP = 1} Since {if CURRENTPREGNANCIES.PARTPREGCP = 2} [ff_IntDate] has your partner been pregnant at all, even if this did not result in a live birth?
  *Answers:* 1 Pregnant at last interview · 2 Yes, has had pregnancy · 3 No pregnancies
- **COUNTER**
  (No question wording: the interviewer enters it or the program computes it.)
- **PREGM** (Month of pregnancy)
  In what month and year did you {if Preg = 2 | MORPREG = 1} they {if PARTHADPREG = 2 | MORPREG = 2} become pregnant? Interviewer INCLUDE STILLBIRTHS, MISCARRIAGES AND TERMINATIONS Instruction: PLEASE ENTER THE MONTH
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **PREGY4** (Year of pregnancy)
  use drop down list of response options
- **PREGFERT** (Used fertility treatment)
  Did you/your partner receive any form of fertility treatment before becoming pregnant?
  *Answers:* 1 Yes Yes · 2 No
- **PREGFT**
  Which of these types of fertility treatments did you/your partner receive? You can just say the numbers of the answers that apply. Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 In vitro fertilisation treatment · 2 Medication · 3 Sperm donation · 4 Egg donation · 5 Artificial insemination · 6 Other treatment · 96 None of these
- **PREGSPD** (Sperm donation)
  To preserve the confidentiality of your answer to the next question, the question is printed on the card for you to read yourself. Please just tell me the answer.
  *Answers:* 1 Yes Yes · 2 No
- **PREGOUT** (Outcome of pregnancy)
  Last time we interviewed you, you were pregnant. {if PREG = 1 | ff_hlpreg = 1} Last time we interviewed you, your partner was pregnant. {if PARTHADPREG = 1 | ff_parthlpreg = 1} Did this pregnancy result in a live birth with a normal delivery or by caesarean section?
  *Answers:* 1 Live birth - normal delivery · 2 Live birth - caesarean · 3 Not live birth
- **PREGEND** (How pregnancy ended)
  How did this pregnancy end? Please just tell me the number from the card.
  *Answers:* 1 Miscarriage · 2 Stillbirth · 3 Termination · 4 Ectopic or tubal
- **ENDMNTH**
  I am sorry to hear that. How many months pregnant were you {if PREG = 1 | PREG = 2 | MORPREG = 1 | ff_hlpreg = 1} was your partner {if PARTHADPREG = 1 | PARTHADPREG = 2 | MORPREG = 2 | ff_parthlpreg = 1} when this pregnancy ended. Was it less than 3 months, between 3 and 6 months, or 6 months or more?
  *Answers:* 1 Less than 3 months · 2 Between 3 and 6 months · 3 6 months or more
- **PREGSMOKE**
  Did you smoke at all during this pregnancy, including before you were aware that you were pregnant?
  *Answers:* 1 Yes Yes · 2 No
- **SMKMNTH** (Trimesters smoked)
  During which months of this pregnancy did you smoke? Did you smoke in... Interviewer READ OUT AND CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Months 1 to · 3 3 · 2 Months 4 to · 6 6 · 3 Months 7 to · 9 9
- **PREGSMK1**
  On average, how many cigarettes did you smoke per day during months one to three of this pregnancy? Interviewer ENTER NUMBER Instruction:
- **PREGSMK2**
  On average, how many cigarettes did you smoke per day during months four to six of this pregnancy? Page 478 of 1038 Interviewer ENTER NUMBER Instruction:
- **PREGSMK3**
  On average, how many cigarettes did you smoke per day during months seven to nine of this pregnancy? Interviewer ENTER NUMBER Instruction:
- **AEDROF** (Freq alcohol while preg)
  Which of these best describes how often you usually drank alcohol during this pregnancy?
  *Answers:* 1 Every day · 2 5-6 times per week · 3 3-4 times per week · 4 1-2 times per week · 5 1-2 times per month · 6 Less than once a month · 7 Never
- **AEPUWK** (Units alcohol per week)
  And in an average week, how many units did you drink? Interviewer ADD IF NECESSARY "By a unit I mean 1/2 pint of beer, a glass of wine or a single Instruction: measure of spirit or liqueur"
- **AEPUDA** (Units alcohol per occasion)
  And on the days when you did drink alcohol, on average how many units did you drink in a day? Interviewer ADD IF NECESSARY "By a unit I mean 1/2 pint of beer, a glass of wine or a single Instruction: measure of spirit or liqueur"
- **LCHMULTI**
  I am sorry to hear your baby/babies were stillborn. {if Pregend=2} Did you have a multiple birth such as twins or triplets with this pregnancy {if Pregout=1|2} stillbirth {if Pregend=2} ?
  *Answers:* 1 Yes, twins · 2 Yes, triplets · 3 Yes, quadruplets or more · 4 No, it was a single birth
- **LCHBIO** (Baby is R's biological child)
  Can I just check, [is/was/are/were] [this baby/these babies] your biological [child/children] ?
  *Answers:* 1 Yes Yes · 2 No
- **LCHNBIO** (R adopted baby)
  Have you adopted the [baby/babies] or become their legal parent?
  *Answers:* 1 Yes Yes · 2 No
- **LCHREL** (Parental relationship)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Biological · 2 Adopted/legal parent · 3 Step
- **NBIRTH**
  (No question wording: the interviewer enters it or the program computes it.)
- **LCHLV** (Child still lives with parent)
  Is your [first/second/third/fourth] new baby still living with you?
  *Answers:* 1 Yes · 2 No · 3 Died Died
- **LCHNO** (PNO of child)
  Please confirm which newborn child this is. Delete Interviewer instruction
  *Answers:* 1 [CHILD NAME] aged [CHILDS AGE] · 2 [CHILD NAME] aged [CHILDS child 2 AGE] · 3 [CHILD NAME] aged [CHILDS child 3 AGE] · 4 [CHILD NAME] aged [CHILDS child 4 AGE] · 5 [CHILD NAME] aged [CHILDS child 5 AGE] · 6 [CHILD NAME] aged [CHILDS child 6 AGE] · 7 [CHILD NAME] aged [CHILDS child 7 AGE] · 8 [CHILD NAME] aged [CHILDS child 8 AGE] · 9 [CHILD NAME] aged [CHILDS child 9 AGE] · 10 [CHILD NAME] aged [CHILDS child 10 AGE] · 11 [CHILD NAME] aged [CHILDS child 11 AGE] · 12 [CHILD NAME] aged [CHILDS child 12 AGE] · 13 [CHILD NAME] aged [CHILDS child 13 AGE] · 14 [CHILD NAME] aged [CHILDS child 14 AGE] · 15 [CHILD NAME] aged [CHILDS child 15 AGE] · 16 [CHILD NAME] aged [CHILDS child 16 AGE] · 99 Child not on the Child not on the list list
- **LCHCHK**
  Can I check, [CHILD'S NAME] is a [boy/girl] and their date of birth is [DOB] ?
  *Answers:* 1 Yes Yes · 2 No
- **LCHNAME**
  Thinking of your [first/second/third/fourth] baby, could {if Nbirth>1 & Pregend =2} Could {if Nbirth=1} Could {if Nbirth>1 & Pregend <> 2} you please tell me their name? Interviewer ENTER CHILD'S FIRST NAME Instruction:
- **LCHAL**
  How old was [CHILD'S NAME] when they last lived with you? Interviewer ENTER AGE IN MONTHS. CODE 0 IF CHILD NEVER LIVED WITH Instruction: RESPONDENT
- **LCHDODD**
  I am sorry to hear [CHILD'S NAME] died {if PREGEND <>2} was stillborn {if PREGEND = 2} . What date did that happen? Interviewer ENTER DAY Instruction:
- **LCHDODM**
  Use drop down list of response options Delete Interviewer instruction
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **LCHDODYR**
  Use drop down list of response options Delete Interviewer instruction
- **LCHSX** (Child's sex)
  Are {if Lchlv=2} Were {if Lchlv=3} they a boy or a girl?
  *Answers:* 1 Boy Boy · 2 Girl
- **LCHDOBD**
  What is {if Lchlv=2} was {if Lchlv=3} [CHILD'S NAME] 's date of birth? Interviewer ENTER DAY Instruction:
- **LCHDOBM**
  Use drop down list of response options Delete Interviewer instruction
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **LCHDOBYR**
  Use drop down list of response options Delete Interviewer instruction
- **LCHHGMIS**
  Can I just check, does [CHILD'S NAME] 's mother/father/other legal parent live here with you? If so, who is it?
  *Answers:* 0 Not resident here · 1 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 1] · 2 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 2] · 3 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 3] · 4 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 4] · 5 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 5] · 6 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 6] · 7 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 7] · 8 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 8] · 9 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 9] · 10 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 10] · 11 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 11] · 12 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 12] · 13 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 13] · 14 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 14] · 15 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 15] · 16 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 16]
- **RELTOPWCNBBIRTH**
  Which of these best describes your relationship to [CHILD NAME] 's mother/father/other parent when [CHILD NAME] was born?
  *Answers:* 1 Married and living together · 2 Cohabiting/living together · 3 Separated · 4 Divorced · 5 A couple/married/in a relationship but not living together · 6 Married but not in relationship and not living together · 7 Not in a relationship/just friends · 8 Sperm donation/surrogacy · 9 Deceased
- **RELTOPWCNBDONOR**
  Can we just check, was the sperm donation/surrogacy using the eggs/sperm of your partner at the time?
  *Answers:* 1 Yes · 2 No · 3 I didn’t have a partner at the time
- **RELTOPWCNBLPAR**
  Is/was this partner [CHILD NAME] ’s adoptive or legal parent?
  *Answers:* 1 Yes Yes · 2 No
- **RELTOPWCNBCURR**
  Which of these best describes your current relationship to [CHILD NAME] 's mother/father/other parent {if RELTOPWCNBBIRTH<8} this other parent {if RELTOPWCNBLPAR = 1} ?
  *Answers:* 1 Currently in relationship/married but not living together · 2 Currently married but not in a relationship and not living together relationship and not living together · 3 Separated · 4 Divorced · 5 Never married and no longer in a relationship · 6 Deceased
- **BWTXP** (Child born when expected)
  Was [CHILD'S NAME] born within one week of the expected due date?
  *Answers:* 1 Yes Yes · 2 No
- **BWTEL** (Child born early or late)
  Was [CHILD'S NAME] born early or late?
  *Answers:* 1 Early Early · 2 Late
- **BWTWK** (Weeks early or late)
  How many weeks [early/late] was [CHILD NAME] ? Interviewer ROUND UP HALF WEEKS Instruction:
- **BWT** (Birthweight)
  How much did [CHILD'S NAME] weigh when they were born? Interviewer RECORD WHETHER ANSWERS IN LB/OUNCES OR KILOGRAMS AT THIS Instruction: QUESTION AND ACTUAL WEIGHT AT SUBSEQUENT ONE
  *Answers:* 1 Answer in lbs and ounces · 2 Answer in kilograms
- **BWTLB** (Birthweight in pounds)
  This question should only appear on screen if BWT = 1.
- **BWTOZ** (Birthweight in ounces)
  This question should only appear on screen if BWT = 1.
- **BWTK** (Birthweight kilograms)
  This question should only appear on screen if BWT = 2.
- **BWTG5**
  Did [CHILD NAME] weigh more than 5.5lbs (2.5kg)?
  *Answers:* 1 Yes Yes · 2 No
- **NBCLMPRB**
  How easy or difficult is it for you to calm or soothe [CHILD NAME] when he/she is upset?
  *Answers:* 1 Very easy · 2 Somewhat easy · 3 About average · 4 Somewhat difficult Somewhat difficult · 5 Very difficult
- **NBFUSS**
  How often does [CHILD NAME] usually fuss and cry during a typical 24 hour period (e.g. yesterday)?
  *Answers:* 1 Most of the time · 2 Quite a bit of the time · 3 Some of the time · 4 Not very often · 5 Rarely if at all
- **NBSLEEP**
  How long does it usually take you to settle [CHILD NAME] for his or her night time sleep once you have started the process? Interviewer ENTER TIME IN MINUTES Instruction:
- **NBWAKES**
  How many times does [CHILD NAME] usually wake him/herself up at night? Interviewer ENTER NUMBER OF TIMES Instruction:
- **NBREFEAT**
  How true are the following statements about [CHILD NAME] ? [CHILD NAME] refuses to eat.
  *Answers:* 1 Not true · 2 Somewhat true Somewhat true · 3 Certainly true
- **NBNOAPP** (No appetite statement)
  [CHILD'S NAME] seems to have no appetite.
  *Answers:* 1 Not true · 2 Somewhat true Somewhat true · 3 Certainly true
- **BRFED** (Breastfeed)
  Did you breastfeed [CHILD NAME] , even if only for a short time?
  *Answers:* 1 Yes · 2 No · 3 Currently breastfeeding Currently breastfeeding
- **BRFEDEND**
  And how old was [CHILD NAME] when you stopped breastfeeding him/her altogether? Interviewer ENTER NUMBER AND CODE UNIT ON NEXT SCREEN Instruction:
- **BRFEDEND2**
  Use drop down list of response options. Delete Interviewer instruction
  *Answers:* 1 Days · 2 Weeks · 3 Months Months · 4 Years
- **MORPREG**
  Have you/your partner had any other pregnancies since we interviewed you on [ff_IntDate] ?
  *Answers:* 1 Yes - respondent has {if DEMOGRAPHICS.PSEX = 2 & Yes - ((DEMOGRAPHICS.PDVAge > 15 & DEMOGRAPHICS.PDVAge < 50) | you (GRIDVARIABLES.NewMum = 1))} · 2 Yes - Yes - partner has {if HHGrid.R = 1|2|3 & (DEMOGRAPHICS.PSEX = 2 & your ((HHGrid.dvage > 15) & (HHgrid.dvage < 50)))} partner · 3 No
- **COUNTER**
  (No question wording: the interviewer enters it or the program computes it.)
- **TWINCONF** (Twins in hh)
  Can we just confirm, are {if PREGOUT <> 3} were {if any PREGOUT = 3} [CHILD1] and [CHILD2] twins?
  *Answers:* 1 Yes Yes · 2 No
- **TWINZYG** (Zygotic twins in hh)
  Are {if PREGOUT <> 3} Were {if any PREGOUT = 3} [CHILD1] and [CHILD2] identical twins?
  *Answers:* 1 Yes Yes · 2 No
- **ZYGOSITY1** (PNO of twin 1)
  (No question wording: the interviewer enters it or the program computes it.)
- **ZYGOSITY2** (PNO of twin 2)
  (No question wording: the interviewer enters it or the program computes it.)
- **NBORNLW**
  (No question wording: the interviewer enters it or the program computes it.)
- **NBORNLWB**
  (No question wording: the interviewer enters it or the program computes it.)
- **NBORNLWA**
  (No question wording: the interviewer enters it or the program computes it.)
- **NBORNLWS**
  (No question wording: the interviewer enters it or the program computes it.)
- **BRFEDSTILL** (Still breastfed)
  Last time we interviewed you (on [ff_IntDate] ), you were breastfeeding [CHILD NAME] . Are you still breastfeeding [CHILD NAME] ?
  *Answers:* 1 Yes Yes · 2 No
- **BRFDLWE**
  And how old was [CHILD NAME] when you stopped breastfeeding altogether? Interviewer ENTER NUMBER AND CODE UNIT ON NEXT SCREEN Instruction:
- **BRFDLWE2**
  Use drop down list of response options. Delete Interviewer instruction
  *Answers:* 1 Days · 2 Weeks · 3 Months Months · 4 Years

### Module: fertilityhistory (92 questions)

- **FERTINTROADP2** (Fertility intro)
  The next questions are about any children you have or have ever had - including biological, adopted and step-children. Because family life is changing and many more parents nowadays don't live with their children, it's really important to us that Understanding Society builds an accurate picture of what family life in the UK looks like. So, as well as telling me about any children you currently live with, please tell me about any children you've lived with in the past - even if you're no longer in touch with them, or any who may have died.
  *Answers:* 1 Continue Continue
- **LPRNTADP2** (Ever had/fathered children)
  Have you ever [fathered/had] any biological children? Please include all children, including any you never lived or no longer live with, or are not in touch with, or any who may have died. Interviewer BIOLOGICAL CHILDREN ONLY: INCLUDE STILLBIRTHS EXCLUDE ADOPTED, FOSTERED OR Instruction: STEP-CHILDREN
  *Answers:* 1 Yes Yes · 2 No
- **LNPRNT2**
  Can I just check, how many biological children have you [fathered/had] ? Interviewer BIOLOGICAL CHILDREN ONLY: INCLUDE STILLBIRTHS EXCLUDE ADOPTED, FOSTERED OR Instruction: STEP-CHILDREN Help: Include any stillborn children but not miscarriages. In the case of a still birth, a death certificate must be issued, but not in the case of a miscarriage. If you are male, this question includes children where you and the child's mother never actually lived together.
- **CHILDINT** (Biological child(ren) preamble)
  I'd like to ask you about each biological child, starting with your first born.
  *Answers:* 1 Continue Continue
- **LCHLVFH** (Child resident - biological)
  Thinking about your [first/second/third/fourth] born biological child, are they still living with you? Page 516 of 1038
  *Answers:* 1 Yes · 2 No · 3 Died · 4 Stillborn Stillborn
- **LCHNOFH** (PNO of resident biological child)
  Please confirm which child this is. Delete Interviewer instruction
  *Answers:* 1 [CHILD NAME] aged [CHILDS child 1 AGE] · 2 [CHILD NAME] aged [CHILDS child 2 AGE] · 3 [CHILD NAME] aged [CHILDS child 3 AGE] · 4 [CHILD NAME] aged [CHILDS child 4 AGE] · 5 [CHILD NAME] aged [CHILDS child 5 AGE] · 6 [CHILD NAME] aged [CHILDS child 6 AGE] · 7 [CHILD NAME] aged [CHILDS child 7 AGE] · 8 [CHILD NAME] aged [CHILDS child 8 AGE] · 9 [CHILD NAME] aged [CHILDS child 9 AGE] · 10 [CHILD NAME] aged [CHILDS child 10 AGE] · 11 [CHILD NAME] aged [CHILDS child 11 AGE] · 12 [CHILD NAME] aged [CHILDS AGE] · 13 [CHILD NAME] aged [CHILDS child 13 AGE] · 14 [CHILD NAME] aged [CHILDS child 14 AGE] · 15 [CHILD NAME] aged [CHILDS child 15 AGE] · 16 [CHILD NAME] aged [CHILDS child 16 AGE] · 99 Child not on the Child not on the list list
- **LCHCHKFH**
  Can I check [CHILD'S NAME] is a [boy/girl] and their date of birth is [DOB] ? Interviewer IF NOT CORRECT ALTER HHGRID Instruction:
  *Answers:* 1 Yes Yes · 2 No
- **LCHNAMEFH**
  Could you please tell me their name? Interviewer ENTER CHILD'S FIRST NAME Instruction:
- **LCHDODDFH** (Child's DOD day)
  I am sorry to hear [CHILD NAME] died {if Lchlvfh=3} was stillborn {if Lchlvfh=4} . What date did that happen? Interviewer ENTER DAY Instruction:
- **LCHDODMFH** (Child's DOD month)
  Use drop down list of response options
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **LCHDODYRFH** (Child's DOD year)
  Use drop down list of response options
- **LCHALFH** (Child age last lived with resp)
  How old was [CHILD NAME] when they last lived with you? Interviewer IF CHILD HAS NEVER LIVED WITH RESPONDENT, ENTER 0 Instruction:
- **LCHSXFH** (Child's sex)
  [Are/Were] they a boy or a girl?
  *Answers:* 1 Boy Boy · 2 Girl
- **LCHDOBDFH** (Child's DOB day)
  What [is/was] [CHILD NAME] 's date of birth? Interviewer ENTER DAY Instruction:
- **LCHDOBMFH** (Child's DOB month)
  Use drop down list of response options
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **LCHDOBYRFH** (Child's DOB year)
  Use drop down list of response options
- **LBCHHGMIS**
  Can we just check, does [LCHNAME] 's mother/father/other legal parent live here with you? If so, who is it?
  *Answers:* 0 Not resident here · 1 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 1] · 2 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 2] · 3 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 3] · 4 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 4] · 5 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 5] · 6 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 6] · 7 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 7] · 8 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 8] · 9 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 9] · 10 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 10] · 11 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 11] · 12 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 12] · 13 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 13] · 14 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 14] · 15 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 15] · 16 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 16]
- **RELTOPWCBBIRTH**
  Which of these best describes your relationship to [CHILD NAME] 's mother/father/other parent when [CHILD NAME] was born?
  *Answers:* 1 Married and living together · 2 Cohabiting/living together · 3 Separated · 4 Divorced · 5 A couple/married/in a relationship but not living together · 6 Married but not in a relationship and not living together · 7 Not in a relationship/just friends · 8 Sperm donation/surrogacy · 9 Deceased
- **RELTOPWCBDONOR**
  Can I just check, was the sperm donation/surrogacy using the eggs/sperm of your partner at the time?
  *Answers:* 1 Yes · 2 No · 3 I didn’t have a partner at the time
- **RELTOPWCBLPAR**
  Is/was this partner [CHILD NAME] ’s adoptive or legal parent?
  *Answers:* 1 Yes Yes · 2 No
- **RELTOPWCBCURR**
  Which of these best describes your current relationship to [CHILD NAME]'s mother/father/other parent {if RELTOPWCBBirth < 8} this partner {if RELTOPWCBlpar = 1} ?
  *Answers:* 1 Currently in a relationship/married but not living together · 2 Currently married but not in a relationship and not living together relationship and not living together · 3 Separated · 4 Divorced · 5 Never married and no longer in a relationship · 6 Deceased
- **BWTXPFH** (Child born when expected)
  Was [CHILD NAME] born within one week of the expected due date?
  *Answers:* 1 Yes Yes · 2 No
- **BWTELFH** (Child born early or late)
  Was [CHILD NAME] born early or late?
  *Answers:* 1 Early Early · 2 Late
- **BWTWKFH** (Weeks early or late)
  How many weeks early {if BwtELFH = 1} late {if BwtELFH = 2} was [CHILD NAME] ? Interviewer ROUND UP HALF WEEKS Instruction:
- **BWTFH** (Birthweight)
  How much did [CHILD NAME] weigh when they were born? Interviewer RECORD WHETHER ANSWERS IN LB/OUNCES OR KILOGRAMS AT THIS Instruction: QUESTION AND ACTUAL WEIGHT AT SUBSEQUENT ONE
  *Answers:* 1 Answer in lbs and ounces · 2 Answer in kilograms
- **BWTLBFH** (Birthweight in pounds)
  This question should only appear on screen if BWTFH = 1.
- **BWTOZFH** (Birthweight in ounces)
  This question should only appear on screen if BWTFH = 1.
- **BWTKFH** (Birthweight kilograms)
  This question should only appear on screen if BWT = 2.
- **BWTG5FH**
  Did [CHILD NAME] weigh more than 5.5lbs (2.5kg)?
  *Answers:* 1 Yes Yes · 2 No
- **PREGCESFH** (Cesarean delivery)
  Was [CHILD NAME] born by a cesarean section?
  *Answers:* 1 Yes Yes · 2 No
- **PREGSMOKEFH**
  Did you smoke at all during this pregnancy, including before you were aware that you were pregnant?
  *Answers:* 1 Yes Yes · 2 No
- **PREGSMKFH**
  On average, how many cigarettes did you smoke per day during this pregnancy? Interviewer ENTER NUMBER Instruction:
- **AUDITC1FH**
  During this pregnancy, did you drink alcohol?
  *Answers:* 1 Yes Yes · 2 No
- **AUDITC2FH**
  Compared to before this pregnancy, did you drink more, less or the same amount of alcohol?
  *Answers:* 1 More · 2 Less · 3 The same
- **AUDITC3FH**
  How often did you have a drink containing alcohol?
  *Answers:* 1 Never · 2 Monthly or less · 3 2-4 times per month · 4 2-3 times per week · 5 4+ times per week
- **AUDITC4FH** (Drinks on typical day)
  How many drinks did you have on a typical day when you were drinking?
  *Answers:* 1 1-2 drinks · 2 3-4 drinks · 3 5-6 drinks · 4 7-9 drinks · 5 10+ drinks 10+ drinks
- **AUDITC5FH**
  How often did you have 6 or more units, on a single occasion during this pregnancy?
  *Answers:* 1 Never · 2 Less than monthly · 3 Monthly · 4 Weekly · 5 Daily or almost daily Help: spirit or liqueur.
- **NBCLMPRBFH**
  How easy or difficult is it for you to calm or soothe [CHILD'S NAME] when he/she is upset?
  *Answers:* 1 Very easy · 2 Somewhat easy · 3 About average · 4 Somewhat difficult Somewhat difficult · 5 Very difficult
- **NBFUSSFH**
  How often does [CHILD NAME] usually fuss and cry during a typical 24 hour period (e.g. yesterday)?
  *Answers:* 1 Most of the time · 2 Quite a bit of the time · 3 Some of the time · 4 Not very often · 5 Rarely if at all
- **NBSLEEPFH**
  How long does it usually take you to settle [CHILD NAME] for his or her night time sleep once you have started the process? Interviewer ENTER TIME IN MINUTES Instruction:
- **NBWAKESFH**
  How many times does [CHILD NAME] usually wake him/herself up at night? Interviewer ENTER NUMBER OF TIMES Instruction:
- **NBREFEATFH**
  How true are the following statements about [CHILD NAME] ? [CHILD NAME] refuses to eat.
  *Answers:* 1 Not true · 2 Somewhat true Somewhat true · 3 Certainly true
- **NBNOAPPFH** (No appetite statement)
  [CHILD'S NAME] seems to have no appetite.
  *Answers:* 1 Not true · 2 Somewhat true Somewhat true · 3 Certainly true
- **BRFEDFH** (Breastfeed)
  Did you breastfeed [CHILD NAME] , even if only for a short time?
  *Answers:* 1 Yes · 2 No · 3 Currently breastfeeding Currently breastfeeding
- **BRFEDENDFH**
  And how old was [CHILD NAME] when you stopped breastfeeding him/her altogether? Interviewer ENTER NUMBER AND CODE UNIT ON NEXT SCREEN Instruction:
- **BRFEDEND2FH**
  Use drop down list of response options. Delete Interviewer instruction
  *Answers:* 1 Days · 2 Weeks · 3 Months Months · 4 Years
- **TWINCONFFH** (Twins)
  Can I just confirm, are {if LCHLVFH <> 3|4} were {if any LCHLVFH = 3|4} [CHILD1] and [CHILD2] twins?
  *Answers:* 1 Yes Yes · 2 No
- **TWINZYGFH** (Zygotic twins)
  Are {if LCHLVFH <> 3|4} Were {if any LCHLVFH = 3|4} [CHILD1] and [CHILD2] identical twins?
  *Answers:* 1 Yes Yes · 2 No
- **ZYGOSITY1FH** (PNO of twin 1)
  (No question wording: the interviewer enters it or the program computes it.)
- **ZYGOSITY2FH** (PNO of twin 2)
  (No question wording: the interviewer enters it or the program computes it.)
- **NNRCBIOU16**
  (No question wording: the interviewer enters it or the program computes it.)
- **LADOPTED2** (Ever had adopted child(ren))
  Have you ever adopted or become the legal parent of a child? Please include any adopted children, even if you are not living with them or are not in touch with them, or any who may have died.
  *Answers:* 1 Yes Yes · 2 No Help: * Children of all ages, not just those under 18. * Cases where you were the guardian of children of relatives on a long term basis. This excludes: * Foster children unless they have subsequently been adopted.
- **LNADOPTED2** (Number of adopted child(ren))
  Can I just check, how many children have you adopted or become the legal parent of?
- **ADOPTINT** (Adoption preamble)
  I'd like to ask you about each adopted/legal child in turn, starting with the eldest.
  *Answers:* 1 Continue Continue
- **LACYB4** (Year adopted child joined resp HH)
  Thinking about your eldest {if LNADOPTED2 > 1 and loop = 1} next eldest {if LNADOPTED2 > 1 and loop greater than 1} adopted/legal child, in what year did they begin living with you? Help: If a child spends some time in two homes (where a couple has split), the child should be counted as living with the parent with whom they spend the largest part of the year. If equal parts of the year, count as living with the mother
- **LACLV** (Adopted child still lives in resp HH)
  Does he/she still live with you?
  *Answers:* 1 Yes · 2 No · 3 Died Died
- **LACNO** (PNO of adopted child in HH)
  Please confirm which child this is. Delete Interviewer instruction
  *Answers:* 1 [CHILD NAME] aged [CHILDS child 1 AGE] · 2 [CHILD NAME] aged [CHILDS child 2 AGE] · 3 [CHILD NAME] aged [CHILDS child 3 AGE] · 4 [CHILD NAME] aged [CHILDS child 4 AGE] · 5 [CHILD NAME] aged [CHILDS child 5 AGE] · 6 [CHILD NAME] aged [CHILDS child 6 AGE] · 7 [CHILD NAME] aged [CHILDS child 7 AGE] · 8 [CHILD NAME] aged [CHILDS AGE] · 9 [CHILD NAME] aged [CHILDS child 9 AGE] · 10 [CHILD NAME] aged [CHILDS child 10 AGE] · 11 [CHILD NAME] aged [CHILDS child 11 AGE] · 12 [CHILD NAME] aged [CHILDS child 12 AGE] · 13 [CHILD NAME] aged [CHILDS child 13 AGE] · 14 [CHILD NAME] aged [CHILDS child 14 AGE] · 15 [CHILD NAME] aged [CHILDS child 15 AGE] · 16 [CHILD NAME] aged [CHILDS child 16 AGE] · 99 Child not on the Child not on the list list
- **LCHCHKADP**
  Can I check [CHILD NAME] is a [boy/girl] and their date of birth is [DOB] ? Interviewer IF NOT CORRECT ALTER HHGRID Instruction:
  *Answers:* 1 Yes Yes · 2 No
- **LACNAME**
  Could you please tell me their name? Interviewer ENTER CHILD'S FIRST NAME Instruction:
- **LADODDFH** (Adopted child's DOD day)
  I am sorry to hear [CHILD NAME] died. What date did that happen? Interviewer ENTER DAY Instruction:
- **LADODMFH** (Adopted child's DOD month)
  Use drop down list of response options
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **LADODYRFH** (Adopted child's DOD year)
  Use drop down list of response options
- **LACSX** (Sex of adopted child)
  [Are/Were] they a boy or a girl?
  *Answers:* 1 Boy Boy · 2 Girl
- **LACAL**
  What age was [he/she] when [he/she] last lived with you?
- **LADOBDFH** (Adopted child's DOB day)
  What [is/was] [CHILD NAME] 's date of birth? Interviewer ENTER DAY Instruction:
- **LADOBMFH** (Adopted child's DOB month)
  Use drop down list of response options
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **LADOBYRFH** (Adopted child's DOB year)
  Use drop down list of response options
- **LACHHGMIS**
  Can we just check, does [LACNAME] 's mother/father/other legal parent live here with you? If so, who is it?
  *Answers:* 0 Not resident here · 1 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 1] · 2 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 2] · 3 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 3] · 4 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 4] · 5 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 5] · 6 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 6] · 7 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 7] · 8 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 8] · 9 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 9] · 10 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 10] · 11 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 11] · 12 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 12] · 13 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 13] · 14 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 14] · 15 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 15] · 16 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 16]
- **RELTOPWCAELSE**
  Did you adopt [CHILD NAME] with anyone else?
  *Answers:* 1 Yes · 2 No, I adopted alone · 3 No, my partner was [CHILD NAME] 's biological parent
- **RELTOPWCADOP**
  Which of these best describes your relationship to this person when you adopted/became [CHILD NAME] 's legal parent? Interviewer READ OUT Instruction:
  *Answers:* 1 Married and living together · 2 Cohabiting/living together · 3 Something else
- **RELTOPWCACURR**
  Which of these best describes your current relationship to [CHILD NAME] 's other parent?
  *Answers:* 1 Currently in a relationship/married but not living together · 2 Currently married but not in a relationship and not living together relationship and not living together · 3 Separated · 4 Divorced · 5 Never married and no longer in a relationship · 6 Deceased
- **NNRCADPU16**
  (No question wording: the interviewer enters it or the program computes it.)
- **LSTEP2** (Ever had step-child(ren))
  Have you ever lived with any step-children? Please include any step children, even if you are not living with them or are not in touch with them, or any who may have died. Interviewer IF NECESSARY: By step-children, I mean the children of any husband/wife/partner that you are Instruction: living with, or were living with at the time.
  *Answers:* 1 Yes Yes · 2 No Help: * Children of all ages, not just those under 18. * Children from a spouse or partner's previous marriages or relationships, both now and at any time in the past. * Step-children including de facto step-children, that is children living with you as well as those acquired formally through marriage.
- **LNSTEP2** (Number of step-child(ren))
  Can I just check, how many step-children do you currently live with or have you lived with in the past?
- **STEPINT** (Step-children preamble)
  I'd like to ask you about each step-child in turn, starting with the eldest.
  *Answers:* 1 Continue Continue
- **LSCYB4** (Year step-child joined resp HH)
  Thinking about your eldest {if LNSTEP2 > 1 and loop = 1} next eldest {if LNSTEP2 > 1 and loop greater than 1} step-child, in what year did they begin living with you? Help: If a child spends some time in two homes (where a couple has split), the child should be counted as living with the parent with whom they spend the largest part of the year. If equal parts of the year, count as living with the mother
- **LSCLV** (Step-child still lives in resp HH)
  Does he/she still live with you?
  *Answers:* 1 Yes · 2 No · 3 Died Died
- **LSCNO** (PNO of step-child in HH)
  Please confirm which step-child this is. Delete Interviewer instruction
  *Answers:* 1 [CHILD NAME] aged [CHILDS AGE] · 2 [CHILD NAME] aged [CHILDS child 2 AGE] · 3 [CHILD NAME] aged [CHILDS child 3 AGE] · 4 [CHILD NAME] aged [CHILDS child 4 AGE] · 5 [CHILD NAME] aged [CHILDS child 5 AGE] · 6 [CHILD NAME] aged [CHILDS child 6 AGE] · 7 [CHILD NAME] aged [CHILDS child 7 AGE] · 8 [CHILD NAME] aged [CHILDS child 8 AGE] · 9 [CHILD NAME] aged [CHILDS child 9 AGE] · 10 [CHILD NAME] aged [CHILDS child 10 AGE] · 11 [CHILD NAME] aged [CHILDS child 11 AGE] · 12 [CHILD NAME] aged [CHILDS child 12 AGE] · 13 [CHILD NAME] aged [CHILDS child 13 AGE] · 14 [CHILD NAME] aged [CHILDS child 14 AGE] · 15 [CHILD NAME] aged [CHILDS child 15 AGE] · 16 [CHILD NAME] aged [CHILDS child 16 AGE] · 99 Child not on the Child not on the list list
- **LCHCHKSTEP**
  Can I check [CHILD NAME] is a [boy/girl] and their date of birth is [DOB] ? Interviewer IF NOT CORRECT ALTER HHGRID Instruction:
  *Answers:* 1 Yes Yes · 2 No
- **LSNAME**
  Could you please tell me their name? Interviewer ENTER CHILD'S FIRST NAME Instruction:
- **LSDODDFH** (Step child's DOD day)
  I am sorry to hear [CHILD NAME] died. What date did that happen? Interviewer ENTER DAY Instruction:
- **LSDODMFH** (Step child's DOD month)
  Use drop down list of response options
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **LSDODYRFH** (Step child's DOD year)
  Use drop down list of response options
- **LSCSX** (Sex of step-child)
  [Are/Were] they a boy or a girl?
  *Answers:* 1 Boy Boy · 2 Girl
- **LSCAL**
  What age was [he/she] when [he/she] last lived with you?
- **LSDOBDFH** (Child's DOB Day)
  What [is/was] [CHILD NAME] 's date of birth? Interviewer ENTER DAY Instruction:
- **LSDOBMFH** (Child's DOB month)
  Use drop down list of response options
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **LSDOBYRFH** (Child's DOB year)
  Use drop down list of response options
- **LSCHHGMIS**
  Can we just check, does [LSNAME] 's mother/father/other legal parent live here with you? If so, who is it?
  *Answers:* 0 Not resident here · 1 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 1] · 2 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 2] · 3 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 3] · 4 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 4] · 5 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 5] · 6 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 6] · 7 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 7] · 8 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 8] · 9 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 9] · 10 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 10] · 11 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 11] · 12 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 12] · 13 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 13] · 14 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 14] · 15 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 15] · 16 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 16]
- **RELTOPWCSTEP**
  Which of these best describes your relationship to [CHILD NAME] 's other parent when you became [his/her] step parent? Interviewer READ OUT Instruction:
  *Answers:* 1 Married and living together · 2 Cohabiting/living together · 3 Something else
- **RELTOPWCSCURR**
  Which of these best describes your current relationship to [CHILD NAME] 's other parent?
  *Answers:* 1 Currently in a relationship/married but not living together · 2 Currently married but not in a relationship and not living together · 3 Separated · 4 Divorced · 5 Never married and no longer in a relationship · 6 Deceased
- **NNRCSTEPU16**
  (No question wording: the interviewer enters it or the program computes it.)

### Module: childsummary (93 questions)

- **CHID** (Identification number for each child of respondent)
  (No question wording: the interviewer enters it or the program computes it.)
- **CHNAME** (Child name)
  (No question wording: the interviewer enters it or the program computes it.)
- **CHSEX** (Child sex)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Male · 2 Female Female
- **CHDOBDMY** (Child date of birth)
  (No question wording: the interviewer enters it or the program computes it.)
- **CHREL** (Relationship to child)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Biological · 2 Adopted/legal parent · 3 Step
- **CHLV** (Lives with child)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Lives with you · 2 Does not live with you
- **CHDODDMY** (Child date of death)
  (No question wording: the interviewer enters it or the program computes it.)
- **CHDUPCHK** (Duplicate check)
  Can I just check, do you have just one child with the following details? [CHNAME] [CHDOBDMY] Interviewer READ OUT Instruction:
  *Answers:* 1 Yes, only one · 2 No, more than one
- **CHDIED** (Deceased child flag)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 Child alive · 1 Child deceased
- **CHDIEDN** (Number of deceased children)
  (No question wording: the interviewer enters it or the program computes it.)
- **CHDIEDCHK** (Bereaved parents check)
  Previously you told us about your child {if CHIDIEDN = 1} children {if CHIDIEDN > 1} , [CHILD NAME(s)] , who died. Losing a child is one of the most difficult things to go through. Some parents have found comfort in talking about their child who has {if CHIDIEDN = 1} children who have {if CHIDIEDN > 1} passed away. Are you happy for us to mention [CHILD NAME(s)] ?
  *Answers:* 1 Yes Yes · 2 No
- **CHCORDET** (Correct child details check)
  We just need to check that we have the correct details for all your children. Please confirm, for each child, if the following information is all correct. Interviewer READ OUT EACH LINE AND CODE IF CORRECT. Page 580 of 1038 Instruction:
  *Answers:* 1 [CHNAME] [CHSEX] [CHDOBDMY] [CHREL] [CHLV] [CHDODDMY] · 2 [CHNAME] [CHSEX] [CHDOBDMY] [CHREL] [CHLV] [CHDODDMY] · 3 [CHNAME] [CHSEX] [CHDOBDMY] [CHREL] [CHLV] [CHDODDMY] · 4 [CHNAME] [CHSEX] [CHDOBDMY] [CHREL] [CHLV] [CHDODDMY] · 5 [CHNAME] [CHSEX] [CHDOBDMY] [CHREL] [CHLV] [CHDODDMY] · 6 [CHNAME] [CHSEX] [CHDOBDMY] [CHREL] [CHLV] [CHDODDMY] · 7 [CHNAME] [CHSEX] [CHDOBDMY] [CHREL] [CHLV] [CHDODDMY] · 8 [CHNAME] [CHSEX] [CHDOBDMY] [CHREL] [CHLV] [CHDODDMY] · 9 [CHNAME] [CHSEX] [CHDOBDMY] [CHREL] [CHLV] [CHDODDMY] · 10 [CHNAME] [CHSEX] [CHDOBDMY] [CHREL] [CHLV] [CHDODDMY] · 11 [CHNAME] [CHSEX] [CHDOBDMY] [CHREL] [CHLV] [CHDODDMY] · 12 [CHNAME] [CHSEX] [CHDOBDMY] [CHREL] [CHLV] [CHDODDMY] · 13 [CHNAME] [CHSEX] [CHDOBDMY] [CHREL] [CHLV] [CHDODDMY] · 14 [CHNAME] [CHSEX] [CHDOBDMY] [CHREL] [CHLV] [CHDODDMY] · 15 [CHNAME] [CHSEX] [CHDOBDMY] [CHREL] [CHLV] [CHDODDMY] · 16 [CHNAME] [CHSEX] [CHDOBDMY] [CHREL] [CHLV] [CHDODDMY] · 96 None correct
- **CHNAMECOR** (Child’s correct name)
  What is the correct name? (Details collected previously: [NAME] [SEX] [DOB] [Relationship] [Lives with you] [DOD] ) Interviewer ENTER CORRECT NAME Instruction: IF THE NAME IS CORRECT, CLICK TO CONTINUE
- **CHLVCOR** (Child’s lives in R’s household: correction)
  Does [CHILD NAME] still live with you? (Details collected previously: [NAME] [SEX] [DOB] [Relationship] [Lives with you] [DOD] ) Interviewer ENTER WHETHER CHILD LIVES WITH RESPONDENT Instruction: IF THE RELATIONSHIP IS CORRECT, CLICK TO CONTINUE
  *Answers:* 1 Yes · 2 No · 3 Died · 4 Stillborn Stillborn
- **CHDODDCOR** (Child’s correct DOD: day)
  I am sorry to hear [CHILD NAME] died {if CHLVCOR = 3} was stillborn {if CHLVCOR = 4}. On which date did that happen? (Details collected previously: [NAME] [SEX] [DOB] [Relationship] [Lives with you] [DOD] ) Interviewer ENTER DAY OF MONTH Instruction: IF THE DAY OF MONTH IS CORRECT, CLICK TO CONTINUE
- **CHDODMCOR** (Child’s correct DOD: month)
  I am sorry to hear [CHILD NAME] died {if CHLVCOR = 3} was stillborn {if CHLVCOR = 4}. On which date did that happen? (Details collected previously: [NAME] [SEX] [DOB] [Relationship] [Lives with you] [DOD] ) Interviewer ENTER MONTH Instruction: IF THE MONTH IS CORRECT, CLICK TO CONTINUE
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **CHDODYRCOR** (Child’s correct DOD: year)
  I am sorry to hear [CHILD NAME] died {if CHLVCOR = 3} was stillborn {if CHLVCOR = 4}. On which date did that happen? (Details collected previously: [NAME] [SEX] [DOB] [Relationship] [Lives with you] [DOD] ) Interviewer ENTER YEAR Instruction: IF THE YEAR IS CORRECT, CLICK TO CONTINUE
- **CHSEXCOR** (Child’s correct sex)
  What [is/was] [CHILD NAME] 's sex? (Details collected previously: [NAME] [SEX] [DOB] [Relationship] [Lives with you] [DOD] ) Interviewer ENTER CORRECT SEX Instruction: IF THE SEX IS CORRECT, CLICK TO CONTINUE
  *Answers:* 1 Boy Boy · 2 Girl
- **CHDOBDCOR** (Child’s correct DOB: day)
  What [is/was] [CHILD NAME] 's date of birth? (Details collected previously: [NAME] [SEX] [DOB] [Relationship] [Lives with you] [DOD] ) Interviewer ENTER DAY OF MONTH Instruction: IF THE DAY OF MONTH IS CORRECT, CLICK TO CONTINUE
- **CHDOBMCOR** (Child’s correct DOB: month)
  What [is/was] [CHILD NAME] 's date of birth? (Details collected previously: [NAME] [SEX] [DOB] [Relationship] [Lives with you] [DOD] ) Interviewer ENTER MONTH Instruction: IF THE MONTH IS CORRECT, CLICK TO CONTINUE.
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **CHDOBYRCOR** (Child’s correct DOB: year)
  What [is/was] [CHILD NAME] date of birth? (Details collected previously: [NAME] [SEX] [DOB] [Relationship] [Lives with you] [DOD] ) Interviewer ENTER YEAR Instruction: IF THE YEAR IS CORRECT, CLICK TO CONTINUE.
- **CHAGECOR** (Child’s correct age)
  What was [CHILD NAME] s age at their last birthday? If you don't know, please give your best estimate.
- **CHRELCOR** (Child’s correct relationship)
  [Is/Was] [CHILD NAME] your biological, adopted or step [son/daughter] ? (Details collected previously: [NAME] [SEX] [DOB] [Relationship] [Lives with you] [DOD] ) Interviewer ENTER RELATIONSHIP Instruction: IF THE RELATIONSHIP IS CORRECT, CLICK TO CONTINUE.
  *Answers:* 1 Biological son/daughter · 2 Adopted son/daughter · 3 Step son/daughter
- **CHDUPCHK2** (Duplicate check 2)
  Can I just check, do you have just one child with the following details? [CHNAMECOR/CHNAME] [CHDOBDMYCOR/CHDOBDMY] Interviewer READ OUT Instruction:
  *Answers:* 1 Yes, only one · 2 No, more than one
- **CHNONE** (No children check)
  We need to make sure we have the correct details for any children you may have had. Our records show that, to date, you have never had any biological, adopted nor step-children. Is that correct?
  *Answers:* 1 No - has/had biological child(ren) · 2 No - has/had adopted child(ren) · 3 No - has/had step child(ren) · 4 Yes, has never had any children
- **CHMORE** (More children)
  Do you have or have you ever had any other biological, adopted or step-children?
  *Answers:* 1 Yes, biological child(ren) Yes, biological child(ren) · 2 Yes, adopted child(ren) · 3 Yes, step-child(ren) · 4 No
- **CHBN** (Number of additional biological children)
  How many other {if ChID>0} biological children do you have or have you ever had?
- **CHBNAME** (Additional child: name)
  Please could you tell me their name? {if Chbn =1} the name of your other {if ChID>0} biological child that was born first {if Chbn>1 & loop =1} next {f Chbn>1 & loop >1}`? Interviewer ENTER CHILD'S FIRST NAME Instruction:
- **CHBLV** (Additional child: lives with)
  Are they still living with you?
  *Answers:* 1 Yes · 2 No · 3 Died · 4 Stillborn Stillborn
- **CHBPNO** (PNO of additional biological child)
  Please confirm which child this is Delete Interviewer instruction
  *Answers:* 1 [CHILD NAME] aged [CHILDS child 1 AGE] · 2 [CHILD NAME] aged [CHILDS child 2 AGE] · 3 [CHILD NAME] aged [CHILDS child 3 AGE] · 4 [CHILD NAME] aged [CHILDS child 4 AGE] · 5 [CHILD NAME] aged [CHILDS child 5 AGE] · 6 [CHILD NAME] aged [CHILDS child 6 AGE] · 7 [CHILD NAME] aged [CHILDS child 7 AGE] · 8 [CHILD NAME] aged [CHILDS child 8 AGE] · 9 [CHILD NAME] aged [CHILDS child 9 AGE] · 10 [CHILD NAME] aged [CHILDS child 10 AGE] · 11 [CHILD NAME] aged [CHILDS child 11 AGE] · 12 [CHILD NAME] aged [CHILDS child 12 AGE] · 13 [CHILD NAME] aged [CHILDS child 13 AGE] · 14 [CHILD NAME] aged [CHILDS child 14 AGE] · 15 [CHILD NAME] aged [CHILDS child 15 AGE] · 16 [CHILD NAME] aged [CHILDS child 16 AGE] · 99 Child not on the Child not on the list list
- **CHBCK**
  Can I check [CHBNAME] is a [boy/girl] and their date of birth is [DOB] ? Interviewer IF NOT CORRECT ALTER HHGRID Instruction:
  *Answers:* 1 Yes Yes · 2 No
- **CHBAL** (Age last lived with resp)
  How old was [he/she] when [he/she] last lived with you? Interviewer IF CHILD HAS NEVER LIVED WITH RESPONDENT, ENTER 0 Instruction:
- **CHBDODD** (Additional biological child DOD day)
  I am sorry to hear [Chbname] died {Chblv = 3} was stillborn {Chblv = 4}. What date did that happen? Interviewer ENTER DAY Instruction:
- **CHBDODM** (Additional biological child DOD day)
  Use drop down menu of response options Delete Interviewer instruction
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **CHBDODYR**
  Interviewer instruction
- **CHBSEX** (Sex of additional biological child)
  [Are/Were] they a boy or girl?
  *Answers:* 1 Boy Boy · 2 Girl
- **CHBDOBD** (Additional bio child DOB: day)
  What [is/was] [Chbname] 's date of birth? Interviewer ENTER DAY Instruction:
- **CHBDOBM** (Additional bio child's DOB: month)
  Use drop down list of response options Delete Interviewer instruction
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **CHBDOBDYR** (Additional bio child's DOB: year)
  Interviewer instruction
- **CHBHHGMIS** (Other parent lives in hh)
  Can we just check, does [Chbname] 's mother/father/other legal parent live here with you? If so, who is it?
  *Answers:* 0 Not resident here · 1 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 1] · 2 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 2] · 3 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 3] · 4 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 4] · 5 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 5] · 6 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 6] · 7 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 7] · 8 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 8] · 9 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 9] · 10 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 10] · 11 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 11] · 12 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 12] · 13 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 13] · 14 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 14] · 15 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 15] · 16 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 16]
- **CHBRELTOPWCBIRTH**
  Which of these best describes your relationship to [Chbname] 's mother/father/other parent when [Chbname] was born?
  *Answers:* 1 Married and living together · 2 Cohabiting/living together · 3 Separated · 4 Divorced · 5 A couple/married/in a relationship but not living together · 6 Married but not in relationship and not living together · 7 Not in a relationship/just friends · 8 Sperm donation/surrogacy · 9 Deceased
- **CHBRELTOPWCDONOR**
  Can I just check, was the sperm donation/surrogacy using the eggs/sperm of your partner at the time?
  *Answers:* 1 Yes · 2 No · 3 I didn’t have a partner at the time
- **CHBRELTOPWCLPAR**
  Is/was this partner [Chbname] ’s adoptive or legal parent?
  *Answers:* 1 Yes Yes · 2 No
- **CHBRELTOPWCCURR**
  Which of these best describes your current relationship to [Chbname]'s mother/father/other parent {if CHBRELTOPWCBirth < 8} this partner {if CHBRELTOPWClpar = 1} ?
  *Answers:* 1 Currently in relationship/married but not living together · 2 Currently married but not in a relationship and not living together · 3 Separated · 4 Divorced · 5 Never married and no longer in a relationship · 6 Deceased
- **CHAN** (Number of additional adopted children)
  How many other {if ChID>0} adopted children do you have or have you ever had?
- **CHANAME** (Additional adopted child: name)
  Please could you tell me their name? {if Chan =1} the name of your other {if ChID>0} adopted child that was born first {if Chan>1 & loop =1} next {f Chan>1 & loop >1}`? Interviewer ENTER CHILD'S FIRST NAME Instruction:
- **CHAYB4** (Year first lived with)
  In which year did they begin living with you? Interviewer ENTER YEAR Instruction:
- **CHALV** (Additional adopted child: lives with)
  Are they still living with you?
  *Answers:* 1 Yes · 2 No · 3 Died Died
- **CHAPNO** (PNO of additional adopted child)
  Please confirm which child this is Delete Interviewer instruction
  *Answers:* 1 [CHILD NAME] aged [CHILDS child 1 AGE] · 2 [CHILD NAME] aged [CHILDS child 2 AGE] · 3 [CHILD NAME] aged [CHILDS child 3 AGE] · 4 [CHILD NAME] aged [CHILDS child 4 AGE] · 5 [CHILD NAME] aged [CHILDS child 5 AGE] · 6 [CHILD NAME] aged [CHILDS child 6 AGE] · 7 [CHILD NAME] aged [CHILDS child 7 AGE] · 8 [CHILD NAME] aged [CHILDS child 8 AGE] · 9 [CHILD NAME] aged [CHILDS child 9 AGE] · 10 [CHILD NAME] aged [CHILDS child 10 AGE] · 11 [CHILD NAME] aged [CHILDS child 11 AGE] · 12 [CHILD NAME] aged [CHILDS AGE] · 13 [CHILD NAME] aged [CHILDS child 13 AGE] · 14 [CHILD NAME] aged [CHILDS child 14 AGE] · 15 [CHILD NAME] aged [CHILDS child 15 AGE] · 16 [CHILD NAME] aged [CHILDS child 16 AGE] · 99 Child not on the Child not on the list list
- **CHACK**
  Can I check [CHANAME] is a [boy/girl] and their date of birth is [DOB] ?
  *Answers:* 1 Yes Yes · 2 No
- **CHAAL** (Age last lived with resp)
  How old was [he/she] when [he/she] last lived with you? Interviewer IF CHILD HAS NEVER LIVED WITH RESPONDENT, ENTER 0 Instruction:
- **CHADODD** (Additional adopted child DOD day)
  I am sorry to hear [Chaname] died. What date did that happen? Interviewer ENTER DAY Instruction:
- **CHADODM**
  Use drop down menu of response options Delete Interviewer instruction
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **CHADODYR**
  Interviewer instruction
- **CHASEX** (Sex of additional adopted child)
  [Are/Were] they a boy or girl?
  *Answers:* 1 Boy Boy · 2 Girl
- **CHADOBD** (Additional adopted child DOB: day)
  What [is/was] [Chaname] 's date of birth? Interviewer ENTER DAY Instruction:
- **CHADOBM**
  Use drop down list of response options Delete Interviewer instruction
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **CHADOBYR**
  Interviewer instruction
- **CHAHHGMIS** (Other parent lives in household)
  Can we just check, does [Chaname] 's mother/father/other legal parent live here with you? If so, who is it?
  *Answers:* 0 Not resident here · 1 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 1] · 2 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 2] · 3 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 3] · 4 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 4] · 5 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 5] · 6 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 6] · 7 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 7] · 8 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 8] · 9 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 9] · 10 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 10] · 11 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 11] · 12 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 12] · 13 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 13] · 14 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 14] · 15 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 15] · 16 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 16]
- **CHARELTOPWCELSE**
  Did you adopt [Chaname] with anyone else?
  *Answers:* 1 Yes · 2 No, I adopted alone · 3 No, my partner was [CHILD NAME] 's biological parent
- **CHARELTOPWCADOP**
  Which of these best describes your relationship to this person when you adopted/became [Chaname] 's legal parent? Interviewer READ OUT Instruction:
  *Answers:* 1 Married and living together · 2 Cohabiting/living together · 3 Something else
- **CHARELTOPWCCURR**
  Which of these best describes your current relationship to [Chaname] 's other parent?
  *Answers:* 1 Currently in relationship/married but not living together · 2 Currently married but not in a relationship and not living together · 3 Separated · 4 Divorced · 5 Never married and no longer in a relationship · 6 Deceased
- **CHSN** (Number of additional step children)
  How many other {if ChID>0} step children do you have or have you ever had?
- **CHSNAME** (Additional step child: name)
  Please could you tell me their name? {if Chsn =1} the name of your other {if ChID>0} adopted child that was born first {if Chsn>1 & loop =1} next {f Chsn>1 & loop >1}`? Interviewer ENTER CHILD'S FIRST NAME Instruction:
- **CHSYB4** (Year first lived with)
  In which year did they begin living with you? Interviewer ENTER YEAR Instruction:
- **CHSLV** (Additional step child: lives with)
  Are they still living with you?
  *Answers:* 1 Yes · 2 No · 3 Died Died
- **CHSPNO** (PNO of additional step child)
  Please confirm which child this is Delete Interviewer instruction
  *Answers:* 1 [CHILD NAME] aged [CHILDS child 1 AGE] · 2 [CHILD NAME] aged [CHILDS child 2 AGE] · 3 [CHILD NAME] aged [CHILDS child 3 AGE] · 4 [CHILD NAME] aged [CHILDS child 4 AGE] · 5 [CHILD NAME] aged [CHILDS child 5 AGE] · 6 [CHILD NAME] aged [CHILDS child 6 AGE] · 7 [CHILD NAME] aged [CHILDS child 7 AGE] · 8 [CHILD NAME] aged [CHILDS AGE] · 9 [CHILD NAME] aged [CHILDS child 9 AGE] · 10 [CHILD NAME] aged [CHILDS child 10 AGE] · 11 [CHILD NAME] aged [CHILDS child 11 AGE] · 12 [CHILD NAME] aged [CHILDS child 12 AGE] · 13 [CHILD NAME] aged [CHILDS child 13 AGE] · 14 [CHILD NAME] aged [CHILDS child 14 AGE] · 15 [CHILD NAME] aged [CHILDS child 15 AGE] · 16 [CHILD NAME] aged [CHILDS child 16 AGE] · 99 Child not on the Child not on the list list
- **CHSCK**
  Can I check [CHSNAME] is a [boy/girl] and their date of birth is [DOB] ?
  *Answers:* 1 Yes Yes · 2 No
- **CHSAL** (Age last lived with resp)
  How old was [he/she] when [he/she] last lived with you? Interviewer IF CHILD HAS NEVER LIVED WITH RESPONDENT, ENTER 0 Instruction:
- **CHSDODD** (Additional step child DOD day)
  I am sorry to hear [Chsname] died. What date did that happen? Interviewer ENTER DAY Instruction:
- **CHSDODM** (Additional step child DOD month)
  Use drop down menu of response options Delete Interviewer instruction
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **CHSDODYR** (Additional step child DOD: year)
  Interviewer instruction
- **CHSSEX** (Sex of additional step child)
  [Are/Were] they a boy or girl?
  *Answers:* 1 Boy Boy · 2 Girl
- **CHSDOBD** (Additional step child DOB: day)
  What [is/was] [Chsname] 's date of birth? Interviewer ENTER DAY Instruction:
- **CHSDOBM** (Additional step child's DOB: month)
  Use drop down list of response options Delete Interviewer instruction
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **CHSDOBYR** (Additional step child's DOB: year)
  Interviewer instruction
- **CHSHHGMIS** (Other parent lives in household)
  Can we just check, does [Chsname] 's mother/father/other legal parent live here with you? If so, who is it?
  *Answers:* 0 Not resident here · 1 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 1] · 2 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 2] · 3 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 3] · 4 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 4] · 5 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 5] · 6 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 6] · 7 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 7] · 8 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 8] · 9 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 9] · 10 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 10] · 11 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 11] · 12 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 12] · 13 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 13] · 14 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 14] · 15 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 15] · 16 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 16]
- **CHSRELTOPWCSTEP**
  Which of these best describes your relationship to [Chsname] 's other parent when you became [his/her] step parent? Interviewer READ OUT Instruction:
  *Answers:* 1 Married and living together · 2 Cohabiting/living together · 3 Something else
- **CHSRELTOPWCCURR**
  Which of these best describes your current relationship to [Chsname] 's other parent?
  *Answers:* 1 Currently in relationship/married but not living together · 2 Currently married but not in a relationship and not living together · 3 Separated · 4 Divorced · 5 Never married and no longer in a relationship · 6 Deceased
- **CHIDADD** (Identification number for each additional child)
  (No question wording: the interviewer enters it or the program computes it.)
- **RCHILD** (Child under 16 resident flag)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 Not (child under 16 & resident in household) · 1 Child under 16 & resident in the household
- **NRCHILD16** (Child over 15 not resident flag)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 Not (child 16 or over & living elsewhere) · 1 Child 16 or over & living elsewhere
- **NRCHILD** (Child under 16 not resident flag)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 Not (child under 16 & living elsewhere) · 1 Child under 16 & living elsewhere
- **RESCHOPARNR**
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 Other parent resident · 1 Other parent not resident
- **NRPARENTEX**
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 Non-resident parent is R's current partner · 1 Non resident parent not R's current partner
- **NRPARENTLAT** (Other non-res parent R’s LAT flag)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 Non-resident parent not R's partner · 1 Non-resident parent is R's partner
- **CHNAMEFIN** (Child's name final)
  (No question wording: the interviewer enters it or the program computes it.)
- **CHSEXFIN** (Child's sex final)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Male · 2 Female Female
- **CHDOBYFIN** (Child's year of birth final)
  (No question wording: the interviewer enters it or the program computes it.)
- **CHDOBMFIN** (Child's month of birth final)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **CHRELFIN** (Relationship to child final)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Biological · 2 Adopted/legal parent · 3 Step
- **NCHILDLV** (Number of living children)
  (No question wording: the interviewer enters it or the program computes it.)
- **NCHILDU16LV** (Number of living children U16)
  (No question wording: the interviewer enters it or the program computes it.)

### Module: parentsreturntowork (9 questions)

- **MATLEAVENEW**
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 No · 1 Yes Yes
- **MLFUTRNEW**
  As you have recently taken maternity/adoption/shared parental leave {if MATLEAVENEW = 1} are a new parent {if MATLEAVENEW = 0} do you plan to start/return to work at any time in the future?
  *Answers:* 1 Yes · 2 No · 3 Maybe Maybe
- **MLRNOTNEW**
  Why is that? Interviewer PROBE FOR ANY OTHER REASONS Instruction: CODE ALL THAT APPLY
  *Answers:* 1 I prefer to look after my child(ren) myself · 2 I cannot earn enough to pay for childcare · 3 I cannot find suitable childcare · 4 There are no jobs in the right place for me · 5 There are no jobs with the right hours for me · 6 There are no jobs available for me · 7 I am in full-time education · 8 I am on a training course · 9 My family would lose benefits if I was earning · 10 I am caring for an elderly or ill relative or friend · 11 I cannot work because of poor health · 12 I prefer not to work · 13 My spouse/partner disapproves · 97 Some other reason
- **MLAGSTNEW**
  How old will [CHILD NAME] and [CHILD NAME] {if more than one youngest child e.g. twins} be at the time you would hope to start/return to working? Interviewer ENTER AGE Instruction: IF ANSWERED RECORD WHETHER AGE GIVEN IN MONTHS OR YEARS AT NEXT QUESTION
- **MLAGSTUNEW**
  UNIT Delete
  *Answers:* 1 Months Months · 2 Years
- **MLWKRTMNTH**
  In which month and year will you start/return to work?
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **MLWKRTYEAR**
  Year
- **MLWKAFPT**
  When you start/return to work, will you be working full-time or part-time, where part-time is working less than 30 hours a week?
  *Answers:* 1 Full-time · 2 Part-time Part-time · 3 Not sure
- **MLWKFPTNEW**
  And would you prefer to start/return to work full-time or part-time?
  *Answers:* 1 Full-time · 2 Part-time Part-time

### Module: childcare (10 questions)

- **CCARE** (Uses childcare)
  Do you ever use any type of childcare for your child {if NCH14Resp = 1} children {if NCH14Resp greater than 1} ? By 'childcare' I {if CAPI} I {if CATI} we {if WEB} mean care carried out by anyone other than yourself (or your partner).
  *Answers:* 1 Yes Yes · 2 No Help:
- **CCWORK** (Other arrangements for child whilst working)
  Can I {if CAPI} I {if CATI} we {if WEB} just check what arrangements you use to look after your child {if NCH14Resp = 1} children {if NCH14Resp greater than 1} when you are working?
  *Answers:* 1 Looked after by husband/wife/partner · 2 Old enough to look after themselves · 3 I only work during school hours · 4 I work at home · 5 Other type of arrangement
- **CCPROVIDER** (Childcare providers used)
  At any time during the seven days ending Sunday the [Date = Sunday before date of interview] did [CHILD NAME] attend any of the following places? Interviewer WE ARE INTERESTED IN ALL CHILDCARE USED WHETHER IT IS REGULAR OR Instruction: OCCASIONAL, FORMAL OR INFORMAL CODE ALL THAT APPLY
  *Answers:* 1 Playgroup or pre-school (including Welsh medium) · 2 Day nursery or workplace creche · 3 Nursery School · 4 Nursery class attached to a primary or infant's school · 5 Reception class at a primary or infant's school · 6 Breakfast club · 7 After school club/activities · 8 Holiday scheme/club · 9 Special day school or nursery or unit for children with special educational needs · 10 The child's grandparent(s) · 11 My ex-husband/wife/partner/the child's non resident parent · 12 Child's brother or sister · 13 Other relative(s) · 14 Childminder · 15 Nanny or au pair or childcarer in the home · 16 Friends or neighbours · 17 Other non-relatives (including babysitters) · 96 None of the above
- **CCCODE** (Childcare code used for looping)
  (No question wording: the interviewer enters it or the program computes it.)
- **CCHOURS** (Hours spent in type of childcare)
  About how many hours in the seven days ending Sunday the [Date = Sunday before date of interview] did [CHILD NAME] spend being looked after by [CCCODE] ?
- **CCCOST** (Pays for childcare type)
  Does [CHILD NAME] 's childcare provided by [CCCODE] cost you anything?
  *Answers:* 1 Yes Yes · 2 No
- **CCAMT** (Most recent childcare payment: Amount)
  How much was your most recent payment for [CHILD NAME] 's childcare provided by [CCCODE] ? Please include any amounts using money received from the childcare element of Working Tax Credit or Universal Credit, salary sacrifice childcare vouchers or Tax-free Childcare accounts. Please exclude payments made by others, e.g. grandparents, or where payment is made with non-salary sacrifice childcare vouchers. Interviewer RECORD AMOUNT GIVEN BY RESPONDENT (POUNDS AND PENCE) ON THIS Instruction: SCREEN. ENTER REFERENCE PERIOD FOR PAYMENT ON NEXT SCREEN.
- **CCAMTPER**
  And what period did that cover? Interviewer ASK OR RECORD Instruction:
  *Answers:* 1 One week · 4 Four weeks · 5 Calendar month · 52 One year/12 months/52 weeks · 17 Per school term · 2 Two weeks · 3 Three weeks · 6 Two calendar months · 7 Eight times a year · 8 Nine times a year · 9 Ten times a year · 13 Three months/13 weeks · 26 Six months/26 weeks · 90 Less than once a week · 95 One off/lump sum · 96 None of these
- **CCNTERM** (Number of childcare terms)
  How many school terms does this childcare have?
- **CCPERUWK**
  How many hours did this payment cover?

### Module: scachilddevelopment (75 questions)

- **CDPREAMBLE**
  Next, we are interested in knowing a little more about any of your children that have been age 3, 5, 8 or 12 since we last interviewed you.
  *Answers:* 1 Continue Continue
- **CDCOND** (Child health conditions)
  Thinking now about [CHILD NAME] , in general, would you say [CHILD NAME] 's health is...
  *Answers:* 1 Excellent · 2 Very good Very good · 3 Good · 4 Fair · 5 Poor
- **CDDIS**
  Does [CHILD NAME] have long-term conditions that have been diagnosed by a health professional? By long-term we mean anything that [CHILD NAME] has had for at least 3 months or is expected to continue for at least the next three months.
  *Answers:* 1 Yes Yes · 2 No
- **CDLMT**
  Does this limit [him/her] at play or from joining in any other activity normal for a child [his/her] age?
  *Answers:* 1 Yes Yes · 2 No
- **CD3PERA** (Agree: happy and content)
  To what extent do you agree with the following statements about [CHILD NAME] ? [CHILD NAME] is usually happy and content
  *Answers:* 1 Agree completely · 2 Agree somewhat · 3 Disagree somewhat · 4 Disagree completely
- **CD3PERB** (Agree: irritated and cries)
  [CHILD NAME] is easily irritated and cries frequently
  *Answers:* 1 Agree completely · 2 Agree somewhat · 3 Disagree somewhat · 4 Disagree completely
- **CD3PERC** (Agree: difficult to comfort)
  [CHILD NAME] is difficult to comfort when crying
  *Answers:* 1 Agree completely · 2 Agree somewhat · 3 Disagree somewhat · 4 Disagree completely
- **CD3PERD** (Agree: curious and active)
  [CHILD NAME] is curious and active
  *Answers:* 1 Agree completely · 2 Agree somewhat · 3 Disagree somewhat · 4 Disagree completely
- **CD3PERE** (Agree: communicative)
  [CHILD NAME] is communicative and likes to talk
  *Answers:* 1 Agree completely · 2 Agree somewhat · 3 Disagree somewhat · 4 Disagree completely
- **CD3PERF** (Agree: shows empathy)
  [CHILD NAME] shows empathy when others are sad
  *Answers:* 1 Agree completely · 2 Agree somewhat · 3 Disagree somewhat · 4 Disagree completely
- **CD3PERG** (Agree: worried about health)
  I am worried about [CHILD NAME] 's health
  *Answers:* 1 Agree completely · 2 Agree somewhat · 3 Disagree somewhat · 4 Disagree completely
- **CDVLA** (Learn: get shoes)
  For parents, it is always a big event when their child learns something new. Here is a list of things that children learn to do. Please indicate whether [CHILD NAME] can now do these things using the responses below. Understands brief instructions such as "go get your shoes"
  *Answers:* 1 Yes · 2 To some extent · 3 No
- **CDVLB** (Learn: two word sentences)
  Forms sentences with at least two words
  *Answers:* 1 Yes · 2 To some extent · 3 No
- **CDVLC** (Learn: full sentences)
  Speaks in full sentences (with four or more words)
  *Answers:* 1 Yes · 2 To some extent · 3 No
- **CDVLD** (Learn: listens attentively)
  Listens attentively to a story for five minutes or longer
  *Answers:* 1 Yes · 2 To some extent · 3 No
- **CDVLE** (Learn: passes messages)
  Passes on simple messages such as "dinner is ready"
  *Answers:* 1 Yes · 2 To some extent · 3 No
- **CDVLF** (Learn: uses a spoon)
  Uses a spoon to eat, without assistance and without dripping
  *Answers:* 1 Yes · 2 To some extent · 3 No
- **CDVLG** (Learn: blows nose)
  Blows his/her nose without assistance
  *Answers:* 1 Yes · 2 To some extent · 3 No
- **CDVLH** (Learn: uses toilet)
  Uses the toilet to do "number two"
  *Answers:* 1 Yes · 2 To some extent · 3 No
- **CDVLI** (Learn: pants)
  Puts on pants and underpants the right way around
  *Answers:* 1 Yes · 2 To some extent · 3 No
- **CDVLJ** (Learn: brushes teeth)
  Brushes his/her teeth without assistance
  *Answers:* 1 Yes · 2 To some extent · 3 No
- **CDVLK** (Learn: stairs)
  Walks forward down the stairs
  *Answers:* 1 Yes · 2 To some extent · 3 No
- **CDVLL** (Learn: door handle)
  Opens doors with the door handle
  *Answers:* 1 Yes · 2 To some extent · 3 No
- **CDVLM** (Learn: climbing)
  Climbs up playground climbing equipment and other high playground structures
  *Answers:* 1 Yes · 2 To some extent · 3 No
- **CDVLN** (Learn: scissors)
  Cuts paper with scissors
  *Answers:* 1 Yes · 2 To some extent · 3 No
- **CDVLO** (Learn: create shapes)
  Paints/draws recognisable shapes on paper
  *Answers:* 1 Yes · 2 To some extent · 3 No
- **CDVLP** (Learn: names)
  Calls familiar people by name, for example, says "Mummy" and "Daddy" or uses the father's first name
  *Answers:* 1 Yes · 2 To some extent · 3 No
- **CDVLQ** (Learn: participates in games)
  Participates in games with other children
  *Answers:* 1 Yes · 2 To some extent · 3 No
- **CDVLR** (Learn: playing pretend)
  Gets involved in role-playing games ("playing pretend")
  *Answers:* 1 Yes · 2 To some extent · 3 No
- **CDVLS** (Learn: particular friends)
  Shows a special liking for particular playmates or friends
  *Answers:* 1 Yes · 2 To some extent · 3 No
- **CDVLT** (Learn: knows feelings)
  Calls his/her own feelings by name, e.g. "sad", "happy", "scared"
  *Answers:* 1 Yes · 2 To some extent · 3 No
- **CHSDPF** (behaviour:considerate)
  We next have some questions about what [CHILD NAME] is like. For each item, please mark the box for Not True, Somewhat True or Certainly True. It would help us if you answered all items as best you can even if you are not absolutely certain or the item seems daft! Please give your answers on the basis of [CHILD NAME] 's behaviour over the last six months. [CHILD NAME] is considerate of other people's feelings
  *Answers:* 1 Not true · 2 Somewhat true Somewhat true · 3 Certainly true
- **CHSDRO** (behaviour: restless)
  [CHILD NAME] is restless, overactive, cannot stay still for long
  *Answers:* 1 Not true · 2 Somewhat true Somewhat true · 3 Certainly true
- **CHSDHS** (behaviour:headaches)
  [CHILD NAME] often complains of headaches, stomach-aches or sickness
  *Answers:* 1 Not true · 2 Somewhat true Somewhat true · 3 Certainly true
- **CHSDSR** (behaviour:shares readily)
  [CHILD NAME] shares readily with other children (treats, toys, pencils etc.)
  *Answers:* 1 Not true · 2 Somewhat true Somewhat true · 3 Certainly true
- **CHSDTT** (behaviour:temper tantrums)
  [CHILD NAME] often has temper tantrums or hot tempers
  *Answers:* 1 Not true · 2 Somewhat true Somewhat true · 3 Certainly true
- **CHSDSP** (behaviour:solitary)
  [CHILD NAME] is rather solitary, tends to play alone
  *Answers:* 1 Not true · 2 Somewhat true Somewhat true · 3 Certainly true
- **CHSDOR** (behaviour:obedient)
  [CHILD NAME] is generally obedient, usually does what adults request
  *Answers:* 1 Not true · 2 Somewhat true Somewhat true · 3 Certainly true
- **CHSDMW** (behaviour:many worries)
  [CHILD NAME] has many worries, often seems worried
  *Answers:* 1 Not true · 2 Somewhat true Somewhat true · 3 Certainly true
- **CHSDHU** (behaviour:helpful)
  [CHILD NAME] is helpful if someone is hurt, upset or feeling ill
  *Answers:* 1 Not true · 2 Somewhat true Somewhat true · 3 Certainly true
- **CHSDFS** (behaviour:fidgeting)
  [CHILD NAME] is constantly fidgeting or squirming
  *Answers:* 1 Not true · 2 Somewhat true Somewhat true · 3 Certainly true
- **CHSDGF** (behaviour:good friend)
  [CHILD NAME] has at least one good friend
  *Answers:* 1 Not true · 2 Somewhat true Somewhat true · 3 Certainly true
- **CHSDFB** (behaviour:fights)
  [CHILD NAME] often fights with other children or bullies them
  *Answers:* 1 Not true · 2 Somewhat true Somewhat true · 3 Certainly true
- **CHSDUD** (behaviour:unhappy)
  [CHILD NAME] is often unhappy, down-hearted or tearful
  *Answers:* 1 Not true · 2 Somewhat true Somewhat true · 3 Certainly true
- **CHSDLC** (behaviour:liked)
  [CHILD NAME] is generally liked by other children
  *Answers:* 1 Not true · 2 Somewhat true Somewhat true · 3 Certainly true
- **CHSDDC** (behaviour:distracted)
  [CHILD NAME] is easily distracted, concentration wanders
  *Answers:* 1 Not true · 2 Somewhat true Somewhat true · 3 Certainly true
- **CHSDNC** (behaviour:nervous)
  [CHILD NAME] is nervous or clingy in new situations, easily loses confidence
  *Answers:* 1 Not true · 2 Somewhat true Somewhat true · 3 Certainly true
- **CDSDKY** (behaviour:kind)
  [CHILD NAME] is kind to younger children
  *Answers:* 1 Not true · 2 Somewhat true Somewhat true · 3 Certainly true
- **CHSDOA** (behaviour:often lies)
  [CHILD NAME] often lies or cheats
  *Answers:* 1 Not true · 2 Somewhat true Somewhat true · 3 Certainly true
- **CHSDPB** (behaviour:bullied)
  [CHILD NAME] is picked on or bullied by other children
  *Answers:* 1 Not true · 2 Somewhat true Somewhat true · 3 Certainly true
- **CHSDVH** (behaviour:volunteers)
  [CHILD NAME] often volunteers to help others (parents, teachers, other children)
  *Answers:* 1 Not true · 2 Somewhat true Somewhat true · 3 Certainly true
- **CHSDST** (behaviour:thinks)
  [CHILD NAME] thinks things out before acting
  *Answers:* 1 Not true · 2 Somewhat true Somewhat true · 3 Certainly true
- **CHSDCS** (behaviour:steals)
  [CHILD NAME] steals from home, school or elsewhere
  *Answers:* 1 Not true · 2 Somewhat true Somewhat true · 3 Certainly true
- **CHSDGB** (behaviour:gets on better)
  [CHILD NAME] gets on better with adults than with other children
  *Answers:* 1 Not true · 2 Somewhat true Somewhat true · 3 Certainly true
- **CHSDFE** (behaviour:fears)
  [CHILD NAME] has many fears, easily scared
  *Answers:* 1 Not true · 2 Somewhat true Somewhat true · 3 Certainly true
- **CHSDTE** (behaviour:completes tasks)
  [CHILD NAME] sees tasks through to the end, good attention span
  *Answers:* 1 Not true · 2 Somewhat true Somewhat true · 3 Certainly true
- **CDCREAD** (Parent reads to child)
  How often do you read to [CHILD NAME] ?
  *Answers:* 1 Every day · 2 Several times a week · 3 Once or twice a week · 4 Once or twice a month · 5 Less often · 6 Not at all
- **CDOREAD** (Others read to child)
  Does anyone else at home ever read to [CHILD NAME] ?
  *Answers:* 1 Yes Yes · 2 No
- **CDWREAD** (Who else reads to child)
  Who else at home reads to [CHILD NAME] ? Please select all that apply.
  *Answers:* 1 [CHILD NAME] 's mum or step-mum · 2 [CHILD NAME] 's dad or step-dad · 3 A brother or sister (or step- brother/step-sister) · 4 Another relative living here · 5 A non-relative living here
- **CDEREAD**
  How often does anyone else at home read to [CHILD NAME] ?
  *Answers:* 1 Every day · 2 Several times a week · 3 Once or twice a week · 4 Once or twice a month · 5 Less often · 6 Not at all
- **MEALSREG**
  Does [CHILD NAME] have meals at regular times?
  *Answers:* 1 No, never or almost never · 2 Yes, sometimes · 3 Yes, usually · 4 Yes, always
- **BEDREG**
  Does [CHILD NAME] go to bed at a regular time? {if CHILD is aged 3} On weekdays during term-time, does [CHILD NAME] go to bed at a regular time? {if CHILD is aged 5 or 8}
  *Answers:* 1 No, never or almost never · 2 Yes, sometimes · 3 Yes, usually · 4 Yes, always
- **CDTVVIDHRS**
  On a normal school day, how many hours does [CHILD NAME] spend using a tablet, TV, smartphone, games console or computer?
  *Answers:* 1 None · 2 Less than an hour · 3 1-3 hours · 4 4-6 hours · 5 7 or more hours
- **CDTVVIDHRW**
  On a weekend, that is on a Saturday or Sunday, how many hours does [CHILD NAME] spend using a tablet, TV, smartphone, games console or computer?
  *Answers:* 1 None · 2 Less than an hour · 3 1-3 hours · 4 4-6 hours · 5 7 or more hours
- **CDDVPVM**
  How often does [CHILD NAME] use a tablet, TV, smartphone, games console or computer for.... Watching programmes, videos, or movies
  *Answers:* 1 Every day · 2 At least once a week · 3 At least once a month · 4 Less often than once a month · 5 Never
- **CDDVVC** (Child device use: video calling)
  Video calling
  *Answers:* 1 Every day · 2 At least once a week · 3 At least once a month · 4 Less often than once a month · 5 Never
- **CDDVPG** (Child device use: play games)
  Playing games
  *Answers:* 1 Every day · 2 At least once a week · 3 At least once a month · 4 Less often than once a month · 5 Never
- **CDDVHW** (Child device use: school work)
  School work or studying
  *Answers:* 1 Every day · 2 At least once a week · 3 At least once a month · 4 Less often than once a month · 5 Never
- **CDDVCRT** (Child device use: post things)
  Posting pictures, videos, or other things
  *Answers:* 1 Every day · 2 At least once a week · 3 At least once a month · 4 Less often than once a month · 5 Never
- **CDDVACTO** (Child device use: other)
  Are there other activities [CHILD NAME] uses these devices for?
- **CDPHSC** (Child happy in school)
  On a scale from 1 to 7 where 1 means "Completely Happy" and 7 means "Not at all happy", how happy is [CHILD NAME] in the school [he/she] goes to?
  *Answers:* 1 Completely happy · 2 display number only on CASI/CAWI, no label · 3 display number only on CASI/CAWI, no label · 4 display number only on CASI/CAWI, no label · 5 display number only on CASI/CAWI, no label · 6 display number only on CASI/CAWI, no label · 7 Not at all happy · 8 Does not attend a Does not attend a school school
- **CDPHSCY** (Problems at school)
  Does [CHILD NAME] have any of the following problems at school? Please select all that apply.
  *Answers:* 1 Finds schoolwork difficult or challenging · 2 Problems getting along with teacher(s) · 3 Is bullied by other students · 4 Bullies other students · 5 Is just not interested in school · 6 Other sorts of problems · 7 No, no problems at school
- **CHRISK**
  Using a scale from 1 to 7 where 1 means "Completely unwilling to take risks" and 7 means "Completely willing to take risks", how willing is [CHILD NAME] to take risks?
  *Answers:* 1 Completely unwilling to take Won't take risks risks · 2 display number only on CASI/CAWI, no label · 3 display number only on CASI/CAWI, no label · 4 display number only on CASI/CAWI, no label · 5 display number only on CASI/CAWI, no label · 6 display number only on CASI/CAWI, no label · 7 Completely willing to take risks
- **CHPAT**
  Is [CHILD NAME] generally an impatient child, or a child with a lot of patience?
  *Answers:* 1 Very impatient Very impatient · 2 display number only on CASI/CAWI, no label · 3 display number only on CASI/CAWI, no label · 4 display number only on CASI/CAWI, no label · 5 display number only on CASI/CAWI, no label · 6 display number only on CASI/CAWI, no label · 7 Very patient
- **CHDELAY**
  Is [CHILD NAME] generally a child who takes a long time to reflect on things and thinks before acting, in other words, not at all impulsive, or is [CHILD NAME] a child who acts without much reflection, in other words, is very impulsive?
  *Answers:* 1 Not at all Not at all impulsive impulsive · 2 display number only on CASI/CAWI, no label · 3 display number only on CASI/CAWI, no label · 4 display number only on CASI/CAWI, no label · 5 display number only on CASI/CAWI, no label · 6 display number only on CASI/CAWI, no label · 7 Very impulsive

### Module: scaparentingstyles (32 questions)

- **PS1** (Responsive to child's needs)
  Next, we are interested in knowing a little about your children that have been age 10 since we last interviewed you. Here is a list of ways you could interact with your child. Please mark the answer that best indicates how often you usually do each. I am responsive to [CHILD NAME] 's feelings and needs.
  *Answers:* 1 Never · 2 Once in a while · 3 About half the time · 4 Very often · 5 Always
- **PS2**
  I use physical punishment as a way of disciplining [CHILD NAME] .
  *Answers:* 1 Never · 2 Once in a while · 3 About half the time · 4 Very often · 5 Always
- **PS3** (Take child's desires into account)
  I take [CHILD NAME] 's desires into account before asking [him/her] to do something.
  *Answers:* 1 Never · 2 Once in a while · 3 About half the time · 4 Very often · 5 Always
- **PS4** (Reasons for requests not given)
  When [CHILD NAME] asks why [he/she] has to do something, I say 'because I say so' or 'I am your parent and I want you to'.
  *Answers:* 1 Never · 2 Once in a while · 3 About half the time · 4 Very often · 5 Always
- **PS5** (Give feedback on child's behaviour)
  I explain to [CHILD NAME] about how I feel about [his/her] good and bad behaviour.
  *Answers:* 1 Never · 2 Once in a while · 3 About half the time · 4 Very often · 5 Always
- **PS6** (Spank child when disobedient)
  I spank [CHILD NAME] when [he/she] is disobedient.
  *Answers:* 1 Never · 2 Once in a while · 3 About half the time · 4 Very often · 5 Always
- **PS7** (Encourage child to talk about feelings)
  I encourage [CHILD NAME] to talk about [his/her] troubles and/or feelings.
  *Answers:* 1 Never · 2 Once in a while · 3 About half the time · 4 Very often · 5 Always
- **PS8** (Find it difficult to discipline child)
  I find it difficult to discipline [CHILD NAME] .
  *Answers:* 1 Never · 2 Once in a while · 3 About half the time · 4 Very often · 5 Always
- **PS9** (Encourage child to express self)
  I encourage [CHILD NAME] to freely express [him/herself] even when disagreeing with parents.
  *Answers:* 1 Never · 2 Once in a while · 3 About half the time · 4 Very often · 5 Always
- **PS10**
  I punish by taking privileges away from [CHILD NAME] without telling [him/her] why.
  *Answers:* 1 Never · 2 Once in a while · 3 About half the time · 4 Very often · 5 Always
- **PS11** (Emphasise reasons for rules)
  Still thinking about [CHILD NAME] , please select the answer that indicates how often you do each of these things. I emphasise the reasons for rules to [CHILD NAME]
  *Answers:* 1 Never · 2 Once in a while · 3 About half the time · 4 Very often · 5 Always
- **PS12** (Comfort child when upset)
  I give comfort and understanding when [CHILD NAME] is upset.
  *Answers:* 1 Never · 2 Once in a while · 3 About half the time · 4 Very often · 5 Always
- **PS13** (Yell when child misbehaves)
  I yell or shout when [CHILD NAME] misbehaves.
  *Answers:* 1 Never · 2 Once in a while · 3 About half the time · 4 Very often · 5 Always
- **PS14** (Praise child when good)
  I give praise when [CHILD NAME] is good.
  *Answers:* 1 Never · 2 Once in a while · 3 About half the time · 4 Very often · 5 Always
- **PS15** (Give in when child makes a fuss)
  I give in to [CHILD NAME] when [he/she] causes a commotion or creates a fuss about something.
  *Answers:* 1 Never · 2 Once in a while · 3 About half the time · 4 Very often · 5 Always
- **PS16** (Explode in anger towards child)
  I explode in anger towards [CHILD NAME] .
  *Answers:* 1 Never · 2 Once in a while · 3 About half the time · 4 Very often · 5 Always
- **PS17** (Threaten punishment more than give)
  I threaten [CHILD NAME] with punishment more often than actually giving it.
  *Answers:* 1 Never · 2 Once in a while · 3 About half the time · 4 Very often · 5 Always
- **PS18**
  I take into account [CHILD NAME] 's likes and dislikes when making plans for the family.
  *Answers:* 1 Never · 2 Once in a while · 3 About half the time · 4 Very often · 5 Always
- **PS19** (Grab child when disobedient)
  I grab [CHILD NAME] when [he/she] is being disobedient.
  *Answers:* 1 Never · 2 Once in a while · 3 About half the time · 4 Very often · 5 Always
- **PS20** (State punishment but don't give)
  I state punishments to [CHILD NAME] and do not actually do them.
  *Answers:* 1 Never · 2 Once in a while · 3 About half the time · 4 Very often · 5 Always
- **PS21** (Respect child's opinion)
  Still thinking about [CHILD NAME] , please select the answer that indicates how often you do each of these things. I show respect for [CHILD NAME] 's opinions by encouraging [him/her] to express them.
  *Answers:* 1 Never · 2 Once in a while · 3 About half the time · 4 Very often · 5 Always
- **PS22** (Allow child input into rules)
  I allow [CHILD NAME] to give input into family rules.
  *Answers:* 1 Never · 2 Once in a while · 3 About half the time · 4 Very often · 5 Always
- **PS23** (Scold and criticise)
  I scold and criticise to make [CHILD NAME] improve.
  *Answers:* 1 Never · 2 Once in a while · 3 About half the time · 4 Very often · 5 Always
- **PS24** (Spoil child)
  I spoil [CHILD NAME] .
  *Answers:* 1 Never · 2 Once in a while · 3 About half the time · 4 Very often · 5 Always
- **PS25** (Give reasons rules should be followed)
  I give [CHILD NAME] reasons why rules should be obeyed or followed.
  *Answers:* 1 Never · 2 Once in a while · 3 About half the time · 4 Very often · 5 Always
- **PS26** (Use threats with no justification)
  I use threats as punishment with little or no justification or explanation.
  *Answers:* 1 Never · 2 Once in a while · 3 About half the time · 4 Very often · 5 Always
- **PS27** (Warm happy times with child)
  I have warm, happy and comforting times together with [CHILD NAME] .
  *Answers:* 1 Never · 2 Once in a while · 3 About half the time · 4 Very often · 5 Always
- **PS28** (Child left alone with no explanation)
  I punish [CHILD NAME] by putting [him/her] somewhere alone with little or no explanation.
  *Answers:* 1 Never · 2 Once in a while · 3 About half the time · 4 Very often · 5 Always
- **PS29**
  I help [CHILD NAME] to understand the effect of behaviour by encouraging [CHILD NAME] to talk about the consequences of [his/her] own actions.
  *Answers:* 1 Never · 2 Once in a while · 3 About half the time · 4 Very often · 5 Always
- **PS30**
  I scold or criticise when [CHILD NAME] 's behaviour doesn't meet my expectations.
  *Answers:* 1 Never · 2 Once in a while · 3 About half the time · 4 Very often · 5 Always
- **PS31**
  I explain the consequences of [CHILD NAME] 's behaviour.
  *Answers:* 1 Never · 2 Once in a while · 3 About half the time · 4 Very often · 5 Always
- **PS32** (Slap child when misbehaves)
  I slap [CHILD NAME] when [he/she] misbehaves.
  *Answers:* 1 Never · 2 Once in a while · 3 About half the time · 4 Very often · 5 Always

## Work

### Module: ownfirstjob (10 questions)

- **J1NONE** (Still in full-time education / never had a job)
  Since leaving full-time education, have you ever had a paid job?
  *Answers:* 1 SPONTANEOUS: Still in full-time education · 2 Never had a paid job · 3 Had a paid job
- **J1MNTH** (First job start month)
  In what month and year did you start your first job?
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **J1YEAR** (First job start year)
  (No question wording: the interviewer enters it or the program computes it.)
- **J1SOC00** (First job (SOC) after leaving school)
  What was your own first job after leaving full-time education? Please tell me the exact job title and describe the work you did. Interviewer TYPE IN JOB TITLE AND DESCRIPTION Instruction:
- **J1SEMP** (Employee or self-employed: First job)
  Were you working as an employee or were you self-employed?
  *Answers:* 1 Employee · 2 Self-employed Self-employed
- **J1BOSS** (Hired employees: First job)
  Did you have employees?
  *Answers:* 1 Yes Yes · 2 No
- **J1MNGR** (Managerial duties: first job)
  Did you have any managerial duties or were you supervising any other employees?
  *Answers:* 1 Manager · 2 Foreman/Supervisor · 3 Not manager or supervisor
- **J1STILL** (Still in first job)
  Are you still working in this job?
  *Answers:* 1 Yes Yes · 2 No
- **J1ENDMNTH** (First job end month)
  In what month and year did you stop working at your first job?
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **J1ENDYEAR** (First job end year)
  (No question wording: the interviewer enters it or the program computes it.)

### Module: annualemploymenthistory (53 questions)

- **NOTEMPCHK**
  Last time we interviewed you, you were [ff_JBSTAT] . Have you been continuously [ff_JBSTAT] since [ff_IntDate] ?
  *Answers:* 1 Yes Yes · 2 No
- **EMPCHK**
  Last time we interviewed you, you were [ff_JBSTAT] . Have you been continuously [ff_JBSTAT] since [ff_IntDate] ? {if ff_empLW = 1 & ff_JBSTAT = 1|2|12|13} Last time we interviewed you, you were doing some paid work. Have you been continuously in paid work since [ff_IntDate] ? {if (ff_empLW = 1 & ff_JBSTAT <> 1|2|12|13) OR (ff_empLW = 2 & ff_JBSTAT less than 3)}
  *Answers:* 1 Yes Yes · 2 No
- **EMPSTENDD**
  On what date did you stop being [ff_JBSTAT] {if NotEmpChk = 2 | (EMPCHK = 2 & ff_JBSTAT <> 12|13)} working in the job you were doing on [ff_IntDate] {if EmpChk = 2 & NotEmpChk <> 2 & ff_JBSTAT <> 12|13} ? Interviewer ENTER DAY Instruction:
- **EMPSTENDM**
  Use drop down list of response options Delete
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **EMPSTENDY4**
  Use drop down list of response options Delete
- **STENDREAS**
  Can you tell me why you stopped doing that job? Interviewer CODE ALL. PROBE "Any other reasons?" Instruction:
  *Answers:* 1 Promoted · 2 Left for better job · 3 Made redundant · 4 Dismissed/sacked · 5 Temporary job ended · 6 Took retirement · 7 Health reasons · 8 Left to have baby · 9 Look after family · 10 Look after other person · 11 Moved area · 97 Other reason
- **STENDOTH**
  What other reason was that? Interviewer WRITE IN Instruction:
- **NXTST** (Next employment status)
  Immediately following that period of [ff_JBSTAT] {if NotEmpChk = 2 | (EMPCHK = 2 & ff_JBSTAT = 12|13)} job {if EmpChk = 2 & NOTEMPCHK <> 2 & (ff_JBSTAT <> 12|13)} , did you have a period of paid work or did you do something else?
  *Answers:* 1 Paid work · 2 Something else
- **NXTSTELSE**
  What were you doing? Were you... Interviewer READ OUT Instruction:
  *Answers:* 1 Unemployed/looking for work · 2 Retired · 3 On maternity/shared parental leave/adoption leave · 9 On paternity leave · 4 Looking after the family or home · 5 In full-time education/student · 6 Long-term sick or disabled · 7 On a government training scheme · 8 Something else
- **CSTAT**
  Has this period of being [NxtStElse] {if NxtStElse <> DK|REF} activity {if NxtStElse = DK|REF} ended or is this what you are doing now?
  *Answers:* 1 Yes, ended · 2 Not ended, current status Not ended, current status
- **NXTSTENDD** (Next status end: day)
  On what date did you stop being [NxtStElse] {if NxtStElse <> DK|REF} doing this activity {if NxtStElse = DK|REF} ? Interviewer ENTER DAY Instruction:
- **NXTSTENDM**
  Use drop down list of response options. Delete
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **NXTSTENDY4**
  use drop down list of response options. Delete
- **JBSAMR** (Same employer check)
  And have you worked continuously for the same employer since [ff_IntDate] ? Interviewer IF TRADING NAME HAS CHANGED OR EMPLOYER OWNERSHIP HAS CHANGED, CODE YES Instruction: INDICATING SAME EMPLOYER
  *Answers:* 1 Yes Yes · 2 No
- **WKPLSAM** (Same workplace check)
  Are you still working at the same workplace as the job you had on [ff_IntDate] ?
  *Answers:* 1 Yes Yes · 2 No
- **SAMEJOB**
  Have you been working continuously in the same job since [ff_IntDate] ?
  *Answers:* 1 Yes Yes · 2 No
- **MATLVNEW**
  Have you had any periods of maternity, paternity, adoption or shared parental leave since [ff_IntDate] , or no such leave?
  *Answers:* 1 Maternity leave · 2 Paternity leave · 3 Adoption leave · 4 Shared parental leave · 5 No such leave
- **MATLVCODE**
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Maternity leave · 2 Paternity leave · 3 Adoption leave · 4 Shared parental leave
- **MATLVSTARTD**
  What was the day, month and year you started your {if LOOP = 1} that {if LOOP > 1} period of [MatLvCode] ? Interviewer ENTER DAY Instruction:
- **MATLVSTARTM**
  Use drop down list of repsonse options Delete
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **MATLVSTARTY4**
  use drop down list of response options. Delete
- **MATLVCURRSTAT**
  Has that period of [MatLvCode] ended?
  *Answers:* 1 Yes, ended · 2 Not ended, I am currently on [MatLvCode]
- **MATLLEAVENDD**
  What was the day, month and year you ended that period of [MatLvCode] ? Interviewer ENTER DAY Instruction:
- **MATLLEAVENDM**
  use drop down list of response options. Delete
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **MATLLEAVENDY4**
  use drop down list of response options. Delete
- **MATLVMORE**
  Have you had any other periods of shared parental leave since [ff_IntDate] ?
  *Answers:* 1 Yes Yes · 2 No
- **JBENDD** (Job end: day)
  On what date did you stop working in the job you were doing on [ff_IntDate] ? Interviewer ENTER DAY Instruction:
- **JBENDM** (Job end: Month)
  use drop down list of response options. Delete
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **JBENDY4** (Job end: year)
  use drop down list of response options. Delete
- **JBENDREAS** (Reason job ended)
  Can you tell me why you stopped doing that job? Interviewer CODE ALL. PROBE "Any other reasons?" Instruction:
  *Answers:* 1 Promoted · 2 Left for better job · 3 Made redundant · 4 Dismissed/sacked · 5 Temporary job ended · 6 Took retirement · 7 Health reasons · 8 Left to have baby · 9 Look after family · 10 Look after other person · 11 Moved area · 97 Other reason
- **JBENDOTH**
  What other reason was that? Interviewer WRITE IN Instruction:
- **CJOB** (Current job indicator)
  Was that {if NxtSt = 1 your {if JbSamR = 2 | SameJob = 2} next job your current job?
  *Answers:* 1 Yes Yes · 2 No
- **NXTJBHRS** (Next job hours)
  Was that job full-time or part-time, where part-time is working less than 30 hours a week?
  *Answers:* 1 Full-time · 2 Part-time Part-time
- **NXTJBES**
  In that job were you employed or self-employed?
  *Answers:* 1 Employee · 2 Self-employed Self-employed
- **NXTJBENDD** (Next job end: day)
  On what date did you end that job? Interviewer ENTER DAY Instruction:
- **NXTJBENDM** (Next job end: month)
  use drop down list of response options. Delete
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **NXTJBENDY4** (Next job end: year)
  use drop down list of response options. Delete
- **NXTENDREAS** (Reason job ended)
  Why did you stop doing that job? Interviewer CODE ALL. PROBE "Any other reasons?" Instruction:
  *Answers:* 1 Promoted · 2 Left for better job · 3 Made redundant · 4 Dismissed/sacked · 5 Temporary job ended · 6 Took retirement · 7 Health reasons · 8 Left to have baby · 9 Look after family · 10 Look after other person · 11 Moved area · 97 Other reason
- **NXTENDOTH**
  What other reason was that? Interviewer WRITE IN Instruction:
- **CJBATT**
  What was the main thing about your current job that attracted you to it? Interviewer PROBE AS REQUIRED. CODE ONE ONLY. Instruction: PRIORITY CODE. LOWER NUMBERED CODES HAVE PRIORITY OVER HIGHER NUMBERED CODES
  *Answers:* 1 Better money · 2 Better career prospects · 3 More responsibility · 4 More secure job · 5 More interesting work · 6 Wanted specific type of job · 7 To be own boss · 8 More opportunity to use own initiative · 9 Closer to home - less travelling time to work · 10 Shorter/fewer hours · 11 More flexible hours · 12 Health reasons · 13 Suited respondent's qualifications, training or experience · 14 Work less demanding/easier · 15 Preferred to previous job · 97 Other
- **COUNTER**
  (No question wording: the interviewer enters it or the program computes it.)
- **NEXTSTAT**
  Immediately following that period of [NxtStElseF] {if NxtSt = 2 & (NxtStElse <> DK | REF)} activity {if NxtSt = 2 & (NxtStElse = DK | REF)} period of [NextStat(i-1)] {if NxtSt = 2 and 2nd or subsequent loop} job {if NxtSt = 1} , did you have a period of paid employment or did you do something else?
  *Answers:* 1 Paid employment · 2 Something else
- **NEXTELSE**
  What were you doing? Were you... Interviewer READ OUT Instruction: PROBE USING RESPONSE CATEGORIES
  *Answers:* 1 Unemployed/looking for work · 2 Retired · 3 On maternity/shared parental leave/adoption leave · 9 On paternity leave · 4 Looking after the family or home · 5 In full-time education/student · 6 Long-term sick or disabled · 7 On a government training scheme · 8 Something else
- **CURRSTAT**
  Has this period of being [NextElse] ended or is this what you are doing now?
  *Answers:* 1 Yes, ended · 2 Not ended, current status Not ended, current status
- **NEXTJOB** (Next job)
  Was this next period of employment... Interviewer READ OUT Instruction:
  *Answers:* 1 Doing a different job for the same employer · 2 Working for a different employer · 3 Working for yourself/self-employed · 4 Or did you return to the same job with Or did you return to the same job with the same employer?
- **CURRJOB** (Current job indicator)
  Is this your current job?
  *Answers:* 1 Yes Yes · 2 No
- **JOBHOURS** (Next job hours)
  Was this job full-time or part-time, where part-time is working less than 30 hours a week?
  *Answers:* 1 Full-time · 2 Part-time Part-time
- **REASEND** (Reason job ended)
  Can you tell me why you stopped doing that job? Interviewer CODE ALL. PROBE "Any other reasons?" Instruction:
  *Answers:* 1 Promoted · 2 Left for better job · 3 Made redundant · 4 Dismissed/sacked · 5 Temporary job ended · 6 Took retirement · 7 Health reasons · 8 Left to have baby · 9 Look after family · 10 Look after other person · 11 Moved area · 97 Other reason
- **REASENDOTH**
  What other reason was that? Interviewer WRITE IN Instruction:
- **JBATT**
  What was the main thing about your current job that attracted you to it? Interviewer PROBE AS REQUIRED. CODE ONE ONLY. Instruction: PRIORITY CODE. LOWER NUMBERED CODES HAVE PRIORITY OVER HIGHER NUMBERED CODES.
  *Answers:* 1 Better money · 2 Better career prospects · 3 More responsibility · 4 More secure job · 5 More interesting work · 6 Wanted specific type of job · 7 To be own boss {if NEXTJOB =3} · 8 More opportunity to use own initiative · 9 Closer to home - less travelling time Closer to home - less travelling time to work · 10 Shorter/fewer hours · 11 More flexible hours · 12 Health reasons · 13 Suited respondent's qualifications, training or experience · 14 Work less demanding/easier · 15 Preferred to previous job · 97 Other
- **STATENDD**
  On what date did you stop doing that and start your next job or other activity?
- **STATENDM**
  use drop down list of response options. Delete
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **STATENDY4**
  use drop down list of response options. Delete

### Module: currentemployment (24 questions)

- **JBHAS** (Did paid work last week)
  Can I just check, did you do any paid work last week - that is in the seven days ending last Sunday - either as an employee or self-employed? Include casual work, Saturday jobs or earning money whilst using a website or digital platform.
  *Answers:* 1 Yes Yes · 2 No Help: (e.g. parents at home with dependent children, full-time students) to whom you feel this may apply. *Anyone using a website or digital platform as a medium for their business services. *Anyone using a website or digital platform to provide a driving, delivery or personal service, or professional, administrative or manual work. *Anyone who was paid a wage or salary by an employer while attending an educational establishment. *Someone working for any number of hours in a spouse's business as long as they were paid, i.e. received (or will receive) an amount of money in remuneration or a share of the profits. *Someone working unpaid in a spouse's business provided they work 15 hours or more per week. *Anyone else working in a friend's or relative's business, as long as he or she received (or will receive) an amount of money in remuneration or a share of the profits. *Students on 'sandwich courses' currently with an employer or those on employer placements should be coded as employed only if they receive regular payment from the employer. Government Training Schemes: If a respondent was on such a scheme last week, they should be coded as employed if they are 'employer based'. This is defined as: 1) Last week they were with an employer or on a project providing work experience or practical training or 2) If they are normally 'employer based' but were away last week because of illness or for some other reason (including attending a college based course). If respondents are not normally 'employer based' that is they usually attend a college or other training centre, they should be coded "No" at JBHAS and JBOFF with the following exceptions: 1) those who have employment outside the training scheme. Code here as employed and take details of this secondary employment. 2) those sent on training schemes by employers who continue to pay their wages or salaries. Treat as employed and code "Attending training course" at JBOFFY. Record details of their job with the employer who has seconded them to the training scheme.
- **JBOFF** (No work last week but has paid job)
  Even though you weren't working did you have a job that you were away from last week?
  *Answers:* 1 Yes · 2 No · 3 Waiting to take up job Help: maternity/paternity/adoption/shared parental leave, unpaid leave, lay-off or similar reason, provided they have a job to return to with the same employer. Do not include those receiving redundancy payments who have no job to return to. Do not include people who have a job arranged but have not yet started work in it: such people should be coded "Waiting to take up job" at JBOFF. A job exists if there is a definite arrangement for work on a regular basis (i.e. every week or every month) whether this work is full- time or part-time.
- **JBOFFY** (Reason off work last week)
  What was the main reason you were away from work last week?
  *Answers:* 1 Maternity leave · 9 Paternity leave · 10 Shared parental leave · 11 Adoption leave · 2 Other leave/holiday · 3 Sick/injured · 4 Attending training course · 5 Laid off/on short time · 6 On strike · 7 Other personal/family reasons · 97 Other reasons Help: main reason?' Maternity/paternity/adoption/shared parental leave: only parents who are on the special period of maternity/paternity/adoption/shared parental leave allowed either by law or their contract should be included here. Any other leave taken for reasons of child bearing or child rearing should be coded "Other personal/family reasons". Any leave taken for pregnancy related sickness not covered by maternity leave should be coded "Sick/injured". Count parents on maternity/paternity/adoption/shared parental leave from a job as employed even if they say it is their intention not to return to their jobs at the end of the statutory or contractual period of leave.
- **JOBCODECHK** (Job title and firm check)
  Last time we interviewed you on [ff_intdate], you reported the following [job/jobs]. Are you still doing [this job/each of these jobs]?
  *Answers:* 1 Yes Yes · 2 No
- **MULTIJOBSCHK**
  [Array for any JOBCODECHK = 1] JOB 1: TITLE at NAME OF FIRM JOB 2: TITLE at NAME OF FIRM JOB 3: TITLE at NAME OF FIRM Aside from the [job/jobs] shown here {if any JOBCODECHK = 1}, how many other jobs do you have, either as an employee or self-employed?
- **MULTIJOBS** (How many jobs)
  In total, how many jobs do you have currently?
- **MULTIJOBSTOTAL** (Total number of all jobs)
  (No question wording: the interviewer enters it or the program computes it.)
- **ALLJOBSTITLE** (Exact job title)
  [if MULTIJOBS > 0] What is the exact job title for your job {if MULTIJOBS = 1}/first/next job {if MULTIJOBS > 1} ? [if MULTIJOBSCHK greater than 0] [Array for any JOBCODECHK = 1] JOB 1: TITLE at NAME OF FIRM JOB 2: TITLE at NAME OF FIRM JOB 3: TITLE at NAME OF FIRM Aside from the [job/jobs] shown here, what is the exact job title for your additional job {if MULTIJOBSCHK = 1}/first/next additional job {if MULTIJOBSCHK greater than 1} ?
- **ALLJOBSFIRM** (Firm organisation name)
  What is the name of the firm or organisation where you work in this job? Help: If you do not work at a firm/organisation, please enter self-employment or the name of your business/company.
- **JOBCODE** (Job title and name of firm)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 [Alljobstitle] at Job number 1 [Alljobsfirm] , · 2 [Alljobstitle] at Job number 2 [Alljobsfirm] , · 3 [Alljobstitle] at Job number 3 [Alljobsfirm] , · 4 [Alljobstitle] at Job number 4 [Alljobsfirm] , · 5 [Alljobstitle] at Job number 5 [Alljobsfirm] , · 6 [Alljobstitle] at Job number 6 [Alljobsfirm] , · 7 [Alljobstitle] at Job number 7 [Alljobsfirm] , · 8 [Alljobstitle] at Job number 8 [Alljobsfirm] , · 9 [Alljobstitle] at Job number 9 [Alljobsfirm] , · 10 [Alljobstitle] at [Alljobsfirm] , · 11 [Alljobstitle] at [Alljobsfirm] , · 12 [Alljobstitle] at [Alljobsfirm] , · 13 [Alljobstitle] at [Alljobsfirm] , · 14 [Alljobstitle] at [Alljobsfirm] , · 15 [Alljobstitle] at [Alljobsfirm] , · 16 [Alljobstitle] at [Alljobsfirm] , · 17 [Alljobstitle] at [Alljobsfirm] , · 18 [Alljobstitle] at [Alljobsfirm] , · 19 [Alljobstitle] at [Alljobsfirm] , · 20 [Alljobstitle] at [Alljobsfirm] , · 21 [Alljobstitle] at [Alljobsfirm] , · 22 [Alljobstitle] at [Alljobsfirm] , · 23 [Alljobstitle] at [Alljobsfirm] , · 24 [Alljobstitle] at [Alljobsfirm] , · 25 [Alljobstitle] at [Alljobsfirm] , · 26 [Alljobstitle] at [Alljobsfirm] , · 27 [Alljobstitle] at [Alljobsfirm] , · 28 [Alljobstitle] at [Alljobsfirm] , · 29 [Alljobstitle] at [Alljobsfirm] , · 30 [Alljobstitle] at [Alljobsfirm] , · 31 [Alljobstitle] at [Alljobsfirm] , · 32 [Alljobstitle] at [Alljobsfirm] ,
- **JBTERM1** (Current job: permanent or temporary)
  Leaving aside your own personal intentions and circumstances, is your job as a/an [JOBCODE] {if MULTIJOBSTOTAL > 1} / job {if MULTIJOBSTOTAL = 1} ... Interviewer READ OUT Instruction:
  *Answers:* 1 A permanent job · 2 Or is there some way that it is not permanent? Help: dismissal.
- **JBTERM2** (Type of non-permanent job)
  In what way is the job not permanent, is it... Interviewer READ OUT Instruction:
  *Answers:* 1 Seasonal work · 2 Done under contract for a fixed period or a fixed task · 3 Agency temping · 4 Casual type of work · 97 Or is there some other way that it is not permanent?
- **ZEROHOUR** (Hours set)
  How are your hours set at this job?
  *Answers:* 1 Fixed weekly hours · 2 I choose my hours · 3 My employer chooses my hours, with a minimum guaranteed number of hours · 4 My employer chooses my hours, with no minimum guaranteed number of hours
- **JBSIC07**
  What does the firm/organisation you work for in your job as a/an [JOBCODE] {if MULTIJOBSTOTAL > 1} mainly make or do? Interviewer PROBE MANUFACTURING OR PROCESSING OR DISTRIBUTION ETC. AND MAIN GOODS Instruction: PRODUCED, MATERIALS USED, WHOLESALE OR RETAIL ETC. INFORMATION ON INDUSTRY IS NECESSARY TO DISTINGUISH BETWEEN SOME OCCUPATIONS AT THE DETAILED LEVEL. DESCRIBE FULLY. Help: This should be the firm or company that issued your contract of employment. If you are self- employed, please describe what you mainly make or do.
- **JBSOC00**
  Please describe fully the sort of work you do for your job as a/an [JOBCODE] {if MULTIJOBSTOTAL > 1} . Help: Please remember your general training as an interviewer that asks you always to probe for as detailed job description as you can get including title, qualifications or apprenticeships, responsibilities etc.
- **GIGEMPJOB2** (Gig economy job)
  Is this job part of the 'gig economy'? That is, do you use websites or digital platforms to get work for this job?
  *Answers:* 1 Yes Yes · 2 No Help: service on a short term, payment by task basis.
- **GIGEMPTYP** (Type of gig economy job)
  What type(s) of work do you get using these websites or digital platforms? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Providing a driving or taxi service, for a fee · 2 Providing delivery or courier services · 3 Providing professional work, such as consultancy, legal advice, accounting services · 4 Providing creative or IT work, such as writing, graphic design, or web development · 5 Providing administrative work, such as data entry or ‘click work’ · 6 Providing skilled manual work, such as plumbing, building, electrical maintenance and carpentry · 7 Providing personal services, such as cleaning, moving, or DIY tasks · 8 Selling goods or crafts that I have made (e.g. via Etsy, etc.) · 9 Selling goods that I have bought to resell · 10 Renting out a place (my home or another property I own) for a short-term stay (e.g. via Airbnb, etc.). · 97 Other · 96 None of these
- **GIGEMPTYPO** (Other gig job)
  What type of work do you get using these websites or digital platforms? Interviewer WRITE IN Instruction:
- **JBSEMP**
  As a/an [JOBCODE] are {if MULTIJOBSTOTAL > 1} / Are {if MULTIJOBSTOTAL = 1}you an employee or self-employed?
  *Answers:* 1 Employee · 2 Self-employed Self-employed Help: For self-employed, tax is not normally deducted at source but paid directly to the Inland Revenue. People working as child minders or odd-jobbing etc are usually classified as self-employed. If someone is self employed and works under contract to an employer, he or she may be treated as an employee for tax purposes (e.g. in the construction industry). Treat such people as self-employed. For all directors and managers who say that they are self-employed, check whether they work for a limited company. If they do, code them as employees for tax and NI purposes. An employee working through an agency (e.g. secretary, nurse etc) may either be an employee of that agency (i.e. the agency pays part of their NI contributions) or an employee with each different employer they go to.
- **JBBGD** (Day started current job)
  On what date did you start working at this job? If you have been promoted or changed grades, please give me the date of that change. Otherwise please give me the date when you started doing the job you are doing now for your present employer or working self-employed. Interviewer ENTER THE DAY Instruction:
- **JBBGM** (Month started current job)
  Use drop down list
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **JBBGY** (Year started current job)
  Use drop down list
- **JBMAIN** (Main job)
  Which of your jobs is your main job? If you have more than one job the main job is the highest paid. If your jobs have equal earnings, the main job is the one with the most hours. Interviewer SELECT MAIN JOB Instruction:
  *Answers:* 1 [JOBCODE] , Job number 1 · 2 [JOBCODE] , Job number 2 · 3 [JOBCODE] , Job number 3 · 4 [JOBCODE] , Job number 4 · 5 [JOBCODE] , Job number 5 · 6 [JOBCODE] , Job number 6 · 7 [JOBCODE] , Job number 7 · 8 [JOBCODE] , Job number 8 · 9 [JOBCODE] , Job number 9 · 10 Job number [JOBCODE] , · 11 Job number [JOBCODE] , · 12 Job number [JOBCODE] , · 13 Job number [JOBCODE] , · 14 Job number [JOBCODE] , · 15 Job number [JOBCODE] , · 16 Job number [JOBCODE] ,
- **JBINTRO** (Main job intro)
  I will now ask you about your main job, but will ask you some additional questions about your other job/s later.
  *Answers:* 1 Continue Continue

### Module: employees (39 questions)

- **EMPINTRO** (Main job intro)
  The following questions are about your job as a/an [TITLE] at [FIRM] {if MULTIJOBSTOTAL > 1 & ((ALLJOBSTITLE <> DK|REF|MIS) & (ALLJOBSFIRM <> DK|REF|MIS)) your main job {if MULTIJOBSTOTAL > 1 & ((ALLJOBSTITLE = DK|REF|MIS) | (ALLJOBSFIRM = DK|REF|MIS)} .
  *Answers:* 1 Continue Continue
- **JBPAIDWHO** (Paid directly by employer)
  May I just check, how are you paid for that work {if MULTIJOBSTOTAL = 1} in your job as a/an [TITLE] at [FIRM] {if MULTIJOBSTOTAL > 1 & ((ALLJOBSTITLE <> DK|REF|MIS)&(ALLJOBSFIRM <> DK|REF|MIS)) in your main job {if MULTIJOBSTOTAL > 1 & ((ALLJOBSTITLE = DK|REF|MIS)| (ALLJOBSFIRM = DK|REF|MIS)} ? Interviewer READ OUT Instruction:
  *Answers:* 1 By the organisation or company you actually did the work for, · 2 Or by a different organisation or company?
- **JBNITAX** (Pays own NI)
  Do you pay your own National Insurance and Tax or is this usually deducted by the organisation(s) you work for, for example, your client, employer, agency etc.? Interviewer READ OUT Instruction:
  *Answers:* 1 Pay your own National Insurance and Tax · 2 Pay your own National Insurance or Tax but not both · 3 National Insurance and Tax deducted by National Insurance and Tax deducted by the organisation(s) you work for, for the organisation(s) you work for, for example, your client, employer, agency example, your client, employer, agency etc. etc.
- **JBMNGR** (Managerial duties: current job)
  Do you have any managerial duties or do you supervise any other employees in your job as a/an [TITLE] at [FIRM] {if MULTIJOBSTOTAL > 1 & ((ALLJOBSTITLE <> DK|REF|MIS)&(ALLJOBSFIRM <> DK|REF|MIS)) in your main job {if MULTIJOBSTOTAL > 1 & ((ALLJOBSTITLE = DK|REF|MIS)| (ALLJOBSFIRM = DK|REF|MIS)} ?
  *Answers:* 1 Manager · 2 Foreman/supervisor · 3 NOT manager or supervisor Help: responsibility for policy or long term planning. Foremen and supervisors have day-to-day control over a group of workers whom they supervise directly, sometimes themselves doing some of the work they supervise. Job titles can be misleading (e.g. a 'playground supervisor' supervises children, not employees and so should be coded not a supervisor). A stores manager may be a store-keeper and not a manager or supervisor of employees.
- **JBSIZE** (No. employed at workplace: current job)
  How many people are employed at the place where you work for this job {if MULTIJOBSTOTAL > 1}? Interviewer INCLUDE ALL EMPLOYEES INCLUDING PART-TIME AND SHIFT WORKERS. EXCLUDE Instruction: VOLUNTEERS.
  *Answers:* 1 1-2 · 2 3-9 · 3 10 - 24 · 4 25 - 49 · 5 50 - 99 · 6 100 - 199 · 7 200 - 499 · 8 500 - 999 · 9 1000 or more · 10 Don't know but fewer than · 25 25 · 11 Don't know but 25 or more Help: particular section or department in which the respondent works. Include part time and shift workers. If a respondent works from a depot or office (e.g. a service engineer), base the answer on the number of people who work from that depot. People employed by employment agencies should answer these questions with reference to the place at which they are currently working (or last worked) rather than the agency. People working for sub contractors or merchandisers within a larger workplace should answer with reference to the larger workplace (for example, school meals staff should answer with respect to the school rather than the kitchens, and people working on a fish stall franchise within a supermarket should answer with respect to the supermarket).
- **JBSECT** (Private company)
  Do you work for a private firm or business or other limited company or do you work for some other type of organisation in this job {if MULTIJOBSTOTAL > 1?
  *Answers:* 1 Private firm or business, a limited company · 2 Other type of organisation
- **JBSECTPUB** (Non-private organisation)
  What kind of non-private organisation do you work for?
  *Answers:* 1 A public limited company (check it is not a private firm or business as at JbSect) · 2 A nationalised industry/state corporation · 3 Central government or civil service · 4 Local government or council (including police, fire service and local authority controlled schools/colleges) · 5 A university or other grant-funded education establishment (include opted-out schools) · 6 A health authority or NHS trust · 7 A charity, voluntary organisation or trust · 8 The armed forces · 9 Some other kind of organisation
- **JBHRS** (No. of hours normally worked per week)
  Thinking about your job {if MULTIJOBSTOTAL = 1} job as a/an [TITLE] at [FIRM] {if MULTIJOBSTOTAL > 1 & ((ALLJOBSTITLE <> DK|REF|MIS) & (ALLJOBSFIRM <> DK|REF|MIS)) main job {if MULTIJOBSTOTAL > 1 & ((ALLJOBSTITLE = DK|REF|MIS) | (ALLJOBSFIRM = DK|REF|MIS)} , how many hours, excluding overtime and meal breaks, are you expected to work in a normal week? Interviewer IF NO NORMAL HOURS ASK FOR AVERAGE HOURS Instruction: Help: In the case of people permanently on call, probe for the total hours usually worked when on call (excluding overtime). If the hours vary or the work is intermittent (e.g. casual workers), try to obtain the weekly average over the past few months.
- **JBOT** (No. of overtime hours in normal week)
  And how many hours overtime do you usually work in a normal week for this job {if MULTIJOBSTOTAL > 1} ? Interviewer IF NO USUAL HOURS, ASK FOR AVERAGE HOURS Instruction: IF NONE CODE 0 Help: Include unpaid overtime
- **JBOTPD** (No. of hours worked as paid overtime)
  How much of that overtime is usually paid overtime? Interviewer IF NO USUAL HOURS, ASK FOR AVERAGE HOURS Instruction: IF NO PAID OVERTIME CODE 0 Help: This includes any time for which respondents are paid above and beyond their basic wage or salary. Such overtime payments need not be at any increased rate.
- **JBHRCPR** (Change hours work per week)
  If you could choose the number of hours you work each week for this job {if MULTIJOBSTOTAL > 1}, and taking into account how that would affect your income, would you prefer to work...
  *Answers:* 1 Fewer hours than you do now? · 2 About the same hours as you do now? · 3 Or more hours than you do now?
- **JBPRHR** (Number of hours choose to work per week)
  In total, how many hours a week, on average, would you choose to work for this job {if MULTIJOBSTOTAL > 1} ? Again, take into account how that would affect your income. Interviewer THIS INCLUDES ANY WORK DONE AT THE WORKPLACE AND AT HOME. Instruction: IF RESPONDENT INDICATES THEY WOULD PREFER NOT TO WORK AT ALL, EMPHASISE THAT THIS ALSO MEANS THEY WILL RECEIVE NO INCOME FROM WAGES OR SALARY.
- **JBPL** (Work location)
  Thinking about your job as a/an [TITLE] at [FIRM], do {if MULTIJOBSTOTAL > 1 & ((ALLJOBSTITLE <> DK|REF|MIS)&(ALLJOBSFIRM <> DK|REF|MIS)) Thinking about your main job, do {if MULTIJOBSTOTAL > 1 & ((ALLJOBSTITLE = DK|REF|MIS)|(ALLJOBSFIRM = DK|REF|MIS)} Do {if MULTIJOBSTOTAL = 1} you work mainly... Interviewer READ OUT Instruction:
  *Answers:* 1 At home · 2 At your employer's premises · 3 Driving or travelling around · 4 Or at one or more other places? · 97 SPONTANEOUS Other Help:
- **JBWAHNEW** (Working at home)
  How often do you work at/from home in this job {if MULTIJOBSTOTAL > 1}? Interviewer READ OUT Instruction:
  *Answers:* 1 Never · 2 1-4 days a month · 3 1 day a week · 4 2 days a week · 5 3 days a week · 6 4 days a week · 7 Always · 8 Variable
- **PAYGL** (Gross pay at last payment)
  The last time you were paid in your job as a/an [TITLE] at [FIRM] {if MULTIJOBSTOTAL > 1 & ((ALLJOBSTITLE <> DK|REF|MIS)&(ALLJOBSFIRM <> DK|REF|MIS)) in your main job {if MULTIJOBSTOTAL > 1 & ((ALLJOBSTITLE = DK|REF|MIS)|(ALLJOBSFIRM = DK|REF|MIS)} , what was your total (gross) pay before any deductions? This is before any deductions for tax, National Insurance or pension contributions, student loan repayments, union dues and so on. Please include any overtime, bonuses, commission, tips or tax refunds. Interviewer IF DON'T KNOW/CAN'T REMEMBER PROBE FOR APPROXIMATE AMOUNT Instruction: ENTER TO NEAREST POUND RESPONDENT TO CHECK PAYSLIP IF POSSIBLE Help: Include cases where respondent received Statutory Sick Pay or Statutory Maternity Pay (i.e. is currently on paid maternity leave). If it is possible to persuade the respondent to refer to his or her current or last payslip you should do so.
- **PAYGWC** (Pay period: gross pay)
  How long a period did that cover?
  *Answers:* 1 One week · 4 Four weeks · 5 Calendar month · 52 One year/12 months/52 weeks · 0 Per hour · 2 Two weeks · 3 Three weeks · 6 Two calendar months · 7 Eight times a year · 8 Nine times a year · 9 Ten times a year · 13 Three months/13 weeks · 26 Six months/26 weeks · 90 Less than once a week · 95 One off/lump sum · 96 None of these Help: respondent is paid more regularly than once a week, code 'less than once a week'.
- **PAYGL_CAWI**
  If possible, please provide an answer to this question as this is one of the key questions in this study. Please be assured that the information you give us will be treated confidentially. The last time you were paid in your job as a/an [TITLE] at [FIRM] {if MULTIJOBSTOTAL > 1 & ((ALLJOBSTITLE <> DK|REF|MIS)&(ALLJOBSFIRM <> DK|REF|MIS)) in your main job {if MULTIJOBSTOTAL > 1 & ((ALLJOBSTITLE = DK|REF|MIS)|(ALLJOBSFIRM = DK|REF|MIS)} , what was your total (gross) pay before any deductions? This is before any deductions for tax, National Insurance or pension contributions, student loan repayments, union dues and so on. Please include any overtime, bonuses, commission, tips or tax refunds.
- **PAYGWC_CAWI**
  If possible, please provide an answer to this question as this is one of the key questions in this study. Please be assured that the information you give us will be treated confidentially. How long a period did that cover?
  *Answers:* 1 One week · 4 Four weeks · 5 Calendar month · 52 One year/12 months/52 weeks · 0 Per hour · 2 Two weeks · 3 Three weeks · 6 Two calendar months · 7 Eight times a year · 8 Nine times a year · 9 Ten times a year · 13 Three months/13 weeks · 26 Six months/26 weeks · 90 Less than once a week · 95 One off/lump sum · 96 None of these
- **PAYNL** (Take home pay at last payment)
  And what was your take home pay last time for this job {if MULTIJOBSTOTAL > 1}, that is after any deductions were made for tax, National Insurance, pensions, student loan repayments, union dues etc.? Interviewer ENTER TO NEAREST POUND Instruction: IF NO DEDUCTIONS MADE PLEASE ENTER 0 IF DON'T KNOW/CAN'T REMEMBER PROBE FOR APPROXIMATE AMOUNT RESPONDENT TO CHECK PAYSLIP IF POSSIBLE Help: Include cases where respondent received Statutory Sick Pay or Statutory Maternity Pay (i.e. is currently on paid maternity leave). If it is possible to persuade the respondent to refer to his or her current or last payslip you should do so.
- **PAYNWC** (Pay period: take home pay)
  How long a period did that cover?
  *Answers:* 1 One week · 4 Four weeks · 5 Calendar month · 52 One year/12 months/52 weeks · 0 Per hour · 2 Two weeks · 3 Three weeks · 6 Two calendar months · 7 Eight times a year · 8 Nine times a year · 9 Ten times a year · 13 Three months/13 weeks · 26 Six months/26 weeks · 90 Less than once a week · 95 One off/lump sum · 96 None of these Help: respondent is paid more regularly than once a week, code 'less than once a week'.
- **PAYNL_CAWI**
  If possible, please provide an answer to this question as this is one of the key questions in this study. Please be assured that the information you give us will be treated confidentially. And what was your take-home pay last time, that is after any deductions were made for tax, National Insurance, pensions, student loan repayments, union dues etc.? If no deductions, enter 0. Otherwise, please provide an amount to the nearest pound. Check your payslip if possible.
- **PAYNWC_CAWI**
  If possible, please provide an answer to this question as this is one of the key questions in this study. Please be assured that the information you give us will be treated confidentially. How long a period did that cover?
  *Answers:* 1 One week · 4 Four weeks · 5 Calendar month · 52 One year/12 months/52 weeks · 0 Per hour · 2 Two weeks · 3 Three weeks · 6 Two calendar months · 7 Eight times a year · 8 Nine times a year · 9 Ten times a year · 13 Three months/13 weeks · 26 Six months/26 weeks · 90 Less than once a week · 95 One off/lump sum · 96 None of these
- **PAYUSL** (Last take home pay the usual amount)
  Your take home pay last time was £[PAYNL] {if PAYNL > 0} £[PAYGL] {if PAYNL = 0} for this job {if MULTIJOBSTOTAL > 1} . Is this the amount you usually receive (before any statutory sick pay or statutory maternity, paternity or adoption pay)?
  *Answers:* 1 Yes; Yes; · 2 No; Help: the last change in circumstances affecting pay such as a pay rise or a change of job. Include bonus or overtime payments, if these are usually received. If the respondent is on short time the usual pay should be that received before short-time working began. For seasonal workers record the usual amount earned in a year.
- **PAYU** (Usual pay)
  How much are you usually paid [for this job] {if MULTIJOBSTOTAL > 1}? Interviewer IF NO USUAL GIVE AVERAGE Instruction: IF DON'T KNOW/CAN'T REMEMBER PROBE FOR APPROXIMATE AMOUNT ENTER TO NEAREST POUND
- **PAYUWC** (Pay period: usual pay)
  How long a period did that cover?
  *Answers:* 1 One week · 4 Four weeks · 5 Calendar month · 52 One year/12 months/52 weeks · 0 Per hour · 2 Two weeks · 3 Three weeks · 6 Two calendar months · 7 Eight times a year · 8 Nine times a year · 9 Ten times a year · 13 Three months/13 weeks · 26 Six months/26 weeks · 90 Less than once a week · 95 One off/lump sum · 96 None of these Help: respondent is paid more regularly than once a week, code 'less than once a week'.
- **PAYUG** (Usual pay: gross/net of deductions)
  And is that before or after any deductions for tax, National Insurance, union dues and so on or are there usually no deductions at all made from your salary?
  *Answers:* 1 Before deductions · 2 After deductions · 3 No deductions
- **PAYTYP** (Salaried or paid by the hour)
  How is your pay calculated in your job as a/an [TITLE] at [FIRM] {if MULTIJOBSTOTAL > 1 & ((ALLJOBSTITLE <> DK|REF|MIS)&(ALLJOBSFIRM <> DK|REF|MIS)) in your main job {if MULTIJOBSTOTAL > 1 & ((ALLJOBSTITLE = DK|REF|MIS)|(ALLJOBSFIRM = DK|REF|MIS)} , in particular are you salaried or paid by the hour?
  *Answers:* 1 Salaried · 2 Basic salary plus commission · 3 Paid by the hour · 97 Other
- **PVTPAY** (Additional pay for extra hours)
  If you were to work more hours than usual during some week, would you receive additional pay for these extra hours of work for this job {if MULTIJOBSTOTAL > 1}?
  *Answers:* 1 Yes · 2 No · 3 Sometimes/depends Sometimes/depends
- **PVTPYSET**
  Is this extra pay a set amount or does it vary from time to time?
  *Answers:* 1 Set amount · 2 Varies/No set amount
- **EXTRATE**
  About how much would you be paid per hour for those extra hours? Interviewer ENTER POUNDS AND PENCE Instruction:
- **BASNSET** (Basic pay: set amount)
  Is your hourly rate of pay for basic hours of work a set amount or does it varyfor this job {if MULTIJOBSTOTAL > 1} ?
  *Answers:* 1 Set amount · 2 Varies/No set amount
- **BASRATE** (Basic pay hourly rate)
  What is your hourly rate of pay for your basic hours of work? Interviewer ENTER POUNDS AND PENCE Instruction:
- **BASRATE_CAWI**
  If possible, please provide an answer to this question as this is one of the key questions in this study. Please be assured that the information you give us will be treated confidentially. What is your hourly rate of pay for your basic hours of work? Please enter both pounds and pence.
- **OVTNSET** (Overtime pay: set amount)
  How are you paid for any overtime you work in your job as a/an [TITLE] at [FIRM] {if MULTIJOBSTOTAL > 1 & ((ALLJOBSTITLE <> DK|REF|MIS)&(ALLJOBSFIRM <> DK|REF|MIS)) in your main job {if MULTIJOBSTOTAL > 1 & ((ALLJOBSTITLE = DK|REF|MIS)|(ALLJOBSFIRM = DK|REF|MIS)} ?
  *Answers:* 1 A set amount · 2 No set amount/varies · 3 No paid overtime
- **OVTRATE** (Overtime pay hourly rate)
  What is your hourly rate of pay for overtime? Interviewer ENTER POUNDS AND PENCE Instruction:
- **JBTTWT** (Minutes spent travelling to work)
  About how much time does it usually take for you to get to work each day, door to door (in minutes) in your job as a/an [TITLE] at [FIRM] {if MULTIJOBSTOTAL > 1 & ((ALLJOBSTITLE <> DK|REF|MIS)&(ALLJOBSFIRM <> DK|REF|MIS)) in your main job {if MULTIJOBSTOTAL > 1 & ((ALLJOBSTITLE = DK|REF|MIS)|(ALLJOBSFIRM = DK|REF|MIS)} ? Interviewer ONE WAY JOURNEY ONLY Instruction: IF NO USUAL GIVE AVERAGE MINUTES IF DOESN'T APPLY ENTER 0 Help: If respondent works mainly by travelling around or travels to one or more places ask how long it takes to get to an office or depot if this place is visited at least once a week. Note this is for getting to work not the full round trip. Please only use 'Doesn't Apply' in extreme cases where it is impossible to give any kind of average i.e. the respondent never visits a depot etc.
- **WKTRV** (Mode(s) of transport for journey to work)
  And how do you usually get to your place of work? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Drive myself by car or van · 2 Get a lift with someone from household · 3 Get a lift with someone outside the household · 4 Motorcycle/moped/scooter · 5 Taxi/minicab · 6 Bus/coach · 7 Train · 8 Underground/Metro/Tram/Light railway {if region = England/Scotland/Wales} · 9 Cycle · 10 Walk · 97 Other
- **WKTRVFAR** (Main mode of transport to work)
  Which do you use for the furthest part of your journey to work? Interviewer CODE ONE ONLY Instruction:
  *Answers:* 1 Drive myself by car or van · 2 Get a lift with someone from household · 3 Get a lift with someone outside the household · 4 Motorcycle/moped/scooter · 5 Taxi/minicab · 6 Bus/coach · 7 Train · 8 Underground/Metro/Tram/Light railway {if Underground/Metro/Tram/Light railway {if region = England/Scotland/Wales} · 9 Cycle · 10 Walk · 97 Other
- **MAINWKTRV** (Main mode of travel to work: computed)
  (No question wording: the interviewer enters it or the program computes it.)

### Module: selfemployment (36 questions)

- **SEMPINTRO** (Main job intro)
  The following questions are about your job as a/an [TITLE] at [FIRM] {if MULTIJOBSTOTAL > 1 & ((ALLJOBSTITLE <> DK|REF|MIS)&(ALLJOBSFIRM <> DK|REF|MIS)) your main job {if MULTIJOBSTOTAL > 1 & ((ALLJOBSTITLE = DK|REF|MIS)|(ALLJOBSFIRM = DK|REF|MIS)} .
  *Answers:* 1 Continue Continue
- **JSBOSS** (S/emp: hires employees)
  Do you have any employees in your job as a/an [TITLE] at [FIRM] {if MULTIJOBSTOTAL > 1 & ((ALLJOBSTITLE <> DK|REF|MIS)&(ALLJOBSFIRM <> DK|REF|MIS)) in your main job {if MULTIJOBSTOTAL > 1 & ((ALLJOBSTITLE = DK|REF|MIS)|(ALLJOBSFIRM = DK|REF|MIS)} .
  *Answers:* 1 Yes Yes · 2 No Help: herself) where they pay wages and are responsible for Tax or NI deductions etc. Exclude those employed by firms as consultants etc. Exclude fellow partners in professional practice or business. These are all separately self-employed.
- **JSSIZE** (S/emp: number of employees)
  How many people do you employ for this job {if MULTIJOBSTOTAL > 1}?
  *Answers:* 1 1-2 · 2 3-9 · 3 10 - 24 · 4 25 - 49 · 5 50 - 99 · 6 100 - 199 · 7 200 - 499 · 8 500 - 999 · 9 1000 or more · 10 Don't know but fewer than · 25 25 · 11 Don't know but 25 or more
- **JSHRS** (S/emp: hours normally worked per week)
  How many hours in total do you usually work in a week in your job as a/an [TITLE] at [FIRM] {if MULTIJOBSTOTAL > 1 & ((ALLJOBSTITLE <> DK|REF|MIS)&(ALLJOBSFIRM <> DK|REF|MIS)) in your main job {if MULTIJOBSTOTAL > 1 & ((ALLJOBSTITLE = DK|REF|MIS)|(ALLJOBSFIRM = DK|REF|MIS)} ? Interviewer IF NO USUAL, GIVE AVERAGE Instruction: WRITE IN HOURS Page 756 of 1038 ENTER TO THE NEAREST HOUR
- **JSHRCPR** (Change hours work per week)
  If you could choose the number of hours you work each week for this job {if MULTIJOBSTOTAL > 1}, and taking into account how that would affect your income, would you prefer to work...
  *Answers:* 1 Fewer hours than you do now? · 2 About the same hours as you do now? · 3 Or more hours than you do now?
- **JSPRHR**
  In total, how many hours a week, on average, would you choose to work for this job {if MULTIJOBSTOTAL > 1} ? Again, take into account how that would affect your income. Page 757 of 1038 Interviewer THIS INCLUDES ANY WORK DONE AT THE WORKPLACE AND AT HOME. Instruction: IF RESPONDENT INDICATES THEY WOULD PREFER NOT TO WORK AT ALL, EMPHASISE THAT THIS ALSO MEANS THEY WILL RECEIVE NO INCOME FROM WAGES OR SALARY.
- **JSTYPEB** (S/emp: nature of employment)
  Which of these best describes your employment situation `for your job as a/an [(JOBCODE at CURRENTEMPLOYMENT.JBMAIN) Title at Firm] {if MULTIJOBSTOTAL > 1}... Interviewer READ OUT Instruction:
  *Answers:* 1 Running a business or professional practice · 2 Partner in a business or a professional practice · 3 Working for myself · 4 A sub-contractor · 5 Doing freelance work · 6 Or self-employed in some other way? Help: and have an accountant, but they should only be coded 'Running a business or professional practice' if they regard themselves as having a specific small business.
- **JSNITAX** (S/emp: pays own NI)
  Do you pay your own National Insurance and Tax or is this usually deducted by the organisation(s) you work for, for example, your client, employer, agency etc.`for this job {MULTIJOBSTOTAL > 1}? Interviewer READ OUT Instruction:
  *Answers:* 1 Pay your own National Insurance and Tax · 2 Pay your own National Insurance or Tax but not both · 3 National Insurance and tax deducted by the organisation(s) you work for, for example, your client, employer, agency, etc.
- **JSACCS** (S/emp: draws up profit/loss accounts)
  In this job/business are annual business accounts prepared for HM Revenue and Customs for tax purposes?
  *Answers:* 1 Yes · 2 No · 3 Not yet but will be
- **JSPART** (S/emp: own account or partnership)
  Are you working on your own account or are you in partnership with someone else?
  *Answers:* 1 Own account (sole owner) Own account (sole owner) · 2 In partnership
- **JSPRBM** (S/emp: date accounts began: month)
  What is the most recent period for which accounts have been prepared for HM Revenue and Customs for your job as a/an [TITLE] at [FIRM] {if MULTIJOBSTOTAL > 1 & ((ALLJOBSTITLE <> DK|REF|MIS)&(ALLJOBSFIRM <> DK|REF|MIS)) for your main job {if MULTIJOBSTOTAL > 1 & ((ALLJOBSTITLE = DK|REF|MIS)|(ALLJOBSFIRM = DK|REF|MIS)} ? Interviewer INCLUDE IF PREPARED BY ACCOUNTANT Instruction: PLEASE ENTER THE BEGINNING MONTH
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December Help:
- **JSPRBY4** (S/emp: date accounts began: year)
  use drop down list
- **JSPREM** (S/emp: date accounts ended: month)
  Use drop down list
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **JSPREY4** (S/emp: date accounts ended: year)
  Use drop down list
- **JSPRF** (S/emp: net profit in last yearly account)
  What was the amount of (your share of) the profit or loss figure shown on these accounts for this period? Interviewer IF DON'T KNOW / CAN'T REMEMBER PROBE FOR APPROXIMATE AMOUNT Instruction: WRITE IN TO NEAREST £ Help: Include any money subsequently put back into the business
- **JSPRF_CAWI**
  If possible, please provide an answer to this question as this is one of the key questions in this study. Please be assured that the information you give us will be treated confidentially. What was the amount of (your share of) the profit or loss figure shown on these accounts for this period? Include any money subsequently put back into the business. Please provide an amount to the nearest pound.
- **JSPRLS** (Sole accounts: Whether profit/loss)
  Does this figure relate to profit or loss?
  *Answers:* 1 Profit/earnings Profit/earnings · 2 Loss
- **JSPRTX** (Sole accounts: whether before tax)
  Is that figure before deduction of income tax?
  *Answers:* 1 Yes, before tax · 2 No, after tax
- **JSPRNI** (Sole accounts: whether before NI)
  Is that figure before deduction of National Insurance?
  *Answers:* 1 Yes, before NI · 2 No, after NI
- **JSWORKAC** (Work account)
  Do you have separate bank or building society accounts for your work and your private finances?
  *Answers:* 1 Yes Yes · 2 No
- **JSOWNSUM** (Draw money for non-business)
  Do you draw money from your work account for any non-business purposes, such as any of these? Interviewer CODE YES IF ANY APPLY Instruction:
  *Answers:* 1 Yes Yes · 2 No
- **JSOWNAMT**
  Thinking of the last 12 months, on average how much have you taken EACH MONTH for these non-business purposes? Interviewer ENTER AMOUNT Instruction: Help: The purpose of this question is to get a picture of current monthly income from self- employment. An estimate is acceptable. If a business has been in operation for less than a year, give an average over the length of time the business has been in operation.
- **JSOWNOTH** (Other non-business income)
  Apart from any drawings from the bank/building society, do you receive any other income from this job/business, for personal use?
  *Answers:* 1 Yes Yes · 2 No
- **JSOWOTAM**
  On average, how much is that each month? Interviewer ENTER AMOUNT Instruction:
- **JSPAYU** (Average income from job/business)
  After paying for any materials, equipment or goods that you use(d) in your work, what was your weekly or monthly income, on average, from this job/business as a/an [TITLE] at [FIRM] {if MULTIJOBSTOTAL > 1 & ((ALLJOBSTITLE <> DK|REF|MIS)&(ALLJOBSFIRM <> DK|REF|MIS)) in your main job {if MULTIJOBSTOTAL > 1 & ((ALLJOBSTITLE = DK|REF|MIS)|(ALLJOBSFIRM = DK|REF|MIS)} over the last 12 months? Interviewer IF DON'T KNOW / CAN'T REMEMBER PROBE FOR APPROXIMATE AMOUNT Instruction: ENTER TO THE NEAREST POUND
- **JSPAYW**
  Was that weekly or monthly income?
  *Answers:* 1 Weekly income · 2 Monthly income Monthly income · 97 Other
- **JSPYTX**
  Is that figure before deduction of income tax?
  *Answers:* 1 Yes, before tax · 2 No, after tax
- **JSPYNI** (Job/business income: whether before NI)
  Is that figure before deduction of National Insurance?
  *Answers:* 1 Yes, before NI · 2 No, after NI
- **JSPL** (S/emp: work location)
  Where do you mainly work in your job as a/an [TITLE] at [FIRM] {if MULTIJOBSTOTAL > 1 & ((ALLJOBSTITLE <> DK|REF|MIS)&(ALLJOBSFIRM <> DK|REF|MIS)) in your main job {if MULTIJOBSTOTAL > 1 & ((ALLJOBSTITLE = DK|REF|MIS)|(ALLJOBSFIRM = DK|REF|MIS)} ? Is it... Interviewer READ OUT Instruction:
  *Answers:* 1 At home · 2 From your own home · 3 From separate business premises · 4 From a van or stall · 5 From client's or customer's premises · 6 Driving or travelling around · 97 Or some other place? Help: running a home typing service). Someone who works from home has the home as their base (e.g. for telephone calls) and travels to customers homes or businesses to work e.g. a plumber.
- **JSWAHNEW** (Working at home)
  How often do you work at/from home in this job {MULTIJOBSTOTAL > 1}? Interviewer READ OUT Instruction:
  *Answers:* 1 Never · 2 1-4 days a month · 3 1 day a week · 4 2 days a week · 5 3 days a week · 6 4 days a week · 7 Always · 8 Variable
- **JSTTWTB_CAWI**
  How many minutes does it usually take for you to get to work each day door to door? Please provide the time for a one-way journey. Please answer 0 if you find it impossible to give any kind of average e.g. you never visit an office or depot.
- **JSTTWT** (S/emp: commuting time provided)
  About how much time does it usually take for you to get to work each day, door to door? Help: If respondent works mainly by travelling around or travels to one or more places ask how long it takes to get to an office or depot if this place is visited at least once a week. Note this is for getting to work not the full round trip time. Please only use the 'Doesn't apply' code in extreme cases where it is impossible to give any kind of average i.e. the respondent never visits a depot.
- **JSTTWTB** (S/emp: commuting time)
  (No question wording: the interviewer enters it or the program computes it.)
- **JSWKTRV** (S/emp: mode(s) of transport to work)
  And how do you usually get to your place of work for this job {if MULTIJOBSTOTAL > 1}? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Drive myself by car or van · 2 Get a lift with someone from household · 3 Get a lift with someone outside the household · 4 Motorcycle/moped/scooter · 5 Taxi/minicab · 6 Bus/coach · 7 Train · 8 Underground/Metro/Tram/Light railway {if region = England/Scotland/Wales} · 9 Cycle · 10 Walk · 97 Other
- **JSWKTRVFAR**
  Which do you use for the furthest part of your journey to work? Interviewer CODE ONE ONLY Instruction:
  *Answers:* 1 Drive myself by car or van · 2 Get a lift with someone from household · 3 Get a lift with someone outside the household · 4 Motorcycle/moped/scooter · 5 Taxi/minicab · 6 Bus/coach · 7 Train · 8 Underground/Metro/Tram/Light railway {if Underground/Metro/Tram/Light railway {if region = England/Scotland/Wales} · 9 Cycle · 10 Walk · 97 Other
- **JSMAINWKTRV**
  (No question wording: the interviewer enters it or the program computes it.)

### Module: otherwork (7 questions)

- **OWINT** (Other work intro)
  Now we would like to ask you some questions about each of your other jobs.
  *Answers:* 1 Continue Continue
- **OWHRS** (No. of hours worked per month, other job)
  How many hours do you usually work in a month in your job as a/an [CURRENTEMPLOYMENT.JOBCODE]? {if (CURRENTEMPLOYMENT.ALLJOBSTITLE <> DK|REF|MIS) & (CURRENTEMPLOYMENT.ALLJOBSFIRM <> DK|REF|MIS)} [second/third/fourth] job? {if (CURRENTEMPLOYMENT.ALLJOBSTITLE = DK|REF|MIS) | (CURRENTEMPLOYMENT.ALLJOBSFIRM = DK|REF|MIS)} Interviewer IF NO USUAL, GIVE AVERAGE Instruction: WRITE IN HOURS
- **OWPAYU** (Other work usual pay)
  How much do you earn from your job as a/an [CURRENTEMPLOYMENT.JOBCODE] {if CURRENTEMPLOYMENT.ALLJOBSTITLE is not DK|REF|MIS & CURRENTEMPLOYMENT.ALLJOBSFIRM is not DK|REF|MIS} [second/third/fourth] job {if CURRENTEMPLOYMENT.ALLJOBSTITLE = DK|REF|MIS & CURRENTEMPLOYMENT.ALLJOBSFIRM = DK|REF|MIS} in a usual month?
- **OWEARNNOTH** (Other job no earnings reason)
  You have said that you work [OWHRS] hours but earn nothing in a usual month. Why is that? Interviewer TYPE IN Instruction:
- **OWPAYUG**
  And is that before or after any deductions for tax, National Insurance, union dues and so on or are there usually no deductions at all made?
  *Answers:* 1 Before deductions · 2 After deductions · 3 No deductions
- **OWWAHNEW** (Other work at home)
  How often do you work at/from home as a/an [JOBCODE] ?
  *Answers:* 1 Never · 2 1-4 days a month · 3 1 day a week · 4 2 days a week · 5 3 days a week · 6 4 days a week · 7 Always · 8 Variable
- **OWMAINTRV** (Other work main travel)
  When you travel to work, which do you use for the farthest part of the journey? Interviewer CODE ONE ONLY Instruction:
  *Answers:* 1 Drive myself by car or van · 2 Get a lift with someone from Get a lift with someone from household household · 3 Get a lift with someone outside Get a lift with someone outside the household the household · 4 Motorcycle/moped/scooter · 5 Taxi/minicab · 6 Bus/coach · 7 Train · 8 Underground/Metro/Tram/Light railway {if region = England/Scotland/Wales} · 9 Cycle · 10 Walk · 97 Other

### Module: nonemployment (14 questions)

- **JULK4WK** (Looked for work in last 4 weeks)
  Have you looked for any kind of paid work or government training scheme in the last four weeks?
  *Answers:* 1 Yes Yes · 2 No Help: employers, checking newspaper advertisements, making inquiries of friends etc.
- **JULKJB** (Would like a regular paid job)
  Although you are not looking for paid work at the moment, would you like to have a regular paid job even if only for a few hours a week?
  *Answers:* 1 Yes Yes · 2 No Help: problems due to health, disability, age or having to care for dependants
- **JUBGN** (Able to start work within 2 weeks)
  If a job or a place on a government training scheme had been available in the week ending last Sunday, would you have been able to start within two weeks?
  *Answers:* 1 Yes Yes · 2 No
- **JULK4X** (Looked for work in last 4 weeks)
  In the past four weeks what active steps have you taken to find work? Have you... Interviewer READ OUT AND CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Applied directly to an employer · 2 Studied or replied to advertisements · 3 Searched for jobs/information about jobs on the internet · 4 Contacted a private employment agency or job centre · 5 Asked friends or contacts · 6 Taken steps to start your own business · 96 Or none of these steps?
- **JBHAD** (Ever had paid employment)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Yes Yes · 2 No
- **JLENDM** (Month left last job)
  In what month and year did you leave your last paid job? Interviewer SELECT MONTH Instruction: IF CAN'T REMEMBER GIVE ESTIMATE
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **JLENDY** (Year left last job)
  Interviewer Instruction
- **JLSIC07** (Industry (SIC07) of last job)
  What did the firm/organisation you worked for mainly make or do (at the place where you worked)? Interviewer PROBE MANUFACTURING OR PROCESSING OR DISTRIBUTION ETC. AND MAIN GOODS Instruction: PRODUCED, MATERIALS USED, WHOLESALE OR RETAIL ETC. INFORMATION ON INDUSTRY IS NECESSARY TO DISTINGUISH BETWEEN SOME OCCUPATIONS AT THE DETAILED LEVEL. DESCRIBE FULLY
- **JLSOC00** (Occupation (SOC2000) of last job)
  What was your job? Interviewer ENTER JOB TITLE AND DESCRIBE THE WORK DONE Instruction: IF MORE THAN ONE JOB, MAIN JOB IS THE JOB THAT IS HIGHEST PAID. IF EQUAL EARNINGS THEN MAIN JOB IS THE JOB WITH MOST HOURS.
- **JLSEMP** (Employee or self employed, last job)
  Were you working as an employee or were you self-employed?
  *Answers:* 1 Employee · 2 Self-employed Self-employed
- **JLBOSS** (Hired employees, last job)
  Did you have any employees?
  *Answers:* 1 Yes Yes · 2 No
- **JLMNGR** (Managerial duties, last job)
  Did you have any managerial duties or were you supervising any other employees?
  *Answers:* 1 Manager · 2 Foreman/Supervisor · 3 NOT manager or supervisor
- **JLSIZE**
  How many people did you employ? {if JLBOSS = 1} were employed at the place where you worked? {if JLSEMP = 1}
  *Answers:* 1 1-2 · 2 3-9 · 3 10 - 24 · 4 25 - 49 · 5 50 - 99 · 6 100 - 199 · 7 200 - 499 · 8 500 - 999 · 9 1000 or more · 10 Don't know but fewer than · 25 25 · 11 Don't know but 25 or more
- **EPROSH** (Chance starting work within 12 months)
  How likely do you think it is that you will begin paid work in the next twelve months? Do you think it is... Interviewer READ OUT Instruction:
  *Answers:* 1 Very likely · 2 Likely · 3 Unlikely · 4 Very unlikely

### Module: jobsearch (11 questions)

- **JULKSOC001** (Job 1 searching for)
  What is the main type of job you are looking for? Please provide the exact job title and describe fully the sort of work you are looking for.
- **NEWOCC1** (New occupation 1)
  Is this a job you have done before?
  *Answers:* 1 Yes Yes · 2 No
- **JUMNGR1** (New job: managerial duties)
  Would you have any managerial duties or supervise any other employees in this job?
  *Answers:* 1 Manager · 2 Foreman/supervisor · 3 NOT manager or supervisor
- **JULAN1** (Another job search)
  Have you looked for any other type of job?
  *Answers:* 1 Yes Yes · 2 No
- **JULKSOC002** (Job 2 searching for)
  What is this other type of job you are looking for? Please provide the exact job title and describe fully the sort of work you are looking for.
- **NEWOCC2** (New occupation 2)
  Is this a job you have done before
  *Answers:* 1 Yes Yes · 2 No
- **JUMNGR2** (New job: managerial duties 2)
  Would you have any managerial duties or supervise any other employees in this job?
  *Answers:* 1 Manager · 2 Foreman/supervisor · 3 NOT manager or supervisor
- **JULAN2** (Another job search 2)
  Have you looked for any other type of job?
  *Answers:* 1 Yes Yes · 2 No
- **JULKSOC003** (Job 3 searching for)
  What is this other type of job you are looking for? Please provide the exact job title and describe fully the sort of work you are looking for.
- **NEWOCC3** (New occupation 3)
  Is this a job you have done before?
  *Answers:* 1 Yes Yes · 2 No
- **JUMNGR3** (New job: managerial duties 3)
  Would you have any managerial duties or supervise any other employees in this job?
  *Answers:* 1 Manager · 2 Foreman/supervisor · 3 NOT manager or supervisor

### Module: jobsatisfaction (1 questions)

- **JBSAT** (Job satisfaction)
  On a scale of 1 to 7 where 1 means 'Completely dissatisfied' and 7 means 'Completely satisfied', how dissatisfied or satisfied are you with your present job overall? Interviewer WRITE IN NUMBER CHOSEN Instruction:
  *Answers:* 7 Completely satisfied · 6 Mostly satisfied · 5 Somewhat satisfied · 4 Neither satisfied nor dissatisfied · 3 Somewhat dissatisfied · 2 Mostly dissatisfied · 1 Completely dissatisfied

### Module: scalabourmarketexpectations (25 questions)

- **CURREMPJOB**
  We'd now like you to think about your employment expectations over the coming year. What is the chance that your current main {if CURRENTEMPLOYMENT.MULTIJOBSTOTAL > 1} employer will offer you a different job/role between now and [MONTH] [YEAR + 1] ? Please think about this as a percentage chance where 0 means 'no chance' and 100 means 'certain'.
- **DIFFEMPJOB**
  And what is the chance that a different employer will offer you a job between now and [MONTH] [YEAR + 1] ? Please think about this as a percentage chance where 0 means 'no chance' and 100 means 'certain'.
- **STAYWITHCURR**
  What do you think is the percentage chance that the following will happen between now and [MONTH] [YEAR + 1] ... Remember, this is a percentage chance where 0 means 'no chance' and 100 means 'certain' Note that your answers to these three items need to add up to 100. To help you, the total of your responses is shown at the bottom of the page. You stay in your current job?
- **QUITCURRJOB**
  You quit your current job (including retirement)?
- **LAIDOFFCURR**
  You are laid-off from your current job?
- **LMECURRWAGE** (Current wage)
  How much do you earn per year from your current main {if CURRENTEMPLOYMENT.MULTIJOBSTOTAL > 1} job, before taxes and other deductions?
- **LMEMINW**
  You told us that your annual wage for your [current {if CURRENTEMPLOYMENT.MULTIJOBSTOTAL = 1}] [main {if CURRENTEMPLOYMENT.MULTIJOBSTOTAL > 1}] job before taxes and other deductions is [LMECURRWAGE]. {if LMECURRWAGE <> MIS] Now, suppose someone offered you a job today in line with your experience and qualifications. This could be your current employer or a different employer offering you a job. Roughly speaking, what do you think would be... The minimum annual wage that you could be offered?
- **LMEMAXW**
  The maximum annual wage that you could be offered?
- **LMETYPOFF** (Typical salary offer)
  [Again, suppose someone offered you a job today in line with your experience and qualifications. Within {if ff_lmeexpw17 = 1}] [And within {if ff_lmeexpw17 = 2}] the range [LMEMINW] to [LMEMAXW], what {if (LMEMINW <> MIS) & (LMEMAXW <> MIS)} What {if (LMEMINW = MIS) | (LMEMAXW = MIS)} do you think would be the typical annual wage you would be offered?
- **LMEMINOFF**
  [Again, suppose someone offered you a job today in line with your experience and qualifications. Within {if ff_lmeexpw17 = 1}] [And within {if ff_lmeexpw17 = 2}] the range [LMEMINW] to [LMEMAXW], what {if (LMEMINW <> MIS) & (LMEMAXW <> MIS)} What {if (LMEMINW = MIS) | (LMEMAXW = MIS)} do you think would be the minimum annual wage you would accept?
- **LMEMINOFFNO**
  (No question wording: the interviewer enters it or the program computes it.)
- **LMEOFFHIGH**
  Although you would not accept a job offer within the range [LMEMINW] to [LMEMAXW] , would you consider an offer with a higher wage than [LMEMAXW] ?
  *Answers:* 1 Yes Yes · 2 No
- **LMEANCHOR** (Anchor wage)
  (No question wording: the interviewer enters it or the program computes it.)
- **LME1YEAR1**
  Now we are interested in what you believe your annual wage will be in a year's time. If you were to remain in your current main {if CURRENTEMPLOYMENT.MULTIJOBSTOTAL > 1} job for the next year, what do you think is the percentage chance that in one year's time, your annual earnings will be… Remember, this is a percentage chance where 0 means 'no chance' and 100 means 'certain'. Your answers to these six items need to add up to 100. To help you, the total of your responses is shown at the bottom of the page. Less than £ [0.85 x LMEANCHOR] ?
- **LME1YEAR2**
  £ [0.85 x LMEANCHOR] - £ [0.95 x LMEANCHOR] ?
- **LME1YEAR3**
  £ [(0.95 x LMEANCHOR)+1] - £ [LMEANCHOR] ?
- **LME1YEAR4**
  £ [LMEANCHOR+1] - £ [1.05 x LMEANCHOR] ?
- **LME1YEAR5**
  £ [(1.05 x LMEANCHOR)+1] - £ [1.15 x LMEANCHOR] ? Page 854 of 1038
- **LME1YEAR6**
  More than £ [1.15 x LMEANCHOR] ?
- **LMEOFF1YEAR1**
  Thinking again about the job offers that you may receive within the coming year, what do you think is the percentage chance that the job with the best offer will have an annual wage of… Remember, this as a percentage chance where 0 means 'no chance' and 100 means 'certain' Your answers to these six items need to add up to 100. To help you, the total of your responses is shown at the bottom of the page. Less than £ [0.85 x LMEANCHOR] ?
- **LMEOFF1YEAR2**
  £ [0.85 x LMEANCHOR] - £ [0.95 x LMEANCHOR] ?
- **LMEOFF1YEAR3**
  £ [(0.95 x LMEANCHOR)+1] - £ [LMEANCHOR] ?
- **LMEOFF1YEAR4**
  £ [LMEANCHOR+1] - £ [1.05 x LMEANCHOR] ?
- **LMEOFF1YEAR5**
  £ [(1.05 x LMEANCHOR)+1] - £ [1.15 x LMEANCHOR] ?
- **LMEOFF1YEAR6**
  More than £ [1.15 x LMEANCHOR] ?

## Money and benefits

### Module: benefits (20 questions)

- **INTBENEFIT** (Benefit module intro)
  One of the most important parts of our research is how people are getting by financially these days. We have found that we need to ask about a number of different types of income, otherwise our results could be misleading. Please think about ALL of the extra sources of income you receive, as well as any benefits or tax credits. If you are at all unsure about whether something would count, you can check with me. {if GRIDVARIABLES.ModeType = 1 | 2} We'd like to remind you that anything you tell us is completely confidential.
  *Answers:* 1 Continue Continue
- **BENBASE** (Income: Receives core benefits)
  First, are you currently receiving any of these payments , either just yourself or jointly {if hhsize > 1 & (livesp = 1 or livewith = 1)} ? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Income Support · 2 Job Seeker's Allowance Job Seeker's Allowance · 3 Child Benefit · 4 Universal Credit · 96 None of these Help: often paid along with other benefits as a supplement. Any maintenance payments from a former or separated spouse or for child support which are paid through the DWP or other government agencies should not be included as Income Support. Code 2: Job Seeker's Allowance replaced Unemployment Benefit in October 1996. Those receiving JSA are capable of work and available for work and actively seeking work and have a current Job Seeker's agreement with the Employment Service. Full-time students, those on temporary release from prison and those receiving maternity allowance or statutory maternity pay are not eligible for JSA. There are two types of JSA - Contribution-based and Income- based. The Contribution-based component is paid in the first 26 weeks of unemployment if enough NI contributions have been paid. The Income-based component is a means-tested benefit (paid after 26 weeks for those who qualify for Contribution-based and pass the means-test) and is being replaced by Universal Credit. Code 3: Child Benefit is a payment for those who are responsible for a child under 16 or over 16 and in relevant education or training. It is normally paid to the mother (unless there is none in the household) and should be shown as her income. Where it is paid into a joint bank account this should still be recorded as the mother's income. Code 4: From October 2013 Universal Credit replaces Income Support, income-based Job Seeker's Allowance, income-related Employment Support Allowance, Housing Benefit, Child Tax Credit and Working Tax Credit.
- **BENCTC** (Income: Receives Child Tax Credit)
  Are you receiving Child Tax Credit , either just yourself or jointly {if hhsize > 1 & (livesp = 1 or livewith = 1)} ?
  *Answers:* 1 Yes Yes · 2 No Help: person only in the household. It is being replaced by Universal Credit.
- **BENWCA** (Work Capability Assessment)
  Universal Credit can include support for those with health conditions or disabilities that limit the work they can do. Have you had a Work Capability Assessment for Universal Credit?
  *Answers:* 1 Yes, and I have received a decision outcome · 2 Yes, and I am awaiting a decision outcome · 3 No
- **BENWCAOTC** (Work Capability Assessment outcome)
  What was the outcome?
  *Answers:* 1 Fit for work - you will be expected to look for work or to increase your earnings · 2 Limited capability for work - you may not be able to look for work now but you can prepare for work with the aim of working at some time in the future · 3 Limited capability for work and work-related activity - you will not be asked to look for work, or to prepare for work
- **BENPEN** (Income: Pensions)
  Are you receiving any of these types of payments , either just yourself or jointly {if hhsize > 1 & (livesp = 1 or livewith = 1)} ? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 State Retirement (Old Age) Pension · 2 A pension from a previous employer · 3 A pension from a spouse's previous employer · 4 Pension Credit including Guarantee Credit & Savings Credit · 5 Private Pension or Annuity · 6 Widow's or War Widow's Pension · 7 Widowed Mother's Allowance, Parent's Allowance or Bereavement Allowance · 8 War Disablement Pension · 96 None of these Help: pensions and pensions paid before retirement. Code 3: A Pension from a spouse's previous employer may be received in respect of a deceased spouse. Code 4: Pension Credit is a means tested benefit paid to pensioners, they will not receive it unless they have applied for it. Code 6: A Widow's/War Widow's Pension should not include Widow's Benefit (a single lump sum payment). Code 8: A War Disablement Pension is payable to members of the armed forces disabled in the 1914-18 war or after 2nd September 1939. Merchant seamen and civilians disabled in the Second World War are also eligible.
- **BENDIS** (Income: Disability benefits)
  Are you currently receiving any of these payments , either just yourself or jointly {if hhsize > 1 & (livesp = 1 or livewith = 1)} ? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Incapacity Benefit · 2 Employment and Support Allowance · 3 Severe Disablement Allowance · 4 Carer's Allowance · 5 Disability Living Allowance · 13 Child Disability Payment {if region = 3} · 12 Personal Independence Payments · 14 Adult Disability Payment {if region = 3} · 7 Attendance Allowance · 15 Pension Age Disability Payment {if region = Pension Age Disability Payment 3} · 8 Industrial Injury Disablement Benefit · 10 Sickness and Accident Insurance · 97 Any other disability related benefit or Any other disability related benefit or payment payment · 96 None of these Help: Code 3: Severe Disablement Allowance is for people of working age who have not been able to work for at least 28 weeks but who cannot get Incapacity Benefit. Married women unable to perform household work may also receive it. Code 4: Carer's Allowance is for people of working age who give up working to look after someone receiving Attendance Allowance or Disability Living Allowance. Codes 5 & 7: The Disability Living Allowance replaced the Attendance Allowance for those under 66. For those over 66 it is still the Attendance Allowance. Where the person is under 16 the Allowance will normally be paid to the person responsible for them. In such cases it should be recorded as income on the questionnaire for the responsible adult for the child. Where someone is 16 or over this should be recorded on the person's own questionnaire. Code 10: Sickness and Accident Insurance includes any payments to compensate for lost wages during time off work through sickness. Code 12: Personal Independence Payment (PIP) started to replace Disability Living Allowance (DLA) from 8 April 2013 for people aged 16 to 64 with a long-term health condition or disability.
- **BENESA**
  Do you know whether the Employment and Support Allowance is in the.... Interviewer READ OUT Instruction:
  *Answers:* 1 Work-Related Activity Group · 2 Support Group · 3 SPONTANEOUS: Not sure/Don't know
- **OTHBEN** (Other benefits or credits)
  Are you currently receiving any of these payments , either just yourself or jointly {if hhsize > 1 & (livesp = 1 or livewith = 1)} ? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Foster Allowance · 2 Maternity Allowance · 5 Working Tax Credit {if BenBase <> 4} · 6 Council Tax Reduction {if region = 1|2|3} · 7 Rate Rebate {if region = 4} · 8 Housing Benefit {if (region = 1|2|3) & BenBase <> Housing Benefit 4} · 9 Rent Rebate {if region = 4 & BenBase <> 4} · 10 Scottish Child Payment {if region = 3} · 97 Any other state benefit or Any other state benefit or credit credit · 96 None of these Help: receiving Maternity Allowance will be either self-employed or will have recently changed jobs. Code 5: Working Tax Credit replaced Working Families Tax Credit and Disabled Person's Tax Credit in April 2003. It is paid to families with at least one dependent child or those with a disability who are working. In some cases it can be paid alongside JSA or income support for those not working. If the respondent qualifies for the childcare element of Working Tax Credit, this will always be paid with the Child Tax Credit, even if the respondent is not themselves in receipt of Working Tax Credit. It is, nevertheless, replaced by Universal Credit. Code 6: Council Tax Reduction, formerly Council Tax Benefit, is usually credited to the council directly, so the benefit would show on a reduced tax bill. This can include reductions for being in receipt of other benefits but also discounts and exemptions under various circumstances including being a student, being a single person household, pensioners, or having someone in the household who is in receipt of social care. Please record the value of the reduction. Code 8: Housing Benefit is benefit paid to help with housing costs, either by the DWP or the Local Authority. Include here only if it is paid direct to the respondent. It is being replaced by Universal Credit.
- **BENSTA** (Income: Other sources)
  And aside from the types of income we've just been discussing, are you currently receiving any of these types of payments , either just yourself or jointly {if hhsize > 1 & (livesp = 1 or livewith = 1)}? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 8 Student Loan and/or Tuition Fee Loan · 2 Other Education Grant · 3 Trade Union or Friendly Society Payment · 4 Maintenance or Alimony · 5 Payments from a family member not living with you · 6 Rent from Boarders or Lodgers (not family members) living here with you · 7 Rent from any other property even if that only covers that property's mortgage or running costs · 97 Or any other regular payment · 96 None of these Help: institutions. They cover tuition fees and living costs whilst at University, and are repaid once the borrower starts earning over a certain amount. Code 2: Educational Grants and Scholarships may be provided by Local Authorities, the DfES, Research Councils, charities, prospective employers (e.g. companies or the Armed Forces), educational institutions, family trusts and a number of other bodies such as Trade Unions. Code 3: For Trade Union/ Friendly Society Payments include all payments from such bodies here with the exception of Educational Grants and Sickness or Accident Insurance. Include Strike Pay. Code 4: Maintenance or Alimony can be received by men or women. In most cases such payments come direct but they may also come via a solicitor, a court or the DWP. If it is paid by the DWP, check it has not been included in any Income Support already mentioned. Codes 5 & 6: Payments from a family member not living with the respondent should not include payments for 'keep' from those living there although Rent from Boarders or Lodgers (not family members) living there should be included at code 6. Code 97: For any other regular payment, in any cases of doubt survey participants should be asked to decide for him/herself whether or not a payment is to be classed as 'regular'.
- **MISSOURCE**
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 Do not check if receiving benefit at current interview · 1 Check if receiving benefit at current interview
- **NFH** (Further income sources)
  Can I just check, according to our records, you have in the past received[ff_bentype01] - [ff_bentype46] . Are you currently receiving [ff_bentype01] - [ff_bentype46] either just yourself or jointly {if HHGRID.HHSIZE > 1 & (HHGRID.LIVESP = 1 or HHGRID.LIVEWITH = 1)} ?
  *Answers:* 1 Yes Yes · 2 No
- **FICODE** (Income receipt code)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 NI Retirement/State Retirement (Old Age) Pension · 2 A Pension from a previous employer · 3 A Pension from a spouse's previous employer · 4 A Private Pension/Annuity · 5 A Widow's or War Widow's Pension · 6 A Widowed Mother's Allowance / Widowed Parent's Allowance / Bereavement Allowance · 7 Pension Credit (includes Guarantee Credit & Saving Credit) · 8 Severe Disablement Allowance · 9 Industrial Injury Disablement Allowance · 10 Disability Living Allowance · 11 Attendance Allowance · 12 Carer's Allowance (formerly Invalid Care Allowance) · 13 War Disablement Pension · 14 Incapacity Benefit · 15 Income Support · 16 Job Seeker's Allowance · 18 Child Benefit (including Lone-Parent Child Benefit payments) · 19 Child Tax Credit · 20 Working Tax Credit (includes Disabled Person's Tax Credit) · 21 Maternity Allowance · 22 Housing Benefit · 23 Council Tax Benefit · 24 Educational Grant (not Student Loan or Tuition Fee Loan) · 25 Trade Union / Friendly Society Payment · 26 Maintenance or Alimony · 27 Payments from a family member not living here · 28 Rent from Boarders or Lodgers (not family members) living here with you · 29 Rent from any other property · 30 Foster Allowance / Guardian Allowance · 31 Rent Rebate · 32 Rate Rebate · 33 Employment and Support Allowance · 35 Sickness and Accident Insurance · 37 Other Disability Related Benefit or Payment · 38 Any other regular payment · 39 Any other state benefit · 40 Universal Credit · 41 Personal Independence Payments · 42 Student Loan and/or Tuition Fee Loan · 43 Child Disability Payment · ... (45 options)
- **FISEQ** (Income receipt sequence number)
  (No question wording: the interviewer enters it or the program computes it.)
- **FRVAL** (Last amount received)
  How much was the last payment of [FICODE] you received (to nearest £)? Interviewer IF 'DON'T KNOW/CAN'T REMEMBER' PROBE FOR APPROXIMATE AMOUNT Instruction: IF RESPONDENT CANNOT SEPARATE OUT THE AMOUNTS FOR A SPECIFIC STATE BENEFIT, RECORD TOTAL AMOUNT FOR ALL COMBINED STATE BENEFITS THEN INDICATE AT SUBSEQUENT STATE BENEFITS THAT THE SPECIFIC AMOUNT HAS BEEN INCLUDED AS PART OF A PAYMENT ALREADY RECORDED BY ENTERING A VALUE OF £0.
- **FRWC** (Period covered by last amount received)
  What period did that cover?
  *Answers:* 1 One week · 2 Two weeks · 3 Three weeks · 4 Four weeks · 5 Calendar month · 7 Two calendar months · 8 Eight times a year · 9 Nine times a year · 10 Ten times a year · 13 Three months/13 weeks · 26 Six months/26 weeks · 33 Academic year · 52 One year/12 months/52 weeks · 90 Less than one week · 95 One off/lump sum · 96 None of these
- **FRJT** (Last payment: Sole or joint recipient)
  Do you receive that solely in your name or jointly with someone else?
  *Answers:* 1 Sole · 2 Joint Joint
- **FRJTPN** (PNO of joint recipient)
  With whom do you receive [FICODE] ? Interviewer IF PERSON NOT IN HOUSEHOLD SELECT "NON-HOUSEHOLD MEMBER" Instruction:
  *Answers:* 0 Not resident here · 1 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 1] · 2 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 2] · 3 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 3] · 4 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 4] · 5 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 5] · 6 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 6] · 7 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 7] · 8 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 8] · 9 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 9] · 10 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 10] · 11 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 11] · 12 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 12] · 13 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 13] · 14 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 14] · 15 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 15] · 16 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 16]
- **FITAX** (Pre/post tax income)
  Was this amount received before tax was owed or after tax was paid?
  *Answers:* 1 Before tax · 2 After tax
- **FRADDL** (Received additional payment from source)
  And are you currently receiving any other payments of [FICODE] ?
  *Answers:* 1 Yes Yes · 2 No

### Module: pensiondrawdown (5 questions)

- **PENPOT** (Has a pension pot eligible for drawdown)
  Now thinking further about pensions, with a defined contribution pension you build up a pot of money that you can then use to provide an income in retirement. This differs from defined benefit schemes, which promise a specific income in retirement. Changes to the law mean it is now easier to withdraw cash sums from pension pots in some circumstances. Do you have any defined contribution pension pots that you can now withdraw cash sums from?
  *Answers:* 1 Yes Yes · 2 No
- **PENDD** (Has drawndown pension in last 12 months)
  Have you withdrawn anything from those pension pots in the last 12 months?
  *Answers:* 1 Yes · 2 No · 3 Not currently eligible to withdraw money
- **PENDDAMT** (Pension drawdown: amount)
  In the last 12 months how much in total have you withdrawn? Interviewer WRITE IN TO NEAREST £ Instruction:
- **PENDDCHK** (Pension drawdown: check)
  Was this amount included in any pension income you reported earlier?
  *Answers:* 1 Yes Yes · 2 No
- **PENDDTAX**
  Is this amount before deduction of income tax?
  *Answers:* 1 Yes, before tax · 2 No, after tax

### Module: householdfinances (10 questions)

- **FIYRDIA** (Amount received in interest/dividends)
  In the past 12 months how much have you personally received in the way of dividends or interest from any savings and investments you may have? Interviewer WRITE IN TO NEAREST £ Instruction: PLEASE EXCLUDE RETURNS FROM PREMIUM BONDS IF NONE CODE 0 Help: Probe for an approximate amount. If 'don't know' there will be a series of questions to find out the range of the amount. Those who refuse will be routed past the follow-up questions.
- **FIYRDIA_CAWI**
  If possible, please provide an answer to this question as this is one of the key questions in this study. Please be assured that the information you give us will be treated confidentially. In the past 12 months how much have you personally received in the way of dividends or interest from any savings and investments you may have? Please enter an amount to the nearest pound. If no dividends or interest received, please enter 0. Help: Please exclude returns from Premium Bonds
- **FIYRDB1** (Over 500 in interest/dividends)
  Would it amount to £500 or more?
  *Answers:* 1 Yes; Yes; · 2 No;
- **FIYRDB2** (Over 1000 in interest/dividends)
  Would it amount to £1,000 or more?
  *Answers:* 1 Yes; Yes; · 2 No;
- **FIYRDB3** (Over 5000 in interest/dividends)
  to £5,000 or more?
  *Answers:* 1 Yes; Yes; · 2 No;
- **FIYRDB5** (Over 10000 in interest/dividends)
  to £10,000 or more?
  *Answers:* 1 Yes; Yes; · 2 No;
- **FIYRDB4** (Over 2500 in interest/dividends)
  to £2,500 or more?
  *Answers:* 1 Yes; Yes; · 2 No;
- **FIYRDB6** (Over 100 in interest/dividends)
  Would it amount to £100 or more?
  *Answers:* 1 Yes; Yes; · 2 No;
- **FINNOW** (Subjective financial situation - current)
  How well would you say you yourself are managing financially these days? Would you say you are... Interviewer READ OUT Instruction:
  *Answers:* 1 Living comfortably · 2 Doing alright · 3 Just about getting by · 4 Finding it quite difficult · 5 or finding it very Finding it very diff difficult?
- **FINFUT** (Subjective financial situation - future)
  Looking ahead, how do you think you will be financially a year from now, will you be... Interviewer READ OUT Instruction:
  *Answers:* 1 Better off · 2 Worse off than you are Worse of than now now · 3 or about the or about the same? same?

### Module: benefitconsents (15 questions)

- **CONGRPFTF** (Allocation to consent group CAPI)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Standard DWP consent · 2 Benefit-risk DWP consent · 3 Research and policy DWP consent
- **CONGRPWEB** (Allocation to consent group web)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Standard DWP consent · 2 Benefit-risk DWP consent · 3 Research and policy DWP consent · 4 Reasons pro con DWP consent · 5 Understanding DWP consent
- **CONGRPW17** (Allocation to consent group)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Standard DWP consent · 2 Benefit-risk DWP consent · 3 Research and policy DWP consent · 4 Reasons pro con DWP consent · 5 Understanding DWP consent
- **BENLINK**
  We would like to add records held by the Department for Work and Pensions (DWP), containing information they hold on your benefit claims and time on employment programmes, to the responses you have given to this study. Linking the information will help us to get a fuller picture about who claims benefits or seeks help from the DWP. All information will be used for research purposes only. It will be used by academic or policy researchers under restricted access arrangements which make sure that the information is used responsibly and safely. Please read this leaflet explaining how we would like to attach your DWP records to the answers you have given in this study and let me know if you have any questions. Do you give permission for us to pass your name, address, sex and date of birth to the DWP for this purpose? Interviewer PLEASE HAND LEAFLET INFORMATION ON ADDING ECONOMIC RECORDS TO RESPONDENT Instruction: AND ALLOW RESPONDENT TIME TO READ IT AND ASK QUESTIONS.
  *Answers:* 1 Respondent has read leaflet and is happy to give consent · 2 Respondent does not want to give consent
- **BENLINK2**
  We would like to add records held by the Department for Work and Pensions (DWP), containing information they hold on your benefit claims and time on employment programmes, to the responses you have given to this study. Linking the information will give researchers detailed and accurate information, without having to ask you more survey questions. This will not affect the way you deal with the DWP now or in future and the DWP will not be given any information about answers you have given in this study. All information will be used for research purposes only. It will be used by academic or policy researchers under restricted access arrangements which make sure that the information is used responsibly and safely. Please read this leaflet explaining how we would like to attach your DWP records to the answers you have given in this study and let me know if you have any questions. Do you give permission for us to pass your name, address, sex and date of birth to the DWP for this purpose? Interviewer PLEASE HAND LEAFLET INFORMATION ON ADDING ECONOMIC RECORDS TO RESPONDENT Instruction: AND ALLOW RESPONDENT TIME TO READ IT AND ASK QUESTIONS.
  *Answers:* 1 Respondent has read leaflet and is happy to give consent · 2 Respondent does not want to give consent
- **BENLINK3**
  We would like to add records held by the Department for Work and Pensions (DWP), containing information they hold on your benefit claims and time on employment programmes, to the responses you have given to this study. Linking the information will give researchers a fuller picture about who does and who does not claim pensions or benefits, or seek help from the DWP. This will tell us whether there are people who should be getting support but are missing out, and how much of a difference pensions and benefits make for people nowadays. All information will be used for research purposes only. It will be used by academic or policy researchers under restricted access arrangements which make sure that the information is used responsibly and safely. Please read this leaflet explaining how we would like to attach your DWP records to the answers you have given in this study and let me know if you have any questions. Do you give permission for us to pass your name, address, sex and date of birth to the DWP for this purpose? Interviewer PLEASE HAND LEAFLET INFORMATION ON ADDING ECONOMIC RECORDS TO RESPONDENT Instruction: AND ALLOW RESPONDENT TIME TO READ IT AND ASK QUESTIONS.
  *Answers:* 1 Respondent has read leaflet and is happy to give consent · 2 Respondent does not want to give consent
- **BENLINK4**
  We would like to add records held by the Department for Work and Pensions (DWP), containing information they hold on your benefit claims and time on employment programmes, to the responses you have given to this study. Linking the information will help us to get a fuller picture about who claims benefits or seeks help from the DWP. All information will be used for research purposes only. It will be used by academic or policy researchers under restricted access arrangements which make sure that the information is used responsibly and safely. Please read this leaflet explaining how we would like to attach your DWP records to the answers you have given in this study. https://www.understandingsociety.ac.uk/participants/economic-records
  *Answers:* 1 Continue Continue
- **BENLINKLIST1** (List reasons for linkage)
  We would like you to think about the request for permission to link information held by the DWP to your survey responses. What do you think are reasons why you might want to give permission?
- **BENLINKLIST2** (List reasons against linkage)
  And what do you think are reasons why you might not want to give permission?
- **BENLINKLOB1**
  Before we ask you whether you wish to give consent to linkage with the DWP data or not, we would like to understand whether the explanation we gave you about DWP data linkage was clear or unclear. Here are a few statements about how the linkage is done. Please specify whether you think each of the statements is true or false. The DWP will combine the information they have with your answers to this study.
  *Answers:* 1 True · 2 False False
- **BENLINKLOB2**
  The DWP will send us the information they have about you.
  *Answers:* 1 True · 2 False False
- **BENLINKLOB3**
  Your name and address will be saved with the linked data.
  *Answers:* 1 True · 2 False False
- **BENLINKLOB4**
  We will send your name, address, sex, and date of birth to the DWP.
  *Answers:* 1 True · 2 False False
- **LINKRSRC1** (Linkage reassurance screen)
  Thank you for answering the True/False questions about the process of adding DWP data. Just to reassure you: - We will send your name, address, sex, and date of birth to the DWP to allow them to find your records. - The DWP will not combine their information with your survey answers – they will not get access to your survey answers. - The DWP will send us the information they have on you. This will be summarised in a way that will not identify you. - Your name and address will never be saved with the linked data.
  *Answers:* 1 Continue Continue
- **BENLINKDEC** (Post-intervention decision)
  We would like to add records held by the Department for Work and Pensions, containing information they hold on your benefit claims and time on employment programmes, to the responses you have given to this study. Do you give permission for us to pass your name, address, sex and date of birth to the DWP for this purpose?
  *Answers:* 1 I have read the leaflet and am happy to give consent · 2 I do not want to give consent

### Module: scabenefitconsentsfollowup (9 questions)

- **CSUNDSTDW17**
  How well do you think you understand what would happen with your data, if you allowed us to link it to records held by the DWP?
  *Answers:* 1 I do not understand at all · 2 I understand somewhat · 3 I mostly understand · 4 I completely understand
- **CCNFDNCW17**
  We are interested in how people decide whether or not to give us permission to add data held by the DWP to the answers they have given in this study. How confident are you about the decision you made?
  *Answers:* 1 Very confident in my decision · 2 Confident in my decision · 3 Somewhat confident in my decision · 4 Not confident in my decision
- **CDCSNW17** (Decision heuristics question)
  How did you decide whether to say “yes” or “no” in response to the question about linking to your DWP records? Please select all of the answers that apply to you.
  *Answers:* 1 I thought about what would happen if I said “yes” or “no” · 2 Instinct or gut feeling · 3 I said what I usually say when I’m asked for information that is very personal · 4 Trust in the organisations involved · 5 Something else
- **CDCSN3W17** (Cognitive effort)
  On a scale of 0-10, where 0 is 'no effort at all' and 10 is 'a great deal of effort', how much effort did you put into coming up with your answer about data linkage?
  *Answers:* 0 No effort at all · 1 1 · 2 2 · 3 3 · 4 4 · 5 5 · 6 6 · 7 7 · 8 8 · 9 9 · 10 A great deal of effort
- **COUNDSTD1BW17**
  To help us understand whether the explanation we gave you about DWP data and your answers to this study was clear or unclear, here are a few statements about how the linkage is done. Please specify whether you think each of the statements is true or false. The DWP will combine the information they have with your answers to this study.
  *Answers:* 1 True · 2 False False
- **COUNDSTD1EW17**
  The DWP will send us the information they have about you.
  *Answers:* 1 True · 2 False False
- **COUNDSTD1FW17**
  Your name and address will be saved with the linked data.
  *Answers:* 1 True · 2 False False
- **COUNDSTD1GW17**
  We will send your name, address, sex, and date of birth to the DWP.
  *Answers:* 1 True · 2 False False
- **LINKRSRC2W17**
  Thank you for answering the True/False questions about the process of adding DWP data. Just to reassure you, the information you give us is always treated confidentially. Names and addresses are never included with the data. The DWP do not get access to the answers you have given in this study.
  *Answers:* 1 Continue Continue

## Politics and elections

### Module: scageneralelection (3 questions)

- **VOTE7** (Voted in last general election)
  Did you vote in the [month/year of last general election] general election?
  *Answers:* 1 Yes · 2 No · 3 Can't vote
- **VOTE8** (Party voted for in last general election)
  Which political party did you vote for?
  *Answers:* 1 Conservatives {if REGION = England/Scotland/Wales} · 2 Labour {if REGION = England/Scotland/Wales} · 3 Liberal Democrat {if REGION = Liberal Democrat England/Scotland/Wales} · 4 Scottish National Scottish National Party {if REGION = Scotland} Party · 5 Plaid Cymru {if REGION = Wales} · 6 Green Party · 7 Ulster Unionist {if REGION = Northern Ireland} · 8 SDLP {if REGION = Northern Ireland} · 9 Alliance Party {if REGION = Northern Ireland} · 10 Democratic Unionist {if REGION = Northern Ireland} · 11 Sinn Fein {if REGION = Northern Ireland} · 14 Reform UK {if REGION = England/Scotland/Wales} · 97 Other party
- **VOTE8O**
  Which other party was that?

### Module: scadevolvedelectionsscotland (5 questions)

- **SWVT1**
  Did you vote in the Scottish Parliament elections held in May 2021?
  *Answers:* 1 Yes · 2 No · 3 Can't vote
- **WSWVT2**
  In the election you had two votes. Thinking first of all about the 'first' vote for an individual Member of the Scottish Parliament for your constituency, which party did you vote for?
  *Answers:* 1 Conservative · 2 Labour · 3 Liberal Democrat · 4 Scottish National Party (SNP) · 5 Green Party · 6 UK Independence Party · 97 Other party
- **WSWVT2O**
  Which other party was that?
- **WSWVT3**
  Now thinking about the 'second' vote for a party list for your region of Scotland, which party did you vote for?
  *Answers:* 1 Conservative · 2 Labour · 3 Liberal Democrat · 4 Scottish National Party (SNP) · 5 Green Party · 6 UK Independence Party · 7 Alba Party · 97 Other party · -1 Don't know
- **WSWVT3O**
  Which other party was that?

### Module: scadevolvedelectionswales (5 questions)

- **SWVT1W**
  Did you vote in the Welsh Parliament elections held May 2021?
  *Answers:* 1 Yes · 2 No · 3 Can't vote
- **WSWVT2W**
  In the election you had two votes. Thinking first of all about the 'first' vote for an individual Member of the Welsh Parliament for your constituency, which party did you vote for?
  *Answers:* 1 Conservative · 2 Labour · 3 Liberal Democrat · 4 Plaid Cymru · 5 Green Party · 6 UK Independence Party · 97 Other party
- **WSWVT2WO**
  Which other party was that?
- **WSWVT3W**
  Now thinking about the 'second' vote for a party list for your region of Wales, which party did you vote for?
  *Answers:* 1 Conservative · 2 Labour · 3 Liberal Democrat · 4 Plaid Cymru · 5 Green Party · 6 UK Independence Party · 97 Other party
- **WSWVT3WO**
  Which other party was that?

## This wave's special modules

### Module: scasuccessageing (23 questions)

- **VIGNAMEIP17** (Vignette name)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 George, Margaret, Harry · 2 George, Margaret, Anne George, Margaret, Anne · 3 George, Harry, Margaret George, Harry, Margaret · 4 Margaret, George, Harry Margaret, George, Harry · 5 Margaret, George, Anne Margaret, George, Anne · 6 Margaret, Anne, George Margaret, Anne, George
- **VDISEASE1IP17** (Disease 1)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 no long-term illness · 2 diabetes
- **VDISEASE2IP17** (Disease 2)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 no long-term illness · 2 diabetes
- **VDISEASE3IP17** (Disease 3)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 no long-term illness · 2 diabetes
- **VDISABILITY1IP17** (Disability 1)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 no difficulties climbing stairs · 2 difficulties climbing stairs
- **VDISABILITY2IP17** (Disability 2)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 no difficulties climbing stairs · 2 difficulties climbing stairs
- **VDISABILITY3IP17** (Disability 3)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 no difficulties climbing stairs · 2 difficulties climbing stairs
- **VCOGNIT1IP17** (Cognition 1)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 no problems remembering · 2 problems remembering
- **VCOGNIT2IP17** (Cognition 2)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 no problems remembering · 2 problems remembering
- **VCOGNIT3IP17** (Cognition 3)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 no problems remembering · 2 problems remembering
- **VPHYS1IP17** (Physical 1)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 opens food packaging easily · 2 struggles to open food packaging
- **VPHYS2IP17** (Physical 2)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 opens food packaging easily · 2 struggles to open food packaging
- **VPHYS3IP17** (Physical 3)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 opens food packaging easily · 2 struggles to open food packaging
- **VINTERP1IP17** (Interpersonal 1)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 regularly regularly · 2 rarely
- **VINTERP2IP17** (Interpersonal 2)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 regularly regularly · 2 rarely
- **VINTERP3IP17** (Interpersonal 3)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 regularly regularly · 2 rarely
- **VVOLUN1IP17** (Volunteers 1)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 often volunteers · 2 doesn’t volunteer doesn’t volunteer
- **VVOLUN2IP17** (Volunteers 2)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 often volunteers · 2 doesn’t volunteer doesn’t volunteer
- **VVOLUN3IP17** (Volunteers 3)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 often volunteers · 2 doesn’t volunteer doesn’t volunteer
- **VIGNINTROIP17** (Vignette intro)
  We are interested in how people view the ageing process. Three different imaginary people will be described and you will be asked how successfully you think they are ageing. There are no right or wrong answers!
  *Answers:* 1 Continue Continue
- **VIGN1IP17** (Vignette 1)
  George {if VIGNAMEIP17 = 1|2|3} Margaret {if VIGNAMEIP17 = 4|5|6} is 75 years old and has no long- term illness {if VDISEASE1IP17 = 1} diabetes {if VDISEASE1IP17 = 2}. He {if VIGNAMEIP17 = 1|2|3} She {if VIGNAMEIP17 = 4|5|6} has no difficulties climbing stairs {if VDISABILITY1IP17 = 1} difficulties climbing stairs {if VDISABILITY1IP17 = 2} , has no problems remembering {if VCOGNIT1IP17 = 1} has problems remembering {if VCOGNIT1IP17 = 2} , and opens food packaging easily {if VPHYS1IP17 = 1} struggles to open food packaging {if VPHYS1IP17 = 2}. He {if VIGNAMEIP17 = 1|2|3} She {if VIGNAMEIP17 = 4|5|6} sees his {if VIGNAMEIP17 = 1|2|3} her {if VIGNAMEIP17 = 4|5|6} family and friends regularly {if VINTERP1IP17 = 1} rarely {if VINTERP1IP17 = 2}, and often volunteers {if VVOLUN1IP17 = 1} doesn't volunteer {if VVOLUN1IP17 = 2} . How successfully is George {if VIGNAMEIP17 = 1|2|3} Margaret {if VIGNAMEIP17 = 4|5|6} ageing?
  *Answers:* 0 Not successfully · 1 1 · 2 2 · 3 3 · 4 4 · 5 5 · 6 6 · 7 7 · 8 8 · 9 9 · 10 Very successfully
- **VIGN2IP17** (Vignette 2)
  Margaret {if VIGNAMEIP17 = 1|2} Harry {if VIGNAMEIP17 = 3} George {if VIGNAMEIP17 = 4|5} Anne {if VIGNAMEIP17 = 6} is 75 years old and has no long-term illness {if VDISEASE2IP17 = 1} diabetes {if VDISEASE2IP17 = 2} . He {if VIGNAMEIP17 = 3|4|5} She {if VIGNAMEIP17 = 1|2|6} has no difficulties climbing stairs {if VDISABILITY2IP17 = 1} difficulties climbing stairs {if VDISABILITY2IP17 = 2}, has no problems remembering {if VCOGNIT2IP17 = 1} has problems remembering {if VCOGNIT2IP17 = 2}, and opens food packaging easily {if VPHYS2IP17 = 1} struggles to open food packaging {if VPHYS2IP17 = 2} . He {if VIGNAMEIP17 = 3|4|5} She {if VIGNAMEIP17 = 1|2|6} sees his {if VIGNAMEIP17 = 3|4|5} her {if VIGNAMEIP17 = 1|2|6} family and friends regularly {if VINTERP2IP17 = 1} rarely {if VINTERP2IP17 = 2}, and often volunteers {if VVOLUN2IP17 = 1} doesn't volunteer {if VVOLUN2IP17 = 2} . How successfully is Margaret {if VIGNAMEIP17 = 1|2} Harry {if VIGNAMEIP17 = 3} George {if VIGNAMEIP17 = 4|5} Anne {if VIGNAMEIP17 = 6} ageing?
  *Answers:* 0 Not successfully · 1 1 · 2 2 · 3 3 · 4 4 · 5 5 · 6 6 · 7 7 · 8 8 · 9 9 · 10 Very successfully
- **VIGN3IP17** (Vignette 3)
  Harry {if VIGNAMEIP17 = 1|4} Anne {if VIGNAMEIP17 = 2|5} George {if VIGNAMEIP17 = 6} Margaret {if VIGNAMEIP17 = 3} is 75 years old and has no long-term illness {if VDISEASE3IP17 = 1} diabetes {if VDISEASE3IP17 = 2} . He {if VIGNAMEIP17 = 1|4|6} She {if VIGNAMEIP17 = 2|3|5} has no difficulties climbing stairs {if VDISABILITY3IP17 = 1} difficulties climbing stairs {if VDISABILITY3IP17 = 2}, has no problems remembering {if VCOGNIT3IP17 = 1} has problems remembering {if VCOGNIT3IP17 = 2}, and opens food packaging easily {if VPHYS3IP17 = 1} struggles to open food packaging {if VPHYS3IP17 = 2} . He {if VIGNAMEIP17 = 1|4|6} She {if VIGNAMEIP17 = 2|3|5} sees his {if VIGNAMEIP17 = 1|4|6} her {if VIGNAMEIP17 = 2|3|5} family and friends regularly {if VINTERP3IP17 = 1} rarely {if VINTERP3IP17 = 2}, and often volunteers {if VVOLUN3IP17 = 1} doesn't volunteer {if VVOLUN3IP17 = 2} . How successfully is Harry {if VIGNAMEIP17 = 1|4} Anne {if VIGNAMEIP17 = 2|5} George {if VIGNAMEIP17 = 6} Margaret {if VIGNAMEIP17 = 3} ageing?
  *Answers:* 0 Not successfully · 1 1 · 2 2 · 3 3 · 4 4 · 5 5 · 6 6 · 7 7 · 8 8 · 9 9 · 10 Very successfully

### Module: scaclimateadaptation (10 questions)

- **CLIMWOR** (Negative affect - worried)
  We are interested in how thinking about climate change makes you feel. To what extent do you feel the following emotions when thinking about climate change? Worried
  *Answers:* 1 Not at all · 2 2 · 3 3 · 4 4 · 5 5 · 6 6 · 7 Very Strongly Very Strongly
- **CLIMDIS** (Negative affect - disappointed)
  Disappointed
  *Answers:* 1 Not at all · 2 2 · 3 3 · 4 4 · 5 5 · 6 6 · 7 Very Strongly Very Strongly
- **CLIMINT** (Negative affect - Interested)
  Interested
  *Answers:* 1 Not at all · 2 2 · 3 3 · 4 4 · 5 5 · 6 6 · 7 Very Strongly Very Strongly
- **CLIMHOP** (Negative affect - Hopeful)
  Hopeful
  *Answers:* 1 Not at all · 2 2 · 3 3 · 4 4 · 5 5 · 6 6 · 7 Very Strongly Very Strongly
- **CLIMFEAR** (Negative affect - Fearful)
  Fearful
  *Answers:* 1 Not at all · 2 2 · 3 3 · 4 4 · 5 5 · 6 6 · 7 Very Strongly Very Strongly
- **CLIMCALM** (Negative affect - Calm)
  Calm
  *Answers:* 1 Not at all · 2 2 · 3 3 · 4 4 · 5 5 · 6 6 · 7 Very Strongly Very Strongly
- **CPOLVEH** (End sale of petrol/diesel vehicles)
  To what extent do you support or oppose the following policies? End the sale of new petrol and diesel vehicles by 2030 and end the sale of hybrid cars by 2035.
  *Answers:* 0 Completely Oppose Completely Oppose · 1 1 · 2 2 · 3 3 · 4 4 · 5 5 · 6 6 · 7 7 · 8 8 · 9 9 · 10 Completely Support Completely Support
- **CPOLFOS** (End to fossil fuel expansion)
  An immediate end to any expansion of fossil fuel exploration, extraction and production.
  *Answers:* 0 Completely Oppose Completely Oppose · 1 1 · 2 2 · 3 3 · 4 4 · 5 5 · 6 6 · 7 7 · 8 8 · 9 9 · 10 Completely Support Completely Support
- **CPOLRND**
  UK government to ensure 2.4% of gross domestic product is invested in research and development, including green innovations, by 2027.
  *Answers:* 0 Completely Oppose Completely Oppose · 1 1 · 2 2 · 3 3 · 4 4 · 5 5 · 6 6 · 7 7 · 8 8 · 9 9 · 10 Completely Support Completely Support
- **CPOLWIND** (Increase offshore wind capacity)
  UK government to increase UK’s offshore wind capacity from 14GW in 2023 to 50GW by 2030, generating more power than all the homes in the UK use today.
  *Answers:* 0 Completely Oppose Completely Oppose · 1 1 · 2 2 · 3 3 · 4 4 · 5 5 · 6 6 · 7 7 · 8 8 · 9 9 · 10 Completely Support Completely Support

### Module: scalat (16 questions)

- **NCRR1** (Non co-resident relationship)
  Do you have a steady relationship with someone you are not living with here, whom you think of as your 'partner'? Please include your spouse or partner if you are not currently living with them. {if GRIDVARIABLES.PMarStat = 2|3 & (HHGRID.LiveSp = 2 | HHGRID.LiveWith = 2)}
  *Answers:* 1 Yes Yes · 2 No
- **NCRRSAME**
  Is this the same person you told us about last time we interviewed you, on [ff_indate] , that you were in a relationship but not living with?
  *Answers:* 1 Yes Yes · 2 No
- **NCRRM** (Month relationship started)
  In what month and year did this relationship start?
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **NCRRY4** (Year relationship started)
  Year Telephone Post-text Interviewer Instruction
- **NCRR3** (Definite decision not to live together)
  Have you and/or your partner made a definite decision not to live together (at least for the time being)?
  *Answers:* 1 Yes - result of definite decision · 2 No - no definite decision made by either me or my partner
- **NCRR4** (Whose decision to live apart)
  Whose decision was it to live apart? Yours, your partner's or was it a joint decision?
  *Answers:* 1 Mine · 2 My partner's · 3 Both me and my partner
- **NCRR5** (Sex of non co-resident partner)
  Is your partner male or female?
  *Answers:* 1 man · 2 woman woman
- **NCRR6** (Labour market status of partner)
  Which of these categories best describes what your partner is mainly doing at present?
  *Answers:* 1 Self employed · 2 In paid employment (full or part-time) · 13 Temporarily laid off/short time working · 3 Unemployed · 4 Retired · 5 On maternity leave · 14 On shared parental leave · 15 On adoption leave · 6 Looking after family or home · 7 Full-time student · 8 Long-term sick or disabled · 9 On a government training scheme · 10 Unpaid worker in family business · 11 Working in an apprenticeship · 97 Doing something else
- **NCRR8** (Where partner lives)
  About how long would it take you to get to where your partner lives? Think about the time it usually takes door to door.
  *Answers:* 1 Less than 15 minutes · 2 Between 15 and 30 minutes · 3 Between 30 minutes and 1 hour Between 30 minutes and 1 hour · 4 Between 1 and 2 hours · 5 More than 2 hours
- **NCRR9** (Frequency of seeing partner)
  How often do you see [him/her] ?
  *Answers:* 1 Daily · 2 Several times per week · 3 At least once per week · 4 Several times per month · 5 At least once per month · 6 Less often
- **NCRR11** (Intention to live together within 3 years)
  Do you intend to start living with your current partner during the next three years?
  *Answers:* 1 Yes Yes · 2 No
- **NCRR12** (Likelihood of marrying partner in future)
  How likely is it that you and your partner will ever marry (or form a civil partnership) in the future?
  *Answers:* 1 Very likely · 2 Likely · 3 Not sure · 4 Unlikely · 5 Very unlikely · 6 Prefer not to disclose
- **NCRREQUEST** (Asking for details of non-co-resident partner)
  We are keen to track and understand relationships over time. To do this, please could you provide us with your partner’s title and full name. This information will not be used for any other purpose other than tracking and will not be shared.
  *Answers:* 1 Continue Continue
- **NCRTITLE** (NCR partner title)
  What is your partner's name and title?
- **NCRFNAME** (NCR partner forename)
  (No question wording: the interviewer enters it or the program computes it.)
- **NCRSNAME** (NCR partner surname)
  (No question wording: the interviewer enters it or the program computes it.)

## Interview admin

### Module: weblogin (8 questions)

- **CHKWEBDOBD** (Check Respondent day of birth web)
  Thank you for taking part in the web survey for Understanding Society. {if HHGrid.NAMEPERM = 1} We need to make sure we are surveying the correct person. What is your date of birth?
- **CHKWEBDOBM** (Check Respondent month of birth web)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **CHKWEBDOBY** (Check Respondent year of birth web)
  (No question wording: the interviewer enters it or the program computes it.)
- **DOBNOMATCH** (Date of birth does not match records)
  The date of birth you have entered does not match the one we hold in our records. Please contact our helpdesk on <[helpdesk number]> to give us your correct date of birth if you would like to continue to take part online. Alternatively, if you would prefer, an interviewer will call on you to give you the chance to take part.
  *Answers:* 1 Continue Continue
- **WEBDOBU16** (Respondent aged under 16)
  Thank you for your help but we would like you to complete a youth questionnaire as you are aged under 16 and we will be in contact with you in the next couple of weeks.
- **ADDRCHCKWEB**
  Your participation is completely voluntary and if you don’t want to answer any of the questions, please just click to move on to the next one. Before we get started, we would like to check we have your correct address. Can you please confirm if the first line of your address is as follows? [ff_address1]
  *Answers:* 1 Yes Yes · 2 No
- **ADDRCHCKWEB2TEXT**
  Thank you for this information. Only people ordinarily resident at [ff_address1] should take part in the survey. As your address does not match the address on the invitation letter, you do not need to do anything further. Please contact our helpdesk on [insert helpdesk number] if you would like further information.
  *Answers:* 1 Continue Continue
- **LOCKEDSERIALMESSAGE** (Locked serial message)
  Thank you for expressing an interest in participating in Understanding Society. Unfortunately, this account is currently locked as your address does not match the sampled address, [ff_address1] . Please contact our helpdesk on [insert helpdesk] if you live at [ff_address1 ] or if you would like further information.

### Module: hhgrid (174 questions)

- **HGLIENG** (Interview conducted in English)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Yes Yes · 2 No
- **HGLITRANS** (Translated language)
  This year it is possible to do your Understanding Society interview in the following languages. Would you like to do your interview in one of these languages? Delete
  *Answers:* 0 English English · 9 Welsh
- **HGLITRANSCONF** (Confirm translated language)
  You have selected that you wish to do your Understanding Society survey in [chosen translated language] . If this is correct, please click to continue. If you wish to change your language, please go back and do so.
  *Answers:* 1 Continue Continue
- **PERGRID** (Who answers HH grid questions)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 New person not recorded in list New person not recorded in list below below · 1 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] Person number 1 [ff_birthy] · 2 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] Person number 2 [ff_birthy] · 3 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy] · 4 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] Person number 4 [ff_birthy] · 5 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] Person number 5 [ff_birthy] · 6 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] Person number 6 [ff_birthy] · 7 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] Person number 7 [ff_birthy] · 8 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] Person number 8 [ff_birthy] · 9 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] Person number 9 [ff_birthy] · 10 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] Person number 10 [ff_birthy] · 11 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] Person number 11 [ff_birthy] · 12 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] Person number 12 [ff_birthy] · 13 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] Person number 13 [ff_birthy] · 14 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] Person number 14 [ff_birthy] · 15 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] Person number 15 [ff_birthy]
- **PNAME** (Forename new person grid respondent)
  Please tell me your first, or given, name? Interviewer ENTER NAME Instruction:
- **PSNAME** (Surname new person grid respondent)
  And please tell me your surname, or family name? Interviewer ENTER SURNAME Instruction:
- **PTITLE** (Title new person grid respondent)
  What title do you use?
  *Answers:* 1 Mr · 2 Master · 3 Mrs · 4 Ms · 5 Miss · 7 Mx · 6 Other title Other title
- **PTITLEX** (Other title new person grid respondent)
  What title do you use? Interviewer TYPE IN Instruction:
- **ADDRCHCK** (Address check - asked)
  There may have been some changes in your household. {if ff_all_moved = 1 | ff_suspsplit = 1 | ff_all_moved = 2} Are you normally resident at this address? READ OUT [ff_address1] [ff_address2] [ff_address3] [ff_address4] , [ff_address5] [ff_postcode] Interviewer IF YOU HAVE TRACED THIS RESPONDENT TO A NEW ADDRESS, CODE 'NO'. Instruction:
  *Answers:* 1 Yes Yes · 2 No
- **ORIGADD**
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Original address · 2 Not at original address
- **CORESWHO** (Confirm co-residence)
  Of the following list of people, please indicate whether you are still currently living with each of them. Please include students who may be away at boarding school or those currently in institutions but have this address as their main residence. Interviewer READ OUT AND CODE EACH PERSON STILL LIVING HERE Instruction:
  *Answers:* 1 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] Person number 1 [ff_birthy] · 2 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] Person number 2 [ff_birthy] · 3 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] Person number 3 [ff_birthy] · 4 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] Person number 4 [ff_birthy] · 5 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] Person number 5 [ff_birthy] · 6 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] Person number 6 [ff_birthy] · 7 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] Person number 7 [ff_birthy] · 8 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] Person number 8 [ff_birthy] · 9 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] Person number 9 [ff_birthy] · 10 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] Person number 10 [ff_birthy] · 11 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] Person number 11 [ff_birthy] · 12 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] Person number 12 [ff_birthy] · 13 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] Person number 13 [ff_birthy] · 14 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] Person number 14 [ff_birthy] · 15 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] Person number 15 [ff_birthy] · 16 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] Person number 16 [ff_birthy] · 96 No longer live with any of these No longer live with any of these people people
- **ABSUN** (Confirm absent at university)
  Last time, [ff_forname] was away at university and living in halls of residence. Is [ff_forname] still living in university halls of residence? Interviewer CODE YES IF RESPONDENT IS STILL IN HALLS OF RESIDENCE, EVEN IF NOT THE SAME Instruction: HALLS OR UNIVERSITY AS LAST YEAR.
  *Answers:* 1 Yes Yes · 2 No
- **UNIHOME** (Confirm main residence)
  Does [ff_forname] live with you as their main residence?
  *Answers:* 1 Yes Yes · 2 No Help: (including breakfast), and expecting to be resident at this address for a period of at least six (6) months.
- **ABSPRIS** (Still in prison)
  Last time [ff_forname] was in prison. Is [ff_forname] still in prison?
  *Answers:* 1 Yes Yes · 2 No
- **PRISHOME** (Confirm main residence)
  Does [ff_forname] live with you as their main residence?
  *Answers:* 1 Yes Yes · 2 No Help: (including breakfast), and expecting to be resident at this address for a period of at least six (6) months.
- **NEWBABY** (New baby resident)
  Are there any new babies who have this address as their main residence?
  *Answers:* 1 Yes Yes · 2 No
- **BABYNUM** (Number of new babies)
  How many new babies are there in this residence?
- **BABYFORENAME** (Forename new baby)
  What is the first name, or given name, of this {if Babynum = 1} / the first/second/third {if Babynum >1} baby? Interviewer ENTER NAME Instruction:
- **BABYSURNAME** (Surname new baby)
  What is their surname or family name?
- **BABYSEX** (New baby sex)
  Is [BABYFORENAME] ...
  *Answers:* 1 Male · 2 Female Female
- **BABYBIRTHD** (New baby DOB day)
  What is [BABYFORENAME] 's date of birth? Interviewer ENTER DAY OF MONTH Instruction:
- **BABYBIRTHM** (New baby DOB month)
  (What is [[BABYFORENAME]'s] date of birth?) Interviewer ENTER MONTH Instruction:
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **BABYBIRTHY** (New baby DOB year)
  (What is [[BABYFORENAME]'s] date of birth?) Interviewer ENTER YEAR Instruction:
- **MORES** (More people resident)
  Text [You have indicated that you live with these people. {PERGRID greater than 0 & CORESWHO NOT EQUAL TO 96}] / [You seem to no longer live with anyone that you were living with the last time we interviewed you. {PERGRID greater than 0 & CORESWHO = 96}] Excluding any new babies you may have already added, is there anyone else who has this address as their main residence, for example other {if NEWBABY = 1} / new {if NEWBABY <> 1} babies, lodgers or students moving home from university? [ [ff_forname] [ff_surname] [ff_birthd] [ff_birthm] [ff_birthy] [ff_forname] [ff_surname] [ff_birthd] [ff_birthm] [ff_birthy] [ff_forname] [ff_surname] [ff_birthd] [ff_birthm] [ff_birthy] [ff_forname] [ff_surname] [ff_birthd] [ff_birthm] [ff_birthy] [ff_forname] [ff_surname] [ff_birthd] [ff_birthm] [ff_birthy] [ff_forname] [ff_surname] [ff_birthd] [ff_birthm] [ff_birthy] [ff_forname] [ff_surname] [ff_birthd] [ff_birthm] [ff_birthy] [ff_forname] [ff_surname] [ff_birthd] [ff_birthm] [ff_birthy] [ff_forname] [ff_surname] [ff_birthd] [ff_birthm] [ff_birthy] [ff_forname] [ff_surname] [ff_birthd] [ff_birthm] [ff_birthy] [ff_forname] [ff_surname] [ff_birthd] [ff_birthm] [ff_birthy] [ff_forname] [ff_surname] [ff_birthd] [ff_birthm] [ff_birthy] [ff_forname] [ff_surname] [ff_birthd] [ff_birthm] [ff_birthy] [ff_forname] [ff_surname] [ff_birthd] [ff_birthm] [ff_birthy] [ff_forname] [ff_surname] [ff_birthd] [ff_birthm] [ff_birthy] [ff_forname] [ff_surname] [ff_birthd] [ff_birthm] [ff_birthy] {PERGRID > 0 & CORESWHO NOT EQUAL TO 96} ] Interviewer INCLUDE NEWBORN BABIES AS NEW HOUSEHOLD MEMBERS Instruction:
  *Answers:* 1 Yes Yes · 2 No Help: breakfast), and expecting to be resident at this address for a period of at least six (6) months.
- **NAME** (Name/identifier for household member)
  What is the first name, or given name, of this other person? For other adults in the household, please ensure you have permission to provide us with the person's name. Interviewer ENTER NAME Instruction:
- **NAMEPERM** (Does not have permission to give name)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Do not have permission to give name
- **SNAME** (Surname for household member)
  What is [NAME] ’s surname, or family name? Interviewer ENTER SURNAME. Instruction: IF [NAME] 'S SURNAME IS ' [ff_surname] ', PRESS THE DOUBLE INVERTED COMMA KEY (")
- **TITLE** (Title for household member)
  What title does [NAME] use?
  *Answers:* 1 Mr · 2 Master · 3 Mrs · 4 Ms · 5 Miss · 7 Mx · 6 Other title Other title
- **TITLEX** (Other title for household member)
  What title does [NAME] use? Interviewer ENTER TITLE Instruction:
- **NONAME** (Identifier where no name is given)
  Even though you were not able to provide their name, we still would like to collect basic information about them to understand your household and personalise your survey. Could you provide letters, another word, a nickname or whatever is easiest for you so you can identify them as you answer later questions?
- **YNEW** (New joiner reason)
  Why [[are you] / [is NAME]] now in this household? Even though you could not give us their name, we would like to collect the following basic details about them, which does not identify them personally. {NAMEPERM = 1}
  *Answers:* 1 New baby · 2 Cohabitation/marriage/civil partnership Cohabitation/marriage/civil partnership · 3 Moved from college/university · 4 Moved from institution · 5 Was resident last wave/never left · 6 Moved in with parent/relative · 7 Shared accommodation · 8 Care/support · 97 Other
- **YNEWO** (Other new joiner reason)
  What other reason is that? Interviewer WRITE IN OTHER REASON Instruction:
- **JNRPREV** (Joiner previous abode)
  Where [[were you] / [was NAME]] living before joining this household?
  *Answers:* 1 Other house/flat · 2 Working away from home · 3 Halls of residence · 4 Boarding school · 5 Prison · 6 Hospital · 7 Care or nursing home · 8 Outside the UK · 9 No fixed abode · 97 Other type of accommodation
- **JNRPREVO** (Other previous abode)
  What other type of accommodation was that? Interviewer WRITE IN OTHER ACCOMMODATION TYPE Instruction:
- **JOINER** (Unlisted joiner)
  In the past, [[have you] / [has NAME]] been in a household that has participated in this study? This could either be as part of this household or in a different household. Interviewer THIS STUDY INCLUDES 'UNDERSTANDING SOCIETY', 'LIVING IN BRITAIN','LIVING IN Instruction: SCOTLAND', 'LIVING IN WALES' AND 'THE NORTHERN IRELAND HOUSEHOLD PANEL STUDY'.
  *Answers:* 1 Yes · 2 No · 3 Don't know
- **REJOINER** (Rejoiner indicator)
  [[Are you] / [Is NAME]] any of these people? Interviewer CODE NUMBER OF REJOINER FROM LIST. Instruction: IF NOT FOUND, SELECT 'No, none of these people' FROM THE LIST.
  *Answers:* 0 No, none of these No, none of these people people · 1 [ff_forname] [ff_surname] [ff_birthd] [ff_birthm] Potential rejoiner 1 [ff_birthy] · 2 [ff_forname] [ff_surname] [ff_birthd] [ff_birthm] Potential rejoiner 2 [ff_birthy] · 3 [ff_forname] [ff_surname] [ff_birthd] [ff_birthm] Potential rejoiner 3 [ff_birthy] · 4 [ff_forname] [ff_surname] [ff_birthd] [ff_birthm] Potential rejoiner 4 [ff_birthy] · 5 [ff_forname] [ff_surname] [ff_birthd] [ff_birthm] Potential rejoiner 5 [ff_birthy] · 6 [ff_forname] [ff_surname] [ff_birthd] [ff_birthm] Potential rejoiner 6 [ff_birthy]
- **REJOINERO** (Joiner indicator)
  [[Are you] / [Is NAME]] any of these people? Interviewer CODE NUMBER OF REJOINER FROM LIST. Instruction: IF NOT FOUND, SELECT 'No, none of these people' FROM THE LIST.
  *Answers:* 0 No, none of these people · 1 [ff_forname] [ff_surname] [ff_birthd] [ff_birthm] [ff_birthy] · 2 [ff_forname] [ff_surname] [ff_birthd] [ff_birthm] [ff_birthy] · 3 [ff_forname] [ff_surname] [ff_birthd] [ff_birthm] [ff_birthy] · 4 [ff_forname] [ff_surname] [ff_birthd] [ff_birthm] [ff_birthy] · 5 [ff_forname] [ff_surname] [ff_birthd] [ff_birthm] [ff_birthy] · 6 [ff_forname] [ff_surname] [ff_birthd] [ff_birthm] [ff_birthy]
- **JNMNTH** (Month joined the household)
  In what month and year did you start living with the other people in this household {if PERGRID = 0} / {NAME} start living with you {if PERGRID greater than 0} ? Interviewer ENTER YEAR Instruction:
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **JNYEAR** (Year joined the household)
  In what month and year did you start living with the other people in this household {if PERGRID = 0} / {NAME} start living with you {if PERGRID greater than 0} ?
- **NESEX** (New entrant sex)
  [[Are you] / [Is NAME]] ...
  *Answers:* 1 Male · 2 Female Female
- **NEBIRTHD** (New entrant DOB day)
  What is [[your]/[NAME]'s]] date of birth?
- **NEBIRTHM** (New entrant DOB month)
  (What is [[your]/[NAME]'s]] date of birth?) Interviewer ENTER MONTH Instruction:
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **NEBIRTHY** (New entrant DOB year)
  (What is [[your]/[NAME]'s]] date of birth?)
- **AGEIF** (Age last birthday)
  What was [[your]/[NAME]'s]] age at [[your]/[their]] last birthday? If you don't know, please give your best estimate.
- **MORE** (More household members)
  Is there anyone else who has this address as their main residence, for example any [other NEWBABY = 1] babies, children, other family members, lodgers or flatmates, or students moving home from university?
  *Answers:* 1 Yes Yes · 2 No Help: breakfast), and expecting to be resident at this address for a period of at least six (6) months.
- **CLSTAT** (Leavers abode)
  Where is [ff_forname {leaver's name}] living now?
  *Answers:* 0 Deceased · 1 Other house/flat · 2 Working away from home · 3 Halls of residence · 4 Boarding school · 5 Prison · 8 Hospital · 9 Care or nursing home · 10 Outside the UK · 11 No fixed abode · 97 Other type of accommodation
- **CLSTATO** (Other leavers abode)
  What other type of accommodation is that? Interviewer WRITE IN OTHER ACCOMMODATION TYPE Instruction:
- **DIEPRISMTH** (Month to prison or died)
  In what month and year did [leaver's name] go to prison? {if CLSTAT = 5} I am sorry to hear about [leaver's name] . In which month and year did that happen? {if CLSTAT = 0} Interviewer ENTER MONTH Instruction:
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **DIEPRISYR** (Year to prison or died)
  Year Delete
- **INCLUD** (Absence check)
  In Understanding Society, we would normally include someone away at boarding school {if CLSTAT = 4} / working away from home {if CLSTAT = 2} as part of this household if it is their main residence. Is this the main residence for [leaver's name{ff_forname}] , even if they are now somewhere else?
  *Answers:* 1 Yes Yes · 2 No Help: (including breakfast), and expecting to be resident at this address for a period of at least six (6) months.
- **STILLRES** (Still resident at issued address)
  Is [ff_forname {leaver's name}] still resident at this address? [ff_address1] [ff_address2] [ff_address3] [ ff_address4] [address5] [ff_postcode]`
  *Answers:* 1 Yes Yes · 2 No
- **STAYWITH** (Who else still resident at issued address)
  Who else is ff_forname {leaver's name}] still resident with?
  *Answers:* 0 None of these people · 1 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy] · 2 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy] · 3 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy] · 4 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy] · 5 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy] · 6 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy] · 7 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy] · 8 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy] · 9 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy] · 10 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy] · 11 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy] · 12 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy] · 13 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy] · 14 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy] · 15 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy] · 16 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy]
- **MOTHR** (Moved with other HH member)
  Did [ff_forname {leaver's name}] move to the same address with any other household members?
  *Answers:* 1 Yes Yes · 2 No
- **MOVEWITH** (PNO of person moved with)
  Who else did [ff_forname {leaver's name}] move with?
  *Answers:* 1 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy] · 2 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy] · 3 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy] · 4 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy] · 5 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy] · 6 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy] · 7 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy] · 8 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy] · 9 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy] · 10 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy] · 11 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy] · 12 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy] · 13 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy] · 14 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy] · 15 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy] · 16 [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] [ff_birthy]
- **LVWHY** (Leavers...Why left)
  Why did [ff_forname {leaver's name}] move or is no longer living with you {if ADDRCHCK = 1 | STILLRES = 1 | PRISHOME = 2} ?
  *Answers:* 2 Separation, Divorce or dissolved Civil Partnership · 3 Left to attend college or university · 11 Returned home from college or university · 6 Left for job · 7 Left to cohabit / Moved in with partner · 8 Marriage or Civil Partnership · 9 To set up own home · 10 Child/Dependent moved with (responsible) adult or carer · 97 Other reason
- **LVWHYO** (Other reason for leaving)
  What other reason was that? Interviewer WRITE IN OTHER REASON Instruction:
- **MOVEMTH** (Month left household)
  In what month and year did [ff_forname {leaver's name}] move or stop living with you? Interviewer ENTER MONTH Instruction:
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **MOVEYR** (Year left Household)
  Year Delete
- **CHMECODE** (Name/address of care/nursing home)
  You mentioned that [ff_forname {leaver's name}'s] has moved into a care or nursing home. We are interested in understanding the changes that happen in people's lives. So that we can use the publicly available information on care and nursing homes, please could you tell me the name of [ff_forname {leaver's name}'s] care or nursing home? Interviewer TYPE IN ANY PART OF CARE/NURSING HOME NAME AND ADDRESS AND THEN Instruction: SELECT THE ANSWER FROM THE DROP DOWN MENU. WHEN YOU HAVE SELECTED THE CORRECT ANSWER PRESS CONTINUE TO CARRY ON. IF NECESSARY TYPE IN MORE DETAIL TO NARROW DOWN THE SELECTION. IF YOU ARE UNABLE TO FIND THE CARE/NURSING HOME IN THE DROP DOWN MENU, SELECT 'NOT LISTED'. IF ASKED WHY CARE/NURSING HOME NAME IS WANTED: HELP Help: We are interested in linking publicly available information on care and nursing homes such as care inspection ratings and staffing levels to understand the effects on resident's lives. The name of the care or nursing home you provide here will be kept confidential.
- **CHMECODEOK**
  Are the details reported below correct? [CARE/NURSING HOME NAME FROM LOOKUP FILE]
  *Answers:* 1 Yes Yes · 2 No
- **CHMENAME**
  Sorry, we don't seem to have the details of [ff_forname {leaver's name}'s] care or nursing home. What is/was the name of their care or nursing home, its address and postcode, or as much detail as you know? {if CHmeCode = 999997} / What are the correct details of [ff_forname {leaver's name}'s] care or nursing home? {if CHmeCodeOK = 2} Interviewer IF ASKED WHY CARE/NURSING HOME NAME IS WANTED SEE HELP Instruction: Help: We are interested in linking publicly available information on care and nursing homes such as care inspection ratings and staffing levels to understand the effects on resident's lives. The name of the care or nursing home you provide here will be kept confidential.
- **CHOMERES2** (Currently resident in care home)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 Does not live in a care home · 1 Lives in a care home
- **CHMEFOUND2**
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 Current care home code not identified via look-up file · 1 Current care home code identified via look-up file
- **CHMECODEFINAL2**
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 No current care home name available · 1 Current care home name available
- **MOVADD1** (Leavers - where moved to)
  Keeping in contact with all participants is very important to us. Please let us know [ff_forname {leaver's name}]'s new details as we may like to ask them to take part in Understanding Society in the future. In giving these details you are not committing [ff_forname {leaver's name}] to take part. All participation is entirely voluntary and they could choose whether or not to participate. {if CLSTAT <> 8} To what address did [ff_forname] move? Interviewer ENTER FIRST LINE OF ADDRESS - HOUSE NUMBER OR NAME AND DETAILS OF Instruction: ROAD(S). IF NOT KNOWN, CODE DON'T KNOW
- **MOVTOWN** (Leavers - new town)
  (To what address did [ff_forname] move?) Interviewer ENTER POSTAL TOWN - THIS IS THE TOWN THAT IMMEDIATELY PRECEDES THE Instruction: POST CODE (OR COUNTRY WHERE THIS IS SHOWN). IF POSTAL TOWN IS NOT KNOWN, CODE DON'T KNOW.
- **MOVPCOD** (Leavers - new postcode)
  What are [ff_forname] ’s new contact details?.
- **MOVCTRY** (Leavers - new country)
  Use drop down list for response options Text What are [ff_forname] ’s new contact details?.
  *Answers:* 1 England · 2 Wales · 3 Scotland · 4 Northern Ireland · 5 Somewhere outside of the UK
- **MOVAREA** (Leavers - new area)
  What area did [ff_forname {leaver's name}] move to? Any information, such as the house or road, village, town, county, region or country would be helpful.
- **MOVETEL** (Leavers - contact telephone number)
  What is [ff_forname {leaver's name}] 's contact telephone number? Interviewer USE NUMBERS ONLY. DO NOT TYPE ANY SPACES OR DASHES. Instruction: IF NOT KNOWN, CODE DON'T KNOW. IF NOT PREPARED TO GIVE IT TO YOU, CODE REFUSED.
- **MVHASEMAIL** (Leavers - contact e-mail)
  What is [ff_forname {leaver's name}] 's contact email address?
  *Answers:* 1 Record e-mail address · 2 Respondent has no e-mail address
- **MVEMAILENT** (Email entry pre-amble)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Continue Continue
- **MVEMAIL** (E-mail address)
  Please enter [ff_forname {leaver's name}] 's e-mail address here.
- **MVEMAIL2** (E-mail address second entry)
  Please re-enter [ff_forname {leaver's name}] 's e-mail address.
- **MVEMAILEND**
  Thank you! Please return the laptop to the interviewer. Interviewer ENTER INTERVIEWER SERIAL NUMBER TO CONTINUE. Instruction:
- **CURSTAT** (Current Residential Status flag)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Resident/living here · 2 Absent/temporarily away · 4 Not resident, having moved · 7 Deceased
- **CORDET** (Correct details check)
  We just need to check that we have the name and date of birth correct for all current household members. Please confirm, for each person, if the following information is all correct. Interviewer READ OUT EACH LINE AND CODE IF CORRECT. Instruction:
  *Answers:* 1 [ff_ttl] [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] · 2 [ff_ttl] [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] · 3 [ff_ttl] [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] · 4 [ff_ttl] [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] · 5 [ff_ttl] [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] · 6 [ff_ttl] [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] · 7 [ff_ttl] [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] · 8 [ff_ttl] [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] · 9 [ff_ttl] [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm] · 10 [ff_ttl] [ff_forname] [ff_surname] , [ff_birthd] [ff_birthm]
- **NEWPER** (New Person Status flag)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 New entrant, never interviewed · 2 Rejoiner/Joiner - prior household member PID found · 3 Rejoiner/Joiner - prior household member PID not found/Rejoiner - not prior household member · 4 Continuing issued sample member · 5 Mover/DK/REF
- **PNO** (PNO)
  (No question wording: the interviewer enters it or the program computes it.)
- **HHSIZE** (Number of people in household)
  (No question wording: the interviewer enters it or the program computes it.)
- **CNAME** (Correct first name)
  What is the correct first name, or given name? (Details collected previously: [TITLE] , [NAME] , [SURNAME] , [DOB] ) Interviewer ENTER CORRECT FIRST NAME Instruction: IF THE NAME IS CORRECT, CLICK TO CONTINUE
- **CSNAME** (Correct surname)
  What is the correct surname, or family name? (Details collected previously: [TITLE] [NAME] [SURNAME] , [DOB] ) Interviewer ENTER CORRECT SURNAME Instruction: IF THE NAME IS CORRECT, CLICK TO CONTINUE
- **CTITLE** (Correct title)
  What is the correct title? (Details collected previously: [TITLE] , [NAME] , [SURNAME] , [DOB] ) Interviewer SELECT CORRECT TITLE Instruction:
  *Answers:* 1 Mr · 2 Master · 3 Mrs · 4 Ms · 5 Miss · 7 Mx · 6 Other title Other title
- **CTITLEX** (if other title used)
  What is the correct title? (Details collected previously: [TITLE] , [NAME] , [SURNAME] , [DOB] )
- **CDOBD** (Correct DOB day)
  What is [your] / [NAME's] / [ff_forname's] date of birth? Interviewer ENTER DAY OF MONTH Instruction: IF THE DAY OF MONTH IS CORRECT, CLICK TO CONTINUE.
- **CDOBM** (Correct DOB month)
  What is [your] / [NAME's] / [ff_forname's] date of birth? (Details collected previously: [TITLE] , [NAME] , [SURNAME] , [DOB] ) Interviewer ENTER MONTH Instruction: IF THE MONTH IS CORRECT, CLICK TO CONTINUE.
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **CDOBY** (Correct DOB year)
  What is [your] / [NAME's] / [ff_forname's] date of birth? (Details collected previously: [TITLE] , [NAME] , [SURNAME] , [DOB] )
- **CAGEIF** (Correct age last birthday)
  What was [NAME] / [ff_forname] ’s age at their last birthday? If you don't know, please give your best estimate.
- **SEX** (Sex)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Male · 2 Female Female
- **BIRTHD** (DOB Day)
  (No question wording: the interviewer enters it or the program computes it.)
- **BIRTHM** (DOB Month)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **BIRTHY** (DOB year)
  (No question wording: the interviewer enters it or the program computes it.)
- **DVAGE** (Age)
  (No question wording: the interviewer enters it or the program computes it.)
- **MARSTAT** (Legal marital status)
  Since personal circumstances can change over time, we would just like to check some important information. What is [[NAME] ’s / [CNAME] ’s / [ff_forname] ’s / [your] ] legal marital status? Interviewer CODE FIRST THAT APPLIES Instruction: RECORD LEGAL MARITAL STATUS EVEN IF E.G. DIVORCED BUT COHABITING IN CURRENT HOUSEHOLD
  *Answers:* 1 Single and never married or never in a legally recognised Civil Partnership · 2 Married · 3 A Civil Partner in a legally recognised Civil Partnership · 4 Separated but legally married · 5 Divorced · 6 Widowed · 7 SPONTANEOUS: Separated from Civil Partner · 8 SPONTANEOUS: A former Civil Partner, the Civil Partnership legally dissolved · 9 SPONTANEOUS: A surviving Civil Partner (partner having died) Help: qualification to this aim is that you should not probe the answer 'separated'. Should a respondent query the term, explain that it covers any person whose spouse is living elsewhere because of estrangement (whether the separation is legal or not). Ignore temporary absences, e.g. on oil rig. A person whose spouse has been working away from home for over 6 months, e.g. on a contract overseas or in the armed forces, should still be coded as married and living with husband/wife if the separation is not permanent.
- **LIVESP** (Live with spouse)
  Does [ [NAME] ’s / [CNAME] ’s / [ff_forname] ’s / [your] ] spouse or civil partner live with [ [NAME] / [CNAME] / [you] ] in this household? Interviewer ASK OR RECORD Instruction:
  *Answers:* 1 Yes Yes · 2 No
- **LIVEWITH** (Live with someone as a couple)
  And, [are you / is [NAME] / is [CNAME] / is [ff_forname] ] living with someone in this household as a couple?
  *Answers:* 1 Yes Yes · 2 No Help: together as a couple. You may code No without asking the question ONLY if all members of the household are too closely related for any to be living together in a de facto marital relationship.
- **EMPLOY** (In paid employment)
  [Are you] / [Is [NAME] / [ff_forname] ] in paid employment?
  *Answers:* 1 Yes Yes · 2 No
- **RELCONF** (Confirm relationship amongst HH members)
  We just need to confirm the relationships amongst the household members. So, starting with [NAME (DOBD/M/Y) / you] can you indicate whether these are correct? [NAME (DOBD/M/Y) / You] [is / are] [your/[NAME (DOBD/M/Y)]'s] [ff_ro] { if first time through the loop} And for [NAME (DOBD/M/Y) / you] can you tell me whether these are correct? [NAME (DOBD/M/Y) / You] [is / are] [your/[NAME (DOBD/M/Y)'s] [ff_ro] {if second and all subsequent times through the loop} Interviewer READ OUT, CONFIRM YES OR NO FOR EACH. Instruction:
  *Answers:* 1 Yes Yes · 2 No Help: THE COHABITING COUPLE WERE MARRIED.
- **R1** (Relationships of household members)
  [NAME (DOBD/M/Y)] [You] [is / are] [your] [NAME (DOBD/M/Y)'s] ...
  *Answers:* 1 Husband/Wife · 2 Partner/Cohabitee · 3 Civil Partner · 4 Biological son/daughter · 5 Adopted son/daughter · 7 Stepson/stepdaughter · 9 BIological parent · 10 Adoptive parent · 12 Step-parent · 14 Biological brother/sister · 15 Half-brother/sister · 16 Step-brother/sister · 17 Adopted brother/sister · 20 Grand-child · 21 Grand-parent · 96 None of the above Help: ONE PERSON. PLEASE ASK IN EVERY CASE. YOU SHOULD NOT MAKE ASSUMPTIONS ABOUT ANY RELATIONSHIP. TREAT RELATIVES OF COHABITING MEMBERS OF THE HOUSEHOLD AS THOUGH THE COHABITING COUPLE WERE MARRIED. ASK RESPONDENT TO GIVE THE NUMBER ON THE CARD RATHER THAN THE RELATIONSHIP
- **R2** (Relationships of household members)
  [NAME (DOBD/M/Y)] [You] [is / are] [your] [NAME (DOBD/M/Y)'s] ...
  *Answers:* 8 Son-in-law/daughter-in-law · 13 Parent-in-law · 19 Brother-in-law/Sister-in-law Brother-in-law/Sister-in-law · 6 Foster child · 11 Foster parent · 18 Foster brother/sister · 32 Legal child · 33 Legal parent · 22 Cousin · 23 Aunt/uncle · 24 Niece/Nephew · 25 Other relative · 26 Employee · 27 Employer · 28 Lodger/Boarder/Tenant · 29 Landlord/Landlady · 30 Other non-relative Help: THAN ONE PERSON. PLEASE ASK IN EVERY CASE. YOU SHOULD NOT MAKE ASSUMPTIONS ABOUT ANY RELATIONSHIP. TREAT RELATIVES OF COHABITING MEMBERS OF THE HOUSEHOLD AS THOUGH THE COHABITING COUPLE WERE MARRIED. ASK RESPONDENT TO GIVE THE NUMBER ON THE CARD RATHER THAN THE RELATIONSHIP
- **R** (Relationships of household members)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Husband/Wife · 2 Partner/Cohabitee · 3 Civil Partner · 4 Biological son/daughter · 5 Adopted son/daughter · 6 Foster child · 7 Stepson/stepdaughter · 8 Son-in-law/daughter-in-law · 9 Biological parent · 10 Adoptive parent · 11 Foster parent · 12 Step-parent · 13 Parent-in-law · 14 Biological brother/sister · 15 Half-brother/sister · 16 Step-brother/sister · 17 Adopted brother/sister · 18 Foster brother/sister · 19 Brother-in-law/Sister-in-law Brother-in-law/Sister-in-law · 20 Grand-child · 21 Grand-parent · 22 Cousin · 23 Aunt/Uncle · 24 Niece/Nephew · 25 Other relative · 26 Employee · 27 Employer · 28 Lodger/Boarder/Tenant · 29 Landlord/Landlady · 30 Other non-relative · 32 Legal child · 33 Legal parent
- **HHLANG** (Anyone in HH need translated interview)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Yes Yes · 2 No
- **LINGUA** (Language translation needed in)
  In which language would you/ [NAME] like to be interviewed?
  *Answers:* 2 Bengali · 4 Gujarati · 10 Polish · 11 Portuguese · 5 Punjabi: Gurmukhi · 6 Punjabi: Urdu · 12 Turkish · 8 Urdu · 9 Welsh · 97 Other language
- **EMAILINTRO** (Household grid email introduction)
  To make it easier to keep in touch and communicate about the study, including possible opportunities to complete the survey on-line, we would like to collect everyone’s email address.
  *Answers:* 1 Continue Continue
- **HHEMAIL** (Household grid email request)
  What is [NAME's] email address? Interviewer CODE HERE AND ENTER EMAIL ADDRESS AT NEXT SCREEN Instruction:
  *Answers:* 1 Has email address · 2 Does not have an email address · 3 Don't know
- **HHEMAILADD** (Household grid email address)
  HHEMAILADD to appear on-screen above HHEMAIL. HHEMAIL Option 1 is computed for CAWI, not shown on screen. Text What is [NAME's] email address? Delete
- **HHEMAILADD2** (Email address check)
  To make sure we have the correct email address, could you please give me [NAME's] email again?
- **RESPEMAILCONF** (Respondent email address check)
  Finally can we confirm your email. Is it [ff_remail] ?
  *Answers:* 1 Yes Yes · 2 No
- **RESPEMAIL** (Respondent email request)
  What is your email address? Interviewer CODE HERE AND ENTER EMAIL ADDRESS AT NEXT SCREEN Instruction:
  *Answers:* 1 Has email address · 2 Does not have an email address · 3 Don't know
- **RESPEMAILADD** (Respondent email address)
  Post-text Interviewer instruction
- **RESPEMAILADD2** (Respondent email address 2)
  To make sure we have the correct email address, could you please give me your email again?
- **HHQREF** (Household Questionnaire Ref Person)
  Who in this household is responsible for paying the bills, such as rent, mortgage, gas or electricity? Interviewer IF MORE THAN ONE PERSON IS RESPONSIBLE, PLEASE SELECT EACH PERSON BELOW. Instruction:
  *Answers:* 0 Person responsible for paying the bills does not live in household · 1 [hhgrid.hhgrid.name where Person number 1 hhgrid.hhgrid.pno = 1] · 2 [hhgrid.hhgrid.name where Person number 2 hhgrid.hhgrid.pno = 2] · 3 [hhgrid.hhgrid.name where Person number 3 hhgrid.hhgrid.pno = 3] · 4 [hhgrid.hhgrid.name where Person number 4 hhgrid.hhgrid.pno = 4] · 5 [hhgrid.hhgrid.name where Person number 5 hhgrid.hhgrid.pno = 5] · 6 [hhgrid.hhgrid.name where Person number 6 hhgrid.hhgrid.pno = 6] · 7 [hhgrid.hhgrid.name where Person number 7 hhgrid.hhgrid.pno = 7] · 8 [hhgrid.hhgrid.name where Person number 8 hhgrid.hhgrid.pno = 8] · 9 [hhgrid.hhgrid.name where Person number 9 hhgrid.hhgrid.pno = 9] · 10 [hhgrid.hhgrid.name where Person number 10 hhgrid.hhgrid.pno = 10] · 11 [hhgrid.hhgrid.name where Person number 11 hhgrid.hhgrid.pno = 11] · 12 [hhgrid.hhgrid.name where Person number 12 hhgrid.hhgrid.pno = 12] · 13 [hhgrid.hhgrid.name where Person number 13 hhgrid.hhgrid.pno = 13] · 14 [hhgrid.hhgrid.name where Person number 14 hhgrid.hhgrid.pno = 14] · 15 [hhgrid.hhgrid.name where Person number 15 hhgrid.hhgrid.pno = 15] · 16 [hhgrid.hhgrid.name where Person number 16 hhgrid.hhgrid.pno = 16]
- **HHELIG** (Household Questionnaire Respondent)
  (No question wording: the interviewer enters it or the program computes it.)
- **ADRESP** (Respondent adult for child under 18)
  (No question wording: the interviewer enters it or the program computes it.)
- **UTINFO** (Follow-up on untraced split-off hhs)
  The last time we interviewed at this household, we learned that [ff_forname ff_surname (list each ff_potrejoiner)] had left. We have been unable to locate them but would still like to speak to them. Do you have any information about how to contact them?
  *Answers:* 1 Yes · 2 No · 3 SPONTANEOUS: Listed sample members unknown to respondent · 4 Has rejoined household
- **UTTYPE** (Info available for untraced split-off hh)
  Do you have an address, telephone number, e-mail address or some other type of information for [ff_forname ff_surname and/or ff_forname ff_surname and/or ff_forname ff_surname]? Interviewer SELECT ALL THAT APPLY Instruction:
  *Answers:* 1 Address · 2 Phone number · 3 E-mail address · 97 Other information Other information
- **UTADD1** (Untraced split-off hh address)
  Please tell me the first line of their address. Interviewer ENTER FIRST LINE OF ADDRESS - HOUSE NUMBER OR NAME AND DETAILS OF Instruction: ROAD(S). IF NOT KNOWN, CODE DON'T KNOW
- **UTTOWN** (Untraced split-off hh town)
  And in which town is that? Interviewer ENTER POSTAL TOWN. IF POSTAL TOWN IS NOT KNOWN, CODE DON'T KNOW Instruction:
- **UTPCODE** (Untraced split-off hh postcode)
  And the postcode please if you know it. Interviewer ENTER POSTAL CODE. IF COMPLETE POSTAL CODE IS NOT KNOWN, CODE DON'T Instruction: KNOW
- **UTAREA** (Untraced split-off hh area)
  Could you tell us either the village, town county or region they moved to, if they moved abroad could you tell us what country they went to? Interviewer PROBE FOR AREA. IF HOUSE AND ROAD NOT KNOWN, PROBE FOR VILLAGE, Instruction: TOWN, COUNTY, REGION. ATTEMPT TO GAIN AS FULL ADDRESS INFORMATION AS POSSIBLE. IF MOVED ABROAD, RECORD COUNTRY.
- **UTTEL1** (Untraced split-off hh phone 1)
  What is their telephone number? Interviewer USE NUMBERS ONLY. DO NOT TYPE ANY SPACES OR DASHES. Instruction: IF NOT KNOWN, CODE DON'T KNOW.
- **UTTEL2** (Untraced split-off hh phone 2)
  Would you have a second telephone number, for example a work, mobile or landline number? Interviewer USE NUMBERS ONLY. DO NOT TYPE ANY SPACES OR DASHES. Instruction: IF NOT KNOWN, CODE DON'T KNOW.
- **UTEMAIL** (Untraced split-off hh e-mail address)
  What is their e-mail address? Interviewer ENTER E-MAIL ADDRESS Instruction:
- **UTOTHER** (Untraced split-off hh other information)
  Please tell us is there any other information which you think might be useful? Interviewer ENTER OTHER INFORMATION HERE Instruction:
- **CHSATPR2** (Satisfaction with care home)
  Overall, how satisfied or dissatisfied are you with the care and support [NAME] receives at [CHMECODEFINAL2] {if CHMEFOUND2 = 1} [their care or nursing home] {if CHMEFOUND2 = 0} ?
  *Answers:* 1 Very dissatisfied · 2 Somewhat dissatisfied · 3 Neither satisfied nor dissatisfied · 4 Somewhat satisfied · 5 Very satisfied
- **CHSATCHRES2** (Satisfaction with care home: proxy)
  Overall, how satisfied or dissatisfied do you think [NAME] is with the care and support they receive at [CHMECODEFINAL2] {if CHMEFOUND2 = 1} [their care or nursing home] {if CHMEFOUND2 = 0} ?
  *Answers:* 1 Very dissatisfied · 2 Somewhat dissatisfied · 3 Neither satisfied nor dissatisfied · 4 Somewhat satisfied · 5 Very satisfied
- **WHODEALCH2**
  Now a few questions about paying for the care [NAME] receives at [CHMECODEFINAL2] {if CHMEFOUND2 = 1} [their care or nursing home] {if CHMEFOUND2 = 0}. Does [NAME] usually deal with paying for their care or does a family member or friend manage this for them? Interviewer OPEN CODE. PROBE IF NECESSARY Instruction:
  *Answers:* 1 [NAME] deals with this all him/herself · 2 [NAME] knows about some of it but not all · 3 [NAME] does not deal with this at all
- **WHODEALCHPNO2**
  Who else deals with paying for [NAME's] care?
  *Answers:* 0 Non-household member · 1 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 1} · 2 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 2} · 3 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 3} · 4 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 4} · 5 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 5} · 6 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 6} · 7 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 7} · 8 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 8} · 9 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno =9} · 10 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = Person number 10 10} · 11 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = Person number 11 11} · 12 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = Person number 12 12} · 13 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = Person number 13 13} · 14 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = Person number 14 14} · 15 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = Person number 15 15} · 16 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = Person number 16 16}
- **INCASSCH2** (Care home: income assessment for care)
  Has the local authority or council made an assessment of what [NAME] can afford for any of their care needs? This is sometimes called an income assessment or means testing.
  *Answers:* 1 Yes, had an income assessment · 2 No
- **CHRESPAYS2** (CH resident covers care costs)
  Does [NAME] pay or give any money for the care and support provided by [CHMECODEFINAL2] {if CHMEFOUND2 = 1} [their care or nursing home] {if CHMEFOUND2 = 0}? Please include any contributions made from income, savings, pensions or assets.
  *Answers:* 1 Yes, they cover all the cost · 2 Yes, they cover some of the cost · 3 No
- **ADDPAYCH2**
  And in addition to what [NAME] pays {if CHRESPAYS2 = 1} As far as you are aware {if CHRESPAYS2 = 2|3|DK|REF} , does anyone else or any organisations pay or give money to [CHMECODEFINAL2] {if CHMEFOUND2 = 1} [their care or nursing home] {if CHMEFOUND2 = 0} for the care that [NAME] receives - for example the council, the NHS or a family member?
  *Answers:* 1 Yes, the council, local authority, social services, or NHS/health services · 2 Yes, a relative or friend with their own money · 3 Yes, other · 4 No, nobody else pays
- **CHSF12** (General health)
  In general, would you say [NAME] 's health is... Interviewer READ OUT Instruction: CODE ONE ONLY
  *Answers:* 1 Excellent · 2 Very good Very good · 3 Good · 4 Fair · 5 or Poor?
- **CHHEALTH2** (Long-standing illness or disability)
  Does [NAME] have any long-standing physical or mental impairment, illness or disability? By 'long-standing' I mean anything that has troubled [NAME] over a period of at least 12 months or that is likely to trouble [NAME] over a period of at least 12 months.
  *Answers:* 1 Yes Yes · 2 No Help:
- **CHDISDIFB** (Type of impairment or disability)
  [Even though [NAME] doesn't have any long-standing health problems, does {if CHHEALTH2 = 2} / Does {if CHHEALTH2 <> 2} [NAME] have any health problems or disabilities that mean they have substantial difficulties with any of the following areas of their life? Interviewer PROBE FOR ANY OTHERS Instruction: CODE ALL THAT APPLY
  *Answers:* 1 Mobility (moving around at home and walking) · 2 Lifting, carrying or moving objects · 3 Manual dexterity (using their hands to carry out everyday tasks) · 4 Continence (bladder and bowel Continence (bladder and bowel control) control) · 5 Hearing (apart from using a standard hearing aid) · 6 Sight (apart from wearing standard Sight (apart from wearing standard glasses) glasses) · 7 Communication or speech Communication or speech problems problems · 8 Memory or ability to concentrate, learn or understand · 9 Recognising when they are in physical danger · 10 Their physical co-ordination (e.g. Their physical co-ordination (e.g. balance) balance) · 11 Difficulties with own personal care (e.g. Difficulties with own personal care getting dressed, taking a bath or shower) · 12 Other health problem or disability · 96 None of these
- **CHOMESTILL** (Follow-up on previous wave care home mover)
  Last time we interviewed at this household, we learned that [ff_forname ff_surname (ff_CHmeMover's name)] had moved into a care or nursing home. Can we just check, does [ff_forname (ff_CHmeMover's name)] still live in a care or nursing home?
  *Answers:* 1 Yes Yes · 2 No
- **CHOMENOSTILL**
  May we ask what has happened to [ff_forname (ff_CHmeMover's name)] ?
  *Answers:* 1 Deceased · 2 Living elswhere Living elswhere
- **DIECHMTH** (Month care home leaver died)
  We are sorry to hear about [ff_forname (ff_CHmeMover's name)] . In which month and year did that happen? Interviewer ENTER MONTH Instruction:
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **DIECHYR** (Year care home leaver died)
  Year Delete
- **CHLVADD1** (Care home leaver address)
  What is [ff_forname ff_surname (ff_CHmeMover's name)] current address? Interviewer ENTER FIRST LINE OF ADDRESS - HOUSE NUMBER OR NAME AND DETAILS OF Instruction: ROAD(S). IF NOT KNOWN, CODE DON'T KNOW
- **CHLVTOWN** (Care home leaver town)
  And in which town is that? Interviewer ENTER POSTAL TOWN. IF POSTAL TOWN IS NOT KNOWN, CODE DON'T KNOW Instruction:
- **CHLVPCOD** (Care home leaver postcode)
  And the postcode please if you know it. Interviewer ENTER POSTAL CODE. IF COMPLETE POSTAL CODE IS NOT KNOWN, CODE DON'T Instruction: KNOW
- **CHLVAREA** (Care home leaver area)
  Could you tell us either the village, town county or region they moved to? Interviewer PROBE FOR AREA. IF HOUSE AND ROAD NOT KNOWN, PROBE FOR VILLAGE, Instruction: TOWN, COUNTY, REGION. ATTEMPT TO GAIN AS FULL ADDRESS INFORMATION AS POSSIBLE.
- **CHMENAMECHK** (Fed forward care home name check)
  Does [ff_forname ff_surname (ff_CHmeMover's name)] still live at [ff_CHMECODEFINAL] ?
  *Answers:* 1 Yes Yes · 2 No
- **CHMECODEN** (Name/address of care/nursing home)
  We are interested in understanding the changes that happen in people's lives. So that we can use the publicly available information on care and nursing homes, please could you tell me the name of [ff_forname {ff_CHmeMover's name}] 's care or nursing home? Interviewer TYPE IN ANY PART OF CARE/NURSING HOME NAME AND ADDRESS AND THEN Instruction: SELECT THE ANSWER FROM THE DROP DOWN MENU. WHEN YOU HAVE SELECTED THE CORRECT ANSWER PRESS CONTINUE TO CARRY ON. IF NECESSARY TYPE IN MORE DETAIL TO NARROW DOWN THE SELECTION. IF YOU ARE UNABLE TO FIND THE CARE/NURSING HOME IN THE DROP DOWN MENU, TYPE THE FULL NAME OF THE CARE/NURSING HOME AND AS MUCH OF THE ADDRESS AS POSSIBLE INTO THE BOX AND PRESS CONTINUE TO CARRY ON. IF ASKED WHY CARE/NURSING HOME NAME IS WANTED: HELP Help: We are interested in linking publicly available information on care and nursing homes such as care inspection ratings and staffing levels to understand the effects on resident's lives. The name of the care or nursing home you provide here will be kept confidential.
- **CHMECODEOKN**
  Are the details reported below correct? [CARE/NURSING HOME NAME FROM LOOKUP FILE]
  *Answers:* 1 Yes Yes · 2 No
- **CHMENAMEN**
  Sorry, we don't seem to have the details of [ff_forname {ff_CHmeMover's name}]'s care or nursing home. What is/was the name of their care or nursing home, its address and postcode, or as much detail as you know? {if CHmeCode = 999997} / What are the correct details of [ff_forname {ff_CHmeMover's name}]'s care or nursing home? {if CHmeCodeOK = 2} Interviewer IF ASKED WHY CARE/NURSING HOME NAME IS WANTED SEE HELP Instruction: Help: We are interested in linking publicly available information on care and nursing homes such as care inspection ratings and staffing levels to understand the effects on resident's lives. The name of the care or nursing home you provide here will be kept confidential.
- **CHOMERES** (Currently resident in care home)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 Does not live in a care home · 1 Lives in a care home
- **CHMEFOUND**
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 Current care home code not identified via look- Current care home code not identified via look- up file · 1 Current care home code identified via look-up file
- **CHMECODEFINAL** (Current care home name available)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 No current care home name available · 1 Current care home name available
- **CHSATPR** (Satisfaction with care home)
  Overall, how satisfied or dissatisfied are you with the care and support [NAME] receives at [CHMECODEFINAL] {if CHMEFOUND = 1} [their care or nursing home] {if CHMEFOUND = 0}?
  *Answers:* 1 Very dissatisfied · 2 Somewhat dissatisfied · 3 Neither satisfied nor dissatisfied · 4 Somewhat satisfied · 5 Very satisfied
- **CHSATCHRES** (Satisfaction with care home: proxy)
  Overall, how satisfied or dissatisfied do you think [NAME] is with the care and support they receive at [CHMECODEFINAL] {if CHMEFOUND = 1} [their care or nursing home] {if CHMEFOUND = 0}?
  *Answers:* 1 Very dissatisfied · 2 Somewhat dissatisfied · 3 Neither satisfied nor dissatisfied · 4 Somewhat satisfied · 5 Very satisfied
- **WHODEALCH** (Care home: Who deals with care payments)
  Now a few questions about paying for the care [NAME] receives at [CHMECODEFINAL] {if CHMEFOUND = 1} [their care or nursing home] {if CHMEFOUND = 0}. Does [NAME] usually deal with paying for their care or does a family member or friend manage this for them? Interviewer OPEN CODE. PROBE IF NECESSARY Instruction:
  *Answers:* 1 [NAME] deals with this all him/herself · 2 [NAME] knows about some of it but not all · 3 [NAME] does not deal with this at all
- **WHODEALCHPNO**
  Who else deals with paying for [NAME's] care?
  *Answers:* 0 Non-household member · 1 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 1} · 2 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 2} · 3 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 3} · 4 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 4} · 5 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 5} · 6 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 6} · 7 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 7} · 8 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 8} · 9 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno =9} · 10 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = Person number 10 10} · 11 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = Person number 11 11} · 12 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = Person number 12 12} · 13 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = Person number 13 13} · 14 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = Person number 14 14} · 15 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = Person number 15 15} · 16 {hhgrid.hhgrid.name where hhgrid.hhgrid.pno = Person number 16 16}
- **INCASSCH** (Care home: income assessment for care)
  Has the local authority or council made an assessment of what [NAME] can afford for any of their care needs? This is sometimes called an income assessment or means testing.
  *Answers:* 1 Yes, had an income assessment · 2 No
- **CHRESPAYS** (CH resident covers care costs)
  Does [NAME] pay or give any money for the care and support provided by [CHMECODEFINAL] {if CHMEFOUND = 1} [their care or nursing home] {if CHMEFOUND = 0}? Please include any contributions made from income, savings, pensions or assets.
  *Answers:* 1 Yes, they cover all the cost · 2 Yes, they cover some of the cost · 3 No
- **ADDPAYCH** (Other payment providers for care home costs)
  And in addition to what [NAME] pays {if CHRESPAYS = 1} As far as you are aware {if CHRESPAYS = 2|3|DK|REF} , does anyone else or any organisations pay or give money to [CHMECODEFINAL] {if CHMEFOUND = 1} [their care or nursing home] {if CHMEFOUND = 0} for the care that [NAME] receives - for example the council, the NHS or a family member?
  *Answers:* 1 Yes, the council, local authority, social services, or NHS/health services · 2 Yes, a relative or friend with their own money · 3 Yes, other · 4 No, nobody else pays
- **CHSF1** (General health)
  In general, would you say [NAME] 's health is... Interviewer READ OUT Instruction: CODE ONE ONLY
  *Answers:* 1 Excellent · 2 Very good Very good · 3 Good · 4 Fair · 5 or Poor?
- **CHHEALTH** (Long-standing illness or disability)
  Does [NAME] have any long-standing physical or mental impairment, illness or disability? By 'long- standing' I mean anything that has troubled [NAME] over a period of at least 12 months or that is likely to trouble [NAME] over a period of at least 12 months.
  *Answers:* 1 Yes Yes · 2 No Help:
- **CHDISDIF** (Type of impairment or disability)
  Even though [NAME] doesn't have any long-standing health problems, does {if CHHEALTH = 2} / Does {if CHHEALTH <> 2} [NAME] have any health problems or disabilities that mean they have substantial difficulties with any of the following areas of their life? Interviewer PROBE FOR ANY OTHERS Instruction: CODE ALL THAT APPLY
  *Answers:* 1 Mobility (moving around at home and Mobility (moving around at home and walking) walking) · 2 Lifting, carrying or moving objects · 3 Manual dexterity (using their hands to carry out everyday tasks) · 4 Continence (bladder and bowel Continence (bladder and bowel control) control) · 5 Hearing (apart from using a standard hearing aid) · 6 Sight (apart from wearing standard Sight (apart from wearing standard glasses) glasses) · 7 Communication or speech problems · 8 Memory or ability to concentrate, learn or understand · 9 Recognising when they are in Recognising when they are in physical danger physical danger · 10 Their physical co-ordination (e.g. Their physical co-ordination (e.g. balance) balance) · 11 Difficulties with own personal care (e.g. getting Difficulties with own personal care dressed, taking a bath or shower) · 12 Other health problem or disability · 96 None of these
- **CONADD1CHK** (CATI/CAWI mover HH address confirmation)
  Is this now your current address? [ff_address1] [ff_address2] [ff_address3] [ff_address4] , [ff_address5] [ff_postcode] Interviewer PLEASE READ THE ADDRESS AND CONFIRM IT IS CORRECT Instruction: GO BACK AND CHANGE IF NOT CORRECT
  *Answers:* 1 Address correct · 2 Address NOT correct Address NOT correct
- **ALLADD1** (CATI/CAWI mover HH address line 1)
  Earlier you said that you are not currently living at this address. [ff_address1] [ff_address2] [ff_address3] [ff_address4] , [ff_address5] [ff_postcode] What is your current address? Interviewer ENTER FIRST LINE OF ADDRESS Instruction:
- **ALLADD2** (CATI/CAWI mover HH address line 2)
  Post-text Interviewer instruction
- **ALLADD3** (CATI/CAWI mover HH address line 3)
  Post-text Interviewer instruction
- **ALLADD4** (CATI/CAWI mover HH address line 4)
  Post-text Interviewer instruction
- **ALLPCODE** (CATI/CAWI mover HH postcode)
  Post-text Interviewer instruction
- **CONADD1** (CATI/CAWI mover HH address confirmation)
  Is this now your current address? [alladd1] [alladd2] [alladd3] [alladd4] [AllPCode] Interviewer PLEASE READ THE ADDRESS AND CONFIRM IT IS CORRECT Instruction: GO BACK AND CHANGE IF NOT CORRECT
  *Answers:* 1 Address correct · 2 Address NOT correct Address NOT correct
- **DWLTYPE** (Type of accommodation)
  Is this property...
  *Answers:* 1 a house or bungalow · 2 a purpose built flat or maisonette · 3 a converted flat or maisonette · 4 a dwelling with business premises · 5 a bedsit · 6 Sheltered accommodation · 7 Institutional accommodation · 8 Or something else?
- **INSTDET** (Type of institutional accommodation)
  What type of institutional accommodation is it?
- **HOUSEBUN** (Type of house/bungalow)
  And is your accommodation…
  *Answers:* 1 Detached · 2 Semi-detached Semi-detached · 3 an end terrace · 4 or terraced?
- **PURPOSEBLT** (Fewer than 10 dwellings in building)
  Are there fewer than 10 dwellings in your building or are there 10 or more?
  *Answers:* 1 Fewer than 10 dwellings · 2 10 or more dwellings
- **BEDSITS** (Bedsit in a building with fewer than 10 dwellings)
  Is your bedsit in a building with fewer than 10 dwellings, 10 or more dwellings or is it a single occupancy building?
  *Answers:* 1 fewer than 10 · 2 10 or more dwellings · 3 single occupancy
- **REGIONCHK** (Region check for movers)
  Can we just check, which Country are you living in? Options 1 England 2 Wales 3 Scotland 4 Northern Ireland 5 Somewhere outside of the UK Delete
  *Answers:* 1 England · 2 Wales · 3 Scotland · 4 Northern Ireland Northern Ireland
- **REGION** (Region computed)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 England · 2 Wales · 3 Scotland · 4 Northern Ireland Northern Ireland
- **HHGRIDCOMPLETE** (HHGrid completed)
  Thanks for telling us a few things about the people you live with. Interviewer THAT IS THE END OF THE HOUSEHOLD GRID. THE SCREENS FOR EACH ADULT ARE NOW Instruction: AVAILABLE VIA THE EREP GRID. YOU CAN CHOOSE WHETHER TO COMPLETE THE HOUSEHOLD QUESTIONNAIRE WITH THE PERSON THAT YOU ARE CURRENTLY TALKING TO, OR YOU CAN CONDUCT THIS PERSON'S INDIVIDUAL QUESTIONNAIRE.
  *Answers:* 1 Continue Continue

### Module: gridvariables (74 questions)

- **RJRFLAG** (Rejoiner to household)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 No · 1 Yes Yes
- **PENSIONER** (Respondent is of pensionable age)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 No · 1 Yes Yes
- **BUTYPE** (Benefit Unit type)
  (No question wording: the interviewer enters it or the program computes it.)
- **LIVPAR** (Living at home with parent(s))
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Yes Yes · 2 No
- **HGPART** (PNO of husband/wife/CP)
  (No question wording: the interviewer enters it or the program computes it.)
- **HGBIOM** (PNO of biological mother)
  (No question wording: the interviewer enters it or the program computes it.)
- **HGBIOF** (PNO of biological father)
  (No question wording: the interviewer enters it or the program computes it.)
- **HGBIOAD1**
  (No question wording: the interviewer enters it or the program computes it.)
- **HGBIOAD2** (PNO of second biological or adoptive parent)
  (No question wording: the interviewer enters it or the program computes it.)
- **HGADOPTM** (PNO of adoptive/legal mother)
  (No question wording: the interviewer enters it or the program computes it.)
- **HGADOPTF** (PNO of adoptive/legal father)
  (No question wording: the interviewer enters it or the program computes it.)
- **NEWMUM** (Biological mother of a new entrant baby)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 Not a biological mother of new entrant baby · 1 Biological mother of a new entrant baby
- **NEWDAD** (Biological father of a new entrant baby)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 Not a biological father of new entrant baby · 1 Biological father of a new entrant baby
- **RESPM16** (Mother of a child under 16)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 Not a mother of a child under · 16 16 · 1 Mother of a child under 16
- **RESPF16** (Father of a child under 16)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 Not a father of a child under · 16 16 · 1 Father of a child under 16
- **P1617COR** (parent of child aged 16 or 17 co-res in hhold)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 No · 1 Yes Yes
- **RISING16**
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 Not enumerated at last wave and 16 at current Not enumerated at last wave and 16 at current wave · 1 Enumerated at last wave and 16 at current wave · -1 Don't Know
- **EMBOOST** (EMBoost sample member)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 No · 1 Yes Yes
- **GPCOMPARE** (GP Comparison sample member)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 No · 1 Yes Yes
- **LDA** (LDA sample member)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 No · 1 Yes Yes
- **MODETYPE** (Mode)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Face to Face · 2 Telephone · 3 Web · -1 Don't Know
- **IEMB** (IEMB sample member)
  (No question wording: the interviewer enters it or the program computes it.)
- **FBORN** (Not born in UK/living with someone not born in UK)
  (No question wording: the interviewer enters it or the program computes it.)
- **NKIDS05** (Number of children aged 0-5 in hhold)
  (No question wording: the interviewer enters it or the program computes it.)
- **NKIDS015** (Number of children aged 0-15 in hhold)
  (No question wording: the interviewer enters it or the program computes it.)
- **N10TO15** (Number of children aged 10-15 in HH)
  (No question wording: the interviewer enters it or the program computes it.)
- **NKIDS615** (Number of children aged 6-15 in hhold)
  (No question wording: the interviewer enters it or the program computes it.)
- **NPENSIONER** (Number of pensioners in the hhold)
  (No question wording: the interviewer enters it or the program computes it.)
- **NCHUNDER16**
  (No question wording: the interviewer enters it or the program computes it.)
- **NCH5TO15**
  (No question wording: the interviewer enters it or the program computes it.)
- **NCH10TO15**
  (No question wording: the interviewer enters it or the program computes it.)
- **NCH10**
  (No question wording: the interviewer enters it or the program computes it.)
- **NUNDER16ABS**
  (No question wording: the interviewer enters it or the program computes it.)
- **N1619ABS**
  (No question wording: the interviewer enters it or the program computes it.)
- **NCHRESP**
  (No question wording: the interviewer enters it or the program computes it.)
- **NCH14RESP**
  (No question wording: the interviewer enters it or the program computes it.)
- **NCH415RESP**
  (No question wording: the interviewer enters it or the program computes it.)
- **NCH3RESP**
  (No question wording: the interviewer enters it or the program computes it.)
- **NCH5RESP**
  (No question wording: the interviewer enters it or the program computes it.)
- **NCH8RESP**
  (No question wording: the interviewer enters it or the program computes it.)
- **RESPCHILD** (PNO of child responsible for)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 1] · 2 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 2] · 3 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 3] · 4 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 4] · 5 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 5] · 6 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 6] · 7 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 7] · 8 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 8] · 9 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 9] · 10 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 10] · 11 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 11] · 12 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 12] · 13 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 13] · 14 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 14] · 15 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 15] · 16 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 16]
- **NADOPTCH**
  (No question wording: the interviewer enters it or the program computes it.)
- **ADOPTCHONLY**
  (No question wording: the interviewer enters it or the program computes it.)
- **NNATCH**
  (No question wording: the interviewer enters it or the program computes it.)
- **NSTEPCH**
  (No question wording: the interviewer enters it or the program computes it.)
- **PMARSTAT** (Current legal marital status)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Single and never married or never in a legally recognised Civil · 2 Married · 3 A Civil Partner in a legally recognised Civil Partnership · 4 Separated but legally married · 5 Divorced · 6 Widowed · 7 Separated from Civil Partner · 8 A former Civil Partner, the Civil Partnership legally dissolved · 9 A surviving Civil Partner (your partner having died)
- **SIBLING** (Has brothers or sisters living at home)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 No · 1 Yes Yes
- **PWCU18ABS**
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 1] · 2 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 2] · 3 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 3] · 4 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 4] · 5 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 5] · 6 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 6] · 7 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 7] · 8 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 8] · 9 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 9] · 10 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 10] · 11 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 11] · 12 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 12] · 13 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 13] · 14 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 14] · 15 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 15] · 16 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 16]
- **NPDFLAG** (NPD and EYC consent should be asked)
  (No question wording: the interviewer enters it or the program computes it.)
- **NPDADULT**
  (No question wording: the interviewer enters it or the program computes it.)
- **NPDA** (Each household member for NPD & EYC consent)
  (No question wording: the interviewer enters it or the program computes it.)
- **PWCU13**
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 1] · 2 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 2] · 3 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 3] · 4 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 4] · 5 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 5] · 6 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 6] · 7 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 7] · 8 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 8] · 9 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 9] · 10 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 10] · 11 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 11] · 12 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 12] · 13 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 13] · 14 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 14] · 15 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 15] · 16 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 16]
- **PWC1015**
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 1] · 2 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 2] · 3 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 3] · 4 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 4] · 5 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 5] · 6 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 6] · 7 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 7] · 8 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 8] · 9 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 9] · 10 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 10] · 11 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 11] · 12 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 12] · 13 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 13] · 14 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 14] · 15 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 15] · 16 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 16]
- **NCH1015RESP**
  (No question wording: the interviewer enters it or the program computes it.)
- **NEWPARENTOTHER**
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 Not a non biological parent of new entrant baby · 1 Non biological parent of a new entrant baby
- **NEWPARENTSALL**
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 Not a biological or non biological parents of a child born since the last · 1 Biological or non biological parents of a child born since the last
- **PWCU16ABS**
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 1] · 2 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 2] · 3 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 3] · 4 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 4] · 5 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 5] · 6 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 6] · 7 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 7] · 8 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 8] · 9 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 9] · 10 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 10] · 11 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 11] · 12 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 12] · 13 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 13] · 14 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 14] · 15 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 15] · 16 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 16]
- **GRIDCOMPLETEDBY**
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 1] · 2 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 2] · 3 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 3] · 4 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 4] · 5 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 5] · 6 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 6] · 7 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 7] · 8 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 8] · 9 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 9] · 10 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 10] · 11 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 11] · 12 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 12] · 13 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 13] · 14 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 14] · 15 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 15] · 16 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 16]
- **CHDEV3**
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 Child not eligible for age 3 development questions · 1 Child eligible for age 3 development questions
- **CHDEV5**
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 Child not eligible for age 5 development questions · 1 Child eligible for age 5 development questions
- **CHDEV8**
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 Child not eligible for age 8 development questions · 1 Child eligible for age 8 development questions
- **CHDEV12**
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 Child not eligible for age 12 development questions · 1 Child eligible for age 12 development questions
- **PSTY10**
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 Child not eligible for age 10 parenting style questions · 1 Child eligible for age 10 parenting style questions
- **CHDEVASK**
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 Do not ask child development questions · 1 Ask child development questions
- **PSTYASK**
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 Do not ask parenting style questions · 1 Ask parenting style questions
- **HGBIOCHM**
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 1] · 2 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 2] · 3 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 3] · 4 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 4] · 5 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 5] · 6 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 6] · 7 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 7] · 8 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 8] · 9 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 9] · 10 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 10] · 11 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 11] · 12 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 12] · 13 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 13] · 14 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 14] · 15 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 15] · 16 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 16]
- **HGBIOCHF**
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 1] · 2 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 2] · 3 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 3] · 4 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 4] · 5 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 5] · 6 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 6] · 7 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 7] · 8 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 8] · 9 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 9] · 10 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 10] · 11 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 11] · 12 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 12] · 13 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 13] · 14 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 14] · 15 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 15] · 16 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 16]
- **TITLEALL** (Respondents title from Household Grid)
  (No question wording: the interviewer enters it or the program computes it.)
- **GRIDRESP** (Respondent was household grid respondent)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 No · 1 Yes Yes
- **GUARDIAN** (Responsible adult where no parent in hh)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 1] · 2 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 2] · 3 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 3] · 4 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 4] · 5 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 5] · 6 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 6] · 7 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 7] · 8 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 8] · 9 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 9] · 10 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 10] · 11 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 11] · 12 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 12] · 13 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 13] · 14 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 14] · 15 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 15] · 16 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 16]
- **NSRAN** (Controlling variable for Number Series Test)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Number Series group · 1 1 · 2 Number Series group · 2 2
- **WRDRCL** (Word Recall Test Group)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Word Recall group · 1 1 · 2 Word Recall group · 2 2 · 3 Word Recall group · 3 3 · 4 Word Recall group · 4 4
- **CHIDINHH** (Child in HH in last wave)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Child in HH · 2 Child not in HH Child not in HH · 3 Child deceased
- **RESPEMAILADDGV**
  (No question wording: the interviewer enters it or the program computes it.)

### Module: indintro (10 questions)

- **INDSTIME** (Individual interview start time)
  (No question wording: the interviewer enters it or the program computes it.)
- **ISTRTDAT** (Interview start date)
  (No question wording: the interviewer enters it or the program computes it.)
- **LIENG** (Interview conducted in English)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Yes Yes · 2 No
- **LITRANS** (Translated language)
  Post-text Interviewer Instruction Text This year it is possible to do your Understanding Society interview in the following languages. Would you like to do your interview in one of these languages?
  *Answers:* 0 English English · 9 Welsh
- **LITRANSCONF** (Confirm translated language)
  You have selected that you wish to do your Understanding Society survey in [chosen translated language] . If this is correct, please click to continue. If you wish to change your language, please go back and do so.
  *Answers:* 1 Continue Continue
- **LIWHO** (Who translated)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Verian/NatCen Accredited Bilingual Interviewer · 2 Agency Translator · 3 Someone else
- **LIHOW** (How translations applied)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Using the standard translated questionnaire · 2 On a question by question basis
- **NEINTRO** (Privacy Notice)
  Thank you for taking part in Understanding Society. This important social science study is managed by the Institute for Social and Economic Research (ISER) at the University of Essex. ISER is the data controller for the study. The fieldwork for the study is contracted to Verian and NatCen Social Research, who act as the data processors. Your personal details are only used so that we can send you information on how the survey is being used by researchers, and so that we can send an interviewer to you each year. These details are never made available to researchers or to any other companies who might use them for marketing purposes. You have the right at any time to withdraw from the survey. For more information about your rights under the General Data Protection Regulations (GDPR) please read this showcard. {if ModeType = 1}
  *Answers:* 1 Participant has read showcard and {if ModeType = 1} agrees to be interviewed · 2 Participant does not want to Participant does not want to continue with interview continue with interview
- **NEINTROEND**
  This is the end of the interview. Thank you for your time.
  *Answers:* 1 Continue Continue
- **INTRO** (Individual interview intro)
  This interview is completely voluntary, if we should come to any question that you don't want to answer, just let me know and we'll go onto the next question.
  *Answers:* 1 Continue Continue

### Module: casistartearly (1 questions)

- **SCACEARLY** (Self-completion accepted)
  For the next set of questions, you could either answer them yourself on the computer, OR I can ask the questions for you: Which do you prefer? Interviewer CODE: HAS THE R ACCEPTED THE SELF-COMPLETION? Instruction: IF R CANNOT DO THE SELF-COMPLETION BY THEMSELVES, SELECT 2 OR 3
  *Answers:* 1 Accepted as self-completion · 2 Accepted self-completion but interviewer to complete due to reading/sight problems etc. · 3 Accepted self-completion but interviewer/someone else to help translate due to language problems · 4 Prefer to have interviewer ask questions · 7 Refused to answer these questions · 6 Does not speak English and no translator available

### Module: casiendearly (2 questions)

- **CASIEND** (Self-completion ending)
  Thank you. Please now return the laptop to the Interviewer.
  *Answers:* 1 INTERVIEWER: Continue INTERVIEWER: Continue
- **CASIINTNOEARLY** (Self-completion interviewer number)
  (No question wording: the interviewer enters it or the program computes it.)

### Module: casistart (1 questions)

- **SCAC** (Self-completion accepted)
  For the next set of questions, you could either answer them yourself on the computer, OR I can ask the questions for you: Which do you prefer? Interviewer CODE: HAS THE R ACCEPTED THE SELF-COMPLETION? Instruction: IF R CANNOT DO THE SELF-COMPLETION BY THEMSELVES, SELECT 2 OR 3
  *Answers:* 1 Accepted as self-completion · 2 Accepted self-completion but interviewer to complete due to reading/sight problems etc. · 3 Accepted self-completion but interviewer/someone else to help translate due to language problems · 4 Prefer to have interviewer ask questions · 7 Refused to answer these questions · 6 Does not speak English and no translator available

### Module: casiend (2 questions)

- **CASIEND** (Self-completion ending)
  Thank you. Please now return the laptop to the Interviewer
  *Answers:* 1 INTERVIEWER: Continue INTERVIEWER: Continue
- **CASIINTNO** (Self-completion interviewer number)
  (No question wording: the interviewer enters it or the program computes it.)

### Module: contactdetails (18 questions)

- **INTCONTACT** (Contact details intro)
  Thank you very much for your time and patience. You have been a great help. One of the things we are most interested in is how things might change. We would like to contact you again in about a year's time and we may also contact you to make sure you were satisfied with the way the interview was conducted {if CAPI} .
  *Answers:* 1 Continue Continue
- **OWEDINCENT** (Owed PERKS incentive)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 No PERKS incentive owed · 1 PERKS incentive owed
- **CONSENTSMS** (Consent to send questions by text)
  May we send you an occasional text message which contains a quick question?
  *Answers:* 1 Yes Yes · 2 No Help:
- **DETINCB** (Details incorrect)
  Earlier you said that you expect to move in the coming year. To help us keep in contact {if DEMOGRAPHICS.XPMOVE = 1} I would just like to confirm the following details we have on record for you. We have... Interviewer READ OUT. Instruction: SELECT IF INCORRECT. QUESTION OBTAINING CORRECT DETAILS FOLLOW.
  *Answers:* 1 Personal mobile [ff_rphmob] {if ff_rphmob <> DK or REF or Personal mobile MIS} · 2 Mobile phone Mobile phone correct correct
- **RPHMOBB** (Mobile phone number)
  Can I please have your personal mobile phone number? Interviewer USE NUMBERS ONLY. DO NOT TYPE ANY SPACES OR DASHES Instruction:
- **MOBNRCHK** (Mobile phone non-response check)
  If possible, please provide your mobile phone number as it is very important to the study to be able to keep in contact with you. Please be assured that the information you give us will be treated confidentially.
- **DETINCOTHR** (Other details)
  We also have... Interviewer READ OUT. Instruction: CODE ANY THAT ARE INCORRECT. IF DETAILS ARE INCORRECT, QUESTIONS OBTAINING CORRECT DETAILS FOLLOW. CODE ALL THAT ARE WRONG.
  *Answers:* 1 A home landline [ff_rhland] {if ff_rhland <> DK or REF or MIS} · 2 A work phone number [ff_rphwrk] {if ff_rphwrk <> DK or REF or MIS} · 3 An e-mail address [GridVariables.RESPEMAILADDGV/ff_remail] {if GridVariables.RESPEMAILADDGV <> MIS | ff_remail <> DK or REF or MIS} · 4 All correct
- **RHLAND** (Home landline phone number)
  Can I please have your home landline number? Interviewer USE NUMBERS ONLY. DO NOT TYPE ANY SPACES OR DASHES. Instruction:
- **RPHWRK** (Work phone number)
  Can I have a work phone number? Interviewer USE NUMBERS ONLY. DO NOT TYPE ANY SPACES OR DASHES Instruction:
- **HASEMAIL** (Has e-mail)
  In the future it may be possible to complete your Understanding Society interview on-line. To do this, we would need your email address so that we can send you a unique link to the survey. We would also like to use your email address to keep in touch. What is your email address?
  *Answers:* 1 Record e-mail address · 2 Respondent has no e-mail address
- **EMAILENT** (Email entry pre-amble)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Continue Continue
- **REMAIL** (E-mail address)
  Please enter your e-mail address here.
- **REMAILCHK** (Email entry interviewer number)
  Thank you! Please return the laptop to the interviewer. Interviewer ENTER INTERVIEWER SERIAL NUMBER TO CONTINUE. Instruction:
- **REMAIL2** (E-mail address second entry)
  Please re-enter your e-mail address.
- **REMAILEND** (Email second entry interviewer number)
  Thank you! Please return the laptop to the interviewer. Interviewer ENTER INTERVIEWER SERIAL NUMBER TO CONTINUE. Instruction:
- **REMAILREF**
  As you have not been able to provide an email address, we will send you your voucher by post.
  *Answers:* 1 Continue Continue
- **OTHCONT** (Other contact details provided)
  Do you have any other contact details you can give us?
  *Answers:* 1 Yes Yes · 2 No
- **RCOTHERD** (Other contact details)
  What are the details for this other type of contact? Interviewer WRITE IN Instruction:

### Module: stablecontact (11 questions)

- **CTCONSCONF** (Confirm stable contact details)
  Sometimes people move homes and forget to let us know. It's really helpful to have the contact details of someone such as a relative or friend who would be able to let us know how to contact you. So it would be great if you could give us the details of someone who could simply put us back in touch with you. Please let this person know that you have given us their details. These are only for the survey team and will not be passed on to anyone else. The information will be stored securely. We only use their contact details if we can no longer contact you, and the person you nominate will only ever be asked how to contact you. Last year, you told us that [ff_ctname] , who is your [ff_ctrel], {if ff_ctrel NOT DK|REF|MIS} would know where to find you if you had moved. Are the following details correct? Please select any details that are INCORRECT. If you would like to change the contact person, please select all details as incorrect and update them at the next screen. {if WEB} Interviewer READ OUT AND CODE EACH THAT NEEDS CHANGING OR CORRECTION. IF NECESSARY, Instruction: REASSURE RESPONDENT THAT THESE DETAILS ARE FOR THE SURVEY TEAM ONLY. THE DETAILS DO NOT GET PASSED TO ANYONE ELSE AND WILL BE STORED SECURELY. THE PERSON NOMINATED WILL ONLY BE ASKED HOW TO CONTACT THE RESPONDENT SO THAT THEY CAN CONTINUE TO BE PART OF THE SURVEY. YOU WILL BE ASKED TO ENTER ANY INFORMATION THAT IS MISSING FOR THIS STABLE CONTACT. IF NONE IS AVAILABLE, CODE DON'T KNOW AT THE FOLLOWING QUESTIONS. IF RESPONDENT SPECIFIES A DIFFERENT CONTACT PERSON THEN INDICATE A CHANGE IN CONTACT'S NAME.
  *Answers:* 1 Relation: [ff_ctrel] {if ff_ctrel <> DK|REF|MIS} · 2 Name: [ff_ctname] {if ff_ctname <> DK|REF|MIS} · 3 Address: [ff_ctadd1], [ff_ctadd2], [ff_ctadd3], [ff_ctadd4], [ff_ctadd5] {if Address ff_ctadd1 <> DK|REF|MIS} · 4 Postcode: [ff_ctpcode] {if ff_ctpcode <> DK|REF|MIS} · 5 Telephone: [ff_cttel1] {if ff_cttel1 <> DK|REF|MIS} · 6 Alternative Alternative telephone: [ff_cttel2] {if ff_cttel2 <> DK|REF|MIS} telephone · 7 Email: [ff_ctemail] {if ff_ctemail <> DK|REF|MIS} · 8 No changes or No changes or corrections corrections · 95 Stable contact SPONTANEOUS: Stable contact details refused refused
- **CTNAME** (Stable contact name)
  Sometimes people move homes and forget to let us know. It's really helpful to have the contact details of someone such as a relative or friend who would be able to let us know how to contact you. So it would be great if you could give us the details of someone who could simply put us back in touch with you. {if ff_ctname = MIS|DK|REF} Please let this person know that you have given us their details. These are only for the survey team and will not be passed on to anyone else. The information will be stored securely. We only use their contact details if we can no longer contact you, and the person you nominate will only ever be asked how to contact you. {if ff_ctname = MIS|DK|REF} What is your contact's name and title? Interviewer ENTER CONTACT TITLE AND NAME Instruction:
- **CTADD1** (Stable contact address line 1)
  And what is their address? Delete Interviewer instruction
- **CTADD2** (Stable contact address line 2)
  Interviewer instruction
- **CTTOWN** (Stable contact town)
  Interviewer instruction
- **CTCNTY** (Stable contact county)
  Interviewer instruction
- **CTPCODE** (Stable contact postcode)
  What is their postcode? Please include a space after the first part of the postal code. Delete Interviewer instruction
- **CTTEL1** (Stable contact telephone 1)
  Please enter a contact telephone number for [CTNAME] . Please do not use spaces or dashes. Delete Interviewer instruction
- **CTTEL2** (Stable contact telephone 2)
  And can we have an alternative contact telephone number for [CTNAME] ? If no alternative number, just leave blank. Please do not use spaces or dashes. Delete Interviewer instruction
- **CTEMAIL** (Stable contact e-mail)
  Can we please have a contact e-mail address for [CTNAME] ? If there is no e-mail, just leave blank. Delete Interviewer instruction
- **CTREL** (Stable contact relation to R)
  What is that person's relationship to you?
  *Answers:* 1 Mother / Father · 2 Son / Daughter · 3 Brother / Sister · 4 Aunt / Uncle · 5 Grandparent · 6 Other Relative · 7 Friend / Work Colleague · 8 Someone else

### Module: endofinterview (9 questions)

- **INCENTIVEVAL** (Incentive value computed)
  (No question wording: the interviewer enters it or the program computes it.)
- **INDIVCOMPLETE** (Final interview statement CAWI)
  Thank you for telling us about you and your experiences, you have been a great help. Your survey responses have now been submitted. To find out more about how Understanding Society data are used visit www.understandingsociety.ac.uk To say thank you for an early completion of your interview, we will send you a [INCENTIVEVAL] voucher. {if IN EARLY BIRD RANGE & CONTACTDETAILS.OWEDINCENT = 1} To say thank you for taking part, we will send you a [INCENTIVEVAL] voucher. {if NOT IN EARLY BIRD RANGE & CONTACTDETAILS.OWEDINCENT = 1} We will send you an email shortly with information on how to collect your voucher. {if CONTACTDETAILS.OWEDINCENT = 1} Children aged 10 to 15 can take part in the study as well. We will shortly send you a youth questionnaire and we will encourage you to have your child/children aged 10 to 15 complete it. Thanks! {if GRIDVARIABLES.NCh10to15 > 0} If you have any questions or comments for us, we encourage you to contact the Participant Liaison Team by e-mailing contact@understandingsociety.ac.uk or by calling Freephone 0800 252 853. Completing your survey may have caused you to think about issues in your life. If you would like to talk to someone, these free helplines may be useful: Samaritans: 116 123 Mind: 0300 123 3393 Age UK: 0800 055 6112 Citizens Advice: England: 0800 123 8848 Wales: 0800 702 2020 Scotland: 0800 028 1456 Advice NI: 0800 915 6112
  *Answers:* 1 Continue {if CONTACTDETAILS.OWEDINCENT <> 1 | (CONTACTDETAILS.OWEDINCENT = 1 & (CONTACTDETAILS.REMAIL = DK|REF|MIS))} · 2 I would like an e-voucher sent to me by email {if CONTACTDETAILS.OWEDINCENT = 1 & ((CONTACTDETAILS.REMAIL <> MIS|DK|REF)|(GRIDVARIABLES.GRIDRESP = 1 & HHGRID.RESPEMAILADD string = 0|DK|REF|MIS)|((ff_remail<>MIS|DK|REF) & CONTACTDETAILS.DETINCOTHR <> 3))} · 3 I would like my voucher sent to me in the post {if CONTACTDETAILS.OWEDINCENT = 1 & ((CONTACTDETAILS.REMAIL <> MIS|DK|REF)|(GRIDVARIABLES.GRIDRESP = 1 & (HHGRID.RESPEMAILADD string = 0|DK|MIS))|((ff_remail <> MIS|DK|REF) & CONTACTDETAILS.DETINCOTHR <> 3))}
- **PERKSEADD** (PERKS Email computed)
  (No question wording: the interviewer enters it or the program computes it.)
- **PERKSEMAILSEND** (PERKS email sent)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 Email not sent · 1 Email sent
- **VOUCHLETTER** (Received voucher and letter)
  Did you receive an Understanding Society advance letter with a voucher? {if (ff_nonprod = 0|MIS & ff_ivlolw = 1|4|5)} Did you receive an Understanding Society advance letter? {if ff_nonprod = 1|2|3|4|5|6|7|8 | (ff_nonprod = 0|MIS & ff_ivlolw = 2|3)}
  *Answers:* 1 Yes Yes · 2 No
- **LASTACAPI** (Not received a voucher: CAPI)
  Thank you very much for taking part, this is a gift card as a thank you for your time. We will have this activated and ready for you to use within 72 hours. Interviewer THIS IS THE END OF THE INTERVIEW. Instruction: BEFORE GIVING THE RESPONDENT A £20 GIFT CARD, PLEASE ENTER THE VOUCHER CODE BELOW. IF NECESSARY: EXPLAIN THAT YOU NEED TO ENTER THE VOUCHER CODE TO ACTIVATE THE GIFT CARD. PLEASE ALSO HAND A THANK YOU LEAFLET TO THE RESPONDENT. PID: [14 DIGIT PID]
  *Answers:* 1 Continue Continue
- **LASTACAPI_1** (Change of address card : CAPI)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Continue Continue
- **LASTAINT** (Not received a voucher: CATI)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Continue Continue
- **LASTSCREENB** (Received a voucher)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Continue Continue

### Module: interviewerobs (11 questions)

- **FINOBSQ** (Interviewer Obs Intro)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Continue Continue
- **IVPRSNT** (Anyone present during interview)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Yes Yes · 2 No
- **IVLIENG** (Entire interview conducted in English)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Yes Yes · 2 No
- **IVLITRANS**
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 English · 2 Bengali · 4 Gujarati · 10 Polish · 11 Portuguese · 5 Punjabi: Gurmukhi · 6 Punjabi: Urdu · 12 Turkish · 8 Urdu · 9 Welsh · 97 Other language
- **IVLIOTH** (Other language also used for interview)
  (No question wording: the interviewer enters it or the program computes it.)
- **IVLIWHO**
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Verian/NatCen Accredited Bilingual Interviewer · 2 Agency Translator · 3 Someone else
- **IVLIBAL**
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Entire questionnaire was in [INDINTRO.LITrans] [IVLITrans] · 2 The majority of the questionnaire was in [INDINTRO.LITrans] [IVLITrans] · 3 Around half the questionnaire was in [INDINTRO.LITrans] [IVLITrans] · 4 The minority of the questionnaire was in [INDINTRO.LITrans] [IVLITrans]
- **WIVPRSNT** (Anyone present during web interview)
  Before you finish, can you just indicate whether any other people were present in the room with you while you were completing the interview?
  *Answers:* 1 Yes Yes · 2 No
- **FINOBS** (End of Interviewer Obs module)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Continue Continue
- **INDENDTIME** (Time at end of individual interview)
  (No question wording: the interviewer enters it or the program computes it.)
- **INDENDDATE** (Date at end of individual interview)
  (No question wording: the interviewer enters it or the program computes it.)

## Proxy interview (answered about someone else)

### Module: proxy (73 questions)

- **DONEPROXY**
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Yes Yes · 2 No
- **IPROXY** (Able to do a proxy)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Do proxy interview for [NAME] now · 2 No interview and no proxy interview - unproductive
- **PSTIME** (Computed Proxy Interview start time)
  (No question wording: the interviewer enters it or the program computes it.)
- **PSTRTDAT** (Computed Proxy Interview start date)
  (No question wording: the interviewer enters it or the program computes it.)
- **PLIENG** (Interview conducted in English)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Yes Yes · 2 No
- **PLITRANS** (Translated language)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 English English · 9 Welsh
- **PINTRO** (Proxy intro)
  I would first like to confirm some details about [NAME] already given in the opening part of the interview.
  *Answers:* 1 Continue Continue
- **PRSEX** (Proxy sex)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Male · 2 Female Female
- **PREL** (Rel between proxy and proxy informant)
  What is your relationship to [NAME] ?
  *Answers:* 1 Husband/Wife · 2 Partner/Cohabitee · 3 Civil Partner · 4 Biological son/daughter · 5 Adopted son/daughter · 6 Foster child · 7 Stepson/stepdaughter · 8 Son-in-law/daughter-in-law · 9 Biological parent · 10 Adoptive parent · 11 Foster parent · 12 Step-parent · 13 Parent-in-law · 14 Biological brother/sister · 15 Half-brother/sister · 16 Step-brother/sister · 17 Adopted brother/sister · 18 Foster brother/sister · 19 Brother-in-law/Sister-in-law Brother-in-law/Sister-in-law · 20 Grand-child · 21 Grand-parent · 22 Cousin · 23 Aunt/Uncle · 24 Niece/Nephew · 25 Other relative · 26 Employee · 27 Employer · 28 Lodger/Boarder/Tenant · 29 Landlord/Landlady · 30 Other non-relative
- **PREASON** (Reason for proxy)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 In institution (e.g. hospital, Old People's In institution (e.g. hospital, OPH) Home) · 2 Studying away from home · 3 On holiday · 4 Away on business or work · 5 Temporarily away from home for other reasons · 6 Unable to contact · 7 Permanently too unwell or disabled · 8 Temporarily unwell · 9 Old age · 10 Deafness or speech problems · 11 Language problems · 12 Individual refused but allows proxy · 97 Any other reason
- **PRIPN** (PNO of proxy informant)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 0 Non-household member · 1 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 1] · 2 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 2] · 3 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 3] · 4 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 4] · 5 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 5] · 6 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 6] · 7 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 7] · 8 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 8] · 9 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 9] · 10 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 10] · 11 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 11] · 12 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 12] · 13 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 13] · 14 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 14] · 15 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 15] · 16 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 16]
- **MVEVER** (Has lived at address whole life)
  Has [NAME] personally lived at this address her/his whole life?
  *Answers:* 1 Yes Yes · 2 No
- **MVMNTH** (Month of move)
  When did [NAME] personally move to this address? Interviewer ENTER MONTH Instruction:
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **MVYR** (Year of move)
  (No question wording: the interviewer enters it or the program computes it.)
- **UKBORN** (Born in UK)
  Was [NAME] born in the UK, that is in England, Scotland, Wales or Northern Ireland?
  *Answers:* 1 Yes, England · 2 Yes, Scotland · 3 Yes, Wales · 4 Yes, Northern Ireland · 5 Not born in the UK
- **PLBORNC** (Country of birth)
  In which country was [NAME] born?
  *Answers:* 5 Republic of Ireland · 6 France · 7 Germany · 8 Italy · 9 Spain · 10 Poland · 32 Ukraine · 11 Cyprus · 12 Turkey · 13 Australia · 14 New Zealand · 15 Canada · 16 U.S.A. · 30 China · 31 Hong Kong · 18 India · 19 Pakistan · 20 Bangladesh · 21 Sri Lanka · 22 Kenya · 23 Ghana · 24 Nigeria · 25 Uganda · 26 South Africa · 27 Jamaica · 97 Other country
- **PLBOTH** (Other country of birth)
  (No question wording: the interviewer enters it or the program computes it.)
- **YR2UK4** (Year came to Britain)
  In what year did [NAME] first come to this country to live, even if [she/he] has spent time abroad since? Interviewer ENTER YEAR Instruction: Help: Definition of 'living in UK' is 3 months or more or a stay with an indefinite period of duration e.g. someone may have arrived in last week with an intention to settle indefinitely.
- **ALLJBSTAT** (All economic activities)
  Which of the following describes [NAME] 's current employment situation? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Self employed · 2 In paid employment (full or part-time) · 13 Temporarily laid off/short time working · 3 Unemployed · 4 Retired · 5 On maternity leave · 14 On shared parental leave · 15 On adoption leave · 6 Looking after family or home · 7 Full-time student · 8 Long-term sick or disabled · 9 On a government training scheme · 10 Unpaid worker in family business · 11 Working in an apprenticeship · 97 Doing something else
- **JBSTAT** (Most important economic activity)
  And of these, which one best describes [NAME] 's current employment situation? Interviewer READ OUT Instruction: CODE ONE ONLY
  *Answers:* 1 Self employed · 2 In paid employment (full or part-time) · 13 Temporarily laid off/short time working · 3 Unemployed · 4 Retired · 5 On maternity leave · 14 On shared parental leave · 15 On adoption leave · 6 Looking after family or home · 7 Full-time student · 8 Long-term sick or disabled · 9 On a government training scheme · 10 Unpaid worker in family business · 11 Working in an apprenticeship · 97 Doing something else Help:
- **LPRNT** (Natural parent of children)
  Does [NAME] have, or has [NAME] ever [had/fathered] any biological children? Interviewer BIOLOGICAL CHILDREN ONLY: INCLUDE STILLBIRTHS EXCLUDE ADOPTED, FOSTERED Instruction: OR STEP CHILDREN
  *Answers:* 1 Yes Yes · 2 No
- **LNPRNT** (No. of children natural parent to)
  Can I just check, how many biological children has [NAME] [had/fathered] in all? Interviewer INCLUDE STILLBIRTHS Instruction: WRITE IN NUMBER
- **CH1BM** (Month first child born)
  Can you please tell me the date of birth of [NAME] 's eldest (first born) child? Month and year is fine if you know them. Interviewer ENTER MONTH Instruction:
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **CH1BY** (Year first child born)
  (No question wording: the interviewer enters it or the program computes it.)
- **SCHOOL** (Never went to/still at school)
  How old was [NAME] when [he/she] left school? Interviewer DO NOT INCLUDE TECHNICAL COLLEGE Instruction:
  *Answers:* 1 Write in age · 2 Never went to school · 3 Still at school Help: currently 16 - because his or her birthday was in the holiday period between school years or terms, record Proxy as having left at the then minimum age.
- **SCEND** (School leaving age)
  (No question wording: the interviewer enters it or the program computes it.)
- **FENOW** (Still in Further Education)
  And how old was [NAME] when [he/she] left college or university, or when [he/she] finished or stopped [his/her] course? Interviewer IF RETURNED TO COLLEGE OR UNIVERSITY AS A MATURE STUDENT AND COURSE Instruction: NOT FINISHED, CODE 'STILL AT COLLEGE OR UNIVERSITY'
  *Answers:* 1 Write in age · 2 Never went to college or university · 3 Still at college or university
- **FEEND** (Further Education leaving age)
  (No question wording: the interviewer enters it or the program computes it.)
- **QFHIGH** (Highest qualification)
  Can you tell me the highest educational or school qualification [NAME] has obtained? Interviewer CODE ONE ONLY Instruction:
  *Answers:* 1 University Higher Degree (e.g. MSc, PhD) · 2 First degree level qualification including foundation degrees, graduate membership of a professional Institute, PGCE · 3 Diploma in higher education · 4 Teaching qualification (excluding PGCE) · 5 Nursing or other medical qualification not yet mentioned · 6 A Level · 16 Advanced Higher / Scottish Baccalaureate · 7 Welsh Baccalaureate · 8 International Baccalaureate · 9 AS Level · 10 Higher Grade · 11 Certificate of sixth year studies · 12 GCSE / O Level · 13 CSE · 14 Credit Standard Grade / Ordinary (O) Grade (National 5 / Intermediate 2) · 17 General Standard Grade (National 4 / Intermediate 1) · 18 Foundation Standard Grade (National 3 / Access 3) · 15 Other school (inc. school leaving exam certificate or matriculation) · 96 None of the above Help: then code as degree. Count degrees obtained overseas as first or higher degrees as appropriate
- **QUALOC** (UK or non-UK qualification)
  Can I just check, did [NAME] gain this qualification in the UK?
  *Answers:* 1 Yes Yes · 2 No
- **QFVOC** (Vocational qualifications)
  And which of the following vocational or other qualifications does [NAME] have, if any? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 Youth training certificate · 2 Key Skills · 3 Basic Skills · 4 Entry level qualifications (Wales) · 5 Modern apprenticeship/trade apprenticeship · 17 Degree apprenticeship · 6 RSA/OCR/Clerical and commercial qualifications (e.g. typing/shorthand/book- qualifications (e.g. typing/shorthand/book- keeping/commerce) · 7 City and Guilds Certificate · 8 GNVQ/GSVQ · 9 NVQ/SVQ - Level 1 - 2 · 10 NVQ/SVQ - Level 3 - 5 · 11 HNC/HND · 12 ONC/OND · 13 BTEC/BEC/TEC/EdExcel/LQL · 14 SCOTVEC, SCOTEC or SCOTBEC · 15 Other vocational, technical or professional qualification · 96 None of the above
- **SF1** (General health)
  In general, would you say [NAME] 's health is... Interviewer READ OUT Instruction: CODE ONE ONLY
  *Answers:* 1 Excellent · 2 Very good Very good · 3 Good · 4 Fair · 5 or Poor?
- **HEALTH** (Long-standing illness or disability)
  Does [NAME] have any long-standing physical or mental impairment, illness or disability? By 'long- standing' I mean anything that has troubled [NAME] over a period of at least 12 months or that is likely to trouble [NAME] over a period of at least 12 months.
  *Answers:* 1 Yes Yes · 2 No Help:
- **DISDIF** (Type of impairment or disability)
  Even though [NAME] doesn't have any long-standing health problems, does {if HEALTH = 2} Does {if HEALTH <> 2} [NAME] have any health problems or disabilities that mean they have substantial difficulties with any of the following areas of their life? Interviewer PROBE FOR ANY OTHERS Instruction: CODE ALL THAT APPLY
  *Answers:* 1 Mobility (moving around at home and Mobility (moving around at home and walking) walking) · 2 Lifting, carrying or moving objects · 3 Manual dexterity (using their hands to carry out everyday tasks) · 4 Continence (bladder and bowel Continence (bladder and bowel control) control) · 5 Hearing (apart from using a standard hearing aid) · 6 Sight (apart from wearing standard Sight (apart from wearing standard glasses) glasses) · 7 Communication or speech problems · 8 Memory or ability to concentrate, learn or understand · 9 Recognising when they are in Recognising when they are in physical danger physical danger · 10 Their physical co-ordination (e.g. Their physical co-ordination (e.g. balance) balance) · 11 Difficulties with own personal care (e.g. getting Difficulties with own personal care dressed, taking a bath or shower) · 12 Other health problem or disability · 96 None of these
- **AIDHH** (Cares for someone in the household)
  Is there anyone living with [NAME] who is sick, disabled or elderly whom [NAME] looks after or gives special help to (for example, a sick, disabled or elderly relative/husband/wife/friend etc)?
  *Answers:* 1 Yes Yes · 2 No Help: have been looking after this person for a long time or because they view it as a natural obligation to look after a close relative, or because they think it normal to provide special care for the elderly. In some cases you may already know of someone in the household who is infirm or disabled. If you have reason to believe that someone within the household is receiving regular care because of age, infirmity or disability but this is not reported by the respondent you should ask 'And what about (NAME OF PERSON)? Does [NAME] look after them at all?' If the respondent does not agree, code answer given.
- **AIDHUA** (PNO of (person) cared for)
  Who does [NAME] look after? Interviewer CODE ALL THAT APPLY Instruction:
  *Answers:* 1 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 1] · 2 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 2] · 3 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 3] · 4 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 4] · 5 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 5] · 6 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 6] · 7 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 7] · 8 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 8] · 9 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 9] · 10 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 10] · 11 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 11] · 12 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 12] · 13 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 13] · 14 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 14] · 15 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 15] · 16 [hhgrid.hhgrid.name where hhgrid.hhgrid.pno = 16]
- **JBHAS** (Did paid work last week)
  Did [NAME] do any paid work last week - that is in the seven days ending last Sunday - either as an employee or self-employed?
  *Answers:* 1 Yes Yes · 2 No Help: *Employment for any number of hours, including Saturday jobs, and casual work, e.g. baby sitting, running mail-order clubs etc. NB Since some informants may not consider casual work to be serious work, please be prepared to probe those (e.g. housewives with dependent children, full-time students) to whom you feel this may apply. *Anyone who was paid a wage or salary by an employer while attending an educational establishment. *Someone working for any number of hours in a spouse's business as long as they were paid, i.e. received (or will receive) an amount of money in remuneration or a share of the profits. *Someone working unpaid in a spouse's business provided they work 15 hours or more per week. *Anyone else working in a friend's or relative's business, as long as he or she received (or will receive) an amount of money in remuneration or a share of the profits. *Students on 'sandwich courses' currently with an employer or those on employer placements should be coded as employed only if they receive regular payment from the employer. Government Training Schemes: If a respondent was on such a scheme last week, they should be coded as employed if they are 'employer based'. This is defined as: 1) Last week they were with an employer or on a project providing work experience or practical training or 2) If they are normally 'employer based' but were away last week because of illness or for some other reason (including attending a college based course). If respondents are not normally 'employer based' that is they usually attend a college or other training centre, they should be coded 'No' at JBHAS and JBOFF with the following exceptions: 1) those who have employment outside the training scheme. Code here as employed and take details of this secondary employment. 2) those sent on training schemes by employers who continue to pay their wages or salaries. Treat as employed and code 'Attending training course' at JBOFFY. Record details of their job with the employer who has seconded them to the training scheme.
- **JBOFF** (No work last week but has paid job)
  Even though [NAME] wasn't working did [she/he] have a job that [she/he] was away from last week?
  *Answers:* 1 Yes · 2 No · 3 Waiting to take up job Help: maternity/paternity/adoption/shared parental leave, lay-off, or a similar reason, provided they have a job to return to with the same employer. Do not include those receiving redundancy payments who have no job to return to. Do not include people who have a job arranged but have not yet started work in it: such people should be coded 'Waiting to take up job' at JBOFF. A job exists if there is a definite arrangement for work on a regular basis (i.e. every week or every month) whether this work is full-time or part-time.
- **JBOFFY** (Reason off work last week)
  What was the main reason [NAME] was away from work last week?
  *Answers:* 1 Maternity leave · 9 Paternity leave · 10 Shared parental leave · 11 Adoption leave · 2 Other leave/holiday · 3 Sick/injured · 4 Attending training course · 5 Laid off/on short time · 6 On strike · 7 Other personal/family reasons · 97 Other reasons Help: was the main reason?' Maternity/paternity/adoption/shared parental leave: only parents who are on the special period of maternity/paternity/adoption/shared parental leave allowed either by law or their contract should be included here. Any other leave taken for reasons of child bearing or child rearing should be coded 'Other personal/family reasons'. Any leave taken for pregnancy related sickness not covered by maternity leave should be coded 'Sick/injured'. Count parents on maternity/paternity/adoption/shared parental leave from a job as employed even if they say it is their intention not to return to their jobs at the end of the statutory or contractual period of leave.
- **PJULK4WK** (Looked for work in last 4 weeks)
  Has [NAME] looked for any kind of paid work or government training scheme in the last four weeks? Page 1019 of 1038
  *Answers:* 1 Yes Yes · 2 No Help: agency, approaching employers, checking newspaper advertisements, making inquiries of friends etc.
- **JBTERM1** (Current job: permanent or temporary)
  Leaving aside [NAME] 's own personal intentions and circumstances, is [NAME] 's job... Interviewer READ OUT Instruction:
  *Answers:* 1 A permanent job · 2 Or is there some way that it is not permanent? Help: dismissal.
- **JBTERM2** (Type of non-permanent job)
  In what way is the job not permanent, is it... Interviewer READ OUT Instruction: CODE ONE ONLY
  *Answers:* 1 Seasonal work · 2 Done under contract for a fixed period or a fixed task · 3 Agency temping · 4 Casual type of work · 97 Or is there some other way that it is not permanent?
- **JBSIC07** (Industry (SIC07) of employer: current job)
  What does the firm/organisation [NAME] works for mainly make or do (at the place where she/he works)? Interviewer PROBE MANUFACTURING OR PROCESSING OR DISTRIBUTION ETC. AND MAIN GOODS Instruction: PRODUCED, MATERIALS USED, WHOLESALE OR RETAIL ETC. IT SHOULD BE NOTED THAT INFORMATION ON INDUSTRY IS NECESSARY TO DISTINGUISH BETWEEN SOME OCCUPATIONS AT THE DETAILED LEVEL. DESCRIBE FULLY. Help: This should be the firm or company that issued the contract of employment for the respondent. If the respondent is self-employed, please describe what they mainly make or do.
- **JBSOC00** (Occupation (SOC2000): current job)
  What was [NAME] 's (main) job last week? Please tell me the exact job title, if you can, and describe fully the sort of work they do. Interviewer IF MORE THAN ONE JOB, MAIN JOB IS THE JOB THAT IS HIGHEST PAID. IF EQUAL Instruction: EARNINGS THEN MAIN JOB IS THE JOB WITH MOST HOURS. Help: Please remember your general training as an interviewer that asks you always to probe for as detailed job description as you can get including title, qualifications or apprenticeships, responsibilities etc.
- **JBSEMP** (Employed or self-employed: current job)
  Is [NAME] an employee or self-employed?
  *Answers:* 1 Employee · 2 Self-employed Self-employed Help: purposes. For self-employed, tax is not normally deducted at source but paid directly to the Inland Revenue. People working as child minders or odd-jobbing etc are usually classified as self- employed. If someone is self-employed and works under contract to an employer, he or she may be treated as an employee for tax purposes (e.g. in the construction industry). Treat such people as self-employed. For all directors and managers who say that they are self-employed, check whether they work for a limited company. If they do, code them as employees for tax and NI purposes. An employee working through an agency (e.g. secretary, nurse etc) may either be an employee of that agency (i.e. the agency pays part of their NI contributions) or an employee with each different employer they go to.
- **JBBGD** (Day started current job)
  And on what date did [NAME] start working in [her/his] present job? (If [she/he] has been promoted or changed grades, please give me the date of that change if it is known. Otherwise please give me the date when [NAME] started doing the job [she/he] is doing now for [her/his] present employer). Interviewer ENTER DAY Instruction:
- **JBBGM** (Month started current job)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 January · 2 February · 3 March · 4 April · 5 May · 6 June · 7 July · 8 August · 9 September September · 10 October · 11 November · 12 December
- **JBBGY** (Year started current job)
  (No question wording: the interviewer enters it or the program computes it.)
- **JBMNGR** (Managerial duties: current job)
  Does [NAME] have any managerial duties or does [NAME] supervise any other employees?
  *Answers:* 1 Manager · 2 Foreman/Supervisor · 3 NOT manager or supervisor Help: more general responsibility for policy or long term planning. Foremen and supervisors have day-to-day control over a group of workers whom they supervise directly, sometimes themselves doing some of the work they supervise. Job titles can be misleading (e.g. a 'playground supervisor' supervises children, not employees and so should be coded not a supervisor). A stores manager may be a store-keeper and not a manager or supervisor of employees.
- **JBSIZE** (Number at workplace (employees))
  How many people are employed at the place where [NAME] works? Interviewer INCLUDE ALL EMPLOYEES INCLUDING PART-TIME AND SHIFT WORKERS Instruction:
  *Answers:* 1 1-2 · 2 3-9 · 3 10 - 24 · 4 25 - 49 · 5 50 - 99 · 6 100 - 199 · 7 200 - 499 · 8 500 - 999 · 9 1000 or more · 10 Don't know but fewer than · 25 25 · 11 Don't know but 25 or more
- **JBHRS** (No. of hours normally worked per week)
  Thinking about [NAME] 's (main) job, how many hours, excluding overtime and meal breaks, is [he/she] expected to work in a normal week? Interviewer IF NO NORMAL HOURS ASK FOR AVERAGE HOURS Instruction: IF NOT APPLICABLE CODE 97 Help: In the case of people permanently on call, probe for the total hours usually worked when on call (excluding overtime). If the hours vary or the work is intermittent (e.g. casual workers), try to obtain the weekly average over the past few months.
- **PJBPTFT** (Part-time or full-time: current job)
  Would you say that [NAME] 's current job is part-time or full-time?
  *Answers:* 1 Part-time Part-time · 2 Full-time
- **JBPL** (Work location)
  Does [NAME] work mainly... Interviewer READ OUT Instruction: CODE ONE ONLY
  *Answers:* 1 At home · 2 At her/his employer's premises · 3 Driving or travelling around · 4 Or at one or more other places? · 97 SPONTANEOUS Other Help: time.
- **JSBOSS** (Hires employees)
  Does [NAME] have any employees?
  *Answers:* 1 Yes Yes · 2 No Help: him or herself) where they pay wages and are responsible for Tax or NI deductions etc. Exclude those employed by firms as consultants etc. Exclude fellow partners in professional practice or business. These are all separately self-employed.
- **JSSIZE** (Number of employees)
  How many people does [NAME] employ?
  *Answers:* 1 1-2 · 2 3-9 · 3 10 - 24 · 4 25 - 49 · 5 50 - 99 · 6 100 - 199 · 7 200 - 499 · 8 500 - 999 · 9 1000 or more · 10 Don't know but fewer than · 25 25 · 11 Don't know but 25 or more
- **JSTYPEB** (S/emp: nature of employment)
  Which of these best describes [NAME] 's employment situation... Interviewer READ OUT Instruction:
  *Answers:* 1 Running a business or a professional practice · 2 Partner in a business or a professional practice · 3 Working for themselves · 4 A sub-contractor · 5 Doing freelance work · 6 Or self-employed in some other way? Help: Revenue and have an accountant, but they should only be coded 'Running a business or a professional practice' if they regard themselves as having a specific small business.
- **JSHRS** (S/emp: hours normally worked per week)
  How many hours in total does [NAME] usually work a week in [her/his] job? Interviewer IF NO USUAL GIVE AVERAGE Instruction: WRITE IN HOURS Help: In the case of people permanently on call, probe for the total hours usually worked when on call (excluding overtime). If the hours vary or the work is intermittent (e.g., casual workers), try to obtain the weekly average over the past few months.
- **PJSPTFT** (S/emp: part-time or full-time)
  Would you say that [NAME] 's current job is part-time or full-time?
  *Answers:* 1 Part-time Part-time · 2 Full-time
- **JSPL** (S/emp: work location)
  Where does [NAME] mainly work? Is it... Interviewer READ OUT Instruction:
  *Answers:* 1 At home · 2 From their own home · 3 From separate business premises · 4 From a van or stall · 5 From client's or customer's premises · 97 Or from some other place? Help: someone running a home typing service). Someone who works from home has the home as their base (e.g. for telephone calls) and travels to customers homes or businesses to work e.g. a plumber.
- **PREARN** (Total earnings)
  Would you please look at this card and give me the number for the group in which you would place [NAME] 's total earnings from this job before tax and other deductions? Interviewer CODE WHETHER ANSWER GIVEN AS WEEKLY OR ANNUAL THEN CODE AMOUNT AT Instruction: NEXT QUESTION
  *Answers:* 1 Answer in weekly amount · 2 Answer in annual amount
- **PREARNW** (Total earnings weekly)
  About how much does [NAME] earn from this job weekly?
  *Answers:* 0 NO INCOME AT ALL · 1 up to £69 · 2 £70 - £129 · 3 £130 - £189 · 4 £190 - £249 · 5 £250 - £309 · 6 £310 - £379 · 7 £380 - £479 · 8 £480 - £599 · 9 £600 - £719 · 10 £720 - £859 · 11 £860 - £999 · 12 £1000 - £1499 · 13 £1500 or more
- **PREARNA** (Total earnings annually)
  About how much does [NAME] earn from this job annually?
  *Answers:* 0 NO INCOME AT ALL · 1 up to £3,599 · 2 £3,600 - £6,599 · 3 £6,600 - £9,599 · 4 £9,600 - £12,599 · 5 £12,600 - £15,599 · 6 £15,600 - £19,199 · 7 £19,200 - £23,999 · 8 £24,000 - £29,999 · 9 £30,000 - £35,999 · 10 £36,000 - £42,999 · 11 £43,000 - £49,999 · 12 £50,000 - £74,999 · 13 £75,000 or more
- **PBNFT** (Income types received)
  We have found that in order to help our research we need to ask a couple of general questions about the income that [NAME] receives. I would like to remind you that anything you tell me is completely confidential. Please look at this card and tell me which, if any, of these types of income does[NAME] currently receive?
  *Answers:* 1 NI Retirement/State Retirement (old age) Pension · 2 Pension from previous employer(s) · 13 Universal Credit {if Istrtdat after 30/9/2013} · 3 Disability Living Allowance · 16 Child Disability Payment {if region = 3} · 14 Personal Independence Payments · 17 Adult Disability Payment {if region = 3} · 15 Attendance Allowance · 18 Pension Age Disability Payment {if region Pension Age Disability = 3} · 4 Job Seekers Allowance (Unemployment) and/or Income Support · 5 Employment and Support Allowance · 6 Child Benefit · 7 Working Tax Credit (formerly Working Family Tax Credit and Disabled Person's Tax Credit) · 8 Housing Benefit/Rent Rebate · 9 Incapacity Benefit (Replaces Invalidity and NI Sickness Benefit) · 11 Child Tax Credit · 12 Pension Credit · 19 Scottish Child Payment {if region = 3} · 10 Any other state benefit · 96 None of these
- **DRIVE** (Driving licence)
  Does [NAME] have a driving licence? Page 1033 of 1038
  *Answers:* 1 Yes Yes · 2 No
- **CARUSE** (Has use of a car or van)
  Does [NAME] normally have access to a car or van that [she/he] can use whenever she/he wants to?
  *Answers:* 1 Yes Yes · 2 No
- **MOBUSE** (Has a mobile phone)
  Does [NAME] personally have a mobile phone?
  *Answers:* 1 Yes Yes · 2 No
- **NETUSE** (Regularly uses internet)
  Does [NAME] regularly use the internet?
  *Answers:* 1 Yes Yes · 2 No
- **PRFITB** (Total personal income)
  Would you please look at this card and give me the number for the group in which you would place [NAME] 's total personal income from all sources before tax and other deductions? Interviewer CODE WHETHER ANSWER GIVEN AS WEEKLY OR ANNUAL THEN CODE AMOUNT AT NEXT Instruction: QUESTION
  *Answers:* 1 Answer in weekly amount · 2 Answer in annual amount
- **PRFITBW** (Total personal income weekly)
  About how much is [NAME] 's total personal income per week?
  *Answers:* 0 NO INCOME AT ALL · 1 up to £69 · 2 £70 - £129 · 3 £130 - £189 · 4 £190 - £249 · 5 £250 - £309 · 6 £310 - £379 · 7 £380 - £479 · 8 £480 - £599 · 9 £600 - £719 · 10 £720 - £859 · 11 £860 - £999 · 12 £1000 - £1499 · 13 £1500 or more
- **PRFITBA** (Total personal income annually)
  About how much is [NAME] 's total personal income per year?
  *Answers:* 0 NO INCOME AT ALL · 1 up to £3,599 · 2 £3,600 - £6,599 · 3 £6,600 - £9,599 · 4 £9,600 - £12,599 · 5 £12,600 - £15,599 · 6 £15,600 - £19,199 · 7 £19,200 - £23,999 · 8 £24,000 - £29,999 · 9 £30,000 - £35,999 · 10 £36,000 - £42,999 · 11 £43,000 - £49,999 · 12 £50,000 - £74,999 · 13 £75,000 or more
- **LASTSCREENP** (End of proxy interview)
  (No question wording: the interviewer enters it or the program computes it.)
  *Answers:* 1 Continue Continue
- **PETIME** (Computed Proxy Interview end time)
  (No question wording: the interviewer enters it or the program computes it.)
- **PENDDAT** (Computed Proxy Interview end date)
  (No question wording: the interviewer enters it or the program computes it.)
