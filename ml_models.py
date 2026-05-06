import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

from xgboost import XGBRegressor

# ==================================================
# LOAD DATASET
# ==================================================

data = pd.read_csv("data/distillation_data.csv")

print("DATASET:")
print(data)

# ==================================================
# FEATURES AND TARGET
# ==================================================

X = data[['Reflux', 'Reboiler Duty']]

y = data['Purity']

# ==================================================
# TRAIN TEST SPLIT
# ==================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTraining Samples:", len(X_train))
print("Testing Samples:", len(X_test))

# ==================================================
# LINEAR REGRESSION
# ==================================================

lr_model = LinearRegression()

lr_model.fit(X_train, y_train)

lr_predictions = lr_model.predict(X_test)

lr_mae = mean_absolute_error(y_test, lr_predictions)

lr_rmse = np.sqrt(mean_squared_error(y_test, lr_predictions))

print("\n==============================")
print("LINEAR REGRESSION")
print("==============================")

print("Predictions:", lr_predictions)

print("Actual Values:", list(y_test))

print("MAE:", lr_mae)

print("RMSE:", lr_rmse)

# ==================================================
# RANDOM FOREST
# ==================================================

rf_model = RandomForestRegressor(random_state=42)

rf_model.fit(X_train, y_train)

rf_predictions = rf_model.predict(X_test)

rf_mae = mean_absolute_error(y_test, rf_predictions)

rf_rmse = np.sqrt(mean_squared_error(y_test, rf_predictions))

print("\n==============================")
print("RANDOM FOREST")
print("==============================")

print("Predictions:", rf_predictions)

print("Actual Values:", list(y_test))

print("MAE:", rf_mae)

print("RMSE:", rf_rmse)

# ==================================================
# FEATURE IMPORTANCE
# ==================================================

print("\nFeature Importance:")

importance = rf_model.feature_importances_

for feature, score in zip(X.columns, importance):
    print(feature, ":", score)

# ==================================================
# SAVE TRAINED MODEL
# ==================================================

joblib.dump(
    rf_model,
    "models/trained_model.pkl"
)

print("\nModel saved successfully.")

# ==================================================
# XGBOOST
# ==================================================

xgb_model = XGBRegressor()

xgb_model.fit(X_train, y_train)

xgb_predictions = xgb_model.predict(X_test)

xgb_mae = mean_absolute_error(y_test, xgb_predictions)

xgb_rmse = np.sqrt(mean_squared_error(y_test, xgb_predictions))

print("\n==============================")
print("XGBOOST")
print("==============================")

print("Predictions:", xgb_predictions)

print("Actual Values:", list(y_test))

print("MAE:", xgb_mae)

print("RMSE:", xgb_rmse)

# ==================================================
# MODEL COMPARISON
# ==================================================

print("\n==============================")
print("MODEL COMPARISON")
print("==============================")

print("Linear Regression MAE:", lr_mae)

print("Random Forest MAE:", rf_mae)

print("XGBoost MAE:", xgb_mae)

print("\nBest model = Lowest MAE")