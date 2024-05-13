# Auf den 13.05.2024 als Hausaufgabe:

# Schreibe eine Funktion string_zu_liste(string: str) -> list, die einen String erhält und eine Liste zurückgibt, die die Buchstaben dieses Strings einzeln als Elemente enthält.
# Beispiel: string_zu_liste("abc123") == ["a", "b", "c", "1", "2", "3"]

# TODO

def string_zu_liste(string: str) -> list:
    ergebnis=[]

    i=0
    while i < len(string):
       ergebnis.append(string[i])
       i += 1

    return ergebnis
print(string_zu_liste("hallo"))
