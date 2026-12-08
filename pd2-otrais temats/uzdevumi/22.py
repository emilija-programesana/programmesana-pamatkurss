# 1.uzd

# a = input('pirmais skaitlis: ')
# b = input('otrais skaitlis')
# # es domaju, ka tiks izvadits 55, jo pec standarta python izvelas str valutas,
# #  lidz netiek noradits cits valiutas tips.
# print(a + b)

# a = int(input('pirmais skaitlis: '))
# b = int(input('otrais skaitlis'))
# # tagad izvadis 10, jo valutas tipi ir int.
# print(a + b)

# 2.uzd

vards = input("vards: ")
hp = int(input('dzivibas punkti: '))
jauda = float(input('uzbrukuma jauda: '))

bojajaums = jauda*hp

print(vards)
print(hp)
print(bojajaums)

# 3.uzd

# 1. ja mainigaja "hp" vai "jauda" ievada 0, tad bojajums bus 0.
# 2. ievadot negativu skaitli mainigaja, rezult'ats bus nelogisks,  jo bojajums bus negativs.
# 3. ValueError: invalid literal for int() with base 10: '', jo netika piedavata valuta, ko var parveidot par int.
# 4. ValueError: could not convert string to float: 'abc', jo so str valutu nevar parveidot par int valutu.
#  Bistamakas no ievadem kodam ir neparveidojamas valutas vai tuksi laucini, jo ar sim ievadem kods nestrada.
