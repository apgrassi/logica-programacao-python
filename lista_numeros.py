print ('Insira uma lista de números e digite 0 quando terminar.')

numeros = []

while True:
    numero = int(input('Digite um número:'))
    if numero == 0:
       break
    numeros.append(numero)
total = 0
for numero in numeros:
    total += numero

print (f'A soma é {total}')

if len(numeros) > 0:
    maior = numeros[0]

    media = total/len(numeros)
    print (f'A média é {media}')

    for numero in numeros:
         if numero > maior:
             maior = numero

print(f'O maior número é {maior}')

maior_positivo = 0
for numero in numeros:
    if numero > maior_positivo:
        maior_positivo = numero
if maior_positivo > 0 :
    print(f'O maior número positivo é {maior_positivo}')
else:
    print('A lista não tem números positivos')

    numeros.sort()
print(f'Lista em ordem crescente: {numeros}')