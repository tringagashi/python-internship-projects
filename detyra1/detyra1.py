# Kontrollon nëse një numër është i thjeshtë apo jo
numri = int(input("Shkruaj një numër: "))

nese_prime = True

if numri <= 1:
    nese_prime = False
else:
    for i in range(2, int(numri**0.5) + 1):
        if numri % i == 0:
            nese_prime = False
            break

if nese_prime:
    print(f"{numri} është numër i thjeshtë.")
else:
    print(f"{numri} nuk është numër i thjeshtë.")
