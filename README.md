# Telecom Customer Churn Prediction

## Project Overview

Telecom Customer Churn Prediction is an end-to-end Data Science and Machine Learning project that predicts whether a telecom customer is likely to leave a company.

The project uses customer demographic information, subscribed services, contract details, and billing information to identify customers who may be at risk of churning.

A Streamlit web application allows users to enter customer details and receive churn predictions.

## Objectives

- Understand customer churn patterns.
- Perform data cleaning and exploratory data analysis.
- Conduct statistical analysis and hypothesis testing.
- Build and compare machine learning classification models.
- Evaluate model performance using classification metrics.
- Develop an interactive Streamlit application.

## Dataset

- **Dataset:** IBM Telco Customer Churn
- **Records:** 7,043 customers
- **Features:** 21 columns
- **Target variable:** Churn

Dataset source: [IBM Telco Customer Churn Dataset](https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv)

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- XGBoost
- Streamlit
- Joblib

## Project Workflow

1. Data Understanding
2. Data Cleaning
3. Exploratory Data Analysis (EDA)
4. Statistical Analysis and Hypothesis Testing
5. Feature Engineering and Data Preprocessing
6. Model Training
7. Model Evaluation
8. Hyperparameter Tuning
9. Feature Importance Analysis
10. Streamlit Application Development

## Machine Learning Models

The following classification algorithms were implemented:

- Logistic Regression
- Decision Tree
- Random Forest
- XGBoost

## Model Comparison

| Model | F1 Score | ROC-AUC |
|---|---:|---:|
| Logistic Regression | 0.6069 | 0.8422 |
| Logistic Regression (Threshold 0.4) | **0.6158** | 0.8422 |
| Tuned Decision Tree | 0.5821 | 0.8272 |
| Random Forest | 0.5498 | 0.8248 |
| XGBoost | 0.5757 | **0.8451** |

Logistic Regression with a classification threshold of 0.4 achieved the highest F1-score among the compared configurations.

The threshold was adjusted to improve the balance between precision and recall.

## Final Model Performance

Selected configuration: Logistic Regression with threshold 0.4.

- Accuracy: 77.86%
- Precision: 57.08%
- Recall: 66.84%
- F1 Score: 61.58%
- ROC-AUC: 84.22%

## Streamlit Application

The project includes an interactive web application where users can:

- Enter customer information.
- View predicted churn probability.
- Get a churn or no-churn prediction.
- Explore customer churn risk.

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/sanafathimaj/Telecom-Customer-Churn
```

### 2. Navigate to the project folder

```bash
cd Telecom-Customer-Churn
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
streamlit run app/app.py
```

Make sure the dataset and saved model are available in their expected locations.

## Project Structure

```text
Telecom-Customer-Churn/
│
├── app/
│   └── app.py
│
├── data/
│   └── raw/
│
├── notebooks/
│   └── telecom_churn_analysis.ipynb
│
├── models/
│   └── churn_model.pkl
│
├── images/
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Conclusion

This project demonstrates an end-to-end Machine Learning workflow, from data exploration and preprocessing to model evaluation and application development.

It provides an interactive way to estimate customer churn risk and demonstrates how Machine Learning can support customer retention strategies.

## Author

Aspiring Data Scientist

