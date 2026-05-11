import pandas as pd 
from sklearn.preprocessing import LabelEncoder 
url_1 = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv" 
url_2 = "https://raw.githubusercontent. com/mwaskom/seaborn-data/master/titanic. csv" 
try:
    df = pd.read_csv(url_1) 
except Exception as e:
    df = pd.read_csv(ur1_2) 
le = LabelEncoder() 
df['Sex_encoded'] = le.fit_transform(df['Sex'])
print(df[['Sex', 'Sex_encoded' ]].head())