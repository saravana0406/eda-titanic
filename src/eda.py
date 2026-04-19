# ==============================
# 1. Import Libraries
# ==============================
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

sns.set(style="whitegrid")

# ==============================
# 2. Create images folder
# ==============================
os.makedirs("images", exist_ok=True)

# ==============================
# 3. Load Dataset
# ==============================
df = pd.read_csv("data/titanic.csv")

print("🔹 First 5 rows")
print(df.head())

# ==============================
# 4. Basic Info
# ==============================
print("\n🔹 Dataset Info")
print(df.info())

print("\n🔹 Shape of dataset:", df.shape)

# ==============================
# 5. Missing Values
# ==============================
print("\n🔹 Missing Values")
print(df.isnull().sum())

plt.figure(figsize=(6,4))
sns.heatmap(df.isnull(), cbar=False)
plt.title("Missing Values Heatmap")
plt.savefig("images/missing_values.png")
plt.close()

# ==============================
# 6. Statistical Summary
# ==============================
print("\n🔹 Statistical Summary")
print(df.describe())

# ==============================
# 7. Data Cleaning
# ==============================
if "Age" in df.columns:
    df["Age"].fillna(df["Age"].median(), inplace=True)

if "Embarked" in df.columns:
    df["Embarked"].fillna(df["Embarked"].mode()[0], inplace=True)

if "Cabin" in df.columns:
    df.drop(columns=["Cabin"], inplace=True)

# ==============================
# 8. Univariate Analysis
# ==============================
plt.figure()
sns.countplot(x="Survived", data=df)
plt.title("Survival Count")
plt.savefig("images/survival_count.png")
plt.close()

if "Sex" in df.columns:
    plt.figure()
    sns.countplot(x="Sex", data=df)
    plt.title("Gender Distribution")
    plt.savefig("images/gender_distribution.png")
    plt.close()

if "Age" in df.columns:
    plt.figure()
    sns.histplot(df["Age"], kde=True)
    plt.title("Age Distribution")
    plt.savefig("images/age_distribution.png")
    plt.close()

# ==============================
# 9. Bivariate Analysis
# ==============================
if "Sex" in df.columns:
    plt.figure()
    sns.countplot(x="Sex", hue="Survived", data=df)
    plt.title("Gender vs Survival")
    plt.savefig("images/gender_vs_survival.png")
    plt.close()

if "Pclass" in df.columns:
    plt.figure()
    sns.countplot(x="Pclass", hue="Survived", data=df)
    plt.title("Class vs Survival")
    plt.savefig("images/class_vs_survival.png")
    plt.close()

if "Age" in df.columns:
    plt.figure()
    sns.boxplot(x="Survived", y="Age", data=df)
    plt.title("Age vs Survival")
    plt.savefig("images/age_vs_survival.png")
    plt.close()

# ==============================
# 10. Correlation Analysis
# ==============================
plt.figure(figsize=(8,6))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Correlation Matrix")
plt.savefig("images/correlation_matrix.png")
plt.close()

# ==============================
# 11. Feature Insights
# ==============================
print("\n🔹 Insights:")
print("- Female survival rate is higher")
print("- First class passengers survived more")
print("- Age influences survival")

# ==============================
# 12. Save Cleaned Data
# ==============================
df.to_csv("data/cleaned_titanic.csv", index=False)

print("\n✅ EDA Completed Successfully!")