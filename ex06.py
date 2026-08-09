print('(M) Matutino - (V) Vespertino - (N) Noturno')

pergunta01 = input('Qual turno você estuda: ').lower()

if pergunta01 == 'm':
    print('Bom Dia!')
elif pergunta01 == 'v':
    print('Boa Tarde!')
elif pergunta01 == 'n':
    print('Boa Noite!')
else:
    print('Valor inválido!')
