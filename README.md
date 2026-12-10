# Australian online pokies: bonus terms, sign-up credit and payments (2026)

Three small tables on 20 online pokies (slots) sites that take Australian players, copied from each operator's own pages. Welcome-bonus terms verified 6 December 2026; every row carries the date it was read.

| File | What it holds |
|---|---|
| `australian-pokies-bonus-terms.csv` | Welcome-bonus turnover multiple, what it is applied to (as worded by the operator), minimum deposit, cash-out cap, payment methods |
| `australian-pokies-sign-up-credit.csv` | Sign-up (no-deposit) credit, balance target, withdrawal cap, and whether the withdrawal is paid out or put back as a deposit |
| `australian-pokies-payments-studios.csv` | Payment methods and game studios shown on public pages |

## Findings

1. **Welcome-bonus terms.** 12 of the 20 print a turnover multiple without saying what it multiplies. Only 1 of the 20 says plainly that the multiple is in bets and what it applies to. The 9 sites that use 3x apply it under 3 different rules.
2. **Sign-up credit.** Every one of the 19 sign-up offers we could read caps what can be withdrawn at between A$10 and A$30 (median A$21). At 8 of the 19, the terms say the withdrawal is put back in the player's wallet as a deposit rather than paid to a bank.
3. **Payments and studios.** 18 of the 20 sites could be read. None of the 18 mentions PayPal, and none shows Aristocrat titles; JILI and Mega888 appear at all 18.

## Method

We copy each operator's own wording and record the date it was read. This is not real-money testing, and "not listed" means "not shown on public pages on the read date". The `review_url` column points to our review of each site, where the captured wording is shown; the files contain no operator links.

- Every column is described in [`DATA_DICTIONARY.md`](DATA_DICTIONARY.md) and in the [Frictionless](https://frictionlessdata.io/) [`datapackage.json`](datapackage.json).
- File checksums are in [`SHA256SUMS`](SHA256SUMS).
- `python3 check_findings.py` recomputes every figure under Findings from the CSVs and checks both of the above. It exits non-zero on any mismatch.

Full reports, weekly updates and column notes:

- [Bonus terms report](https://ausroopokies.com/guides/bonus-terms-report/)
- [Sign-up credit report](https://ausroopokies.com/guides/sign-up-credit-report/)
- [Payments and studios report](https://ausroopokies.com/guides/payments-and-studios-report/)

Dated snapshots: Zenodo DOI [10.5281/zenodo.23009498](https://doi.org/10.5281/zenodo.23009498), [10.5281/zenodo.23538872](https://doi.org/10.5281/zenodo.23538872), [10.5281/zenodo.23853362](https://doi.org/10.5281/zenodo.23853362). Also on [Kaggle](https://www.kaggle.com/datasets/ausroo/australian-online-pokies-bonus-terms-2026).

## Disclosure

AusRoo is a commercial comparison site. It shares ownership with 11 of the 20 sites in these tables (the `shares_ownership_with_ausroo` column marks them) and earns referral fees from others. The figures are copied from each site's own terms either way.

## Licence

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Please credit "AusRoo (ausroopokies.com)".
