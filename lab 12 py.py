import pandas as pd 
from sklearn.model_selection import train_test_split
url_1 = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv" 
url_2 = "https://gist.githubusercontent.com/netj/8836201/raw/iris.csv"
try: 
    df = pd.read_csv(url_1) 
except Exception as e: 
    df = pd.read_csv(url_2) 
X = df.drop(columns=['species' ])
y = df['species']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=1) 
print("X_train shipe:", X_train. shape)
print("X_test shape:", X_test. shape)