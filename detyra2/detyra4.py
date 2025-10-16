def gjej_zanore(fjalia):
    zanore = "aeiouyëAEIOUYË"
    numer_zanoresh = 0
    for karakter in fjalia:
        if karakter in zanore:
            numer_zanoresh += 1
    return numer_zanoresh

print(gjej_zanore("Shkolla është shumë e bukur."))  
