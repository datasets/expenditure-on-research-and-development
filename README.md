<a className="gh-badge" href="https://datahub.io/core/expenditure-on-research-and-development"><img src="https://badgen.net/badge/icon/View%20on%20datahub.io/orange?icon=https://datahub.io/datahub-cube-badge-icon.svg&label&scale=1.25" alt="badge" /></a>

China's spending on research and development grew about seven and a half times between 2003 and 2015, to about $400 billion, close to America's $500 billion, once dollars are adjusted for lower prices in China (purchasing power parity). R&D spending by source of funds and type of research for about 120 countries from 1996 to 2015, from the UNESCO Institute for Statistics. Spending figures are in thousands of dollars at purchasing power parity, in the prices of each year.

## Data

Data comes from the [UNESCO Institute for Statistics](https://databrowser.uis.unesco.org/).

This is a snapshot taken in November 2017 and it is not updated. The Institute has since revised many figures and now has data to 2025: it puts China's total for 2015 at about $375 billion, where this copy adds up to about $396 billion. An empty cell means no figure, or an amount the Institute marked as nil or negligible.

It consists of useful information about how much is spent by government/the private sectors, type of activites like Basic research, Applied research, Experimental development for specific countries. Also, we added spendings for Medical and health sciences. 

## Preparation
The main resource is located in `archive/gerd.csv` 
There are several steps have been done to get final data.

* Extracted separately each resource by source of funds "Business enterprise", "Government" and "Higher Education", "Private non-profit", "Rest of the world", "Not specified source"
* Extracted separately each resource by type of activities "Basic research", "Applied research", "Experimental development", "Not specified activities"
* Extracted by field of R&D "Medical and health sciences"
* Merged them into one resource `data/expenditure.csv` using `pandas` library.


Process is recorded and automated in python script:

```
# to get final merged data which is `data/expenditure.csv`, run the following script
scripts/process.py
```

## License

Public Domain Dedication and License (PDDL)
