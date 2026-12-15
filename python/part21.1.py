#matplotlib
#grafik oluşturma
import matplotlib.pyplot as plt
import numpy as np

#x = [1, 2, 3, 4]
#y = [1, 4, 9, 16]

#plt.plot(x, y, color = "red")
#plt.axis([0, 6, 0, 20])   #x 0-6 arası y 0-20 arası

#plt.title("grafik")
#plt.xaxis("x label")
#plt.ylabel("y label")
#plt.show()              #grafiği gösterir

x = np.linspace(0, 2, 100)

plt.plot(x, x, label = "linear")
plt.plot(x, x ** 2, label = "quadratic")
plt.plot(x, x ** 3, label = "cubic")

plt.xlabel("x label")
plt.ylabel("y label")

plt.legend()
plt.show()