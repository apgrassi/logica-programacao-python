nota_Percentual = float(input('Qual é a sua nota em %? '))

ultimo_Numero = int(nota_Percentual % 10)

if ultimo_Numero >= 7:modificador = '+'
elif ultimo_Numero >= 3:modificador = ''   
else:modificador = '-'

nota_Final = ''

if  nota_Percentual >= 90:
  if modificador == '-':
    nota_Final = 'A-'
  else:
    nota_Final = 'A'
elif nota_Percentual >= 80:
    nota_Final = 'B' + modificador
elif nota_Percentual >= 70:
    nota_Final = 'C' + modificador
elif nota_Percentual >= 60:
    nota_Final = 'D' + modificador
else:
    nota_Final = 'F'

print(f'Sua nota é: {nota_Final}')

if nota_Percentual >= 70:
    print('Você foi aprovado!')
else:
    print('Você foi reprovado!')