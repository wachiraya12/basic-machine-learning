import pandas as pd
url_1 = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv" 
url_2 = "https://gist.githubusercontent.com/netj/8836201/raw/iris.csv"
try:
    df = pd.read_csv(url_1) 
except Exception as e:
    df = pd.read_csv(url_2)
print("Data Shape:", df. shape)
print("Data Types: \n", df.dtypes) 
print("Summary Statistics: \n", df.describe())
    