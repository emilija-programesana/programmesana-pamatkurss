"""(docstring, 2.4 stunda) 

Emīlija Piļāne 09.12.26.

Speles merķis ir ievadit speletaja speku un veiksmi,
 lai iegutu pēc iespējas lielāku punktu skaitu,
 kur maksimālais iegustamais punktu skaits ir 86.9 ."""

print('Nosauc savu varoni, un meģini iegūt pēc iespējas augstāku punktu skaitu ar savu varoni.')

vards = input("Ievadi varoņa vārdu: ")
speks = int(input("Uzbrukuma spēks: "))
veiksme = float(input("Veiksmes koeficients: "))


print(f'varonis - {vards}, spēks - {speks}, veiksme - {veiksme}') #izvada varoņa atrebutus.

rezultāts = (speks**2)*veiksme % 87 #2.5 uzdevuma skaidrotais aprekīns priekš punktu apreķina sistemas.

print(f'{vards} duelI iegūst {rezultāts:.1f} punktus') # punktu izvade ar vienu ciparu aiz komata