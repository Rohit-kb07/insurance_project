import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
from imblearn.over_sampling import SMOTE
import joblib

# Load dataset
df = pd.read_csv("insurance_claims.csv")

# Rename target for clarity
df.rename(columns={"Is_Fraudulent": "fraud"}, inplace=True)

# Drop irrelevant or non-numeric columns
columns_to_drop = [
    'Patient_ID', 'Policy_Number', 'Claim_ID', 'Claim_Date', 'Service_Date', 'Policy_Expiration_Date',
    'Patient_Gender', 'Patient_City', 'Patient_State', 'Hospital_ID', 'Provider_Type',
    'Provider_Specialty', 'Provider_City', 'Provider_State', 'Diagnosis_Code',
    'Procedure_Code', 'Admission_Type', 'Discharge_Type', 'Service_Type', 'Claim_Submitted_Late'
]
df = df.drop(columns=columns_to_drop, errors='ignore')

# Define features and target
features = [
    'Claim_Amount', 'Patient_Age', 'Number_of_Procedures',
    'Length_of_Stay_Days', 'Deductible_Amount', 'CoPay_Amount',
    'Number_of_Previous_Claims_Patient', 'Number_of_Previous_Claims_Provider',
    'Provider_Patient_Distance_Miles'
]
X = df[features]
y = df['fraud']

# Split the data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)

# Handle class imbalance
sm = SMOTE(random_state=42)
X_train_res, y_train_res = sm.fit_resample(X_train, y_train)

# Train the model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train_res, y_train_res)

# Evaluate
y_pred = model.predict(X_test)
print("📊 Classification Report:")
print(classification_report(y_test, y_pred))

# Save the model
joblib.dump(model, "fraud_model.pkl")
print("✅ Model trained and saved as fraud_model.pkl")
