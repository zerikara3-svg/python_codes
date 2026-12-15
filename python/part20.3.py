#kayıp ve bozuk verile
import pandas as pd
import numpy as np

data = np.random.randint(10, 100, 15).reshap(5, 3)
df = pd.DataFrame(data, index = ["a", "c", "e", "f", "h"], columns = ["column1", "column2", "column3"])
df = df.reindex([["a", "b", "c", "d", "e", "f", "g", "h"]])
result = df
print(result)