import pandas as pd 
from sklearn. impute import SimpleImputer
url_1 = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv" 
url_2 = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/titanic. csv" 
try:
    df = pd.read_csv(url_1) 
except Exception as e:
    df = pd.read_csv(url_2) 
print("Null ages before:", df['Age' ].isnull(). sum()) 
imputer = SimpleImputer(strategy='median')
df['Age'] = imputer.fit_transform(df[['Age']])
print("Null ages after:",df['Age'].isnull().sum())