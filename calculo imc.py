def altura_verificar(altura):

    if altura <= 0:
        return "Altura incorreta"   
    
    if altura > 2.5:
        return "Altura invalida"
    
    return "ok"

#validar------------------------------------------

def peso_verificar(peso):

    if peso <= 0:
        return "Peso incorreto"   
    
    if peso > 150:
        return "Peso invalido"
    
    return "ok"

#validar -----------------------------------------

def validacao_imc(nome):

    if not nome.strip():
        return "Campo vazio"
    
    if not nome.replace(" ","").isalpha():
        return "Apenas nomes"
    
    return "ok"

#Imc-----------------------------------------------

def imc_classificacao(peso, altura):

    imc = peso / (altura **2)

    if imc < 18.5:
        return imc,"Abaixo do peso"

    elif imc >= 18.5 and imc < 24.9:
        return imc,"Peso normal"

    elif imc >= 25 and imc < 29.9:
        return imc,"Sobrepeso"
    else:
        return imc,"Obesidade"

#Menu----------------------------------------------

while True:

    nome = input("Digite seu nome: ")    
    validar = validacao_imc(nome)
    if validar != "ok":
        print(validar)
        continue

    try:
        peso = float(input("Digite seu peso (Kg): "))
        verificar = peso_verificar(peso)
        if verificar != "ok":
            print(verificar)
            continue

    except ValueError:
        print("Apenas numeros")
        continue

    try:
        altura = float(input("Digite sua altura (m): "))
        verificar = altura_verificar(altura)
        if verificar != "ok":
            print(verificar)
            continue

    except ValueError:
        print("Apenas numeros")
        continue
    
    imc, classificacao = imc_classificacao(peso, altura)

    nome01 = nome.title()
    print(f"{nome01} seu IMC: {imc:.2f} Situação: {classificacao}")
    continuar = input("Gostaria de continuar? (s/n): ")

    if continuar == "s":
        continue
    else:
        break
