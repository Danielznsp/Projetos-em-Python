numero1 = float(input('Digite um número '))
numero2 = float(input('Digite outro número '))

if numero1 > numero2:
    print(f'{numero1}')
elif numero2 > numero1:
    print(f'{numero2}')
else:
    print('Números iguais')