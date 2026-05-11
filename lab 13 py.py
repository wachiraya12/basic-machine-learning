import pandas as pd
from sklearn.model_selection import train_test_split 
from sklearn. linear_model import LinearRegression
url_1 = "https://raw.githubusercontent.com/justmarkham/scikit-learn-videos/master/data/Advertising.csv" 
url_2 = "https://raw.githubusercontent.com/bforoura/AML/master/Advertising.csv" 
try:
    df = pd.read_csv(url_1)
except Exception as e:
    df = pd.read_csv(url_2) 
X = df[['TV' ]] 
y = df['Sales' ] 
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2,random_state=0)
model = LinearRegression() 
model.fit(X_train, y_train)
predictions = model.predict(X_test) 
print("Predictions:", predictions[:3])