import sys
sys.stdout.reconfigure(encoding='utf-8')

import pandas as pd
from groq import Groq
import os

# Initialize Groq client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# Load the 3 reference files
rules = pd.read_csv("assignment_investment_rules.csv")
sector = pd.read_csv("assignment_sector_data.csv")
mcap = pd.read_csv("assignment_mcap.csv")

# Select strategy and year
strategy_name = rules.iloc[0]["strat_name"]
year = "2021"
portfolio = rules.iloc[0][year]

# System prompt
system_prompt = """
You are a financial portfolio analysis assistant.
Use only the provided reference data.
Do not invent numbers or assume missing data.
"""

# User prompt
user_prompt = f"""
Explain the portfolio strategy "{strategy_name}" for the year {year}.

Portfolio stocks:
{portfolio}

Provide:
1. Sector concentration observation
2. Market capitalization distribution observation
3. Brief portfolio risk commentary
"""

# Groq API call
response = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}
    ]
)

result = response.choices[0].message.content

print(result)