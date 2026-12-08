# 1.uzd.

print(17/5)
print(17//5)
print(17%5)
# 17/5 = 3.4 - dala ar float rezultatu
# 17//5 = 3 - dala tikai to ko var pilniba izdalit
# 17%5 = 2 - parada atlikumu no dalijuma

print(2**3)
# 2**3 = 8
# Darbībās, kur lieto // iegūst pilnu dalijumu, un ar % tu redzi atlikumu no dalijuma.
# Ar * veic kāpināšanu, kur pirmais skiatlis x tiek kāpināts y reizes, x^y.

# 2.uzd

mantas = int(input('Cik tev ir mantu? '))
somas_ietilpība = int(input('Cik mantu ietilpst tava soma? '))

pilnas = mantas // somas_ietilpība
pari = mantas % somas_ietilpība

print(pilnas)
print(pari)

# 3.uzd

print(f'Vajag {pilnas} somas un {pari} mantas paliks pari.')

videji = mantas / somas_ietilpība

print(f'Videji {videji} somas.')
print(f'Videji {videji:.1f} somas.')
# Figuriekavās :.1f noapaLo uz skaitli ar vienu ciparu aiz komata.
#  kur skaitli 1 var mainīt, attiecīgi vēlejamam ciparu skaitam aiz komata.