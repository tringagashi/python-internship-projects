#Heqja e zanoreve nga një listë me strings
lista_strings = ["pershendetje", "shkolla", "elite", "python"]
zanore = "aeiouyAEIOUY"

pa_zanore = [''.join([shkronje for shkronje in fjala if shkronje not in zanore]) for fjala in lista_strings]

print("Pa zanore:", pa_zanore)

#Vetëm strings që kanë më shumë se 5 karaktere
fjale_te_gjata = [fjala for fjala in lista_strings if len(fjala) > 5]
print("Fjalët me më shumë se 5 karaktere:", fjale_te_gjata)

#Gjetja e numrit më të madh dhe më të vogël me for loop
numrat = [7, 13, -5, 0, 88, 2, 42]

me_i_madhi = numrat[0]
me_i_vogli = numrat[0]

for nr in numrat:
    if nr > me_i_madhi:
        me_i_madhi = nr
    if nr < me_i_vogli:
        me_i_vogli = nr

print("Numri më i madh:", me_i_madhi)
print("Numri më i vogël:", me_i_vogli)
