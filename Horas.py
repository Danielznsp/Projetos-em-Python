numero1 = int(input('Digite 2 números inteiros '))
numero2 = int(input('Digite 2 número inteiros '))

if numero1 > 24 or numero2 > 59:
    print('As horas são válidas apartir de 00:00 até as 23:59')
else:
    print(f'As horas são {numero1:02}:{numero2:02}')

