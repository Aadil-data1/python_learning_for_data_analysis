import sklearn
from sklearn.model_selection import train_test_split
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

#print(df.head())

#print(df.describe())

# Separate features and target

X = df.drop(columns="Sales")    # X contains the information we want the model to learn from.

y = df["Sales"]    # y contains actual information.

#print("Features shape:", X.shape)

#print("Target shape:", y.shape)

X_train, X_test, y_train, y_test = train_test_split(

    X,

    y,

    test_size=0.20,     # 20% of the observations will be used for testing.

    random_state=42    # makes the split reproducible.

)

model = LinearRegression()
model.fit(X_train, y_train)    # fit examines the training features and their corresponding sales values and estimates the coefficients of a linear equation

coefficient_table = pd.DataFrame({

    "Feature": X.columns,

    "Coefficient": model.coef_

})

#print(coefficient_table)

# Make Predictions

y_pred = model.predict(X_test)

comparison = pd.DataFrame({

    "Actual_Sales": y_test.values,

    "Predicted_Sales": y_pred

})

#print(comparison.head(10))

# Measuring whether predictions are good
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

mae = mean_absolute_error(y_test, y_pred)

rmse = np.sqrt(
    mean_squared_error(y_test, y_pred)
)

r2 = r2_score(y_test, y_pred)

#print("MAE:", mae)

#print("RMSE:", rmse)

#print("R²:", r2)

# Compare against a simple baseline

from sklearn.dummy import DummyRegressor

baseline = DummyRegressor(
    strategy="mean"
)

baseline.fit(X_train, y_train)

baseline_pred = baseline.predict(X_test)

baseline_mae = mean_absolute_error(
    y_test,
    baseline_pred
)

baseline_rmse = np.sqrt(
    mean_squared_error(y_test, baseline_pred)
)

baseline_r2 = r2_score(
    y_test,
    baseline_pred
)

comparison_metrics = pd.DataFrame({

    "Model": ["Mean Baseline", "Linear Regression"],

    "MAE": [baseline_mae, mae],

    "RMSE": [baseline_rmse, rmse],

    "R2": [baseline_r2, r2]

})

print(comparison_metrics)