import pandas as pd
from sklearn.model_selection import train_test_split

#load data set
url="https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv"
df=pd.read_csv(url)


#define features and target
features =df[['total_bill', 'size']]
target=df[['tip']]
print("features:\n",features.head())
print("Target:  \n:",target.head())

X_train,X_test,y_train,y_test, train_test_split(features,target,test_size=0.2, random_state=42)
