import random

jogar_novamente = "sim"
while jogar_novamente == "sim":

    numero = random.randint(1, 100)

    palpite = 0
    tentativas = 0

    while palpite != numero:
        palpite = int(input("Digite um número entre 1 e 100: "))

        tentativas += 1

        if palpite < numero:
            print("Tente um número maior.")
        elif palpite > numero:
            print("Tente um número menor.")
        else:
            print("Parabéns! Você acertou o número.")

    print(f"Você acertou o número {numero} em {tentativas} tentativas.")

    jogar_novamente = input("Deseja jogar novamente? (sim/não): ").strip().lower()
print("Obrigado por jogar! Até a próxima.")