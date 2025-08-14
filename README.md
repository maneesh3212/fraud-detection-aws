# Fraud Detection with AWS

## Dataset
Credit Card Fraud Detection dataset from Kaggle.

## How to run

```bash
pip install -r requirements.txt
export ML_BUCKET=<your-ml-bucket-name>
python scripts/eda_fraud.py
python scripts/train_ml.py
python scripts/evaluate.py

Download the dataset from Kaggle: [Credit Card Fraud Detection](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)
Place the `creditcard.csv` file into the `data/` folder before running scripts.

