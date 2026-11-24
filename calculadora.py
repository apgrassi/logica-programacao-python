refeicaoInfantil = float(input("Qual é o valor da refeição infantil? "))
refeicaoAdulto = float(input("Qual é o valor da refeição adulto? "))
quantidadeInfantil = int(input("Qual é a quantidade de refeição infantil? "))
quantidadeAdulto = int(input("Qual é a quantidade de refeição adulto? "))

subtotal = (refeicaoInfantil * quantidadeInfantil) + (refeicaoAdulto * quantidadeAdulto)
print(f"Subtotal: R${subtotal:.2f}")

taxaImposto = float(input("Qual é a taxa de imposto sobre vendas em %? "))
imposto = subtotal * (taxaImposto / 100)
print(f"Imposto sobre vendas: R${imposto:.2f}")
print(f"Total: R${subtotal + imposto:.2f}")

valorPago = float(input("Qual é o valor do pagamento? "))
troco = valorPago - (subtotal + imposto)
if troco < 0:
    print(f"Pagamento insuficiente. Faltam R${-troco:.2f}")
if troco == 0:
    print("Pagamento exato. Sem troco.")
else:
    print(f"Troco: R${troco:.2f}")