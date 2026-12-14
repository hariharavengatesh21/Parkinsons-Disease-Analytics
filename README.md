# Parkinson's Disease Analytics

**Exploratory Data Analysis and Explainable Machine Learning Classification Using Synthetic Data**

## About the Project

This project explores a synthetic Parkinson's disease dataset using Python, data analytics, and machine learning.

It demonstrates an end-to-end data science workflow, including data cleaning, exploratory data analysis, preprocessing, model training, evaluation, feature importance analysis, and an interactive Streamlit application.

The project is intended for educational and portfolio purposes.

## Project Features

- Dataset inspection and data quality analysis
- Exploratory Data Analysis (EDA)
- Statistical summaries and visualizations
- Data cleaning and preprocessing
- Logistic Regression and Random Forest classification
- Model evaluation using Accuracy, Precision, Recall, F1-score, and ROC-AUC
- Random Forest feature importance analysis
- Interactive Streamlit application

## Technologies Used

| Category | Tools |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Model Interpretation | Feature Importance |
| Web Application | Streamlit |
| Development | Jupyter Notebook, VS Code |

## Project Structure

```text
Parkinsons-Disease-Analytics/
│
├── dataset/
│   ├── original/
│   │   └── parkinsons_disease_data.csv
│   └── processed/
│       └── parkinsons_cleaned.csv
│
├── notebooks/
│   └── 01_parkinsons_analysis.ipynb
│
├── models/
│   ├── random_forest_model.pkl
│   └── preprocessor.pkl
│
├── app/
│   └── app.py
│
├── reports/
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Dataset Information

The project uses a synthetic Parkinson's disease dataset attributed to **Rabie El Kharoua**.

- Total records: 2,105
- Total features: 35
- License: CC BY 4.0
- Target variable: `Diagnosis`
- Class 0: No diagnosis label
- Class 1: Diagnosis label

### Dataset Files

- `parkinsons_disease_data.csv`: Original dataset.
- `parkinsons_cleaned.csv`: Cleaned dataset exported after data preparation.

The processed CSV contains cleaned data; scaling and one-hot encoding are handled separately by the machine learning preprocessing pipeline.

## Machine Learning Models

Two baseline classification models were trained and evaluated using an 80:20 stratified train-test split.

| Model | Accuracy | Precision | Recall | F1 Score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 51.54% | 63.26% | 52.11% | 57.14% | 51.68% |
| Random Forest | 57.96% | 63.46% | 75.86% | 69.11% | 51.31% |

Random Forest achieved a higher F1-score and recall in this experiment. However, both models demonstrated weak discrimination based on ROC-AUC.

These results are reported transparently and should not be interpreted as evidence of medical prediction capability.

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/hariharavengatesh21/Parkinsons-Disease-Analytics.git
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
- Model scores represent classification performance on synthetic labels only.
- Synthetic-data performance does not establish real-world generalization or clinical validity.
- Feature importance explains model behavior, not causality.
- This project is intended for educational and portfolio purposes only.
- It must not be used for medical diagnosis or treatment decisions.

## Author

**Hariharavengatesh S.**

B.Tech Artificial Intelligence and Data Science

[LinkedIn](https://www.linkedin.com/in/hariharavengateshs) | [GitHub](https://github.com/hariharavengatesh21)

**GitHub Repository:**  
https://github.com/hariharavengatesh21/Parkinsons-Disease-Analytics