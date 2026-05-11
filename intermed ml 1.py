import pandas as pd
from sklearn.experimental import enable_iterative_imputer 
from sklearn.impute import IterativeImputer
url_1 = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv" 
url_2 = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/titanic.csv" 
try:
    df = pd.read_csv(url_1)
except Exception as e:
    df = pd.read_csv(url_2)
features = df[['Age', 'Fare', 'Pclass' ]]
print("Missing before MICE:", features. isnull().sum().sum())
imputer = IterativeImputer(max_iter=10, random_state=42)
imputed_data = imputer. fit_transform(features)
df_imputed = pd.DataFrame(imputed_data, columns=features.columns)
print("Missing after MICE:", df_imputed. isnull().sum(). sum())