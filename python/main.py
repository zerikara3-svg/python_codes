import mod     #modüle ekleme yapılır

result = help(mod)  #modül hakkında bilgi edinmek için
result = help(mod.func)   #modüldeki func hakkında bilgi alrı
result = mod.number
result = mod.numbers
result = mod.person["name"]
result = mod.func(10)

p = mod.Person()    #mod üzerinden person classından object oluşturdm
p.speak()