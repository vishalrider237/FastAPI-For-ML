import joblib
import pandas as pd
from sklearn.linear_model import LinearRegression

# Load the dataset
df = pd.read_csv('housing.csv').iloc[:,:-1].dropna()
print('Read the dataset:', df.head())
x=df.drop(columns='median_house_value')
y=df.median_house_value.copy()
print('Split the dataset')

#Train the model
model = LinearRegression()
model.fit(x,y)
print('Trained the model')

# Save the trained model
joblib.dump(model, 'model.joblib')
print('Saved the model as model.joblib')