#funktion die zurück gibt ob wert enthalten ist

def enthält_symbol(string: str, symbol: str)-> bool:
    i=0
    
    while i < len(string):
        if symbol==string[i]:
           return True
        i+=1 
    return False

print(enthält_symbol("hallo", "l"))


def anzahl_symbol(string:str, symbol:str) -> int:
    i=0
    anzahl=0
    while i < len(string):
        if symbol==string[i]:
            anzahl+=1
        i+=1 
    return anzahl
print(anzahl_symbol("hallo", "l"))
    

           
    

