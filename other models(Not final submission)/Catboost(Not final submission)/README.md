Spaceship Titanic - Submission\_CatBoost



This repository contains the final submission notebook for the Kaggle Spaceship Titanic competition.



Project Framework



├── train.csv                     # Raw training data (required)

├── test.csv                      # Raw test data (required)

├── Preprocessing\_catboost.py      # Data cleaning \& feature engineering

├── Catboost.py                    # Model training, CV \& prediction

├── train\_processed\_ultimate.csv   # Processed training set (auto-generated)

├── test\_processed\_ultimate.csv    # Processed test set (auto-generated)

├── submission\_ultimate.csv        # Final submission file (auto-generated)

└── README.md                      # Documentation



Requirements

The environment needs:





Python >= 3.12.6



pandas >= 2.3.3



numpy >= 2.2.0



catboost >= 1.2.10



scikit-learn >= 1.8.0



How to Run

Unzip the file, and run Preprocessing\_catboost.py first.


After you see train\_processed\_ultimate.csv and test\_processed\_ultimate.csv are successfully generated in the folder, run Catboost.py



PLEASE NOTE: The final submission file is submission\_ultimate.csv



AND test.csv and train.csv are not used in model training, they are only used for data cleaning and feature engineering.


PLEASE DO NOT DELETE THEM.



Average Accuracy should	be around 0.8081

