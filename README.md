# 🏦 Bank Loan Approval Prediction Using Machine Learning

## Project Overview

This project uses Machine Learning classification algorithms to predict whether a loan application is likely to be approved or rejected based on applicant details such as income, education, credit history, marital status, and property area.

The project includes data preprocessing, exploratory data analysis, model training, model evaluation, hyperparameter tuning, and a Streamlit web application for making predictions.

## Objectives

- Analyze applicant and loan-related information.
- Handle missing values and preprocess categorical and numerical features.
- Explore patterns and relationships in the dataset.
- Train and compare multiple Machine Learning models.
- Tune the selected model using GridSearchCV.
- Build an interactive web application for loan status prediction.

## Technologies Used

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- XGBoost
- Streamlit
- Joblib
- Jupyter Notebook

## Machine Learning Models

The following classification algorithms were trained and evaluated:

1. Logistic Regression
2. Random Forest Classifier
3. XGBoost Classifier

**Final selected model:** Tuned Logistic Regression.

## Model Performance

The tuned Logistic Regression model achieved the following results on the validation dataset:

| Metric | Score |
|---|---:|
| Accuracy | 85.37% |
| Precision | 83.17% |
| Recall | 98.82% |
| F1-score | 90.32% |

Hyperparameter tuning was performed using GridSearchCV with 5-fold stratified cross-validation.

Best parameters:

- C: 0.01
- Class weight: None

The application will open in your browser, usually at:

```text
http://localhost:8501
```

## Application Features

- Input applicant personal and financial details.
- Select credit history and property area.
- Predict the loan application status.
- Display the prediction through an interactive Streamlit interface.

## Limitations and Disclaimer

This project is developed for educational and learning purposes. Its predictions are based on the available dataset and should not be treated as actual banking decisions or professional financial advice.

The model has not been validated for real-world lending decisions.

## Future Improvements

- Improve model performance through additional experimentation.
- Add more applicant features and larger datasets.
- Improve the user interface and prediction explanations.
- Deploy the application to a cloud platform.

## Author

**Varshini Konda**

GitHub: [VarshiniKonda](https://github.com/VarshiniKonda)
