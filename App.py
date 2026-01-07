import mysql.connector
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# --- STEP 1: Connect to MySQL and Fetch Data ---
def fetch_data():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="1234",
        database="FinanceDB"
    )
    query = "SELECT income, loan_amount, credit_history, loan_status FROM loan_applicants"
    df = pd.read_sql(query, con=conn)
    conn.close()
    return df

# --- STEP 2: Preprocess and Train Model ---
df = fetch_data()

# Convert target 'loan_status' to numbers: Y -> 1, N -> 0
df['loan_status'] = df['loan_status'].map({'Y': 1, 'N': 0})

X = df[['income', 'loan_amount', 'credit_history']]
y = df['loan_status']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=100)
model.fit(X_train, y_train)

# --- STEP 3: Evaluation ---
y_pred = model.predict(X_test)
print(f"Model Training Complete. Accuracy: {accuracy_score(y_test, y_pred) * 100}%")

# --- STEP 4: Predict for a New Applicant ---
def predict_new(income, loan_amount, credit_history):
    new_data = [[income, loan_amount, credit_history]]
    prediction = model.predict(new_data)
    status = "Approved" if prediction[0] == 1 else "Rejected"
    return status

# Example usage:
result = predict_new(4500, 180, 1)
print(f"New Applicant Status: {result}")