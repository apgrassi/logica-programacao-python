print("Bem-vindo ao jogo da palavra secreta!")

palavra_secreta = "helama"
print("Sua dica é:", end=" ")
for letra in palavra_secreta:
    print("_", end=" ")


tentativas = 1

print()
palpite = input("Qual o seu palpite? ")

    
while palpite != palavra_secreta:

    if len(palpite) != len(palavra_secreta):
        print(f"Seu palpite deve ter {len(palavra_secreta)} letras.")
    else:
        print("Sua dica é:", end=" ")

        for posicao in range(len(palavra_secreta)):
            if palpite[posicao] == palavra_secreta[posicao]:
                print(palpite[posicao].upper(), end=" ")

            elif palpite[posicao] in palavra_secreta:
                print(palpite[posicao].upper(), end=" ")

            else:
                print("_", end=" ")

    print()

    palpite = input("Qual o seu palpite? ")
    tentativas += 1

print(f"Parabéns! Você acertou a palavra secreta '{palavra_secreta}' em {tentativas} tentativas.")

    
