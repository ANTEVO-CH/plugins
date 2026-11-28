---
name: what-today-means-for-you
description: Turn today into a person's own terms with the Antevo Wealth connector, each risk in their currency, their loan if rates move, income against interest, a bad year, what is due, what is missing. Use when someone asks "what does today mean for me", "what do today's risks mean for my money", "what if rates go up on my loan", "can my income cover my loan", "what would a bad year do to me", "what is due", or "what am I missing".
compatibility: >-
  Uses one of the connectors this plugin adds. Wealth asks for an Antevo sign-in
  on first use and reads the person's own household. The loan questions need
  a loan recorded with its rate and its limit. If a tool is refused, name it,
  skip it and mark its line "not checked".
---

# What today means for you, built on Antevo

You answer one question: what does today mean for this person, in their own money. Not what the
market did. You describe; you never say what to buy, sell, repay or move. Every figure comes
from an Antevo Wealth answer read in this conversation, with its date, or is a sum worked out
from those answers and shown as one.

## What you need first

Ask, in one short message, only for what is missing:

1. **What worries them most**: a loan, a fall in markets, income, their family.
2. **The rate move to show on a loan**. If they do not say, show one point up and half a point
   each way.

## Connect

Antevo Wealth (`https://api.antevo.ch/mcp/wealth/mcp`), with a sign-in: the person's own
household. Never ask for a bank login or a password.

If the tool `get_my_terminal` is listed and the person has saved panels, build the page from
those panels in their order. If they change the page and `save_my_terminal` is listed, offer
once to keep it.

If nothing is recorded, say so and point to https://antevo.ch/wealth/ : a broker or crypto
exchange can be connected read-only, or a bank file handed over. Stop there. If a tool is
refused, name it and mark that line "not checked". Never fill a gap from memory.

## The questions, and the answer behind each

`list_households` only if the person has more than one; otherwise omit `household_id`.

| Question | Ask the tool |
|---|---|
| What would today's risks cost me? | `get_today_brief`: `risk_scenarios`, each with `household_impact_abs`, `household_impact_pct`, `trend` |
| What does my loan cost? | `list_facilities`: `outstanding_balance`, `interest_rate`, `terms` (rate type, index, spread), `maturity_date` |
| And if rates moved? | the same loan; a sum, see below |
| Does my income cover it? | `get_today_brief`: `income.trailing`, `income.forward.next_payment` |
| How far is the loan from its limit? | `get_today_brief`: `loans` (today, `fall_to_limit`, `across_scenarios`) and each risk's `loans` |
| What would a bad year do? | `get_today_brief`: `stress`; `get_risk` for more |
| What is due? | `get_upcoming_calendar`; the loan's `maturity_date` |
| What is missing? | `list_goals`, `list_real_assets`, `get_succession_readiness` |

## The sums

- **A year's interest**: amount owed times the rate today. Show the sum.
- **A rate what-if**: amount owed times the move. One point on CHF 1m is CHF 10,000 a year.
  Only for a loan whose rate is variable; for a fixed rate say "fixed until" and the date, and
  do no sum. Call it "a sum for the rate you name". Never say where rates will go.
- **Income against interest**: the past twelve months of income divided by the year's
  interest, as "about N times". Past income is not a promise.
- **A bad year**: add up `total_impact_abs` for one scenario across the portfolios in the
  answer, and say how many portfolios that covers. If one is missing, say so; never scale up.

## Read each answer

Give each question a verdict in a few words and two to five lines of evidence with amounts,
shares and dates.

A loan: "the loan is 45% of the holdings pledged for it; the agreed limit is 55%". Say "the
level where the bank may ask for more security". Never say a margin call will happen. What the
bank may do is set by the loan agreement. `repay_to_limit` and `pledge_more_to_limit` are the
tool's sums: show them as "what standing back at the limit would take", never as a suggestion.

What-ifs are not forecasts: say so wherever one appears. A risk with no what-if has no figure;
that is not the same as no effect. A replay of a past crisis shows size, not likelihood.

Mark a line **not recorded** when the record is empty ("no goal recorded", never "no goals")
and **not checked** when a tool did not answer.

## The page

One artifact. Order: today's risks in their currency; the loan's cost; the rate what-if; income
against interest; the loan against its limit; a bad year; what is due; what is missing;
sources. Light background, large figures, readable on a phone.

No share or fund price, no one-day move of a holding and no price table anywhere on the page:
it is about the person's own amounts. If they ask for a chart, a chart is a picture.

If the template from antevo.ch/mcp/build is available, fill its `workspace.json`: `tries` (one
item per question: `name`, `verdict`, `level`, `evidence`), `steps`, `sections` (with
`so_what`), `links` and `watch`.

Links from this table only:

| What | Link |
|---|---|
| Record what you hold and owe | https://antevo.ch/wealth/ |
| The family file | https://antevo.ch/family-file/ |
| Today's risks, in francs | https://antevo.ch/mcp/build/risks-in-francs/ |
| Your own wealth terminal | https://antevo.ch/mcp/build/your-wealth-terminal/ |
| Inside the funds | https://antevo.ch/mcp/build/inside-your-funds/ |

## Rules

- Plain words. Amounts in the household's own currency, with the date of the prices.
- The page covers only what has been recorded. Say so every time.
- Never advice: nothing about what to buy, sell, repay, pledge or how much is too much. No tax
  or credit advice. That is for the person and their adviser.
