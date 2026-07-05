import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("data/customer_data.csv")

print("First Five Records")
print(df.head())

print("\nDataset Information")
print(df.info())

print("\nSummary Statistics")
print(df.describe())

print("\nMissing Values")
print(df.isnull().sum())

print("\nAverage Spending Score")
print(df.groupby("Gender")["SpendingScore"].mean())

print("\nHighest Spending Customer")
print(df.loc[df["SpendingScore"].idxmax()])

# Age Distribution
plt.figure(figsize=(6,4))
sns.histplot(df["Age"], bins=10, color="blue")
plt.title("Age Distribution")
plt.savefig("image/age_distribution.png")
plt.show()

# Gender Distribution
plt.figure(figsize=(5,5))
df["Gender"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Gender Distribution")
plt.ylabel("")
plt.savefig("image/gender_distribution.png")
plt.show()

# Spending Score
plt.figure(figsize=(6,4))
sns.scatterplot(x="AnnualIncome", y="SpendingScore", hue="Gender", data=df)
plt.title("Income vs Spending Score")
plt.savefig("image/spending_score.png")
plt.show()

# Correlation Heatmap
plt.figure(figsize=(5,4))
sns.heatmap(
    df[["Age","AnnualIncome","SpendingScore"]].corr(),
    annot=True,
    cmap="coolwarm"
)
plt.title("Correlation Matrix")
plt.savefig("image/correlation.png")
plt.show()

print("\nAverage Spending Score")

print(df.groupby("Gender")["SpendingScore"].mean())

print("\nHighest Spending Customer")

print(df.loc[df["SpendingScore"].idxmax()])

