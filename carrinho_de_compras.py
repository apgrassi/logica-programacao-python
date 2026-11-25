# Acrescentei a opção de adicionar vários produtos seguidos sem voltar ao menu.
# O programa repete a pergunta até a pessoa digitar s ou n.

print ('Bem-vindos ao Carrinho de Compras!')
print('----------------------------------')
menu = ['1.Adicionar item', '2.Ver carrinho', '3.Remover item', '4.Calcular total', '5.Sair']
carrinho = []
precos = []
while True:
    print()
    for opcao in menu:
        print(opcao)
    escolha = input('Escolha uma das opções: ')
    print()
    if escolha == '5':
        print('Obrigada por usar o Carrinho de Compras. Até logo!')
        break
    elif escolha == '1':
        while True:
            produto = input('Qual é o produto? ')
            preco = float(input(f'Qual o valor do(a) {produto}? '))
            precos.append(preco)
            carrinho.append(produto)
            print(f'{produto[:1].upper()}{produto[1:]} foi adicionado ao carrinho!')
            print()
            while True:
                continuar = input('Deseja adicionar mais itens? (s/n) ').strip().lower()
                if continuar in ('s','n'):
                    break
                print('Digite apenas s ou n')
            if continuar == 'n':
                break

    elif escolha == '2':
        print(f'Carrinho de compras: ')
        indice = 0
        if len(carrinho) == 0:
            print('Seu carrinho está vazio.')
            print()
        else:    
            for produto in carrinho:
                print(f'{indice + 1}. {produto} - R$ {precos[indice]:.2f}')
                indice +=1
                
    elif escolha == '3':
        if len(carrinho) == 0:
          print('Seu carrinho está vazio.')
          print()
          continue
        while True:
            posicao = 1
            for produto in carrinho:
                print(f'{posicao}. {produto} - R$ {precos[posicao - 1]:.2f}')
                posicao +=1
            remover = int(input('Qual item deseja remover do carrinho ?'))
            if 1<=remover <= len(carrinho):
                indice = remover - 1
                carrinho.pop(indice)
                precos.pop(indice)
                break
            else:
                print('Número inválido')
                print()
                
    elif escolha == '4':
        total = 0
        for preco in precos:
            total += preco
        print(f'Total do carrinho: R$ {total:.2f}')