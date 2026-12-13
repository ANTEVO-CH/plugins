# Changelog

All notable changes to the Antevo plugins are documented here.

## 2026-12-13 — Wealth: the questions first

- **`antevo-wealth`**: the plugin description, the marketplace line and the README now open with the questions people bring (what am I worth, where is everything, what would my family need to find, what is outside my banks, what a move touches). Words only; no skill, tool or count changed.

## 2026-12-02 — Counts worked out from the repository

- **`.github/scripts/counts.py`**: every count in the READMEs, the manifests and
  the pictures (plugins, skills, builds, engines) is computed from the files.
  The check runs in CI; a stale number, alt text or picture fails it. The fix is
  one command: `python3 .github/scripts/counts.py --write`.
- The README pictures are drawn from templates (`assets/src/pictures.json` holds
  the words, never a number) in light and dark, and `assets/src/pictures.lock`
  lets CI check them without drawing.
- README today: nine plugins, 64 skills, twenty-two builds, ten engines (six
  without an account).

## 2026-12-01 — Antevo Guard 0.1.0

- **`antevo-guard`**, new plugin: check a company before you pay it. Two connections:
  the public one (`check_payee`, `check_domain`, no account) and the signed-in one
  (payee book, document checks, alerts and the name watch).
- Four skills: `payee-check`, `document-check`, `payee-book-review`,
  `impersonation-watch`. Each keeps the wording rules: never "safe", "verified" or
  "cleared", never whether to pay, never an account number.
- Registers read today: Switzerland, the UK and Singapore.
- README: nine plugins, 64 skills.

## 2026-11-25 — Build with Antevo 0.8.0

Six new builds, each with a recipe, an example from a real run of 25 Nov 2026 and a
skill; the Wealth connection joins the plugin (eight engines).

- **`portfolio-concentration`**: every account read as one book (Wealth, Tremor
  Watch, Executive Brief). `template/portfolio-concentration.json`: Antevo's model
  book, holdings described, never named.
- **`strategy-desk`**: the day's business board, brief and research desks matched
  to a company's objectives, with possible responses and what would settle each.
  `template/strategy-desk.json`: Vallmer Pack AG, an invented Swiss packaging maker.
- **`franc-rose`**: what a currency move did to a book, in your own currency.
  `template/franc-rose.json`: the model book read in francs.
- **`competitor-watch`**: rivals read on the public record (Companies, Trademark,
  Strategy Radar). `template/competitor-watch.json`: three rivals under invented names.
- **`research-desk`**: one question answered as a research desk (Research, Executive
  Brief, Tremor Watch). `template/research-desk.json`: "Is the chip sell-off spreading?"
- **`intelligence-terminal`**: a morning page from code on the four free engines, with
  `scripts/antevo-terminal.py` (standard library only). `template/intelligence-terminal.json`
  is the script's own output.
- README: 51 skills, thirteen builds.

## 2026-11-25 — Build with Antevo 0.7.0

- **`antevo-build`, `market-entry`**, new skill: reads a new country before a
  company opens there. The name screened in the country's trademark registers,
  company register and domain (Trademark), demand and the currency (Research,
  economy desk), the trade agreement and export rules (Research, geopolitics
  desk), what changed for companies today (Strategy Radar), the dated events
  ahead (Executive Brief) and market strain (Tremor Watch). Export control comes
  first among the steps; the skill never says whether a product is controlled.
  `template/market-entry.json` is the example run of 25 Nov 2026: Alpenmess, an
  example Swiss instrument maker, opening in Singapore.
- README: 45 skills; builds, plugins and cover pictures redrawn.

## 2026-11-25 — Build with Antevo 0.6.1

- **`antevo-build`**, examples: company names in the six example workspaces,
  templates and README are now invented stand-ins (Morvane, Quorvia, Telvaro,
  Lanyu Electronics, Ferrant, Quintal and Talgen Robotics, Varenta Immobilien,
  Helvoran Bank). The findings are still the real 25 November runs; register
  numbers, LEIs, domains and links to individual notices are taken out, and
  towns are given as cantons. Pictures redrawn.

## 2026-11-25 — Build with Antevo 0.6.0

- **`antevo-build`, `family-office`**, new skill: reads the week against what a
  family owns and relies on. The day's brief, the risk radar and the dated
  events ahead (Executive Brief); what touches the family company (Strategy
  Radar); the scenarios for the months ahead (Research, strategy desk); market
  strain (Tremor Watch); the firms the family relies on in the register
  (Companies) and a payee check before anything new is paid (Guard). Each
  holding gets a line on what moved for it, then what to bring to the family
  meeting with the links. Never says what to buy, sell or hedge, and never
  states a value of holdings. `template/family-office.json` is the example
  Swiss family run of 25 Nov 2026.
- **README:** 44 skills.

## 2026-11-25 — Build with Antevo 0.5.0

- **`antevo-build`, `real-estate`**, new skill: reads a property purchase before
  signing. The seller in the register, on the sanctions lists and by its dated
  notices (Companies); where the deposit goes (Guard); the market where the
  buyer buys and the mortgage with the lending rules (Research, real estate and
  mortgages desks); the price against history (Executive Brief, house prices
  since 1970); market strain (Tremor Watch); each with a "so what", then what
  to do before signing with the official links. Never says whether to buy.
  `template/real-estate.json` is the Zurich apartment run of 25 Nov 2026.
- **README:** 43 skills.

## 2026-11-25 — Build with Antevo 0.4.0

- **`antevo-build`, `m-and-a`**, new skill: maps the companies registered in a
  niche (Companies), reads a shortlist one by one — register, dated notices,
  group, sanctions lists, brands (Trademark) — lists what to check before a
  first approach with the official links, and reads the deal climate: financing
  and the currency (Research), market strain (Tremor Watch) and the niche's
  market (Strategy Radar), each with a "so what". Never says a company is for
  sale. `template/m-and-a.json` is the Swiss robotics run of 25 Nov 2026.
- **README:** 42 skills.

## 2026-11-25 — Build with Antevo 0.3.0

- **`antevo-build`, `supply-chain`**, new skill: checks a supply route leg by leg
  before the next order — the supplier (Guard), leaving the origin (risk radar and
  business board), the route (chokepoints, hotspots, disaster alerts, the shipping
  desk), the last mile and fuel and freight — each running, worth a look,
  disrupted or not checked; what to settle with the official links; a "so what"
  for tariffs and curbs, the route, fuel and the dated events ahead.
- **Template:** `grey` level for what was not checked;
  `template/supply-chain.json` is the Taiwan to Basel run of 25 Nov 2026.
- **README:** 41 skills.

## 2026-11-25 — Build with Antevo 0.2.0

- **`antevo-build`, `due-diligence`**, new skill: checks a company before signing,
  paying or partnering. Five checks in turn (the register and LEI, the sanctions
  lists, the website and email domain through Guard, what changed lately, which
  group company signs), each on the record, worth a look, mismatch or not
  checked; what to settle before signing with the official links; a "so what"
  for who is behind it, its brand and its market today. Public records only.
- **Guard** joins the plugin's connectors (`https://api.antevo.ch/mcp/guard/mcp`,
  public): seven engines.
- **`startup-launch`:** a name is clear when every near mark is only loosely
  alike (tier `watch`), whatever its classes; a high-tier mark in the founder's
  classes is a "close call" for a lawyer, not a fall. The old rule called almost
  every real name taken.
- **Template:** `tries.item` names the cards (`Try`, `Check`); links to antevo.ch
  show → rather than ↗. `template/due-diligence.json` is the run of 25 Nov 2026.

## 2026-11-25 — Build with Antevo 0.1.0

- **`antevo-build`**, new: tools built on six Antevo engines. First skill,
  `startup-launch`: tries the candidate names in order until one is clear
  (Trademark: marks, Swiss companies, domains), lists the steps to register it
  with official links and a watch, reads the competition (Companies), the market
  (Strategy Radar), costs and funding (Research), the regime (Executive) and
  market strain (Tremor Watch) with a "so what" for each, joins the findings and
  builds a launch workspace with a 90-day roadmap. `template/` renders any build
  from one `workspace.json` (tries, steps, sections); the example is a real run
  of 25 Nov 2026. Every figure dated; options to consider, never advice.
- **README:** eight plugins, 39 skills; the badge said six and 35.

## 2026-11-23 — Research 0.1.0

- **`antevo-research`**, new: Antevo's research desks
  (`https://api.antevo.ch/mcp/research/mcp`, any Antevo account, one read-only
  tool, `ask_desk`) with three skills: `ask-a-desk`, `joined-up-view` and
  `company-read`. Answers are quoted as Antevo's view with their dates; never a
  recommendation, rating, price target or expected price level; no outlets or
  research houses named.
- **README:** seven connections, 38 skills.

## 2026-11-22 — Strategy Radar 0.1.0

- **`antevo-strategy-radar`**, new: Antevo's daily business board of risks and
  opportunities for companies (`https://api.antevo.ch/mcp/strategy/mcp`, public,
  two read-only tools) with three skills: `strategy-setup`, `strategy-today` and
  `board-read`. Five questions become a profile of exposure tags and objectives
  that stays in the user's assistant; no tool takes company details. Grades stay
  in words; responses are possible responses with reasons, never advice.
- **README:** six connections, 35 skills.

## 2026-11-07 — Wealth 0.7.0

- **`antevo-wealth` succession-readiness**, new: answers "if something happened
  to me tomorrow, what's missing?" from the household's own succession data —
  the readiness band, the first three gaps, the open Legacy checklist items, the
  documents to add to the vault, and the kind of professional to involve. Uses
  the connector's two new read-only tools, `get_succession_readiness` and
  `get_succession_checklist`, which return people by role, never by name, and
  never checklist notes. Not legal or tax advice.
- **README:** thirteen skills; Wealth has 40 tools from `tools/list` once
  antevo-wealth-api#601 is live. A connection made before the succession scope
  existed connects again to include it.

## 2026-10-28 — Tremor Watch 0.1.0

- **`antevo-tremor-watch`**, new: the weekly Antevo Tremor Index
  (`https://api.antevo.ch/mcp/tremor/mcp`, public, four read-only tools) with three
  skills: `market-strain`, `what-broke` and `episode-compare`. Descriptive, not a
  forecast; the skills cite the week and add no price levels.

## 2026-10-27 — Wealth 0.6.1

- **`antevo-wealth` market-signals-period** no longer calls
  `get_correlations(window=…)`: the tool takes only `effect_type` and `limit`,
  so the skill reads correlations as the current read and does not describe a
  shift over the window unless the response dates one. The per-instrument history
  row names `run_technical_analysis(identifier=…, history_days=…)` instead of an
  unnamed tool.
- **READMEs and SECURITY.md:** Trademark's eleven sign-in tools use OAuth 2.1
  like Wealth and Mandates, and four of them change the signed-in user's records.
  Mandates can also assign a team member and create a time-limited share link to
  a document, which is confirm-gated. Tool counts unchanged (Executive 15,
  Trademark 16, Wealth 38, Mandates 24, from `tools/list`).

## 2026-10-26 — Executive 0.4.1, Trademark 0.5.1, Mandates 0.1.2

- **`antevo-executive`** lists as "Antevo Executive Brief" (`displayName`), the
  name of the connector it pairs with.

- Version bumps for the 2026-10-25 changes below (READMEs, listing icons, skill
  fixes), now that the marketplace.json copy change has landed.
- **`antevo-executive`** marketplace description no longer lists cables: the
  connector withholds the submarine-cables layer.

## 2026-10-25 — Executive, Trademark and Mandates ready for the Claude directory

- **READMEs and listing icons.** `antevo-executive`, `antevo-trademark` and
  `antevo-mandates` each get a README.md in the plugin folder, saying what the
  plugin does and what it sends where, and the Antevo mark as
  `.claude-plugin/icon.png`, as `antevo-wealth` has.
- **`antevo-executive` world-map** no longer offers a `submarine_cables` layer.
  The connector withholds it (`layers_withheld`); the skill now lists the eight
  layers it serves, marks `disasters` and `displacement` as opt-in, and reads
  `layers_withheld`. The manifest description and keywords drop submarine cables.
- **`antevo-trademark` holder-investigation** no longer calls `buy_credits`,
  which the connector does not list. Credits are added on the Antevo desk
  (Settings → Investigation credits), never in the conversation.
- **`antevo-mandates`.** meeting-prep says once that the generated brief is not
  available when the connector says so, and does not chase the `get_client_notes`
  tool its message names. reviews-due and succession-scan say the lists cover the
  clients the sign-in can see; succession-scan re-sorts by completion.
- **README:** the Trademark connection lists 16 tools, as `tools/list` returns.
- Versions were bumped on 2026-10-26, after the open marketplace.json change landed.

## 2026-10-10 — Wealth 0.6.0: recording holdings, meeting prep, current tool names

- **`antevo-wealth` 0.6.0**
  - **New skill: `record-holdings`.** It reads holdings from a statement,
    screenshot or list and checks them with the user before any tool call. It then
    records them with `create_portfolio` and `add_position`, a few at a time, each
    only after the user approves the plan. It never buys, sells or moves money.
  - **New skill: `advisor-meeting-prep`.** A one-page brief before a meeting with
    the user's own banker: what that bank holds, drift, credit, goals and dates,
    ending in questions, not verdicts.
  - **Five skills named tools retired in the September tool consolidation;** they
    now call today's tools:
    - `get_portfolio_summary` → `get_net_worth(scope='allocation')`
    - `get_household_aum` → `get_net_worth(scope='aum')`
    - `get_risk_dashboard` / `get_portfolio_risk` → `get_risk`
    - `get_market_brief` → `get_brief(kind='market')`

    daily-brief also stops calling `get_drift_snapshot`, which fails on the
    server; it reads drift per portfolio with `get_portfolio_drift`.
    The affected skills were concentration-and-drift, daily-brief,
    liquidity-and-leverage, portfolio-stress-radar and wealth-portfolio-review.
  - **Plan limits:** record-holdings records the largest holdings first and stops
    cleanly when the plan's holding limit is reached, passing on the server's
    message. wealth-portfolio-review and advisor-meeting-prep treat a
    `forbidden_tier` section as "not included on this plan" and carry on with the
    rest. No skill quotes a price or plan name of its own.
  - **`wealth-portfolio-review`** also covers weekly and monthly reviews. It takes
    portfolio ids from household-wide `get_risk()`, and on an empty book it passes on the
    connector's `next_step` instead of presenting zeros.
- **README:** the Wealth connection now has 38 tools, and it no longer claims every
  tool is read-only.

## 2026-09-15 — Crypto withdrawn

- **`antevo-crypto` removed.** The public Crypto connection is withdrawn and no
  longer offered: the plugin, its three skills and its marketplace entry are gone.
  Executive, Trademark, Wealth and Mandates are unchanged.

## [unreleased] — crypto reference prices and the Mandates desk

- **`antevo-wealth` 0.5.2** — the Wealth connector now tells assistants how
  indicators lean (`signal_lean`, and `lean` with up / down / neutral counts in
  technical analysis) instead of STRONG_BUY / SELL labels. watchlist-review and
  security-analysis read the new fields and say "leans down", never "a sell".

- **`antevo-crypto` 0.1.1** — technical signals now report how indicators lean
  (`up`, `down`, `neutral`, with counts) instead of `BUY` / `STRONG_SELL` labels
  under a `recommendation` key. On a public connector every client showed those
  labels raw, and they read as trading advice. technical-read reads the new fields.
- **README rebuilt** — cover, connection map and skills map as animated SVGs,
  every skill in one table, verbatim sample output from the live connections, and
  a `validate` workflow that checks manifests, connectors, skills and assets.

- **`antevo-mandates` 0.1.1** — the skills no longer ask for a firm ID. The
  connector now uses the signed-in member's own firm when `firm_id` is omitted
  and names each firm when the member belongs to several (antevo-wealth-api).

- **`antevo-crypto` 0.1.0** — new, public. Wires the Antevo Crypto connector
  (`/mcp/crypto/mcp`) and three skills: **price-check**, **crypto-performance**
  and **technical-read**.
- **A reference price is dated, and never a quote.** The connector publishes one
  composite daily price per pair across major exchanges. Every skill states the
  date, refuses to call it live, and never names or guesses the sources.
- **technical-read translates the tally.** The connector labels its vote count
  `BUY` or `STRONG_SELL`. The skill reports the counts in words and never passes a
  label on as a recommendation.
- **`antevo-mandates` 0.1.0** — new, firm account over OAuth. Wires the Antevo
  Mandates connector (`/mcp/mandates/mcp`) and three skills: **reviews-due**,
  **meeting-prep** and **succession-scan**.
- **Mandates can write, so the skills ask.** Recording a review changes the
  record: reviews-due states exactly what will change and waits for a yes.
  meeting-prep says the generated brief uses credits before calling it.
- **succession-scan does not trust a LOW on an empty checklist.** The connector
  marks a client with no checklist at all as low urgency. The skill reports those
  clients as "not started".
- **Firm ID (fixed in 0.1.1):** every Mandates client-book tool needed `firm_id`,
  and no tool on the connector returned it, so the 0.1.0 skills had to ask for it.

## [unreleased] — the desk, the map, and a century of numbers

- **`antevo-executive` 0.4.0** — three more skills, taking it to nine:
  **desk-read** (Antevo's written view on one of fourteen coverage areas —
  shipping through art — retail or institutional, always dated),
  **world-map** (nine layers of where-it-is-happening: chokepoints, submarine
  cables, conflicts, disasters, displacement, sanctions, cyber, regulatory,
  hotspots) and **macro-history** (~80,000 reference series for around 180
  countries, some back to 1920).
- **desk-read distinguishes "not a thing" from "deliberately withheld".** The
  connector answers those two cases differently on purpose; the skill reads the
  difference and stops rather than retrying or hunting for a back door on
  material the public read excludes.
- **world-map tells the model to narrow.** All layers together run to roughly
  40k tokens with two truncated; one or two layers inherit the row budget the
  others were spending. It also reads `layers_unknown`, so a dropped selection
  cannot pass for a complete answer.
- **macro-history dates every figure.** These are quarterly published levels
  that lag — the newest observation is a quarter end, never today — and index
  levels are only comparable within one series. The skill states the vintage
  rather than presenting a 2025 reading as current.

## [0.3.x] — signal read + plain-language decode

- **`antevo-executive` 0.3.0** — two more skills, taking it to six:
  **signal-read** (Antevo's own probability layer — the odds it carries on named
  outcomes, which way they moved, and what the shape means) and **decode**
  (what a move actually means, in plain language).
- **signal-read enforces live bands only.** The desk once published an expired
  band as a current probability and corrected it in the open; `why_it_leads`
  carries that correction. The skill reads it before quoting any number, and
  describes direction rather than quoting a figure it cannot date.
- **decode uses the desk's own plain-language copy rather than paraphrasing.**
  Simplifying a financial claim is where meaning quietly changes — a hedge gets
  dropped, "the odds fell" becomes "it won't happen". The brief already carries
  an authored jargon-free rendering, so the skill routes and frames it instead
  of rewriting it.
- Both lean on the connector's new `sections` argument, so `decode` pulls ~2KB
  instead of the full ~24KB brief.

## [unreleased] — risk radar + Streamable HTTP

- **`antevo-executive` 0.2.0** — two new skills:
  **risk-radar** (what could go wrong from here: each risk graded by trend,
  impact and probability, paired with the reading that would settle it, plus
  the dated forward calendar) and **emerging-risks** (how the board has changed
  over weeks — what's new, escalating, entrenched or gone).
- Backed by three new connector tools: `get_risk_radar`, `track_risk_evolution`
  and `get_catalysts`.
- **emerging-risks groups the risks itself, on purpose.** The connector returns
  every dated board in one call but does NOT thread a risk across days: the
  brief rewords each risk every morning, and matching on wording was measured
  against 14 real briefs to be unreliable (true continuations and unrelated
  pairs scored in the same band). Grouping by meaning is the model's job; the
  skill says so and cites the dates it grouped.
- **Both plugins now connect over Streamable HTTP** (`/mcp/…/mcp`) instead of
  HTTP+SSE (`/mcp/…/sse`). SSE is deprecated in the MCP spec; the streamable
  endpoints were verified live in production before this switch. The SSE
  endpoints remain available for anything still pointed at them.
- Tool titles and read-only/destructive hints now reach `tools/list`, so hosts
  can label what a tool does before running it.

## [unreleased] — marketplace + Executive plugin
- Repo renamed `wealth-plugin` → **`plugins`** — it is a marketplace, not one
  plugin. Install: `/plugin marketplace add ANTEVO-CH/plugins`.
- New **`antevo-executive`** plugin (v0.1.0) — the public Executive Brief
  connector (`/mcp/executive/sse`, **no account**) with two skills:
  **world-brief** (what's happening now) and **story-timeline** (how a story
  developed, from the dated archive).
- README reframed around two plugins; `antevo-wealth` unchanged.

## [0.5.0] — one connection for all of Wealth
- `antevo-wealth` now connects through the single **`/mcp/wealth/sse`** aggregate
  instead of 14 per-domain servers: **one connection, one sign-in**, same tools
  (names unchanged, so every skill works as before). Verified live in PROD.
- The backend also now advertises the **Antevo** brand and a host-aware OAuth
  issuer, so `api.antevo.ch` is self-consistent for strict clients.
- Per-domain endpoints remain available for a narrower tool set.

## [0.4.2] — daily-brief skill
- New **daily-brief** skill for the `/wealth/today` surface — the morning note:
  what matters today, unread alerts, open compliance breaches, drift and the
  upcoming calendar, triaged into one executive read (10 skills total).
- Equity + technical analysis are already covered by **security-analysis** (one
  instrument, both lenses) — deliberately one skill, so the descriptions don't
  overlap and degrade auto-triggering.

## [0.4.1] — Antevo-branded endpoints
- Connector URLs use **`api.antevo.ch`**; MCP server keys namespaced `antevo-*`.
- The backend advertises the Antevo issuer on that host, so the endpoint is
  self-consistent for strict OAuth clients.

## [0.4.0] — Antevo Wealth
- Repo, catalog and plugin aligned to Antevo Wealth. Install:
  `/plugin marketplace add ANTEVO-CH/plugins` →
  `/plugin install antevo-wealth@antevo`.
- Links to antevo.ch (homepage, policies); contact **contact@antevo.ch**.

## [0.3.0]
- Connector tools went live in production — geopolitics, technical analysis,
  equity fundamentals, watchlist and goals — plus a cash-inclusive AUM fix.
- Added skills: **geopolitical-risk**, **security-analysis**, **watchlist-review**,
  **goals-review**.

## [0.2.0]
- Reframed around the agent-agnostic MCP connector (any MCP client), with the
  Claude plugin as one packaging.
- Added skills: **portfolio-stress-radar**, **concentration-and-drift**,
  **liquidity-and-leverage**, **market-signals-period**.

## [0.1.0]
- Initial release of the **antevo-wealth** plugin.
- Bundles the Antevo Wealth MCP connector (remote SSE, OAuth 2.1) — portfolios,
  net worth, real assets, liabilities, accounts, risk, markets, family, documents.
- Adds the **wealth-portfolio-review** skill.
