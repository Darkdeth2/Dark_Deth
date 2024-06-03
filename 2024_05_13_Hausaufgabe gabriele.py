# Auf den 03.06.2024 als Hausaufgabe:

# Schreibe eine Funktion summe(string: str) -> int, die die Summe der ASCII-Werte aller Symbole von string zurückgibt.
# Recherchiere im Internet, was der ASCII-Wert eines Symbols ist und wie man diesen in Python bestimmt.
# Beispiel: summe("abc123") == 444.

# TODO

def summe(string: str) -> int:
    summe = 0
    for symbol in string:
        summe += ord(symbol)
    return summe

print(summe("abc123"))