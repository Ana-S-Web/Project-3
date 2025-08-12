import pandas as pd


df1 = pd.DataFrame({'A' : [1,2,3], 'B' : [4,5,6], 'Names' : ['Ana', 'Sara', 'Bob']} )
df1.to_csv('Data/df1.csv')
