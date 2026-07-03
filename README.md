# 👥 HR Employee Attrition Analysis — Python & Tableau

**Author:** Pratik Koli | **Tools:** Python · pandas · SQL · Tableau  
**Dataset:** IBM HR Employee dataset · 1,470 records · 17 columns  
**Upwork:** [Hire me →](https://www.upwork.com/freelancers/~015a17f418dc5e081c?viewMode=1)

---

## 📌 Project Overview

HR analytics project identifying the key drivers of employee attrition across departments, income bands, and tenure groups.

Starting from a raw dataset with duplicates, inconsistent department casing, and missing values — cleaned and analysed 1,470 employee records to build a composite risk score that flags high-attrition employees before they leave.

### Key findings:
- **Overall attrition rate: 26.2%** — one in four employees leaves
- **Overtime is the strongest single driver** — employees on overtime leave at 2× the rate
- **Low-income employees (<$3K/month) churn at 38%** vs 12% for high earners
- **First 3 years are critical** — attrition is 3× higher in years 0–3 than years 5+
- **Risk score model** identifies that employees scoring 5+ have a 70%+ attrition probability
- **Sales department** has the highest attrition at 30%+

---

## 📁 Repository Structure

```
hr-attrition-analysis/
│
├── hr_raw.csv              # Raw dataset (messy — as received)
├── hr_cleaning.py          # Full pandas cleaning script (annotated)
├── hr_cleaned.csv          # Clean dataset with derived columns
│
├── charts/
│   ├── hr_chart1_dept_overtime.png     # Attrition by dept & overtime
│   ├── hr_chart2_income_satisfaction.png # Income & satisfaction analysis
│   ├── hr_chart3_risk_score.png        # Composite risk score distribution
│   └── hr_chart4_tenure.png            # Attrition by tenure band
│
└── README.md
```

---

## 🧹 Data Cleaning Steps

| Issue | Fix |
|---|---|
| 60 duplicate employee records | `df.drop_duplicates()` |
| Department casing inconsistent (`'human resources'`) | `.str.strip().str.title()` |
| 50 null monthly income values | Imputed with dept + role group median |
| 35 null job satisfaction values | Imputed with column median |
| 30 null years_at_company values | Imputed with median |

**Added derived columns:** `income_band`, `attrition_flag`, `is_overtime`, `risk_score`

**Before:** 1,530 rows · 135 nulls  
**After:** 1,470 rows · 0 nulls · 19 columns

---

## 📊 Charts

### Attrition by Department & Overtime
![Dept Overtime](charts/hr_chart1_dept_overtime.png)

### Income & Satisfaction as Drivers
![Income Satisfaction](charts/hr_chart2_income_satisfaction.png)

### Composite Risk Score
![Risk Score](charts/hr_chart3_risk_score.png)

### Attrition by Tenure
![Tenure](charts/hr_chart4_tenure.png)

---

## 🔑 Risk Score Methodology

Each employee gets a score (0–6) based on:

| Factor | Points |
|---|---|
| Job satisfaction ≤ 2 | +2 |
| Work-life balance ≤ 2 | +2 |
| Working overtime | +1 |
| Frequent business travel | +1 |
| Years at company ≤ 2 | +1 |

**Score 0–1:** Low risk · **Score 2–3:** Medium risk · **Score 4+:** High risk (flag for HR review)

---

## ⚙️ How to Run

```bash
pip install pandas numpy matplotlib

python hr_cleaning.py
```

---

## 💼 About Me

Freelance data analyst — Python · SQL · Power BI · Tableau · Excel  
📩 pratikkoli951@gmail.com | 🔗 [Upwork Profile](https://www.upwork.com/freelancers/~015a17f418dc5e081c?viewMode=1)
