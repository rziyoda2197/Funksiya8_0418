#1
def palindrom(matn):
    matn = matn.lower()
    return matn == matn[::-1]

#2
def toq_sonlar(boshlanish, tugash):
    return [x for x in range(boshlanish, tugash + 1) if x % 2 != 0]

#3
def daraja(son, n):
    if n >= 0:
        return son ** n
    else:
        return 1 / (son ** abs(n))

#4
def kutubxona(ism, kitob_nomi="Noma’lum kitob"):
    return f"{ism}, sizning kitobingiz: {kitob_nomi}"

#5
def qisqartir(matn, chegara=10):
    if len(matn) > chegara:
        return matn[:chegara] + "..."
    return matn
