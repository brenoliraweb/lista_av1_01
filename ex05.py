num01 = float(input('Digite o primeiro número: '))
num02 = float(input('Digite o segundo número: '))
num03 = float(input('Digite o terceiro número: '))

if num01 > num02 and num01 > num03:
    print(f'O maior número é o primeiro: {num01}')
elif num02 > num01 and num02 > num03:
    print(f'O maior número é o segundo: {num02}')
else:
    print(f'O maior número é o terceiro: {num03}')