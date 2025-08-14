import pandas as pd
from sklearn.metrics import classification_report, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns
import boto3
import os

# Load original dataset
df_original = pd.read_csv("creditcard.csv")

# Load predictions from previous training
df_pred = pd.read_csv("predictions.csv")

# Align test set
from sklearn.model_selection import train_test_split
_, df_test, _, _ = train_test_split(df_original, df_original['Class'], test_size=0.3, random_state=42)

# Add predictions
df_test = df_test.copy()
df_test['predicted'] = df_pred['churned_pred'].values

# Metrics
y_true = df_test['Class']
y_pred = df_test['predicted']

print("=== CLASSIFICATION REPORT ===")
print(classification_report(y_true, y_pred))

# Confusion matrix
cm = confusion_matrix(y_true, y_pred)
plt.figure(figsize=(6,5))
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Fraud Detection Confusion Matrix")
plt.savefig("confusion_matrix.png")

# Upload to S3
ML_BUCKET = os.environ['ML_BUCKET']
s3 = boto3.client('s3')
s3.upload_file("confusion_matrix.png", ML_BUCKET, "charts/confusion_matrix.png")
print(f"Confusion matrix uploaded to S3: s3://{ML_BUCKET}/charts/confusion_matrix.png")

