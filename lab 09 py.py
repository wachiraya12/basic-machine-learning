import pandas as pd
url_1 = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv" 
url_2 = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/titanic.csv"
try:
    df = pd.read_csv(url_1)
except Exception as e:
    df = pd.read_csv(url_2) 
df_encoded = pd.get_dummies(df, columns=['Embarked' ], prefix='Port') 
print(df_encoded[['Port_C', 'Port_Q', 'Port_S']].head())