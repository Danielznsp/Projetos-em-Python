numero = int(input('Digite um numero inteiro '))

if numero > 0:
    print(f'Seu número é positivo')
elif numero < 0 :
    numero = numero * -1
    print(f'Seu número é {numero}')
else:
    print('Seu número é 0')
