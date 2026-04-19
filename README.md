# 🚢 Titanic EDA Project

## 📌 Overview

This project performs Exploratory Data Analysis (EDA) on the Titanic dataset using Python.

The script (`eda.py`) loads the dataset, checks missing values, cleans the data, and generates visualizations.

---

## 📂 Project Structure

```
eda-titanic/
│
├── data/
│   ├── titanic.csv
│   └── cleaned_titanic.csv   (generated)
│
├── images/
│   ├── survival_count.png
│   ├── correlation_matrix.png
│   └── ...
│
├── src/
│   └── eda.py
│
├── notebook/
│   └── eda.ipynb
│
└── README.md
```

---

## ⚙️ What the Code Does

### 1. Load Data

* Reads dataset from `data/titanic.csv`

### 2. Data Inspection

* Displays first 5 rows
* Shows dataset info
* Prints dataset shape

### 3. Missing Value Analysis

* Calculates missing values
* Generates heatmap (`missing_values.png`)

### 4. Data Cleaning

* Fills missing `Age` using median
* Fills missing `Embarked` using mode
* Drops `Cabin` column (if exists)

### 5. Univariate Analysis

* Survival count plot → `survival_count.png`
* Gender distribution → `gender_distribution.png`
* Age distribution → `age_distribution.png`

### 6. Bivariate Analysis

* Gender vs Survival → `gender_vs_survival.png`
* Class vs Survival → `class_vs_survival.png`
* Age vs Survival → `age_vs_survival.png`

### 7. Correlation Analysis

* Correlation heatmap → `correlation_matrix.png`

---

## 📊 Sample Outputs

![Survival](images/survival_count.png)
![Correlation](images/correlation_matrix.png)

---

## 📊 Key Insights

* Female passengers had higher survival rates
* First-class passengers survived more than others
* Age has an impact on survival probability
* Majority of passengers did not survive

---

## ▶️ How to Run

Install dependencies:

```bash
pip install pandas numpy matplotlib seaborn
```

Run the script:

```bash
python src/eda.py
```

---

## 📊 Output Files Generated

* missing_values.png
* survival_count.png
* gender_distribution.png
* age_distribution.png
* gender_vs_survival.png
* class_vs_survival.png
* age_vs_survival.png
* correlation_matrix.png
* cleaned_titanic.csv

---

## 🛠️ Tools Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn

---
