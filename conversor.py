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
    

def ConversorDec2Bin(decimal):
    binario = []
    res = decimal
    while True:
        binario.append(res % 2)
        res = res // 2

        if res == 0:
            break
        
    return ''.join(map(str, binario[::-1]))
        

while True:
    try:
        print("1 - Binario para Decimal")
        print("2 - Decimal para Binario")
        print("3 - Sair")
        opc = int(input("Escolha oque quer converter: "))
        if opc ==1 :
            numero = (input("Digite um numero binario: "))
            print(ConversorBin2Dec(numero))
        elif opc ==2:
            numero = int(input("Digite um numero: "))
            print(ConversorDec2Bin(numero))
        elif opc ==3:
            print("Tchau")
            break
        else:
            print("Escolha novamente")
    except ValueError:
        print("Digite um numero valido")
  




