import pandas as pd 
from sklearn.preprocessing import MinMaxScaler 
url_1 = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv" 
url_2 = "https://gist.githubusercontent.com/netj/8836201/raw/iris.csv" 
try:
    df = pd.read_csv(url_1) 
except Exception as e:
    df = pd.read_csv(url_2) 
features = df[['sepal_length', 'sepal_width', 'petal_length', 'petal_width' ]] 
scaler = MinMaxScaler()
scaled_data = scaler. fit_transform(features) 
print("Scaled Data (first 2 rows): \n", scaled_data[:2])