import pandas as pd 
url_1 = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv" 
url_2 = "https://raw.githubusercontent. com/mwaskom/seaborn-data/master/titanic.csv" 
try:
    df = pd.read_csv(url_1) 
except Exception as e:
    df = pd.read_csv(url_2) 
print("Columns before drop:", df.columns. tolist()) 
df_cleaned = df.drop(columns=['Cabin']) 
print("Columns after drop:", df_cleaned. columns. tolist())