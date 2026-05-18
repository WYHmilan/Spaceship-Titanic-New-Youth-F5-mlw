import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')

# load data
train = pd.read_csv("train.csv")
test = pd.read_csv("test.csv")
all_data = pd.concat([train, test], ignore_index=True)

# basic feature engineering
spend_cols = ['RoomService','FoodCourt','ShoppingMall','Spa','VRDeck']
all_data[spend_cols] = all_data[spend_cols].fillna(0)
all_data["Age"] = all_data["Age"].fillna(all_data["Age"].median())

# Split Cabin
cabin = all_data["Cabin"].str.split("/", expand=True)
all_data["Deck"] = cabin[0].fillna("X")
all_data["Side"] = cabin[2].fillna("X")

# Fill Boolean
all_data["CryoSleep"] = all_data["CryoSleep"].fillna(False).astype(int)
all_data["VIP"] = all_data["VIP"].fillna(False).astype(int)

# Fill Categorical 
cat_cols = ["HomePlanet","Destination","Deck","Side"]
for col in cat_cols:
    all_data[col] = all_data[col].fillna("Missing").astype(str)

# Cleaning Columns
drop = ["PassengerId","Name","Cabin"]
all_data = all_data.drop(columns=drop)

# Save
train_df = all_data[all_data["Transported"].notna()].copy()
test_df = all_data[all_data["Transported"].isna()].copy()
train_df.to_csv("train_processed_ultimate.csv",index=False)
test_df.to_csv("test_processed_ultimate.csv",index=False)

print("Preprocessing Done")