# Customer Churn Prediction using Machine Learning

## Project Overview

Customer churn refers to customers who stop using a company's service. This project uses Machine Learning techniques to predict whether a customer is likely to churn based on various features such as tenure, contract type, and monthly charges.

The goal of this project is to help companies identify customers who may leave their service and take preventive actions to retain them.

---

## Dataset

The dataset used in this project is the **IBM Telco Customer Churn Dataset**.

Features include:

* Gender
* Senior Citizen
* Partner
* Tenure
* Internet Service
* Contract Type
* Monthly Charges
* Payment Method
* Total Charges
* Churn (Target Variable)

---

## Technologies Used

* Python 3.10
* Pandas
* NumPy
* Scikit-learn
* Matplotlib
* Seaborn
* Streamlit
* Joblib

---

## Machine Learning Workflow

1. Data Collection
2. Data Preprocessing
3. Exploratory Data Analysis (EDA)
4. Feature Encoding
5. Model Training
6. Model Evaluation
7. Model Saving
8. Web Application using Streamlit

---

## Machine Learning Models Used

* Logistic Regression
* Random Forest Classifier

Random Forest was selected as the final model due to better performance.

---

## Model Evaluation Metrics

The model performance was evaluated using:

* Accuracy Score
* Confusion Matrix
* Precision
* Recall
* F1 Score

---

## Project Structure

```
customer-churn-prediction
│
├── app
│   └── streamlit_app.py
│
├── data
│   └── Churn.csv
│
├── notebooks
│   └── churn_analysis.ipynb
│
├── models
│   ├── churn_model.pkl
│   └── model_columns.pkl
│
├── requirements.txt
└── README.md
```

---

## Running the Project

### 1. Clone the Repository

```
git clone https://github.com/yourusername/customer-churn-prediction.git
```

### 2. Install Dependencies

```
pip install -r requirements.txt
```

### 3. Run the Streamlit Application

```
streamlit run app/streamlit_app.py
```

The application will open in your browser at:

```
http://localhost:8501
```

---

## Application Features

* User-friendly interface built with Streamlit
* Predicts whether a customer will churn
* Interactive input fields for customer data
* Real-time prediction using trained ML model

---

## Results

The trained model successfully predicts customer churn using telecom customer data and helps identify customers who are likely to leave.

---

## Future Improvements

* Use advanced models such as XGBoost
* Add more interactive visualizations
* Deploy the application on cloud platforms
* Integrate Power BI dashboard for business insights

---

## Author

Magesh K
B.Tech Artificial Intelligence and Data Science
IFET College of Engineering
