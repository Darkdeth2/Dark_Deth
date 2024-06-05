# Auf den 10.06.2024 als Hausaufgabe:

# Schreibe eine Funktion fakultät(zahl: int) -> int, die die Fakultät der übergebenen Zahl berechnet und zurückgibt.
# Recherchiere gegebenenfalls im Internet, was die Fakultät einer Zahl ist.
# Beispiel: fakultät(5) == 120.
# Falls eine negative Zahl übergeben wird, soll 0 zurückgegeben werden.

# TODO

def fakultät(zahl: int) -> int:
    if zahl < 0:
        return 0
    else:
        return zahl * fakultät(zahl - 1)
    

print(fakultät("5"))