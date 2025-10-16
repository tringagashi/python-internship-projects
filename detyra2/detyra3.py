def mesatar(numrat):
    if len(numrat) == 0:
        return 0
    mesatarja = sum(numrat) / len(numrat)
    return round(mesatarja, 2)


print(mesatar([4, 5, 6]))  
