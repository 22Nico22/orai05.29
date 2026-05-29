def elso():
    try:
        x = int(input("Adj meg egy szamot!: "))
    except ValueError:
        return 0
    else:
        return x*3
def masodik():
    try:
        szam = float(input("-10 és 10 közötti szám:"))
    except ValueError:
        szam = 1
    while not ((szam >= -10) and (szam <= 10)):
        szam = float(input("Hiba! -10 és 110 közötti szám:"))
    return szam
def osztas():
    (x) = masodik()
    (y) = masodik()
    try:
        eredmeny = x / y
    except ZeroDivisionError:
        return "0-val akartál osztani! eredmény: 0"
    else:
        return eredmeny

def harmadik():
    lista = []
    lista.append(input())