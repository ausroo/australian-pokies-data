# Data dictionary

Empty cell = not stated by the operator, or not readable on the read date. Money is AUD. Dates are YYYY-MM-DD. Booleans are `true` / `false`.


## `australian-pokies-bonus-terms.csv` — Welcome-bonus terms

One row per site. Terms verified on the date in terms_verified.


| Column | Type | Meaning |
|---|---|---|
| `site` | string | Site name as the operator writes it. |
| `review_url` | string | Our review of the site, where the captured wording is shown. Not an operator link. |
| `turnover_multiplier` | number | The multiple printed in the welcome-bonus terms (e.g. 3 for "x3"). |
| `turnover_basis` | string | What the multiple applies to, classified from the operator's own wording: balance-target = the balance must grow to the multiple before withdrawal; named-base = total bets must reach the multiple of an amount the terms name (e.g. deposit + bonus); ambiguous-base = an amount is named but not whether you bet it or grow the balance to it; unstated = a multiple with nothing saying what it multiplies. |
| `turnover_wording_captured` | string | The turnover wording as captured from the operator's page. |
| `bonus_min_deposit_aud` | number | Minimum deposit for the welcome bonus, AUD. |
| `bonus_max_cashout_aud` | number | Maximum withdrawal from the welcome bonus, AUD. Empty = not stated. |
| `licence_authority_named` | string | Licensing authority the site names on its own pages. Empty = none published. |
| `payid` | boolean | PayID shown as a payment method. |
| `deposit_methods` | string | Deposit methods shown, separated by "; ". |
| `no_deposit_offer` | string | Sign-up (no-deposit) offer as summarised from the operator's terms. Empty = none listed. |
| `promotions_listed` | integer | Number of promotions on the operator's promotions page on the read date. |
| `pokies_studios` | integer | Number of game studios offering pokies (slots) in the lobby on the read date. |
| `terms_verified` | date | Date the welcome-bonus terms were last read (YYYY-MM-DD). |
| `shares_ownership_with_ausroo` | boolean | true = the site shares ownership with AusRoo (disclosure). |
| `bonus_max_win_aud` | number | Maximum win from the welcome bonus, AUD. Empty = not stated. |

## `australian-pokies-sign-up-credit.csv` — Sign-up credit

One row per site. Read date per row in read_on.


| Column | Type | Meaning |
|---|---|---|
| `site` | string | Site name as the operator writes it. |
| `review_url` | string | Our review of the site. Not an operator link. |
| `captured` | string | true = a sign-up offer was read; false = no offer could be read; "none listed" = the site lists no sign-up offer. |
| `sign_up_credit_aud` | number | Free credit or chip value on sign-up, AUD. |
| `credit_kind` | string | credit or chips, as the operator names it. |
| `balance_target_aud` | number | Balance the credit must reach before any withdrawal, AUD. Empty when the rule is a turnover instead. |
| `turnover_rule_wording` | string | The turnover rule as worded by the operator, when the rule is a turnover. |
| `max_cash_out_aud` | number | Most that can be withdrawn from the sign-up credit, AUD. |
| `cash_out_becomes_deposit` | boolean | true = the terms say the withdrawal is put back in the player's wallet as a deposit. Empty = not stated. |
| `withdrawal_rule_wording` | string | The withdrawal rule as captured from the operator's page. |
| `read_on` | date | Date the offer was read (YYYY-MM-DD). |
| `shares_ownership_with_ausroo` | boolean | true = the site shares ownership with AusRoo (disclosure). |

## `australian-pokies-payments-studios.csv` — Payment methods and game studios on public pages

One row per site. "Not listed" means not shown on public pages on the read date; empty = the site could not be read.


| Column | Type | Meaning |
|---|---|---|
| `site` | string | Site name as the operator writes it. |
| `review_url` | string | Our review of the site. Not an operator link. |
| `read_date` | date | Date the public pages were read (YYYY-MM-DD). |
| `read_status` | string | read, or unread with the reason (login = pages need an account; blocked = site refused the read). |
| `methods_on_public_pages` | string | Payment methods shown on public pages, separated by "; ". |
| `paypal_listed` | boolean | PayPal shown on public pages. |
| `neosurf_listed` | boolean | Neosurf shown on public pages. |
| `aristocrat_listed` | boolean | Aristocrat titles shown in the public lobby. |
| `jili_listed` | boolean | JILI titles shown in the public lobby. |
| `mega888_listed` | boolean | Mega888 shown in the public lobby. |
| `pg_soft_listed` | boolean | PG Soft titles shown in the public lobby. |
| `welcome_bonus_min_deposit_aud` | number | Minimum deposit for the welcome bonus, AUD. |
| `licence_authority_named` | string | Licensing authority the site names on its own pages. Empty = none published. |
| `shares_ownership_with_ausroo` | boolean | true = the site shares ownership with AusRoo (disclosure). |

## How to check the README figures

`python3 check_findings.py` recomputes every figure in the README's Findings from the CSVs, checks `SHA256SUMS`, and checks that `datapackage.json` matches the CSV headers. It exits non-zero on any mismatch.
