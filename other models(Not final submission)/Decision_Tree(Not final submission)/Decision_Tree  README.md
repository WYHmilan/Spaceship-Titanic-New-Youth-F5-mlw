Spaceship Titanic – Decision Tree Model

This repository contains a Decision Tree classifier for the Kaggle Spaceship Titanic competition.  
The model is implemented in a Jupyter Notebook (`MLW - Decision Tree.ipynb`) and uses preprocessed Excel data.

Project Structure

├── MLW - Decision Tree.ipynb # Main notebook (training, tuning, prediction)
├── train_processed_final_v3.xlsx # Preprocessed training data
├── test_processed_final_v3.xlsx # Preprocessed test data
├── decision_tree_submission_v3.csv # Output submission file (generated)
└── README.md # This file


Requirements & Dependencies

The code requires Python 3.8+ and the following libraries:

- `pandas`
- `numpy`
- `matplotlib`
- `seaborn`
- `scikit-learn`
- `openpyxl` (for reading Excel files)

You can install all dependencies with:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn openpyxl

How to Run

Place the following two Excel files in the same folder as the notebook:

train_processed_final_v3.xlsx

test_processed_final_v3.xlsx

The training file must contain a Transported column (target, 0/1) and a PassengerId column.
The test file must contain a PassengerId column and a dummy Transported column (which is ignored).

Open MLW - Decision Tree.ipynb and run all cells (e.g., Cell → Run All).

The notebook will:

Load and split the data (80% training, 20% validation)

Perform grid search with 5‑fold cross‑validation to find the best Decision Tree hyperparameters

Train the best model on the full training set

Evaluate on the validation set (accuracy, F1, AUC‑ROC) and display a confusion matrix

Predict on the test set and generate decision_tree_submission_v3.csv

The output file decision_tree_submission_v3.csv is ready for Kaggle submission.