import pandas as pd 
import matplotlib.pyplot as plt
url_1 = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv"
url_2 = "https://gist.githubusercontent.com/netj/8836201/raw/iris.csv" 
try:
    df = pd.read_csv(url_1)
except Exception as e:
    df = pd.read_csv(url_2) 
plt.scatter(df['sepal_length'], df['sepal_width']) 
plt.xlabel('Sepal Length') 
plt.ylabel('Sepal Width')
plt.title('Sepal Length vs Width')
plt.show()