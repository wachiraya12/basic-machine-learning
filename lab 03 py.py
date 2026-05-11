import pandas as pd
import numpy as np 
url_1 = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv" 
url_2 = "https://gist.githubusercontent.com/netj/8836201/raw/iris.csv"
try:
    df = pd.read_csv(url_1)
except Exception as e:
    df = pd.read_csv(url_2)
sepal_lengths = df['sepal_length' ]. to_numpy()
print("Array type:", type(sepal_lengths)) 
mean_val = np.mean(sepal_lengths) 
print("Mean Sepal Length:", mean_val)	