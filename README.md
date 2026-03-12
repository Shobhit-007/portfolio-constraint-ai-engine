# Portfolio Constraint & AI Explanation Engine

This project implements a portfolio constraint system that modifies investment strategies by applying market capitalization and sector exposure constraints.

## Objective

The goal is to process investment rule portfolios and enforce the following constraints:

1. Remove companies in the **bottom 20% of market capitalization ranking** each year.
2. Ensure **no more than 25% of the portfolio belongs to a single sector**.
3. Generate an **AI-based explanation of the portfolio** using an LLM.

## Dataset

Three input files are used:

* `assignment_investment_rules.csv` – Strategy portfolios for each year
* `assignment_sector_data.csv` – Company sector mapping
* `assignment_mcap.csv` – Market capitalization data

## Portfolio Constraints

### 1. Market Capitalization Filtering

* Companies are ranked by yearly market capitalization.
* Stocks in the **bottom 20%** are removed.
* Stocks with missing market cap are excluded.

### 2. Sector Exposure Constraint

* Maximum **25% sector exposure** per portfolio.
* If exceeded, the **lowest market cap stocks** in that sector are removed.

### 3. Edge Case Handling

* Missing sector → treated as **Unknown**
* Missing MCap → stock removed

## Output

The output file `output.csv` contains modified portfolios where:

* Strategy names are appended with `_constrained`
* Yearly portfolios follow constraint rules.

## Technologies Used

* Python
* Pandas
* Data Processing
* LLM API (for portfolio explanation)

## Project Structure

```
portfolio_constraint.py
assignment_investment_rules.csv
assignment_sector_data.csv
assignment_mcap.csv
output.csv

```

## Author

Shobhit Kumar
IIT Kharagpur
