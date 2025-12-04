import random

numero = 0
tentativas = 0
numeroAleatorio = round(random.random() *100)

#print(numeroAleatorio)
print("Adivinhe o número. Insira um número entre 1 e 100, tente acertar o número no menor número de tentativas possíveis.")

while numero != numeroAleatorio:
    numero = int(input("Insira um número:" ))
    tentativas += 1;
    if numero > 100 or numero <= 0:
        print("Número Inválido")
            
    elif numero < numeroAleatorio:
        print("O seu número está baixo, chute mais alto.")
    elif numero > numeroAleatorio:
        print("O seu número está alto, chute mais baixo.")
    else:
        print("Você Acerto!!!")
        print("Seu número de tentativas é: ", tentativas)
        
print("Parabens mané!")

