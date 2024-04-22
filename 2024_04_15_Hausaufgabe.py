# Aufgabe 1
# Gib mittels einer while-Schleife alle Zahlen von 1 bis 250 aus.

i = 1
while i <= 250:
    print(i)
    i+=1

# TODO


# Aufgabe 2
# Erstelle mittels einer while-Schleife eine Liste mit allen Zahlen von 1 bis 250 und speichere diese in einer Variable liste1.
# Hinweis: liste1.append(x) fügt der Liste liste1 den Wert x hinzu.

liste1 = []
i = 1
while i <= 250:
    print(i)
    i+=1
liste1.append(i)

# TODO
    

# Aufgabe 3
# Erstelle mittels einer while-Schleife eine Liste mit 100 Zufallszahlen zwischen 1 und 100 und speichere diese in einer Variable liste2.

import random

liste2 = []
count = 1

while count <= 100:
    liste2.append(random.randint(1, 100))
    count += 1

print(liste2)
# TODO


# Aufgabe 4
# Berechne mittels einer while-Schleife die Summe aller Zahlen von 1 bis 250 und speichere diese in einer Variable summe1.

summe1 = 0
number = 1

while number <= 250:
    summe1 += number
    number += 1

print (summe1)

# TODO


# Aufgabe 5
# Berechne mittels einer while-Schleife die Summe aller Zahlen in der in Aufgabe 3 erstellen Liste liste2 und speichere diese in einer Variable summe2.
# Hinweis: liste2[x] greift in liste2 auf die Stelle x zu.

summe2 = 0
i = 0
while i <=99:
    summe2 += liste2[i]
    i+=1

print (summe2)
# TODO