# import libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error
import numpy as np

# Load dataset
data = {
    'make': ['Toyota', 'Honda', 'Ford', 'BMW', 'Audi', 'Toyota', 'Ford', 'Honda'],
    'model': ['Corolla', 'Civic', 'Focus', '3 Series', 'A4', 'Camry', 'Mustang', 'Accord'],
    'year': [2010, 2012, 2015, 2018, 2016, 2011, 2014, 2013],
    'mileage': [70000, 50000, 30000, 20000, 40000, 60000, 35000, 45000],
    'price': [8000, 9000, 12000, 25000, 22000, 8500, 15000, 9500]
}

# Create a DataFrame
df = pd.DataFrame(data)
print("Car Prices DataSet:\n", df)

# Preprocess categorical features using one-hot encoding
df_encoded = pd.get_dummies(df, columns=['make', 'model'], drop_first=True)
print("\nEncoded DataSet:\n", df_encoded)

# Define features and target variable
X = df_encoded.drop('price', axis=1)
y = df_encoded['price']

# Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train a Random Forest Regressor model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# make predictions on the test set
y_pred = model.predict(X_test)

# evaluate the model
print("Model Evaluation Results:")
print("Mean Absolute Error:", mean_absolute_error(y_test, y_pred))
print("Mean Squared Error:", mean_squared_error(y_test, y_pred))
print("R-squared:", model.score(X_test, y_test))
