def ConversorBin2Dec(binario):
    valor = 0
    exp = len(binario)-1
    try:
        for numero in binario:
            if numero not in ['0', '1']:
                raise ValueError
            
            numero = int(numero)
            if numero == 1:
                valor += 2 ** exp
            exp -= 1
        return valor
    
    except ValueError:
        return "Digite um numero binario valido"
    






numero = (input("Digite um numero binario: "))
print(ConversorBin2Dec(numero))
