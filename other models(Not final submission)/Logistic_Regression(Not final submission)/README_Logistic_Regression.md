# Spaceship Titanic - Logistic Regression Submission

This repository contains my Logistic Regression notebook for the Kaggle Spaceship Titanic competition.

## Project Framework

```plaintext
├── Logistic_Regression_Spaceship_Titanic.ipynb      # Main pipeline: preprocessing, training, validation, and prediction
├── train.csv                                        # Training data, required
├── test.csv                                         # Test data, required
├── sample_submission.csv                            # Kaggle submission format, required
├── logistic_regression_submission.csv               # Generated Kaggle submission file
├── preprocessed_train_logistic_regression.csv        # Preprocessed training data before scaling
├── preprocessed_test_logistic_regression.csv         # Preprocessed test data before scaling
├── preprocessed_train_scaled_logistic_regression.csv # Scaled training data used by the model
├── preprocessed_test_scaled_logistic_regression.csv  # Scaled test data used by the model
└── README.md                                       # This file
```

## Python Environment

Recommended environment:

```plaintext
Python 3.10 or 3.11
Jupyter Notebook or JupyterLab
```

This notebook was designed to run in a normal Python machine learning environment.  
Please install the packages listed in `requirements.txt` before running the notebook.

## Requirements

The environment needs:

```plaintext
pandas >= 2.2.3
numpy >= 2.1.3
scikit-learn >= 1.6.1
matplotlib >= 3.8.0
```

Installation command:

```bash
pip install -r requirements.txt
```

If `requirements.txt` is not available, install the packages manually:

```bash
pip install pandas numpy scikit-learn matplotlib
```

## How to Run

Place `train.csv`, `test.csv`, and `sample_submission.csv` in the same folder as the notebook.

Then run:

```plaintext
Logistic_Regression_Spaceship_Titanic.ipynb
```

Execute all cells from top to bottom.

The notebook will generate:

```plaintext
logistic_regression_submission.csv
```

Submit `logistic_regression_submission.csv` to Kaggle.

## Preprocessed Data Files

The notebook also exports preprocessed datasets for checking and reproducibility.

```plaintext
preprocessed_train_logistic_regression.csv
preprocessed_test_logistic_regression.csv
```

These two files are the processed datasets before scaling. They include feature engineering, missing value handling, one-hot encoding, and train/test feature alignment.

```plaintext
preprocessed_train_scaled_logistic_regression.csv
preprocessed_test_scaled_logistic_regression.csv
```

These two files are the scaled datasets used by the Logistic Regression model after `StandardScaler`.

## Model Information

This notebook uses Logistic Regression as the main model.

The main workflow includes:

```plaintext
1. Load train.csv, test.csv, and sample_submission.csv
2. Perform basic feature engineering
3. Handle missing values
4. Convert categorical variables using one-hot encoding
5. Apply StandardScaler
6. Tune the Logistic Regression C parameter
7. Tune the prediction threshold
8. Train the final model
9. Generate logistic_regression_submission.csv
```

## Submission File

The final Kaggle submission file is:

```plaintext
logistic_regression_submission.csv
```

It contains two columns:

```plaintext
PassengerId
Transported
```

Only this file should be submitted to Kaggle.
