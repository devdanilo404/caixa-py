from time import sleep
conta = input('Digite o nome do cliente: ').strip().upper()
print(f'olá {conta}')
saldo = 0.0
saques = []
while True:
 print(''' serviços:
    [1] sacar
    [2] depositar
    [3] saldo
    [4] fechar
    [5] historico
    ''')
 serv = input('serviço: ').strip()

 if serv == '4': break
 elif serv == '1':
    try:
        sacar = float(input('valor: '))
    except ValueError:
             print('digite apenas números')
             continue

    if sacar <= 0 :
        print('valor invalido')
    elif sacar > saldo:
        print('saldo insuficiente')
    else:
            saldo = saldo - sacar
            saques.append(sacar)
            print(f'voce sacou: R${sacar:.2f}')
 elif serv == '2':
    try:
         depositar = float(input('valor: '))
    except ValueError:
         print('digite apenas números')
         continue
    if depositar <= 0 :
        print('valor invalido')
    else:
      saldo = saldo + depositar
      print(f'voce depositou: R$ {depositar:.2f}')
 elif serv == '3':
     print(f' saldo: {saldo}')
 elif serv == '5':
    if not saques:
        print('nenhum saque ainda')
    else:
        for valor in saques:
            print(f'R$ {valor:.2f}')
 else:
    print('digite uma opcao valida')
sleep(5)
