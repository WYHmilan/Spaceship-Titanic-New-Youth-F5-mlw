Spaceship Titanic - Submission



This repository contains the final submission notebook for the Kaggle Spaceship Titanic competition.



Project Framework



├── final\_submission.ipynb # Main pipeline (loads data, trains model, predicts)

├── train.csv # Training data (required)

├── test.csv # Test data (required)

├── sample\_submission.csv # Submission format (required)

├── submission.csv # Generated predictions

├── requirements.txt # Exact Python dependencies

└── README.md # This file



Requirements

The environment needs:



pandas >= 2.2.3



numpy >= 2.1.3



xgboost >= 3.2.0



scikit-learn >= 1.6.1

Python： 3.13.5 | packaged by Anaconda, Inc. | (main, Jun 12 2025, 16:37:03) [MSC v.1929 64 bit (AMD64)]




How to Run

Place train.csv, test.csv, and sample\_submission.csv in the same folder as the notebook.



Run final\_submission.ipynb (execute all cells).



The output file submission.csv will be created.



submit submission.csv



⚠️ ENVIRONMENT WARNING ⚠️



This code must be run with the exact dependencies listed in `requirements.txt` for the following reasons:



1\. Isolation Forest Stability– The model uses a fixed set of features (`\\\["ShoppingMall", "FoodCourt", "RoomService", "Spa", "VRDeck", "Age"]`) to remove anomalies from the training set. Different environments may alter feature columns (due to missing value handling or data type changes), which changes which samples are removed and affects the final model performance.



XGBoost Hyperparameters – All hyperparameters in BOOSTER\_PARAMS (e.g., lambda, alpha, colsample\_bytree, subsample, learning\_rate, n\_estimators) were tuned offline using Optuna. The tuning code is not included in this notebook – only the final optimal values are present. Changing any parameter or environment will make it impossible to reproduce the target score.



How to Run

Place train.csv, test.csv, and sample\_submission.csv in the same folder as final\_submission.ipynb.



Execute all cells in the notebook.



The output file submission.csv will be generated.

