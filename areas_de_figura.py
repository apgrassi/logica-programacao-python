# Área do quadrado
lado = float(input("Qual é o comprimento de um lado do quadrado em cm? "))
area = lado ** 2
convertido = area/10000
print(f"A área do quadrado é: {area} cm²")
print (f"A área do quadrado é: {convertido} m²")

# Área do retângulo
base = float(input("Qual é a base do retângulo em cm? "))
altura = float(input("Qual é a altura do retângulo em cm? "))
area = base * altura
convertido = area/10000
print(f"A área do retângulo é: {area} cm²")
print(f"A área do retângulo é: {convertido} m²")


#Área do cículo
raio = float(input("Qual é o raio do círculo em cm? "))
area = 3.14 * (raio ** 2)
convertido = area/10000
print(f"A área do círculo é: {area} cm²")
print(f"A área do círculo é: {convertido} m²")