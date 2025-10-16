#Rrotullimi i listës list1 në rend zbritës
list1 = [1, 2, 3, 4, 5, 6]
list1.reverse()
print("Lista e rrotulluar:", list1)
#Zëvendësimi i numrit 20 me 2 në list2
list2 = [5, 3, 7, 12, 20, 45, 24, 0, 7, 20]

for i in range(len(list2)):
    if list2[i] == 20:
        list2[i] = 2

print("Lista pas zëvendësimit:", list2)
