print('Bem-vindo ao Jogo de Aventura')

print(
    'É noite de Halloween no parque de diversões.\n'
    'Sua amiga foi ao banheiro e ainda não voltou.\n'
    'As luzes do parque começam a se apagar, e você se lembra '
    'de que ela morre de medo de palhaços.'
)

escolha = input(
    'Você decide ir procurá-la.\n'
    'Por onde você começa a procurar? BANHEIRO, LANCHONETE ou MONTANHA-RUSSA? '
).strip().upper()

if escolha in ('BANHEIRO', 'LANCHONETE', 'MONTANHA-RUSSA'):
    if escolha == 'BANHEIRO':
        print(
            'Você chega ao banheiro e encontra a porta fechada.\n'
            'Então se lembra de que sua amiga disse que estava com fome.\n'
            'Você decide procurá-la na lanchonete.'
        )
    elif escolha == 'MONTANHA-RUSSA':
        print(
            'Você chega à montanha-russa e encontra um funcionário fechando a atração.\n'
            'Quando você pergunta pela sua amiga, ele diz que a viu indo '
            'em direção à lanchonete.\n'
            'Você segue para lá.'
        )

    print(
        'Você chega à lanchonete e encontra sua amiga comendo um lanche enorme.\n'
        'Pela janela, vocês veem que algumas luzes do parque já se apagaram.'
    )

    escolha2 = input(
        'Você quer ESPERAR sua amiga terminar o lanche ou SAIR com ela agora '
        'antes que todas as luzes se apaguem? '
    ).strip().upper()

    if escolha2 in ('ESPERAR', 'SAIR'):
        if escolha2 == 'ESPERAR':
            print(
                'Você decide esperar sua amiga terminar o lanche.\n'
                'De repente, um palhaço assustador aparece na entrada da lanchonete.\n'
                'Sua amiga larga o lanche, e vocês procuram outra saída.'
            )
        else:
            print(
                'Vocês decidem ir embora enquanto algumas luzes do parque ainda estão acesas.\n'
                'Quando chegam à porta da frente, veem um palhaço assustador '
                'bloqueando a passagem.'
            )

        escolha3 = input(
            'Vocês vão para os FUNDOS da lanchonete ou pedem ajuda no BALCÃO? '
        ).strip().upper()

        if escolha3 == 'FUNDOS':
            print(
                'Vocês abrem a porta dos fundos da lanchonete e saem direto no estacionamento.\n'
                'Entram no carro e vão embora.'
            )
        elif escolha3 == 'BALCÃO':
            print(
                'Vocês correm até o balcão para pedir ajuda, mas o atendente '
                'também está fantasiado de palhaço.\n'
                'Sua amiga dá um grito de desespero.\n'
                'O atendente tira a máscara para tranquilizá-la e, quando ela se acalma, '
                'acompanha vocês até a saída do parque.'
            )
        else:
            print('Opção inválida. As opções são FUNDOS e BALCÃO.')
    else:
        print('Opção inválida. As opções são ESPERAR e SAIR.')
else:
    print('Opção inválida. As opções são BANHEIRO, LANCHONETE e MONTANHA-RUSSA.')