# 🛡️ UPI SENTINEL
### Intelligent Digital Payment Fraud Detection

<p align="center">
  <strong>Detect suspicious transactions. Analyze risk. Support safer digital payments.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Machine_Learning-00A896?style=for-the-badge" alt="Machine Learning">
  <img src="https://img.shields.io/badge/Fraud_Detection-FF4B4B?style=for-the-badge" alt="Fraud Detection">
  <img src="https://img.shields.io/badge/Status-Hackathon_Project-6C63FF?style=for-the-badge" alt="Hackathon Project">
</p>

---

## ⚡ Project Overview

**UPI Sentinel** is a machine-learning-based project designed to identify potentially fraudulent UPI transactions and analyze transaction risk.

The project uses transaction data, a Logistic Regression model, analytical charts, and model evaluation results to explore fraud patterns and support data-driven fraud detection.

Our goal is simple: **turn transaction data into meaningful insights that can help identify suspicious payment activity.**

## 🎯 The Problem

Digital payments make transactions faster and easier, but suspicious transactions can create financial risks for users and businesses.

Traditional manual checking can be time-consuming and may not easily reveal hidden patterns in large transaction datasets.

### 💡 Our Approach

UPI Sentinel combines data analysis and machine learning to:

- 🔍 Identify potentially fraudulent transactions.
- 📊 Explore fraud patterns across transaction types and merchant categories.
- ⏰ Analyze transaction activity by hour.
- 🧠 Apply a Logistic Regression classification model.
- 📈 Evaluate model performance using precision-recall analysis.
- ⚖️ Explore classification thresholds and their potential impact.

> **Note:** This is a project prototype. Its predictions should not be treated as proof of fraud or as a substitute for a production-grade payment security system.

## ✨ Key Features

| Feature | Description |
|---|---|
| 🤖 Fraud Classification | Uses a Logistic Regression model for fraud detection. |
| 📊 Data Visualization | Presents transaction and fraud patterns through charts. |
| 🕒 Time-Based Analysis | Examines fraud patterns by transaction hour. |
| 🏪 Merchant Analysis | Explores fraud distribution across merchant categories. |
| 🎚️ Threshold Analysis | Compares classification thresholds and precision-recall trade-offs. |
| 📁 Exported Results | Includes CSV files containing model and analysis results. |

## 🧰 Technology Stack

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Jupyter- F37626?style=flat-square&logo=jupyter&logoColor=white" alt="Jupyter">
  <img src="https://img.shields.io/badge/Scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white" alt="Scikit-learn">
  <img src="https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white" alt="Pandas">
  <img src="https://img.shields.io/badge/GitHub-181717?style=flat-square&logo=github&logoColor=white" alt="GitHub">
</p>

- **Python** — primary programming language
- **Pandas** — transaction data processing
- **Scikit-learn** — machine learning and model evaluation
- **Jupyter Notebook** — experimentation and analysis
- **Matplotlib / visualization tools** — charts and insights
- **Pickle model file** — saved Logistic Regression model

*The exact visualization and application libraries depend on the imports in the project files.*

## 🧠 Machine Learning Workflow

```mermaid
flowchart TD
    A["📂 Transaction Dataset"] --> B["🧹 Data Preparation"]
    B --> C["🔎 Exploratory Data Analysis"]
    C --> D["🤖 Logistic Regression"]
    D --> E["📊 Model Evaluation"]
    E --> F["🎚️ Threshold Analysis"]
    F --> G["🚨 Fraud Risk Insights"]

    style A fill:#102A43,color:#FFFFFF,stroke:#38BDF8
    style B fill:#123B4A,color:#FFFFFF,stroke:#2DD4BF
    style C fill:#123B4A,color:#FFFFFF,stroke:#2DD4BF
    style D fill:#263B72,color:#FFFFFF,stroke:#818CF8
    style E fill:#263B72,color:#FFFFFF,stroke:#818CF8
    style F fill:#123B4A,color:#FFFFFF,stroke:#2DD4BF
    style G fill:#5B2333,color:#FFFFFF,stroke:#FB7185
```

## 📈 Project Visualizations

The repository includes charts generated during the analysis.

### Fraud Distribution
![Fraud Distribution](outputs/charts/fraud_distribution.png)

### Fraud by Transaction Type
![Fraud by Transaction Type](outputs/charts/fraud_by_transaction_type.png)

### Fraud by Merchant Category
![Fraud by Merchant Category](outputs/charts/fraud_by_merchant_category.png)

### Precision-Recall Curve
![Precision Recall Curve](outputs/charts/precision_recall_curve.png)

### Threshold Analysis
![Threshold Precision Recall](outputs/charts/threshold_precision_recall.png)

### Cost vs Threshold
![Cost vs Threshold](outputs/charts/cost_vs_threshold.png)

## 📂 Repository Structure

```text
UPI-Sentinel/
│
├── app.py
├── README.md
├── .gitignore
│
├── data/
│   └── 21015299-upi_transactions_2024/
│       └── upi_transactions 2024.csv
│
├── models/
│   └── upi_fraud_logistic_regression.pkl
│
├── notebooks/
│   └── UPI_Sentinel_Fraud_Detection.ipynb
│
├── outputs/
│   ├── charts/
│   ├── detection_method_comparison.csv
│   ├── final_model_performance.csv
│   ├── model_comparison.csv
│   ├── project_results_summary.csv
│   ├── threshold_results.csv
│   └── transaction_risk_results.csv
│
└── reports/
```

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/ChetanKalagarla/Batch14_2026-10-31_Manthan-Hackathon_UPI-Sentinel-Intelligent-Digital-Payment-Fraud-Detection.git
```

### 2. Open the Project Folder

```bash
cd Batch14_2026-10-31_Manthan-Hackathon_UPI-Sentinel-Intelligent-Digital-Payment-Fraud-Detection
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

Install the packages required by `app.py` and the notebook. For example:

```bash
pip install pandas numpy scikit-learn matplotlib seaborn streamlit joblib
```

*Check the import statements in your files and install any additional required packages.*

### 5. Run the Application

If `app.py` is built with Streamlit, start it using:

```bash
streamlit run app.py
```

Otherwise, follow the execution method defined in `app.py`.

## 📊 Evaluation and Results

The repository contains model evaluation and analysis outputs, including:

- `final_model_performance.csv`
- `model_comparison.csv`
- `detection_method_comparison.csv`
- `threshold_results.csv`
- `project_results_summary.csv`

These files can be used to review the measured results and compare detection approaches.

**Important:** Actual performance values should be reported from the saved results. No accuracy or fraud-detection rate is claimed here without verifying those results.

## 🔮 Future Enhancements

- 🌐 Add real-time transaction risk scoring.
- 📱 Develop a user-friendly fraud monitoring dashboard.
- 🚨 Add configurable alerts for high-risk transactions.
- 🔐 Strengthen model validation and secure data handling.
- ⚙️ Evaluate additional classification algorithms.
- ☁️ Explore deployment on a cloud platform.
- 📉 Monitor model performance as transaction patterns change.

## 🔒 Data and Security

- Do not commit API keys, passwords, or private credentials.
- Use anonymized or appropriately authorized transaction data.
- Protect sensitive payment information.
- Review the dataset's license and usage permissions before redistribution.

## 👨‍💻 Project Information

**Project:** UPI Sentinel — Intelligent Digital Payment Fraud Detection  
**Category:** Machine Learning | Financial Technology | Fraud Analytics  
**Project Type:** Hackathon Project

**Developer:** Chetan Kalagarla

- [GitHub Profile](https://github.com/ChetanKalagarla)
- [Project Repository](https://github.com/ChetanKalagarla/Batch14_2026-10-31_Manthan-Hackathon_UPI-Sentinel-Intelligent-Digital-Payment-Fraud-Detection)

---

<p align="center">
  <strong>🛡️ UPI SENTINEL</strong><br>
  <em>Smarter analysis. Safer digital payments.</em>
</p>

<p align="center">
  Built with Python, machine learning, and a focus on digital payment security.
</p>
