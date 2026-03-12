
import pandas as pd
import numpy as np
import ast
import math


# Load Files

rules = pd.read_csv("assignment_investment_rules.csv")
sector_df = pd.read_csv("assignment_sector_data.csv")
mcap_df = pd.read_csv("assignment_mcap.csv")

# Clean sector column names
sector_df = sector_df.rename(columns={
    "[Sector": "Sector"
})

# Map company -> sector
sector_map = sector_df.set_index("CO_NAME")["Sector"].to_dict()


# Helper Functions

def get_sector(stock):
    """Return sector or Unknown"""
    return sector_map.get(stock, "Unknown")


def get_mcap(stock, year):
    """Return market cap for stock in given year"""
    if stock not in mcap_df["CO_NAME"].values:
        return None

    row = mcap_df[mcap_df["CO_NAME"] == stock]

    if year not in row.columns:
        return None

    value = row[year].values[0]

    if pd.isna(value):
        return None

    return value



# Precompute MCap Rankings


years = [c for c in mcap_df.columns if c != "CO_NAME"]

mcap_rankings = {}

for year in years:

    year_data = mcap_df[["CO_NAME", year]].dropna()

    year_data = year_data.sort_values(by=year, ascending=False)

    year_data["rank"] = range(1, len(year_data) + 1)

    mcap_rankings[year] = year_data


def is_bottom_20(stock, year):
    """Check if stock is in bottom 20% by MCap"""

    ranking = mcap_rankings.get(year)

    if ranking is None:
        return True

    row = ranking[ranking["CO_NAME"] == stock]

    if row.empty:
        return True

    rank = row["rank"].values[0]

    total = len(ranking)

    cutoff = int(total * 0.8)

    return rank > cutoff



# Portfolio Processing


output_rows = []

year_columns = [c for c in rules.columns if c != "strat_name"]

for idx, row in rules.iterrows():

    new_row = {}

    new_row["strat_name"] = row["strat_name"] + "_constrained"

    for year in year_columns:

        stocks = row[year]

        try:
            stocks = ast.literal_eval(stocks)
        except:
            stocks = []

        filtered = []

       
        # Step 1 : MCap Filtering
        

        for stock in stocks:

            mcap_value = get_mcap(stock, year)

            if mcap_value is None:
                continue

            if is_bottom_20(stock, year):
                continue

            filtered.append(stock)

       
        # Step 2 : Sector Constraint
        

        if len(filtered) > 0:

            while True:

                sectors = {}

                for s in filtered:
                    sec = get_sector(s)
                    sectors.setdefault(sec, []).append(s)

                max_allowed = math.floor(0.25 * len(filtered))

                if max_allowed == 0:
                    break

                violation = False

                for sec, stocks_in_sec in sectors.items():

                    if len(stocks_in_sec) > max_allowed:

                        violation = True

                        # remove lowest mcap stock
                        mcap_values = [
                            (s, get_mcap(s, year)) for s in stocks_in_sec
                        ]

                        mcap_values = sorted(mcap_values, key=lambda x: x[1])

                        remove_stock = mcap_values[0][0]

                        filtered.remove(remove_stock)

                        break

                if not violation:
                    break

        new_row[year] = filtered

    output_rows.append(new_row)


# Save Output


output_df = pd.DataFrame(output_rows)

output_df.to_csv("output.csv", index=False)

print("Portfolio constraint processing complete.")
print("Output saved as output.csv")