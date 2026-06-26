# 🚀 Vendor Invoice Intelligence System
**Freight Cost Prediction & Invoice Risk Flagging**

## 📌 Table of Contents
- <a href="#project-overview">Poject Overview</a>
- <a href="#business-objectives">Business Objectives</a>
- <a href="#data-sources">Data Sources</a>
- <a href="#ED-A">Exploratory Data Analysis</a>
- <a href="#model-used">Models Used</a>
- <a href="#metrics">Evaluation Metrics</a>
- <a href="#application">Application</a>
- <a href="#project-structure">Poject Sturcture</a>
- <a href="#how-to-run-this-project">How to Run This Project</a>
- <a href="#autor--contact">Author & contact</a>
---

<h2><a class="anchor" id="project-overview"></a>📌 Poject Overview</h2>

This project implements an **end-to-end machine learining system** designed to support finace teams by:

1. **Predicting expected freight cost** for vendor invoices.
2. **Flagging high-risk invoices** that require manual review due to abnormal cost, freight, or operational patterns.

---

<h2><a class="anchor" id="business-objectives"></a>📌 Business Objectives</h2>

## 1. Freight Cost Prediction(Regression)

**Objective**:
predict the expected freight cost for a vendor invoice using quantity, invoice value, and histroical behavior.

**Why it matters**:

- Freight is a non-trival component of landed cost.
- Poor freight estimation impacts margin analysis and budgeting.
- Early prediction imporves procurement planning and vendor negotitan.
![Regrresion](/Users/mac/Desktop/ML Project/data/img1.png)

## 2. Invoice Risk Flagging(Classification)

**Objective**:
Predict whether a vendor invoice should be flagged for manual approval due to abnormal cost, freight, or delivery patterns.

**Why it matters**:

- Manual invoice review does not scale.
- Financial leakage often occurs in large or complex invoices.
- Early risk detection imporves audit efficienc and operational control.
![Classification](/Users/mac/Desktop/ML Project/data/img2.png)

---

<h2><a class="anchor" id="data-sources"></a>📂 Data Sources</h2>

Data focuses on business-driven questions, such as:

- **vendor_invoice** - Invoice-level financial and timing data
- **purchases** - Item-level purchase details
- **purchase_prices** - Reference purchase prices
- **begin_inventory, end_inventory** - Inventory snapshots

SQL aggregation is used to generage invoice-level features.

---

<h2><a class="anchor" id="ED-A"></a>📊 Exploratory Data Analysis</h2>

EDA fouses on bussiness-driven questions, such as:

- Do flagged invoices have higher financial exposure?
- Does freight scale linearly with quantity?
- Does freight cost depend on quantity?

Statistical tests(t-tests) are used to confim that flagged invoices differ meaningfully from normal invoices

---

<h2><a class="anchor" id="model-used"></a>🤖 Models Used</h2>

## **Regression(Freight Predicition)**

- Linear Regression(baseline)
- Decision Tree Regressor
- Random Forest Regressor(final model)

## **Classification(Invoice Flagging)**

- Logistic Regression(baseline)
- Decision Tree Classifier
- Random Forest Classifier(final model with GridSearchCv)

Hyperparameter tuning is performed using GridSearchCV with F1-score to handle class imbalance.

---


<h2><a class="anchor" id="metrics"></a>📈 Evaluation Metrics</h2>

## **Freight Predicition**

- MAE
- RMSE
- R*R Score

## **Invoice Flagging**

- Accuracy
- Precision, Recall, F1-score
- Classification report
- Feature importance analysis

---

<h2><a class="anchor" id="application"></a>💻 Application</h2>

A streamlit application demonstrates the complete pipeline:

- Input invoices details
- Predict expected freight
- Flag invoices is real time
- Provide human-readable explanations.

---

<h2><a class="anchor" id="project-structure"></a>📂 Poject Sturcture</h2>

```
inventory-invoice-analytics/
├── .git/
├── .venv/
├── README.md
├── app.py
├── data/
├── freight_cost_prediction/
│   ├── __pycache__/
│   ├── data_preprocessing.py
│   ├── model_evaluation.py
│   ├── models/
│   └── train.py
├── inference/
│   ├── __pycache__/
│   ├── predict_freight.py
│   └── predict_invoice_flag.py
├── invoice_flagging/
│   ├── __pycache__/
│   ├── data_preprocessing.py
│   ├── modeling_evaluation.py
│   └── train.py
├── models/
└── notebooks/
    ├── .DS_Store
    ├── Invoice Flagging.ipynb
    └── Predicting Freight Cost.ipynb
```

---

<h2><a class="anchor" id="how-to-run-this-project"></a>🐍 How to Run This Project</h2>

### 1.Clone the repositor:
``` git clone https://github.com/yoursusername/inventory-invoice-analytics.git ```

### 2.Train and Best Fit Models:
``` pyhton freight_cost_prediction/train.py```
``` python invoice_flagging/train.py ```

### 3.Test Models:
``` python inference/predict_freight.py ```
``` python inference/predict_invoice_flag.py ```

### 4.Open Applications:
``` streamlit run app.py ```

---

<h2><a class="anchor" id="autor--contact"></a>Author & contact</h2>

Om Prakash
future Data Scientist

Email : og04914@gmail.com