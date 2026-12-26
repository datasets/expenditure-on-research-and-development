<a className="gh-badge" href="https://datahub.io/core/expenditure-on-research-and-development"><img src="https://badgen.net/badge/icon/View%20on%20datahub.io/orange?icon=https://datahub.io/datahub-cube-badge-icon.svg&label&scale=1.25" alt="badge" /></a>

China spent more on research and development than the United States for the first time in 2024: $1.03 trillion against $1.01 trillion. Those dollars are adjusted for lower prices in China. At ordinary exchange rates America still spent about twice as much. This dataset has the spending of 156 countries and territories since 1996, in total, as a share of the economy and by who paid, from the UNESCO Institute for Statistics.

## Data

- `data/rd-spending.csv`: one row per country and year, 1996 to 2025. Total spending, its share of GDP, and how much came from companies, government, universities, charities and abroad.
- `data/expenditure.csv`: a copy made in November 2017, kept as it was. It splits spending into basic research, applied research and development, which UNESCO's data service no longer offers. UNESCO has since revised many of its figures, so don't join the two files.

Amounts are in thousands of dollars at purchasing power parity, in the prices of each year.

## Before you use it

- **Amounts are adjusted for price differences between countries, not for inflation.** Part of the rise in every country is rising prices. For comparisons over time, use the share of GDP.
- **The gap in 2024 is about 2%, and the American figure is an estimate.** A revision could reverse the order. UNESCO also notes that the American figures do not exactly follow the international definition of research spending.
- **"At ordinary exchange rates" is our own sum:** each country's share of GDP from this file times the World Bank's GDP in current dollars, which gives about $500 billion for China and $1 trillion for the United States in 2024.
- **Countries report late and at different times.** 72 have a total for 2024 and 24 for 2025. India's latest is 2023.
- **Some years are not comparable with the one before.** The `break_in_series` column marks them. The United States has breaks in 2015, 2016, 2021 and 2023, among others.
- **Some totals are incomplete.** UNESCO notes that about one in six covers only part of the country's research, often leaving out companies. This file does not mark them; UNESCO's data browser does.
- **An empty cell means no figure; 0 means UNESCO reports nil.** China, for example, has no separate figure for spending by universities and charities.

## Where it comes from

The [UNESCO Institute for Statistics](https://databrowser.uis.unesco.org/), November 2026 release, read from its public API on 26 December 2026. UNESCO collects the figures from governments and statistics offices each year.

To refresh the main file, run `python3 scripts/fetch_uis.py` (no extra packages needed). There is no automatic update yet. `scripts/process.py` built the 2017 copy from the files in `archive/`.

## Licence

The Institute licenses its work under [Creative Commons Attribution-ShareAlike 4.0](https://creativecommons.org/licenses/by-sa/4.0/) ([its terms](https://databrowser.uis.unesco.org/terms-and-conditions)). Credit the UNESCO Institute for Statistics.
