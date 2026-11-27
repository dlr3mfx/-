a = [-12, 6, 0, -3, 20, -4, 8, 2, -7, 3, 10, -1]

b = []
c = []

for i in range(len(a)):
    if abs(a[i]) > 5:
        b.append(a[i])
    else:
        c.append(a[i])

print(b)
print(c)

s1 = sum(b)
s2 = sum(c)

print("Сума першого:", s1)
print("Сума другого:", s2)

if s1 > s2:
    print("Більша сума у першому")
else:
    print("Більша сума у другому")
 
a = ["apple", "banana", "orange", "grape", "melon"]

print(a)

word = input("Введіть слово: ")

k = -1

for i in range(len(a)):
    if a[i] == word:
        k = i
        break

if k != -1:
    print("Знайдено. Індекс:", k)
else:
    print("Не знайдено") 