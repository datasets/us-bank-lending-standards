US banks saw demand for loans fall in the third quarter of 2026, the weakest reading since January 2024. Home loans fell most: banks that saw less demand outnumbered those that saw more by 32 percentage points. This dataset shows how strict US banks are with borrowers and how much people want to borrow, from the Federal Reserve's survey of loan officers, every quarter since 1990.

## What stands out

- **Demand fell for six of the seven types of loan here.** Only credit cards rose, to their highest since October 2022.
- **Banks have stopped easing.** For over a year more banks were loosening their rules than tightening them. In October 2026 the two were about even.
- **Builders face the strictest banks.** For construction loans, those tightening outnumbered those easing by 16 points, the most since 2024.
- **Banks clam up in a crisis.** The measure of strictness reached 87 in October 2008 and 78 in July 2020.

## How to read it

Every quarter the Fed asks up to 80 large and medium-sized banks two things: have you made it harder or easier to get a loan, and do you see more or less demand? Each figure is the share saying "harder" minus the share saying "easier", or "more" minus "less". Zero means the two sides balance. It doesn't say by how much rules or demand changed.

## Data

- `data/quarterly.csv`: one row per survey. Columns that start with `tighter` show strictness, those that start with `demand` show demand.

## Caveats

- **Each survey looks back three months.** The one dated October 2026 was answered between 21 September and 5 October and covers the third quarter.
- **Changes, not levels.** A figure of zero after a year of tightening means rules are still tight.
- **A small panel.** In October 2026, 61 US banks answered. One bank can move a figure by almost two points.
- **Foreign banks are left out.**
- **Some loans start later.** Home loans begin in 2015, when the Fed changed the question.

## Source and licence

Federal Reserve Board, [Senior Loan Officer Opinion Survey on Bank Lending Practices](https://www.federalreserve.gov/data/sloos.htm) and its [October 2026 report](https://www.federalreserve.gov/data/sloos/sloos-202610.htm), retrieved 26 December 2026. [Public domain](https://www.federalreserve.gov/disclaimer.htm). We chose sixteen of the survey's series and gave them plain names.

See also [US loan delinquency rates](https://datahub.io/core/us-loan-delinquency-rates) and [US bank profits and unrealized losses](https://datahub.io/core/us-bank-profits).

## Upkeep

Updated quarterly: the Fed publishes in February, May, August and November, and a job fetches and checks the figures. Figures quoted here and in the chart text are as of the October 2026 survey.
