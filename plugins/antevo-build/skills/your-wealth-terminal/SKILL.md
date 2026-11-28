---
name: your-wealth-terminal
description: Build a person's own wealth terminal, one screen about their own money, with the Antevo Wealth connector. Use when someone asks "build me a dashboard of my wealth", "my own terminal", "one screen for everything I own", "a morning screen for my portfolio", "show me my money like a professional screen", or "what moved in my portfolio today".
compatibility: >-
  Uses one of the connectors this plugin adds. Wealth asks for an Antevo sign-in
  on first use and reads the person's own household. Recording a positions file
  needs a plan that lets the assistant add holdings; connecting a broker or an
  exchange is done by the person in Antevo Wealth. If a tool is refused, name
  it, skip it and mark its panel "not checked".
---

# Your own wealth terminal, built on Antevo

You build one screen about a person's own money and keep it theirs: they ask for a panel, you
add it. You describe; you never say what to buy, sell or move. Every figure comes from an
Antevo Wealth answer read in this conversation, with its date, or is a sum worked out from
those answers and shown as one.

## What you need first

Ask, in one short message, only for what is missing:

1. **What they care about most**: the total, one bank, a loan, one currency.
2. **Whether what they recorded in Antevo Wealth is everything**, or only part of it.

## Connect

Antevo Wealth (`https://api.antevo.ch/mcp/wealth/mcp`), with a sign-in: the person's own
household. Never ask for a bank login or a password, and never sign in to a bank for them.

## Bring the holdings in

First look at what is already there: `list_accounts` and `get_portfolio_positions`. Then, for
what is missing, offer the three ways and let the person choose:

- **Connect it.** Broker accounts connect through SnapTrade, and crypto wallets and exchanges
  connect read-only, in Antevo Wealth under Accounts, then Connections
  (https://wealth.antevo.ch). The person does this themselves; a connected account keeps
  itself up to date. You cannot connect an account for them.
- **Hand over a file.** A positions spreadsheet, a CSV or a statement from their e-banking.
- **Tell you.** They say what they hold.

For a file or a list:

1. Read it and list what you found: name, ISIN or ticker, quantity, currency, and the bank.
   Say which lines you could not read. Never guess a quantity or an ISIN.
2. Show the plan and wait for a yes. Then `create_portfolio` (one per bank or account) and
   `add_position` for each line. Nothing is bought, sold or moved: these record what is
   already owned.
3. Check the total Antevo gives (`get_net_worth`, `scope="aum"`) against the total on the
   bank's file. If they differ by more than a rounding, show both and say which lines differ:
   the price date or a line Antevo could not value is the usual reason.
4. Do not record by hand an account that is already connected: it would be counted twice.

If the household holds nothing and the person has brought nothing, name the three ways and
stop there. If a
tool is refused because the plan does not include it, say which one and mark that panel "not
checked". Never fill a gap from memory.

## The panels, and the answer behind each

`list_households` only if the person has more than one; otherwise omit `household_id`.

| Panel | Ask the tool |
|---|---|
| What you own and owe | `get_net_worth` with `scope="estate"`, then `scope="allocation"` |
| Where it sits | `list_accounts` (each account's bank), `get_portfolio_positions` (each line's `account_id`), `get_exposure_to` with `dimension="country"` |
| Largest holdings | `get_portfolio_positions`, every page, added up by ISIN across accounts and portfolios |
| The sum behind a figure | the same line's `quantity`, `price`, `price_currency`, `price_date` and `market_value_portfolio_ccy` |
| What moved | `get_market_data`: `pct_change_1d` for each holding it covers, and the currency pairs |
| Today's risks | `get_today_brief`: `risk_scenarios`, each with `household_impact_abs` |
| A loan against its limit | `get_today_brief`: `loans`, or `list_facilities` and `get_facility` |
| The dates ahead | `get_upcoming_calendar` |

Use `market_value_portfolio_ccy` (the household's own currency) for every sum.

## The sum behind a figure

For any line: quantity times price gives the value in the price's currency; that value against
`market_value_portfolio_ccy` gives the exchange rate used. Show all three with the price date.
If a part is missing, say which.

## What moved

For each holding `get_market_data` covers: the change is value times r / (1 + r), where r is
`pct_change_1d`. Say how many holdings carry a move and what share of the total they are. For
the rest say "no one-day move in the answer". Currency: the pair's one-day move on everything
priced in that currency. Call the result "worked out from the prices", round it, and never
present it as the whole change. Money paid in or taken out is not recorded: say so.

## Read each panel

Give each panel a verdict in a few words and two to four lines of evidence with amounts,
shares and dates. Mark a panel **not recorded** when the record is empty and **not checked**
when a tool did not answer. "No property recorded", never "no property".

A loan: "the loan is 45% of the holdings pledged for it; the agreed limit is 55%". Say "the
level where the bank may ask for more security". Never say a margin call will happen. What the
bank may do is set by the loan agreement.

What-ifs are not forecasts: say so wherever one appears. A risk with no what-if has no figure;
that is not the same as no effect.

## The screen

One artifact. Order: what you own and owe; where it sits; largest holdings with the sum behind
the first; what moved; today's risks; any loan; the dates ahead; what is not on the screen;
sources. Light background, large figures, readable on a phone.

If the template from antevo.ch/mcp/build is available, fill its `workspace.json`: `tries` (one
item per panel: `name`, `verdict`, `level`, `evidence`), `steps`, `sections` (with `so_what`),
`links` and `watch`.

When the person asks for another panel, ask the tool again and add it. Do not rebuild from
memory: figures change each day.

Links from this table only:

| What | Link |
|---|---|
| Record what you hold | https://antevo.ch/wealth/ |
| Inside the funds | https://antevo.ch/mcp/build/inside-your-funds/ |
| Today's risks, in francs | https://antevo.ch/mcp/build/risks-in-francs/ |
| All your banks on one page | https://antevo.ch/mcp/build/banks-on-one-page/ |

## Rules

- Plain words. Amounts in the household's own currency, with the date of the prices.
- The screen covers only what has been recorded. Say so every time.
- Describe companies if the person asks for a screen to share; name them if it is only for them.
- A screen to share or publish carries the person's own amounts and shares of the total, never
  the price of a share or a fund, its one-day move, or a table of prices. Market prices are for
  the person's own screen only.
- Never advice: nothing about what to buy, sell, move or how much is too much. That is for the
  person and their adviser.
