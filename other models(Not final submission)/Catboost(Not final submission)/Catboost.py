# ====================  CatBoost  ====================
import pandas as pd
import numpy as np
import warnings
from catboost import CatBoostClassifier, Pool
from sklearn.model_selection import StratifiedKFold
from sklearn.metrics import accuracy_score

warnings.filterwarnings('ignore')

# setup
SEED = 42
FOLDS = 5
CAT_COLS = ["HomePlanet","Destination","Deck","Side"]

# load data
train = pd.read_csv("train_processed_ultimate.csv")
test = pd.read_csv("test_processed_ultimate.csv")
sub = pd.read_csv("test.csv")[["PassengerId"]]

X = train.drop("Transported", axis=1)
y = train["Transported"].astype(int)
X_test = test

# Fix: StratifiedKFold Key words error
skf = StratifiedKFold(n_splits=FOLDS, shuffle=True, random_state=SEED)
test_probs = []
accs = []

# Five Fold Validation
for fold, (tr, va) in enumerate(skf.split(X, y)):
    X_tr, X_va = X.iloc[tr], X.iloc[va]
    y_tr, y_va = y.iloc[tr], y.iloc[va]

    # Official Pool style
    tr_pool = Pool(X_tr, y_tr, cat_features=CAT_COLS)
    va_pool = Pool(X_va, y_va, cat_features=CAT_COLS)
    test_pool = Pool(X_test, cat_features=CAT_COLS)

    # CatBoost model
    model = CatBoostClassifier(
        iterations=1000,
        learning_rate=0.02,
        depth=6,
        random_state=SEED,
        verbose=0
    )
    model.fit(tr_pool)

    # predict
    val_p = model.predict_proba(va_pool)[:, 1]
    test_p = model.predict_proba(test_pool)[:, 1]

    # validation
    val_pred = (val_p > 0.5).astype(int)
    acc = accuracy_score(y_va, val_pred)
    accs.append(acc)
    test_probs.append(test_p)

    print(f"Fold {fold+1} Accuracy: {acc:.4f}")

# generate submission
final_prob = np.mean(test_probs, axis=0)
sub["Transported"] = (final_prob > 0.5).astype(bool)
sub.to_csv("submission_ultimate.csv", index=False)

# output
print("\n" + "="*50)
print("CatBoost train finished")
print(f"Average Accuracy: {np.mean(accs):.4f}")
print("="*50)