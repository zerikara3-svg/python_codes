#pandas
#veri seti üzerinden analiz yapar
import pandas as pd
import numpy as np

#data arraydeki tüm elemanlar aynı type da olmak zorunda değil
numbers = [20, 30, 40, 50]
letters = ["A", "B", "C", 20]    #datatype object
scalar = 5
dict = {"a": 10, "b": 20, "c": 30, "d": 40}
random_numbers = np.random.randint(10, 100, 6)

pandas_series = pd.Series(scalar, [0, 1, 2, 3])   #her dindexse 5 verir
pandas_series = pd.Series(numbers, ["a", "b", "c", "d"])    #numbersin indeksleri harflerle değiştirildi
pandas_series = pd.Series(dict)   #indexler key, elemanlar value
pandas_series = pd.Series(random_numbers)
pandas_series = pd.Series([20, 30, 40, 50], ["a", "b", "c", "d"])
result = pandas_series[0]    #20 printler

result = pandas_series.ndim  #kaç boyutlu olduğunu söyler
result = pandas_series.shape   #kaça kaçlık elemanların olduğunu söyler
result = pandas_series.sum()    #elemanların toplamını verir


print(pandas_series)

#########################################
#dataframe

s1 = pd.Series([3, 2, 0, 1])
s2 = pd.Series([0, 3, 7, 2])

data = dict(apples = s1, oranges = s2)

#df = dataframe

df = pd.DataFrame(data)
print(df)



