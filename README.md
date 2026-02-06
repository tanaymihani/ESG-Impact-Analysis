# Impact of ESG Scores on Corporate Financial Performance
**An Econometric Study using Python and STATA**

## 📌 Project Overview
This research project analyzes the relationship between Environmental, Social, and Governance (ESG) scores and firm profitability. Using a panel dataset of **1,000 companies** over **11 years** (11,000 total observations), I investigate whether sustainable corporate practices lead to improved Profit Margins.

## 🛠️ Technical Workflow

### 1. Data Processing (Python)
* **Library Stack:** `Pandas`, `NumPy`.
* **Cleaning:** Handled missing values and synchronized financial years.
* **Feature Engineering:** Developed a **Marketing Intensity** proxy variable:
  $$Marketing\_Intensity = \frac{Marketing\_Spend}{Revenue}$$
* **Export:** Processed raw CSV data into a `.dta` format for econometric analysis.

### 2. Econometric Analysis (STATA)
* **Panel Data Setup:** Configured dataset using `xtset` for longitudinal analysis.
* **Model Selection:** Employed **Fixed-Effects (FE) Regression** to control for unobserved firm-specific heterogeneity.
* **Key Commands:** `xtreg`, `summarize`, `outreg2`.

## 📊 Key Results
The analysis confirms a statistically significant positive relationship between ESG performance and profitability.

| Variable | Coefficient (β) | P-Value | Significance |
| :--- | :--- | :--- | :--- |
| **ESG Overall** | **0.0321** | **0.024** | **Significant (p < 0.05)** |
| **Revenue** | -0.00005 | 0.000 | Significant |
| **Marketing Intensity** | 0.00001 | 0.823 | Not Significant |

**Insight:** Even after controlling for firm-specific traits, a 1-point increase in ESG score is associated with a 0.032 percentage point increase in Profit Margin.

## 📂 Repository Structure
* `/data`: Contains the `.dta` processed dataset.
* `/scripts`: Includes the Python cleaning script and STATA `.do` file.
* `/results`: Contains the `ESG_Analysis_Log.txt` with raw regression output.

## 🎓 Academic Contribution
This project demonstrates the "Value-Creation Hypothesis." By utilizing **Fixed-Effects modeling**, this study addresses potential omitted variable bias, providing a more rigorous estimate of the impact of sustainability on financial outcomes than standard OLS models.