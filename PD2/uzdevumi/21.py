# 1.uzd

a = '5'
b = 5
c = 5.5
print(type(a))
print(type(b))
print(type(c))
# a + a = bus 55, nevis 10, jo a ir 'str' nevis 'int' vai 'float'.

print(a + a)

# 2.uzd

vards = input('ievadi varona vardu: ')
punkts = int(input('ievadi bazes puktus: '))
reizinatajs = float(input('ievadi reizinataju: '))

kopa = punkts*reizinatajs

print(vards, 'ieguva', kopa, 'punktus.')

# 3.uzd

# 1. ValueError: invalid literal for int() with base 10: 'desmit'
# Programa prasa int valutu, bet tika ievadita str.

# 2. ValueError: could not convert string to float: '1,5'
# Programesnas valoda python ar "," atdala kodu, bet "." nosaka decimelu.

