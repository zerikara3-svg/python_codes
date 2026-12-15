import pandas as pd
from numpy.random import randn

#df = pd.read_csv("sample.csv")
#df = pd.read_json("sample.json", encoding = "UTF-8")
#df = pd.read_excel("sample.xlsx")

df = pd.DataFrame(randn(3, 3), index = ["a", "b", "c"], columns = ["column1", "column2", "column3"])

result = df
result = df["column1"]
result = df[["column1", "column2"]]

#loc["row" "column"]
result = df.loc["a"]     #a satırını döndürür
result = df.loc[:, "column1"]    #sadece 1.column döndürü
result = df.iloc[2]      #2. indeksli satırı döndürür

#column ekleme
df["column4"] = pd.Series(randn(3), ["a", "b", "c"])
df["column5"] = df["column1"] + df["column4"]    #column5 column 1 ve column4 ün toplamından oluşur

#column silme
df.drop("column5", axis = 1)
print(result)

##################################
#dataframe iel filtreleme
import numpy as np

data = np.random.randint(10, 100, 75).reshape(15, 5)
df = pd.DataFrame(data, columns = ["column1", "column2", "column3", "column4", "column5"])
result2 = df.columns  #column bilgilerine ulaşabilirim
result = df.head()     #ilk 5 satırı çağırır
result = df.head(10)   #ilk 10 satırı çağırır
result = df.tail()     #son 5 satırı çağırır
result = df[5 : 15][["column1", "column2"]].head() 
result = df.query("column1 >= 50 & column1 % 2 == 0")  


 #groupby

personeller = {
    "çalişan": ["ahmet yilmaz", "can ertürk", "hasan korkmaz", "cenk saymaz", "ali turan", "riza ertürk", "mustafa can"],
    "departman": ["insan kaynaklari", "bilgi işlem", "muhasebe", "insan kaynaklari", "bilgi işlem", "muhasebe", "bilgi işlem"],
    "yaş": [30, 25, 45, 50, 23, 34, 42],
    "semt": ["kadiköy", "tuzla", "maltepe", "tuzla", "kadiköy", "tuzla", "maltepe"],
    "maaş": [5000, 3000, 4000, 3500, 2750, 6500, 4500]
}

df = pd.DataFrame(personeller)
result 
df = df["maaş"].sum()    #tüm maaşların toplamını verir
result = df.groupy("departman").groups   #departmanda gruplanan yani aynı olan elemanların indexlerini verir
result = df.groupy("departman", "semt").groups   #hem departmanı hem de semti aynı olanları gruplandırır

semtler = df.groupby("semt")

for name, group in semtler:
    print(name)
    print(group)