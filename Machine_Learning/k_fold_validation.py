import sklearn
from sklearn.model_selection import (train_test_split,
                                     KFold,
                                     cross_validate
)
from sklearn.linear_model import LinearRegression

import numpy as np
import pandas as pd

rng = np.random.default_rng(42)

# Number of observations
n = 500            # created 500 business observations.

# Input features
tv_ad_spend = rng.uniform(5000, 50000, n)

digital_ad_spend = rng.uniform(2000, 30000, n)

store_visits = rng.uniform(100, 2000, n)

# Random variation in sales
noise = rng.normal(0, 5000, n)

# Generate sales using an underlying relationship
sales = (
    10000
    + 0.72 * tv_ad_spend
    + 1.15 * digital_ad_spend
    + 28 * store_visits
    + noise
)

# Create DataFrame
df = pd.DataFrame({

    "TV_Ad_Spend": tv_ad_spend,

    "Digital_Ad_Spend": digital_ad_spend,

    "Store_Visits": store_visits,

    "Sales": sales

})

X = df.drop(columns="Sales")

y = df["Sales"]

X_train, X_test, y_train, y_test = train_test_split(

    X,

    y,

    test_size=0.20,

    random_state=42

)

cv = KFold(

    n_splits=5,  # we want five folds.

    shuffle=True,   # randomly shuffles observations before dividing them into folds.

    random_state=42

)

model = LinearRegression()

scores = cross_validate(

    model,

    X_train,

    y_train,

    cv=cv,

    scoring="r2"

)

#print(scores["test_score"])

# calculate the average:
# estimate of the model's average validation performance and how much its performance varies across folds.

cv_scores = scores["test_score"]

#print("Fold scores:", cv_scores)

#print("Mean R²:", cv_scores.mean())

#print("Standard deviation:", cv_scores.std())

#Cross-validation with MAE, RMSE and R²

scores = cross_validate(

    model,

    X_train,

    y_train,

    cv=cv,

    scoring={

        "mae": "neg_mean_absolute_error",

        "rmse": "neg_root_mean_squared_error",

        "r2": "r2"

    }

)
'''
print(
    "MAE by fold:",
    -scores["test_mae"]
)

print(
    "RMSE by fold:",
    -scores["test_rmse"]
)

print(
    "R² by fold:",
    scores["test_r2"]
)

print(
    "Mean MAE:",
    -scores["test_mae"].mean()
)

print(
    "Mean RMSE:",
    -scores["test_rmse"].mean()
)

print(
    "Mean R²:",
    scores["test_r2"].mean()
)
'''
# evaluate on the untouched test set
model.fit(X_train, y_train)
final_predictions = model.predict(X_test)  # Make predictions for the 100 final test observations

# Calculate the final evaluation metrics:
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

final_mae = mean_absolute_error(
    y_test,
    final_predictions
)

final_rmse = np.sqrt(
    mean_squared_error(y_test, final_predictions)
)

final_r2 = r2_score(
    y_test,
    final_predictions
)

print("FINAL TEST RESULTS")

print("MAE:", final_mae)

print("RMSE:", final_rmse)

print("R²:", final_r2)