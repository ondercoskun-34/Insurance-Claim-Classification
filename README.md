# 🚘 Insurance Claim Classification

## 🌐 Live Demo

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://insurance-claim-classification-onder.streamlit.app)

A machine learning project designed to predict vehicle insurance
claims using customer demographics, policy information, and vehicle
characteristics.

## 📌 Project Overview

The objective of this project is to develop and evaluate machine
learning classification models for insurance claim prediction.

The project focuses on handling class imbalance using SMOTE and
comparing model performance before and after oversampling.

## 📊 Dataset

The dataset contains 58,592 observations and 41 columns.

| Feature | Description |
|---------|-------------|
| subscription_length | Insurance subscription duration |
| vehicle_age | Age of the vehicle |
| customer_age | Age of the customer |
| region_density | Regional population density |
| fuel_type | Vehicle fuel type |
| displacement | Engine displacement |
| airbags | Number of airbags |
| ncap_rating | Vehicle safety rating |
| claim_status | Target variable |

### Target Variable

- **0:** No Claim
- **1:** Insurance Claim

### Class Distribution

| Class | Count | Percentage |
|-------|------:|-----------:|
| No Claim | 54,844 | 93.60% |
| Claim | 3,748 | 6.40% |

Dataset source: [Aman Kharwal – Classification on Imbalanced Data](https://amanxai.com/2024/04/01/classification-on-imbalanced-data-using-python/)

## 🔍 Project Workflow

- Data Loading
- Exploratory Data Analysis (EDA)
- Missing Value Analysis
- Duplicate Data Analysis
- Data Visualization
- Correlation Analysis
- Feature Engineering
- One-Hot Encoding
- Train-Test Split
- Class Imbalance Handling with SMOTE
- Model Training and Evaluation
- Model Comparison
- Streamlit Application

## 🤖 Machine Learning Algorithms

Eight classification algorithms were evaluated.

- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier
- Gradient Boosting Classifier
- K-Nearest Neighbors
- AdaBoost Classifier
- Bernoulli Naive Bayes
- Multinomial Naive Bayes

## 📈 Model Performance

### Results After SMOTE

| Model | Accuracy | Precision | Recall | F1 Score |
|-------|---------:|----------:|-------:|---------:|
| Gradient Boosting | 0.8972 | 0.5289 | 0.5234 | 0.5254 |
| Decision Tree | 0.8669 | 0.5178 | 0.5233 | 0.5193 |
| Random Forest | 0.8508 | 0.5143 | 0.5222 | 0.5147 |
| KNN | 0.6959 | 0.5107 | 0.5363 | 0.4726 |
| BernoulliNB | 0.6448 | 0.5059 | 0.5221 | 0.4491 |
| Logistic Regression | 0.6001 | 0.5214 | 0.5864 | 0.4463 |
| AdaBoost | 0.5643 | 0.5212 | 0.5878 | 0.4298 |
| MultinomialNB | 0.4076 | 0.5013 | 0.5053 | 0.3359 |

Precision, Recall and F1 Score represent macro-averaged metrics.

## ⚖️ SMOTE Comparison

The highest Macro F1 scores obtained under each training condition
were compared.

| Metric | Without SMOTE | With SMOTE |
|--------|--------------:|-----------:|
| Model | Decision Tree | Gradient Boosting |
| Accuracy | 87.04% | 89.72% |
| Macro Precision | 51.01% | 52.89% |
| Macro Recall | 51.21% | 52.34% |
| Macro F1 | 51.06% | 52.54% |

## 🏆 Selected Model

**Gradient Boosting Classifier**

- Accuracy: 89.72%
- Macro Precision: 52.89%
- Macro Recall: 52.34%
- Macro F1 Score: 52.54%

### Confusion Matrix

| Actual / Predicted | No Claim | Claim |
|--------------------|---------:|------:|
| No Claim | 10,443 | 526 |
| Claim | 679 | 71 |

### Classification Report

| Class | Precision | Recall | F1 Score |
|-------|----------:|-------:|---------:|
| No Claim | 0.94 | 0.95 | 0.95 |
| Claim | 0.12 | 0.09 | 0.11 |

## 💡 Key Findings

- The dataset exhibits significant class imbalance.
- SMOTE produced a modest improvement in the highest Macro F1 score.
- Gradient Boosting achieved the highest Macro F1 score among the
  evaluated models.
- Minority class detection remains challenging.
- Accuracy alone is insufficient for evaluating this dataset.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Imbalanced-learn
- Streamlit
- Pickle
- Jupyter Notebook

## 📁 Project Files

| File | Description |
|------|-------------|
| 6-InsuranceClaimClassification.ipynb | Data analysis and model training |
| app.py | Streamlit web application |
| insurance_claim_model.pkl | Trained Gradient Boosting model |
| columns.pkl | Model feature names |
| vehicle_data.csv | Vehicle and policy reference data |
| requirements.txt | Application dependencies |
| prediction_0.png | No Claim prediction screenshot |
| prediction_1.png | Insurance Claim prediction screenshot |
| README.md | Project documentation |

## 🚀 Installation

Install the required application dependencies.

```bash
pip install -r requirements.txt
```

Run the Streamlit application.

```bash
streamlit run app.py
```

## 🖥️ Application Preview

### 🟢 No Claim Predicted

The model predicts that no insurance claim will be filed
for the selected customer and vehicle profile.

![No Claim Predicted](prediction_0.png)

---

### 🔴 Insurance Claim Predicted

The model predicts that an insurance claim will be filed
for the selected customer and vehicle profile.

![Insurance Claim Predicted](prediction_1.png)

## 📌 Conclusion

Gradient Boosting achieved the highest Macro F1 score of 0.525
with an accuracy of 89.72%.

Although oversampling provided a modest improvement in Macro F1,
the model identified only 71 of the 750 actual claims in the test
dataset.

Further feature engineering, validation and threshold optimization
could be explored to improve minority class detection.

## ⚠️ Limitations

The models were compared using the test dataset.
Independent validation is required to obtain an unbiased estimate
of generalization performance.

This project is intended for educational and portfolio purposes only.

## 👨‍💻 Author

**Önder Coşkun**

Data Scientist
