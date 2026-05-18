Spaceship Titanic - Submission


This repository contains the final submission notebook for the Kaggle Spaceship Titanic competition.


Project Framework

├── train_processed_final_v4.1.csv    # Training data (required)
├── test_processed_final_v4.1.csv     # Test data (required)
├── test.csv                         # Original test dataset（PassengerId）
├── rf_final_fixed_v4.1.csv           # Generated predictions
├── RF_Final.ipnb                       # Main pipeline (loads data, trains model, predicts)
└── README_RF.md  # This file

Requirements

The environment needs:

python = 3.13.5

pandas >= 2.2.3

numpy >= 2.1.3

scikit-learn >= 1.7.1

Install command:
bash
pip install pandas numpy scikit-learn


How to Run

Place train_processed_final_v4.1.csv, test_processed_final_v4.1.csv, and test.csv in the same folder as the notebook.

Run RF_Final.ipnb.

The output file rf_final_fixed_v4.1.csv  will be created.

submit rf_final_fixed_v4.1.csv 