from datetime import date
atual = date.today().year
nasc = int(input('Ano de nascimento: '))
print('''Qual é o seu gênero:
[1] MASCULINO
[2} FEMININO''')
opção = int(input('Seu gênero: '))
idade = atual - nasc
print('Quem nasceu em {} tem {} anos em {}'.format(nasc, idade, atual))
if opção == 1:
    print('É OBRIGATÓRIO você se alistar!')
    if idade == 18:
        print('Você tem que se alistar IMEDIATAMENTE!!')
    elif idade < 18:
        saldo = 18 - idade
    print('Você ainda não tem 18 anos. Ainda faltam {} anos para alistamento'.format(saldo))
    ano = atual + saldo
    print('Seu alistamento vai ser em {}'.format(ano))
elif idade > 18:
    s = idade - 18
    print('Você já deveria ter se alistado há {} anos'.format(s))
    ano = atual - s
    print('Seu alistamento foi em {}'.format(ano))
elif opção == 2:
    print('Você NÃO É OBRIGATÓRIO se alistar.')




