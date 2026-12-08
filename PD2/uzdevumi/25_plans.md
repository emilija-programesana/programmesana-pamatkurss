## 1.uzd

### Ivade:
    programa speletajam jautas - vardu, speku, veiksmi.

### Apstrade:
    programa veiks aprekinu starp speku un veiksmi

### Izvade:
    programa izvadis speletaja punktu aprekinu.


Progresijas soli:
1. Iepazistināt speletaju ar speles mērķi.
2. Iegūt varoņa vardu. vards = input('Varoņa vards: ')
3. Iegut varoņa speku. speks = int(input('Uzbrukuma spēks'))
4. Iegūt varoņa veiksmes koificentu. veiksme = float(input('Veiksmes koificents: '))
5. Apreķināt speletaja punktus. rezultats = (speks ** 2)*veiksme % 87
6. Izteikt speletaja punktus.

## 2.uzd

    |mainigais | tips | ko glaba | 
    | vards | str | ar intput() noskaidro speletaja vardu|
    | speks | int | ar int(input()) noskaidro speletaja speku|
    | veiksme | float | ar float(input()) nosaka speletaja veiksmi|
    | rezultats | float | aprekinas speku un veiksmi, lai noteiktu punktus|

rezultats = (speks ** 2)*veiksme % 87  - ar so es izmatoju vairakas darbibas, un ar % pieveinoju nelielu veiksmes elementu speletajam, kur's nezin kodu,  jo ja skaitli precizi dalas punkti bus mazaki, vai pat tuvi 0.

## 3.uzd 

25.py(

vards = input()
speks = int(input()) #99, 50, 10
veiksme = float(input()) #99,4.8, 11

rezultats = (speks ** 2)*veiksme % 87
print(f'{rezultats:.0f}')
1. 75
2. 81
3. 56
)

Secinajums:
    Es uzskatu ka programu ir verts parbaudit, jo tas palidz iteikt ka optimalak pateikt punktu formulu, un kas strada labak, ka ari palidz izteikt skaidru ideju par to ko taisies veikdot talak.