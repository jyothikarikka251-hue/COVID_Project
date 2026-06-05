import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create output folder
os.makedirs("output", exist_ok=True)

# Load dataset
df = pd.read_csv("covid_19_clean_complete.csv")

print("Dataset Shape:", df.shape)
print("\nColumns:")
print(df.columns)

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# Top 10 countries by confirmed cases
top_confirmed = df.sort_values(
    by='Confirmed',
    ascending=False
).head(10)

# Top 10 countries by deaths
top_deaths = df.sort_values(
    by='Deaths',
    ascending=False
).head(10)

# Top 10 countries by recovered cases
top_recovered = df.sort_values(
    by='Recovered',
    ascending=False
).head(10)

sns.set_style("whitegrid")

# -------------------------
# Confirmed Cases Chart
# -------------------------
plt.figure(figsize=(12,6))
sns.barplot(
    x='Confirmed',
    y='Country/Region',
    data=top_confirmed
)

plt.title("Top 10 Countries by Confirmed Cases")
plt.tight_layout()
plt.savefig("output/top_confirmed.png")
plt.show()

# -------------------------
# Deaths Chart
# -------------------------
plt.figure(figsize=(12,6))
sns.barplot(
    x='Deaths',
    y='Country/Region',
    data=top_deaths
)

plt.title("Top 10 Countries by Deaths")
plt.tight_layout()
plt.savefig("output/top_deaths.png")
plt.show()

# -------------------------
# Recovered Chart
# -------------------------
plt.figure(figsize=(12,6))
sns.barplot(
    x='Recovered',
    y='Country/Region',
    data=top_recovered
)

plt.title("Top 10 Countries by Recovered Cases")
plt.tight_layout()
plt.savefig("output/top_recovered.png")
plt.show()

# -------------------------
# Pie Chart
# -------------------------
totals = [
    df['Confirmed'].sum(),
    df['Recovered'].sum(),
    df['Deaths'].sum()
]

labels = [
    'Confirmed',
    'Recovered',
    'Deaths'
]

plt.figure(figsize=(8,8))
plt.pie(
    totals,
    labels=labels,
    autopct='%1.1f%%'
)

plt.title("Global COVID Distribution")
plt.savefig("output/global_distribution.png")
plt.show()

print("Analysis Completed Successfully!")