nota01 = float(input('Digite a primeira nota: '))
nota02 = float(input('Digite a segunda nota: '))

media = (nota01 + nota02) / 2

if media == 10:
    print('Aluno aprovado com sucesso!')
elif media >= 7:
    print('Aluno aprovado!')
else:
    print('Aluno reprovado!')

print(f'O aluno obteve a média: {media:.2f}')   