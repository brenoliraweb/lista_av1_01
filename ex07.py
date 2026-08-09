respostas_positivas = 0

# Pergunta 01
resposta = input('Telefonou para a vítima? (sim/nao): ').lower()
if resposta == 'sim':
    respostas_positivas = respostas_positivas + 1

# Pergunta 02
resposta = input('Esteve no local do crime? (sim/nao): ').lower()
if resposta == 'sim':
    respostas_positivas = respostas_positivas + 1

# Pergunta 03
resposta = input('Mora perto da vítima? (sim/nao): ').lower()
if resposta == 'sim':
    respostas_positivas = respostas_positivas + 1

# Pergunta 04
resposta = input('Devia para a vítima? (sim/nao): ').lower()
if resposta == 'sim':
    respostas_positivas = respostas_positivas + 1

# Pergunta 05
resposta = input('Já trabalhou com a vítima? (sim/nao): ').lower()
if resposta == 'sim':
    respostas_positivas = respostas_positivas + 1

if respostas_positivas == 2:
    print('Suspeito!')
elif respostas_positivas == 3 or respostas_positivas == 4:
    print('Cúmplice!')
elif respostas_positivas == 5:
    print('Assasino!')
else:
    print('Inocente!')

print(f'Total de respostas positivas: {respostas_positivas}')