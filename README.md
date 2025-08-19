This project implements an end-to-end, cloud-based ETL pipeline for detecting fraudulent credit card transactions. Raw transaction data is ingested and stored in Amazon S3, transformed with AWS Glue, and queried using Athena for downstream analysis. A trained fraud detection model is deployed to evaluate transactions, while Lambda automates pipeline execution. This setup demonstrates how to build a scalable, production-ready fraud detection system entirely in AWS.-r requirements.txt
export ML_BUCKET=<your-ml-bucket-name>
python scripts/eda_fraud.py
python scripts/train_ml.py
python scripts/evaluate.py

Download the dataset from Kaggle: [Credit Card Fraud Detection](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)
Place the `creditcard.csv` file into the `data/` folder before running scripts.

