<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/builds-dark.png">
  <img alt="Twenty-two builds, one prompt each: Startup launch, Fintech launch, Strategic planner, Invoice check, All your banks, Inside your funds, Risks in francs, A bank’s Monday, Your wealth terminal, What today means for you, Due diligence, Supply chain, M&A intelligence, Real estate, Family office, Market entry, Portfolio concentration, Strategy desk, The franc rose, Competitor watch, Your own research desk and Intelligence terminal, each with one finding from its own run, and a last line for your own build." src="../../assets/builds-light.png" width="100%">
</picture>

# Build with Antevo

**We build the intelligence. You build what's next.** This plugin connects eight Antevo engines
to your assistant and adds builds on top of them: one prompt, the engines answer, and your
assistant joins the answers into a working document. The page: https://antevo.ch/mcp/build/

```text
/plugin marketplace add ANTEVO-CH/plugins
/plugin install antevo-build@antevo
```

Then ask: *"Help me launch an AI fintech in Switzerland, then Germany. My names are Morvane,
Quorvia and Tirano Pay."* Or: *"Check Telvaro AG before we sign with them as a supplier."*

## Startup Launch Intelligence · skill `startup-launch`

One story, in four parts.

| | What happens | Engine |
|---|---|---|
| **1. The name, try by try** | Your names, in your order. Each one is screened across the trademark registers, the companies registered under it and its domains, and called **taken** or **clear on this screen**, with the evidence. It stops at the first clear name. If none is clear, it offers new ones and screens them. | Trademark |
| **2. Register it** | The steps for the clear name, in order, each with its official link: the commercial register, the trademark office at home and in the next market, the domains, then a watch on the name. | Trademark |
| **3. What the markets say, and so what** | Competition, market entry, costs and funding risk, each finding with its date and one line on what it means for the launch. | Companies · Strategy Radar · Research · Executive Brief · Tremor Watch |
| **4. The plan** | How the findings connect, a 90-day roadmap (options to consider) and the dates to watch. | all six |

### A real run, 25 November 2026

The idea: an AI fintech in Switzerland, then Germany. The names are examples, not suggestions.

- **Morvane: taken.** Identical marks on file in the EU, one registered since 2012; Morvane SA and 11 more Swiss companies; both domains registered.
- **Quorvia: taken.** Identical marks registered in the EU since 2023; Quorvia AG and 3 more Swiss companies; both domains registered.
- **Tirano Pay: clear on this screen.** No near marks, no Swiss company, tiranopay.ch and tiranopay.com appear unregistered.
- **Next steps:** [zefix.ch](https://www.zefix.ch) and [easygov.swiss](https://www.easygov.swiss) for the company, [ige.ch](https://www.ige.ch/en/protecting-your-ip/trade-marks) for the Swiss mark, [euipo.europa.eu](https://euipo.europa.eu) for the EU mark, [nic.ch](https://www.nic.ch) for the domain, then an Antevo watch.
- **So what:** Germany comes second (business activity 55 against 46.2 in France); budget for euro-area costs (policy rate 2.5% against 0% at home); plan a longer runway (markets at 2.4 times a normal week, funding for tech tighter).

![The example workspace: the three names tried, then the next steps for Tirano Pay with their links](assets/workspace.png)

## Fintech Launch · skill `fintech-launch`

A Swiss fintech, planned from the name to Germany. One prompt, six engines, four of them free
with no account, and the regulators' own pages. Part 2 of the Tirano Pay story.
The page: https://antevo.ch/mcp/build/fintech-launch/

| | What happens | Engine |
|---|---|---|
| **1. The ground** | The name screened, the field counted on the Swiss register, the licence route read on finma.ch and sif.admin.ch, the rules in the next market. | Trademark · Companies · Research (geopolitics desk) |
| **2. Money and timing** | Rates, the franc, venture funding, the funding and demand entries on the business board, market strain, the dated calendar. | Research (economy desk) · Strategy Radar · Tremor Watch · Executive Brief |
| **3. The strategy** | One paragraph, then four stages over twelve months, each with a gate anyone can check. | all six |
| **4. Risks and measures** | Each risk with the sign that would set it off and a response; what to measure, thresholds left to the founder. | all six |

### A real run, 25 November 2026

Tirano Pay is an example name for an example company: payments and cash-flow software for Swiss
small and mid-sized companies, Switzerland first, then Germany.

- **The strategy:** software first, licence second, Germany third. Software that holds no client money reaches paying customers before a licence; FINMA's preliminary assessment says whether that first product needs one.
- **The licence:** the FinTech licence takes deposits up to CHF 100 million that are not invested and earn no interest; on 22 October 2025 the Federal Council proposed payment instrument institutions to replace it.
- **Germany:** activity grew at its fastest pace in over four years in November, and a Swiss licence cannot be passported, so German clients' money needs an EU licence or a licensed partner.
- **Money:** the Swiss policy rate is 0.00%, so there is no float income; the newest large AI listing fell below its offer price on 24 November, and the radar's response is to lock in funding early.
- **The gates:** FINMA's view, the name filed and a lead investor; pilots paying and renewing; the application filed with no fundamental concerns; the EU rules final and the first German companies live.

The workspace: `template/index.html?w=fintech-launch.json`.

## Company Due Diligence · skill `due-diligence`

Before you sign, pay or partner. One prompt, four engines, three of them free with no account.
The page: https://antevo.ch/mcp/build/due-diligence/

| | What happens | Engine |
|---|---|---|
| **1. Check by check** | Five checks in turn, each **on the record**, **worth a look**, **mismatch** or **not checked**: is it who it says it is, is it on a sanctions list, do the website and email add up, what changed lately, which company signs. | Companies · Guard · Trademark |
| **2. Before you sign** | What to settle, in order, each with its official link: today's register extract, the UID, the sanctions search, a call on a number you already hold for the bank details, then a watch on the company. | Companies |
| **3. What it means** | Who is behind it, its brand and its market today, each with one "so what" line. | Companies · Trademark · Strategy Radar |

### A real run, 25 November 2026

The deal: a new supplier, checked before signing. Telvaro AG is an invented name standing in for a well-known Swiss company checked in a real run; names and numbers are replaced, the findings are not, and nothing is alleged.

- **On the record:** active in the Swiss register (canton Bern), LEI issued; not found on the OFAC, EU, UK or SECO lists; Its domain has had certificates since 2008.
- **Worth a look:** signatories changed on 6 May and 30 June 2026; several Swiss companies carry the name and the trademarks sit with Telvaro (Schweiz) AG.
- **Before you sign:** [zefix.ch](https://www.zefix.ch) for today's extract, [uid.admin.ch](https://www.uid.admin.ch) so the contract and invoice name the same company, the bank details confirmed by phone, [the SECO search](https://www.sesam.search.admin.ch) if your rules need it, then an Antevo watch.
- **So what:** no controlling parent on record, so ask for the beneficial-owner declaration if onboarding needs owners; for a multi-year cloud contract, ask how prices are fixed if funding gets dearer.

The workspace: `template/index.html?w=due-diligence.json`.

## Supply Chain Watch · skill `supply-chain`

Before the next order. One prompt, four engines, three of them free with no account.
The page: https://antevo.ch/mcp/build/supply-chain/

| | What happens | Engine |
|---|---|---|
| **1. Leg by leg** | The supplier, leaving the origin, the route, the last mile, fuel and freight, each **running**, **worth a look**, **disrupted** or **not checked**. | Guard · Executive Brief · Strategy Radar · Research |
| **2. Before the next order** | What to settle, each with its official link: the supplier's register, a price clause or a second supplier, stock, the route and the river, the duty, the daily board. | Strategy Radar |
| **3. What it means** | Tariffs and export curbs, what could change the route, fuel and the dated events ahead, each with one "so what" line. | Strategy Radar · Executive Brief |

### A real run, 25 November 2026

Electronic components from Taiwan to a Swiss machine maker, by sea to Rotterdam and up the
Rhine to Basel. The machine maker is an example; the supplier is named only to show the check.

- **Leg 1, on the record:** the supplier's domain was registered in 2001 and points to a web server; Taiwan's register is not covered by Guard yet.
- **Legs 2, 3 and 5, worth a look:** China's pause on critical-material export curbs runs to January as new US tariffs are readied; the Red Sea's southern gate borders Yemen, third on Antevo's hotspot list; Brent rebounded to 91.40 dollars on 24 November.
- **Leg 4, not checked:** Antevo's shipping desk did not answer that morning, so the Rhine leg says so instead of guessing, and links the [river gauges](https://www.pegelonline.wsv.de) and the [Swiss Rhine ports](https://port-of-switzerland.ch).
- **So what:** the tariff risk and the export-curb risk are one risk with one date, January; ask the forwarder to price both routes, Suez and the Cape.

The workspace: `template/index.html?w=supply-chain.json`.

## M&A Intelligence · skill `m-and-a`

Before you call anyone. One prompt, five engines, three of them free with no account.
The page: https://antevo.ch/mcp/build/m-and-a/

| | What happens | Engine |
|---|---|---|
| **1. Map the niche** | Who is registered under the niche word: names, legal forms, seats, counted. | Companies |
| **2. The shortlist** | Each company's file: register status, dated notices, group, sanctions lists, and who holds which brands; each **a quiet record**, **worth a look**, a **mismatch** or **not checked**. | Companies · Trademark |
| **3. Before a first approach** | The register extract, the notices themselves, patents and designs, owners under a confidentiality agreement, then a watch. | Companies · Trademark |
| **4. The deal climate** | Financing and the currency, market strain and the niche's market, each with one "so what" line. | Research · Tremor Watch · Strategy Radar |

### A real run, 25 November 2026

Swiss robotics. The companies are public register entries, read to show how a buyer works:
nothing says any of them is for sale or has been approached.

- **The niche:** the first ten register matches, seats from Geneva to Ticino.
- **The shortlist:** Ferrant Robotics AG (24 notices since 2019, four this year; one EU trademark pending), Quintal Robotics AG (three notices this year; no trademark filings in the registers read), Talgen Robotics AG (a quiet record).
- **Before a first approach:** [zefix.ch](https://www.zefix.ch) for the extracts, the notices on [shab.ch](https://www.shab.ch), [Swissreg](https://www.swissreg.ch) for patents and designs, owners asked under a confidentiality agreement, then a watch.
- **So what:** financing is cheap but starting to rise (SNB 0.00%, next assessment 10 December); markets are elevated at 2.4 times a normal week, so a price can move before signing; German factories are expanding, so ask for order intake since September.

The workspace: `template/index.html?w=m-and-a.json`.

## Real Estate Acquisition · skill `real-estate`

Before you sign. One prompt, five engines, three of them free with no account.
The page: https://antevo.ch/mcp/build/real-estate/

| | What happens | Engine |
|---|---|---|
| **1. The seller** | Every company that carries the name, then the file on the one named in the offer: register status, stated purpose, dated notices, sanctions lists; each check **on the record**, **not found**, **worth a look**, a **mismatch** or **not checked**. | Companies |
| **2. Where the deposit goes** | The company that asks for the deposit and the domain the request came from, finding by finding. Never "safe" or "cleared". | Guard |
| **3. The market and the money** | Prices, vacancy and supply where you buy; mortgage rates and the lending rules; the price against history; market strain; each with one "so what" line. | Research · Executive Brief · Tremor Watch |
| **4. Before signing** | The register extract, the land register, the public-law restrictions on the plot, the permit for buyers abroad, dated offers from two lenders, the draft deed. | official links |

### A real run, 25 November 2026

A new apartment near Zurich, bought as a home with a mortgage. Varenta Immobilien AG stands in as the
seller because building and selling property is its stated purpose in the register: nothing
says it is party to any sale, and nothing is alleged.

- **The seller:** on the record in canton Zurich, on none of the sanctions lists read, 15 register notices since 2019 and one this year. Seven register entries carry the name, so the reservation and the deed should name the same one.
- **The deposit:** the domain has been registered since 1999 and publishes no DMARC mail policy, so the payee and the account are confirmed by phone before anything is paid.
- **Before signing:** [zefix.ch](https://www.zefix.ch) for the extract, the [land register](https://www.cadastre.ch/de/grundbuch-schweiz), the [cadastre of public-law restrictions](https://www.cadastre.ch/de/oereb-kataster), the [permit for buyers abroad](https://www.bj.admin.ch/de/grundstueckerwerb-durch-personen-im-ausland), dated offers from two lenders, the draft deed.
- **So what:** prices still rise, more slowly (condominiums up 3.9% on the year in the third quarter); the bank tests what you can carry at about 5%, not at today's rate; Swiss real prices stand 36% above their 1989 peak and took 28 years to pass it again, so how long you stay is part of the price; bond markets are unsettled, so ask how long a fixed offer holds.

The workspace: `template/index.html?w=real-estate.json`.

## Family Office · skill `family-office`

The family's week, on one page. One prompt, six engines, four of them free with no account.
The page: https://antevo.ch/mcp/build/family-office/

| | What happens | Engine |
|---|---|---|
| **1. The week** | The day's brief, the risk radar with what would confirm each risk, and the dated events ahead. | Executive Brief |
| **2. The family business** | The board entries that touch the family company and its customers, with impact, likelihood and trend. | Strategy Radar |
| **3. The months ahead** | How the pieces connect for holdings like these: the scenarios and what would change them. Then market strain. | Research · Tremor Watch |
| **4. The firms it relies on** | Each firm's register status, group, sanctions lists and what changed; a payee check before anything new is paid. | Companies · Guard |
| **5. For the family meeting** | Each holding with a line on what moved for it, then what to check, what to ask whom and which date to keep. | all six |

### A real run, 25 November 2026

An example Swiss family, described in words with no amounts: a machine-making company that
sells to Germany and the United States, rented apartment buildings near Zurich, and a portfolio
in francs, euros and dollars. Helvoran Bank AG, an invented name, stands in for a well-known custody bank checked in a real run; names and numbers are replaced, the findings are not, and nothing is alleged.

- **The family company:** two forces pulling apart. German business sentiment rose again in November while Washington is reported to be readying higher tariffs on the EU; rates and dates are not published.
- **The property:** a rate date ahead, the SNB's assessment on 10 December, after Swiss inflation rose to 1.5% in October.
- **The portfolio:** the currency does the work. The gap between the SNB's rate and the Fed's is about 3.9 points, roughly the cost of hedging dollars into francs.
- **The custody bank:** on the record, on none of the sanctions lists read, 16 register notices this year, all changes of signatories.
- **So what:** one event moves the three holdings in different directions (a franc surge cuts the company's euro revenue while franc assets hold their value), so the family reads them on one page.

The engines read the world, not the family's accounts: nothing here is a statement of holdings.

The workspace: `template/index.html?w=family-office.json`.

## Market Entry · skill `market-entry`

A new market, read before you open. One prompt, five engines, four of them free with no account.
The page: https://antevo.ch/mcp/build/market-entry/

| | What happens | Engine |
|---|---|---|
| **1. The name there** | The classes businesses like yours file in, then the name screened in the country's trademark registers, its company register (UK and Singapore today) and its domain. | Trademark |
| **2. Demand** | Growth, the central bank, the currency against yours, and your sector in the country and the region, every figure dated. | Research (economy desk) |
| **3. The rules** | The trade agreement, export controls on the product at home and for US-origin parts, and trade measures in the region. | Research (geopolitics desk) |
| **4. The day and the calendar** | What changed for companies today, the dated events ahead and market strain. | Strategy Radar · Executive Brief · Tremor Watch |
| **5. Before the office opens** | Each piece with its verdict, then the steps in order, export control first, with the official links. | all five |

### A real run, 25 November 2026

Alpenmess is an example name for an example company: a Swiss maker of precision measuring
instruments and calibration software for chip and electronics factories, opening a sales and
service office in Singapore to sell across Southeast Asia.

- **The name in Singapore:** clear on this screen. No near marks in classes 9, 37 and 42, no entity under the name in Singapore's register (ACRA) or Switzerland's, and alpenmess.sg appears unregistered.
- **Demand:** strong now, slower in 2027. Singapore's 2026 growth forecast was raised to around 6% on 24 November; electronics exports rose 73.9% a year on in October; the 2027 guide is 2.5% to 4.5%.
- **Trade rules:** worth a look. The EFTA agreement with Singapore covers the instruments, but a US rule of 19 November puts advanced chips to Singapore, Malaysia, Thailand and Indonesia under licence, with a window to about 17 February 2027.
- **An export licence:** worth a look. Metrology for advanced chip production can count as dual-use and need a licence from SECO; the four countries are not embargoed.
- **The franc:** strong. One franc bought about 1.55 Singapore dollars on 25 November.
- **So what:** factories installed now need calibration and repair for years, so a service office earns from the installed base even if new orders slow in 2027.

Contains information from Entities Registered with ACRA accessed on 25 November 2026 from
data.gov.sg, made available under the terms of the Singapore Open Data Licence version 1.0.

The workspace: `template/index.html?w=market-entry.json`.

## Strategic Planner · skill `strategic-planner`

A company's year, planned on every engine. One prompt, six engines, four of them free with no
account. Part 2 of the Vallmer Pack story (part 1 is Strategy Desk).
The page: https://antevo.ch/mcp/build/strategic-planner/

| | What happens | Engine |
|---|---|---|
| **1. The radar and its history** | Today's risks with trend, grades and the sign to watch; sixty days split in halves to show what grew and what dropped off. | Executive Brief |
| **2. Scenarios** | Base, upside and stress, each with signposts and dates, the lean, and the decisions to keep open. | Research (strategy desk) |
| **3. How unsettled, and where** | The index, fifty-two weeks of history, the breaks per week, the pairs for the company's currency and inputs. | Tremor Watch |
| **4. Board, supply chains, calendar, names** | The business board, the supply-chain and trade indices, the dated events, a new line's name and the register. | Strategy Radar · Executive Brief · Trademark · Companies |
| **5. The plan** | One paragraph, four stages with gates, a risk register, an early-warning dashboard. | all six |

### A real run, 25 November 2026

Vallmer Pack AG is an invented Swiss maker of packaging machines selling mostly in Germany.

- **The lean:** the base case, managed reflation (the ECB peaks around 3.0 to 3.25%, EUR/CHF 0.90 to 0.93, the 15% US arrangement holds), with a stagflation tail drawn at EUR/CHF 0.89.
- **The radar moved:** over 58 mornings, AI concentration rose from 14 of 140 entries to 32 of 150; trade war is rising again.
- **Markets:** Tremor Elevated at 2.42 times a normal week, breaks rising from 10 to 31 a week, credit the one calm family at 0.54x: refinance in the first quarter.
- **Supply chains:** stress at 79 of 100, up from 62 a month earlier: dual-source now, volumes later.
- **The gates:** the SNB and ECB read; two to three German surveys above 53; a permanent US tariff deal; the 2028 scenarios written.

The workspace: `template/index.html?w=strategic-planner.json`.

## Invoice Check · skill `invoice-check`

An invoice says the bank details changed: check before you pay. One prompt, two tools, one of
them free with no account.
The page: https://antevo.ch/mcp/build/invoice-check/

| | What happens | Tool |
|---|---|---|
| **1. The payee** | The company on the register, the website, the email address the invoice came from and the country of the account, each counted as does not match, note, on the record or not checked. | Guard |
| **2. The sender's address** | Whether the address is a lookalike of the website you know, and whether it is registered at all. | Guard |
| **3. The company's own record** | Active or not, four sanctions lists, and any register change in the last 30 days. | Companies (optional) |
| **4. What to confirm yourself** | The call on a number you already have, the last account you paid, the register, and what to do if the money has gone. | you |

### A real run, 25 November 2026

A made-up plumbing firm gets an email from its usual supplier of bathroom fittings: the bank
details have changed. The supplier is a real Swiss company, shown as Aquorim AG.

- **Does not match:** the email came from an address that adds the word "ch" to the supplier's website; that address is not registered at all; the new account is in Lithuania while the company is registered in Switzerland.
- **On the record:** the company is on the Swiss register, its website registered since 6 May 1996; not found on four sanctions lists; no register notice in the last 30 days.
- **Not checked:** one of Guard's four sources did not answer, and the workspace says so.
- **A clean answer is not a green light:** the same invoice from a free webmail address draws one note and nothing else.

Guard never receives an account number, only the two letters it starts with, and it never says
whether a payment should be made.

The workspace: `template/index.html?w=invoice-check.json`.

## All Your Banks On One Page · skill `banks-on-one-page`

Three banks, three statements: what do you actually own? One prompt, one tool.
The page: https://antevo.ch/mcp/build/banks-on-one-page/

| | What happens | Tool |
|---|---|---|
| **1. The banks** | Each account with the bank that holds it. | Wealth |
| **2. Each holding, with its bank** | Every holding matched to its account, added up per bank and in total, in the household's own currency. | Wealth |
| **3. Shares, bonds and the rest** | The split by kind of holding. | Wealth |
| **4. The same thing in more than one place** | Each holding added up across banks and portfolios: the largest, the largest three, and every one held more than once. | Wealth |
| **5. What is not there** | Property and loans, if recorded; "none recorded" if not. | Wealth |

### A real run, 25 November 2026

An example family with three made-up banks (Bank Halvern, Banque Sorvelle, Tessmar Privatbank). Companies are described, not named.

- **Three banks:** CHF 29.55m, CHF 3.91m and CHF 2.09m. Together CHF 35.55m.
- **Shares and bonds:** 87% in shares and share funds, 13% in one bond fund.
- **One company:** a US phone and device maker sits in three portfolios: added up, CHF 5.1m, 14.4% of everything.
- **Three companies:** with a software company and a chip designer, a third of everything.
- **Not on the page:** what is inside the three funds; no property and no loans are recorded.

The workspace: `template/index.html?w=banks-on-one-page.json`.

## What Is Inside Your Funds · skill `inside-your-funds`

A fund is one line on your statement: what is inside it? One prompt, one tool.
The page: https://antevo.ch/mcp/build/inside-your-funds/

| | What happens | Tool |
|---|---|---|
| **1. By industry, twice** | Counted as the statements show it and with the funds opened; which funds were opened; what share of the money each count covers. | Wealth |
| **2. By country, twice** | The same two counts by country. A fund counts as the country it is listed in until it is opened. | Wealth |
| **3. Side by side** | The lines that move most, with one plain sentence on why. | you read it |

### A real run, 25 November 2026

An example family: CHF 35.5m at three made-up banks, in single shares and five funds. Funds and companies are described, not named.

- **Technology:** 39.6% as the statements show it, 46.1% with the funds opened: CHF 2.3m more sits inside the funds.
- **America:** 88.1% on the statements, because four of the funds are American funds; 81.4% with the funds opened.
- **Switzerland:** 11.9%, then 15.4%: one of those American funds holds only Swiss companies.
- **Funds opened:** four of five, holding 20.4% of the money. A bond fund stayed closed, and the answer says so.
- **The limit:** funds are opened by industry and by country, not company by company.

The workspace: `template/index.html?w=inside-your-funds.json`.

## Today's Risks, In Francs · skill `risks-in-francs`

A list of risks every morning: what would each one cost you? One prompt, two tools, one of them free with no account.
The page: https://antevo.ch/mcp/build/risks-in-francs/

| | What happens | Tool |
|---|---|---|
| **1. The list with its figures** | Each risk on today's list, the what-if that stands for it, and its cost in total and for each portfolio. | Wealth |
| **2. In plain words** | What could happen, the what-if by name, the cost, the portfolio that moves most and least. | you read it |
| **3. The story behind each line** | What the risk is, whether it is rising, what to watch. | Executive Brief (optional) |
| **4. Past crashes, for scale** | The worst replays of past crashes on today's holdings. | Wealth |

### A real run, 25 November 2026

An example family: CHF 35.5m in five portfolios at three made-up banks. The risks are Antevo's list of 25 November 2026.

- **Tariffs push prices up:** the what-if is prices that keep rising while growth stalls: −CHF 5.3m, 15.0% of everything.
- **New tariffs on the largest trading partners:** a trade war that escalates: −CHF 1.9m, 5.3%. The cautious portfolio gains 1.1%.
- **The companies that supply AI fall out of favour:** money leaving technology shares: −CHF 1.6m, 4.6%.
- **A firm inflation figure:** interest rates two points higher: −CHF 0.17m, 0.5%.
- **A truce frays in the Gulf:** no what-if fits, so no figure. That is not the same as no effect.

The workspace: `template/index.html?w=risks-in-francs.json`.

## A Bank's Monday · skill `a-banks-monday`

One morning, four seats at a bank: what is unfolding, what it would do to the bank, to its clients and to the loans against their portfolios. One prompt, four tools, three of them free with no account.
The page: https://antevo.ch/mcp/build/a-banks-monday/

| | What happens | Tool |
|---|---|---|
| **1. What is unfolding** | Today's risks, which are rising, how long each has been on the list, how unsettled markets were last week. | Executive Brief, Tremor Watch |
| **2. The bank's own plan** | Each what-if applied to the bank's own split of client assets and income, with the arithmetic shown and the bank's assumptions marked as its own. | Wealth + the bank's figures |
| **3. The client banker** | Where each loan against a portfolio stands today and under each what-if, against the limit agreed with the bank. | Wealth |
| **4. The business clients** | Which lines on today's business board touch each business client. | Strategy Radar |
| **5. Meeting notes** | For each client: what moved and what to ask. | you read it |

### A real run, 26 November 2026

A made-up bank, Bank Halvern, and its made-up figures. The family is Antevo's example household: CHF 35.6m in five portfolios, with a made-up loan of CHF 4.5m against its growth portfolio.

- **The chief executive:** five risks, three rising. Last week markets were 2.4 times as unsettled as a normal week.
- **The bank's own plan:** if leveraged funds cut together (shares falling a fifth everywhere), client assets fall 20.1% and, on the bank's own assumptions, income 13.7%.
- **The client banker:** the loan stands at 46% against a limit of 55%. The portfolio can fall 15.7% before the limit; in the same what-if the loan would stand at 63%.
- **The business client:** two of eight lines on today's board touch a clothing importer: tariffs proposed on fourteen partners and a garment-wage rise in Bangladesh.
- **Across every what-if:** ten of thirty-five take the loan past its limit, four past the level where the bank may ask for more security.

The workspace: `template/index.html?w=a-banks-monday.json`.

## Your Own Wealth Terminal · skill `your-wealth-terminal`

One screen about your own money, built from a connected broker or exchange, or from the positions file your bank already gives you. One prompt, one tool. Antevo never sees a bank login.
The page: https://antevo.ch/mcp/build/your-wealth-terminal/

| | What happens | Tool |
|---|---|---|
| **1. Bring the holdings in** | Three ways: a broker (SnapTrade) or crypto connection in Antevo Wealth, read-only; a spreadsheet or statement handed over, each line recorded after a yes; or told. | Wealth |
| **2. What you own and owe** | Everything held, any loan, the split between shares and bonds, the banks and the countries. | Wealth |
| **3. The sum behind a figure** | Quantity, price with its date, exchange rate. | Wealth |
| **4. What moved** | The one-day move on each holding that has one, worked out from the prices and marked as such. | Wealth |
| **5. Risks, the loan, the dates** | Today's risks as what-ifs in the person's currency, a loan against its agreed limit, the dates ahead. | Wealth |
| **6. More panels** | The person asks for a panel; the tool is asked again. | you ask |

### A real run, 28 November 2026

Antevo's example household at three made-up banks, with a made-up loan. Prices of 27 November.

- **What it owns and owes:** CHF 36.21m held, a loan of CHF 4.5m, CHF 31.71m after the loan.
- **The sum behind a figure:** 8,063 shares at Friday's close, turned from dollars into francs: CHF 2.42m. Share prices are left off the public example.
- **What moved on Friday:** about CHF 236,000 up on the six of twelve holdings that carry a one-day move.
- **Today's risks:** five on the list, four with a figure; shares falling a fifth would take CHF 7.56m off.
- **The loan:** 45% of the pledged holdings against a limit of 55%; nine of thirty-five what-ifs go past the limit.
- **Not recorded:** money paid in and taken out, purchase prices, property.

The workspace: `template/index.html?w=your-wealth-terminal.json`.

## What Today Means For You · skill `what-today-means-for-you`

The news is about the world; this is about you. One prompt, one tool, no share prices.
The page: https://antevo.ch/mcp/build/what-today-means-for-you/

| | What happens | Tool |
|---|---|---|
| **1. Today's risks, in your currency** | Each risk on the morning list with the what-if that stands for it and what it would cost. | Wealth |
| **2. What the loan costs** | The amount owed times today's rate, shown as a sum. | Wealth |
| **3. If rates moved** | The amount owed times the move the person names. A sum, never a view on rates. | you work it out |
| **4. Income against interest** | The past twelve months of dividends and interest, set against the year's interest. | Wealth |
| **5. The loan against its limit** | Today and in each what-if; never what the bank will do. | Wealth |
| **6. A bad year, what is due, what is missing** | Past crises replayed, the dates ahead, and every empty line said plainly. | Wealth |

### A real run, 28 November 2026

Antevo's example household, with a made-up bank and a made-up loan. Prices of 27 November.

- **Today's risks:** five on the list, four with a figure, from CHF 1.85m to CHF 7.56m. What-ifs, not forecasts.
- **The loan's cost:** CHF 4.5m at 1.06% is CHF 47,700 a year. One point more is CHF 45,000.
- **Income against interest:** CHF 434,000 over twelve months, about nine times the interest.
- **The loan against its limit:** 45% against 55% today; 61% if shares fell a fifth.
- **A bad year:** a replay of 2000 to 2002 takes CHF 14.84m off four of the five portfolios in the answer.
- **Not recorded:** goals, property, money paid in and taken out.

The workspace: `template/index.html?w=what-today-means-for-you.json`.

## Portfolio Concentration · skill `portfolio-concentration`

Every account read as one book. One prompt, three engines; Wealth needs your Antevo account.
The page: https://antevo.ch/mcp/build/portfolio-concentration/

### A real run, 25 November 2026

Antevo's model book: three accounts named Capital Preservation, Balanced and Growth. Holdings are described, never named.

- **One company:** worth a look. The largest holding, a US phone and device maker, is 17.3% of the whole and sits in all three accounts; three US technology shares make 40.7%.
- **One industry:** worth a look. Technology 48%; a US bank share and a US bank fund are the same industry twice.
- **One country, one currency:** worth a look. 85.9% in the United States and in dollars, for a household that spends francs.
- **The names on the accounts:** worth a look. Five of the nine holdings sit in all three; a replay of 2000 to 2002 gives −34%, −46% and −61%. A replay, not a forecast.
- **Cash when needed:** on the record. Every position is listed and counted as sellable within a day.

The workspace: `template/index.html?w=portfolio-concentration.json`.

## Strategy Desk · skill `strategy-desk`

Today's developments matched to a company's objectives. One prompt, three engines.
The page: https://antevo.ch/mcp/build/strategy-desk/

### A real run, 25 November 2026

Vallmer Pack AG is an invented Swiss packaging maker with five objectives.

- **Grow sales in Germany:** an opening. German surveys at 55 in November, above forecasts; France contracted.
- **Open a US service hub:** worth a look. Higher US tariffs on the EU, China and more are reported for the week; rates and dates not yet published.
- **A second source outside China:** worth a look. The reported list names the EU as well.
- **Hold margins with a strong franc:** worth a look. The franc is 2.2% stronger against the euro in a year; the Swiss National Bank decides on 10 December.
- **So what:** the same German order earns more euros and fewer francs, so objectives 1 and 4 pull against each other.

The business board is credited as the Antevo Executive Brief. The workspace: `template/index.html?w=strategy-desk.json`.

## The Franc Rose · skill `franc-rose`

What a currency move did to your money, in your own currency. One prompt, three engines.
The page: https://antevo.ch/mcp/build/franc-rose/

### A real run, 25 November 2026

Antevo's model book, read in francs.

- **The currencies:** 85.9% priced in dollars, 14.1% in francs, none in euros.
- **This week:** the dollar lost 1.5% against the franc; about 1.3% off the book in francs from the currency alone.
- **This year:** the dollar is up 3.4%; about 2.9% added in francs.
- **The steady part:** a short-dated US government bond fund, 32.5% of Capital Preservation, moves with the dollar in francs.
- **The dates:** US inflation on 25 November, US jobs on 4 December, the Swiss National Bank on 10 December.

The workspace: `template/index.html?w=franc-rose.json`.

## Competitor Watch · skill `competitor-watch`

Your rivals, read on the public record. One prompt, three engines.
The page: https://antevo.ch/mcp/build/competitor-watch/

### A real run, 25 November 2026

Three real Swiss rivals of the invented Vallmer Pack AG, under invented names.

- **Brenvik Packaging Systems AG:** a busy record. A merger in 2024, signatories changed three times since, first marks abroad in December 2025, in classes 7, 9 and 42.
- **Tessmer Pack AG:** worth a look. Eight marks in Australia, Canada, Israel and Singapore; seven registered, one pending, none lapsed.
- **Orvanta Group AG:** a quiet record. A holding company since 2018; no marks under its own name.
- **So what:** two rivals file in Canada, and US tariff plans were reported this week.

The workspace: `template/index.html?w=competitor-watch.json`.

## Your Own Research Desk · skill `research-desk`

One question, answered as a research desk. One prompt, three engines; Research uses credits.
The page: https://antevo.ch/mcp/build/research-desk/

### A real run, 25 November 2026

The question: is the chip sell-off spreading?

- **Across markets:** wider than usual, easing. Tremor Watch elevated, 2.42 times a normal week, down from 3.84.
- **Where it sits:** Taiwan at the centre; Taiwan and the US fear gauge were the week's most unusual pair.
- **US shoppers and credit:** not reached. The chip index fell 7.9% on 24 November while retailers rose 2.3%.
- **Metals:** joined the same trade.
- **The cause:** policy, still unfolding: a US rule on AI chip licences and tariff findings on 16 economies.

The workspace: `template/index.html?w=research-desk.json`.

## Intelligence Terminal · skill `intelligence-terminal`

Your own morning page, built from code on the four free engines. No account, no API key, no model in between.
The page: https://antevo.ch/mcp/build/intelligence-terminal/

```bash
python3 skills/intelligence-terminal/scripts/antevo-terminal.py              # writes workspace.json
python3 skills/intelligence-terminal/scripts/antevo-terminal.py --watch-name Yourbrand   # adds a name screen
```

The script (standard library only) calls the Executive Brief, Tremor Watch, Strategy Radar and, with
`--watch-name`, Trademark over MCP, and writes four panels: markets today, market strain, the business board
and the next two weeks. `template/intelligence-terminal.json` is its own output of 25 November 2026.

## The template

`template/` is one page that renders one file, `workspace.json`. The skill fills it; so can your
own agent. Restyle it, rename it, turn it into your own product.

```bash
cd template && python3 -m http.server 8000   # then open http://localhost:8000
```

The file's blocks are all optional, so the same page renders other builds too: `tries` (options
checked one by one), `steps` (next actions with links), `sections` (a finding, its `so_what`, its
evidence and source), `links`, `roadmap` and `watch`. `index.html?w=due-diligence.json`,
`index.html?w=supply-chain.json`, `index.html?w=m-and-a.json`, `index.html?w=real-estate.json`, `index.html?w=family-office.json`, `index.html?w=market-entry.json`, `index.html?w=fintech-launch.json`, `index.html?w=strategic-planner.json`, `index.html?w=invoice-check.json`, `index.html?w=banks-on-one-page.json`, `index.html?w=inside-your-funds.json`, `index.html?w=risks-in-francs.json`, `index.html?w=a-banks-monday.json`, `index.html?w=your-wealth-terminal.json`, `index.html?w=what-today-means-for-you.json`, `index.html?w=portfolio-concentration.json`, `index.html?w=strategy-desk.json`, `index.html?w=franc-rose.json`, `index.html?w=competitor-watch.json`, `index.html?w=research-desk.json` and `index.html?w=intelligence-terminal.json` render the other runs. See [template/README.md](template/README.md).

## The eight engines

| Engine | Address | Access |
|---|---|---|
| Trademark | `https://trademark.antevo.ch/mcp` | free, no account |
| Guard | `https://api.antevo.ch/mcp/guard/mcp` | free, no account |
| Strategy Radar | `https://api.antevo.ch/mcp/strategy/mcp` | free, no account |
| Executive Brief | `https://api.antevo.ch/mcp/executive/mcp` | free, no account |
| Tremor Watch | `https://api.antevo.ch/mcp/tremor/mcp` | free, no account |
| Companies | `https://api.antevo.ch/mcp/companies/mcp` | any Antevo account; finding is free, opening a file uses credits |
| Research | `https://api.antevo.ch/mcp/research/mcp` | any Antevo account; answers use credits |
| Wealth | `https://api.antevo.ch/mcp/wealth/mcp` | your Antevo Wealth account; read only in these builds |

Not on Claude? Add the addresses to any MCP client and paste a recipe at the start of the
conversation: [antevo-startup-launch.md](https://antevo.ch/mcp/build/antevo-startup-launch.md),
[antevo-due-diligence.md](https://antevo.ch/mcp/build/due-diligence/antevo-due-diligence.md),
[antevo-supply-chain.md](https://antevo.ch/mcp/build/supply-chain/antevo-supply-chain.md),
[antevo-m-and-a.md](https://antevo.ch/mcp/build/m-and-a/antevo-m-and-a.md),
[antevo-real-estate.md](https://antevo.ch/mcp/build/real-estate/antevo-real-estate.md) or
[antevo-family-office.md](https://antevo.ch/mcp/build/family-office/antevo-family-office.md), or the recipe on any build's page under [antevo.ch/mcp/build](https://antevo.ch/mcp/build/).

## More builds

The same engines, a different building on top: twenty-two builds so far, and the template is yours to build the next.

## The rules every build keeps

Every figure keeps its date, and Antevo's answers are quoted as Antevo's. A trademark screen is
not legal clearance, and an unregistered domain can be taken at any time. An M&A read never says a company is for sale and never guesses why a notice was filed. A property read never says whether to buy and is not a legal review of the purchase. A family read never says what to buy, sell or hedge and never states a value of holdings. A quiet week on a route means no alerts in the sources read, never a safe route. The plan is options to
consider, never investment, legal or tax advice. A due-diligence read is public records only:
not a KYC, AML or sanctions-compliance screen, not a credit report, and never about a person's conduct. A portfolio or currency read never says what to buy, sell or hedge, and a crash replay is never a forecast. A strategy read gives possible responses with what would make each right, never a decision. A competitor read is the public record only and never says why a notice was filed. Nothing here trades, moves money or decides for you.
