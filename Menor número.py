num1 = float(input('Digite o primeiro número '))
num2 = float(input('Digite o segundo número '))
num3 = float(input('Digite o segundo número '))

if num1 < num2 and num3:
    print(f'{num1}')
elif num2 < num1 and num3:
    print(f'{num2}')
elif num3 < num1 and num2:
    print(f'{num3}')
else:
    print('São números iguais')