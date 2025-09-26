import pandas as pd
import matplotlib.pyplot as plt

# Load dataset (Excel)
df = pd.read_csv("updated_movies.csv")


# Rename columns
df = df.rename(columns={
    "Series_Title": "title",
    "Star1": "star",
    "IMDB_Rating": "rating"
})

# Drop rows with missing key values
df = df.dropna(subset=["budget", "revenue", "rating"])

# Total Revenue by Star
revenue_by_star = df.groupby("star")["revenue"].sum().sort_values(ascending=False).head(10)

# Average Budget vs Revenue
avg_budget_revenue = df.groupby("star")[["budget", "revenue"]].mean().head(10)

# Popularity Score
df["popularity_score"] = (df["revenue"] * df["rating"]) / df["budget"]
popularity_by_star = df.groupby("star")["popularity_score"].mean().sort_values(ascending=False).head(10)

# Plotting Dashboard (2x2)
fig, axs = plt.subplots(2, 2, figsize=(14, 10))

# Chart 1: Total Revenue
revenue_by_star.plot(kind="bar", ax=axs[0, 0], color="skyblue")
axs[0, 0].set_title("Total Revenue by Star")
axs[0, 0].set_ylabel("Revenue ($)")

# Chart 2: Avg Budget vs Avg Revenue
axs[0, 1].scatter(avg_budget_revenue["budget"], avg_budget_revenue["revenue"], s=200, alpha=0.6)
for i, star in enumerate(avg_budget_revenue.index):
    axs[0, 1].text(avg_budget_revenue["budget"][i], avg_budget_revenue["revenue"][i], star, fontsize=8)
axs[0, 1].set_title("Avg Budget vs Avg Revenue by Star")
axs[0, 1].set_xlabel("Average Budget ($)")
axs[0, 1].set_ylabel("Average Revenue ($)")

# Chart 3: Popularity Score
popularity_by_star.plot(kind="barh", ax=axs[1, 0], color="lightgreen")
axs[1, 0].set_title("Popularity Score by Star")
axs[1, 0].set_xlabel("Score")

# Chart 4: Ratings Distribution
df.boxplot(column="rating", by="star", ax=axs[1, 1])
axs[1, 1].set_title("Ratings Distribution by Star")
axs[1, 1].set_ylabel("Rating")
axs[1, 1].set_xlabel("Star")

# Layout and show
plt.suptitle("Movie Analytics Dashboard", fontsize=16)
plt.tight_layout()
plt.show()
