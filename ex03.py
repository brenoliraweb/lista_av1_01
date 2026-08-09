print('Digite uma letra para saber se ela é vogal ou consoante.')

letra = input('Digite sua letra: ').lower()

# if letra == 'a' or letra == 'e' or letra == 'i' or letra == 'o' or letra == 'u':
#     print('Essa letra é uma vogal!')
# else:
#     print('Essa letra é uma consoante!')

# in = está dentro / contém esse valor nesse outro

if letra in 'aeiou':
    print('Essa letra é uma vogal!')
else:
    print('Essa letra é uma consoante!')