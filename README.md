# Parkinson's Disease Analytics

**Exploratory Data Analysis and Explainable Machine Learning Classification Using Synthetic Data**

## About the Project

This project explores a synthetic Parkinson's disease dataset using Python, data analytics, and machine learning.

It includes data cleaning, exploratory data analysis, machine learning model comparison, feature importance analysis, and an interactive Streamlit application.

The objective is to demonstrate an end-to-end data science workflow and understand the limitations of classification models.

## Project Features

- Dataset inspection and data quality analysis
- Exploratory Data Analysis (EDA)
- Statistical summaries and visualizations
- Data preprocessing and feature engineering
- Logistic Regression and Random Forest classification
- Model evaluation using Accuracy, Precision, Recall, F1-score, and ROC-AUC
- Feature importance analysis
- Interactive Streamlit application

## Technologies Used

| Category | Tools |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Model Explainability | Feature Importance |
| Web Application | Streamlit |
| Development | Jupyter Notebook, VS Code |

## Project Structure

```text
Parkinsons-Disease-Analytics/
│
├── dataset/
│   ├── original/
│   └── processed/
├── notebooks/
│   └── 01_parkinsons_analysis.ipynb
├── models/
├── app/
│   └── app.py
├── reports/
├── requirements.txt
├── README.md
└── .gitignore
```

## Machine Learning Results

Baseline model evaluation using an 80:20 stratified train-test split:

| Model | Accuracy | Precision | Recall | F1 Score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 51.54% | 63.26% | 52.11% | 57.14% | 51.68% |
| Random Forest | 57.96% | 63.46% | 75.86% | 69.11% | 51.31% |

Random Forest achieved a higher F1-score and recall in this experiment. However, both models showed weak class discrimination based on ROC-AUC.

## Dataset Information

The project uses a synthetic Parkinson's disease dataset attributed to Rabie El Kharoua.

- Records: 2,105
- Features: 35
- License: CC BY 4.0
- Target: Diagnosis (0 = No, 1 = Yes)

The dataset is synthetic and intended for educational purposes. Refer to the original dataset source for attribution and usage details.

## How to Run

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Parkinsons-Disease-Analytics
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows:

```powershell
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Streamlit application

```bash
streamlit run app/app.py
```

## Limitations and Disclaimer

- The dataset contains synthetic records, not verified real-world patient observations.
- Model performance on synthetic data does not establish clinical validity.
- The baseline models have limited discriminatory performance.
- Feature importance describes model behavior, not causal relationships.
- This project is for educational and portfolio purposes only.
- It must not be used for medical diagnosis or treatment decisions.

## Author

**Hariharavengatesh**

B.Tech Artificial Intelligence and Data Science

[LinkedIn](https://www.linkedin.com/in/hariharavengateshs) | [GitHub](https://github.com/hariharavengatesh21)