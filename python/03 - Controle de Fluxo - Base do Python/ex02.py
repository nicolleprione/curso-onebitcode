numero = int(input('Digite um número entre 1 e 10: '))

print('-- TABUADA --')
for contador in range(1, 11):
    print(f'{numero} x {contador} = {numero*contador}')