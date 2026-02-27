
saldo = 1000
retirar = 0
depositar = 0

def RetirarOperacion(x,y):
    print(x-y)

def DepositarOperacion(x,y):
    print(x+y)
    
print("------------------------------------")
print("| Bienvenido - Simulador de Cajero  |")
print("------------------------------------")
print("|   elija la operacion a realizar   |")
print("------------------------------------")

try:
    operacion = int(input("""| Que operacion desea realizar:     |
        1 → Consultar saldo
        2 → Retirar dinero
        3 → Depositar dinero 
        Entrada →  """))
    print("------------------------------------")

    if(operacion == 1):
        print("| Este es el saldo inicial:        |")
        print("------------------------------------")
        print (saldo)
        print("------------------------------------")
    if (operacion == 2): 
        while retirar <= 0:
            retirar = int(input("""| Escriba el monto a retirar:       |
                """))
            if(retirar <=  saldo):
                print("| Su retiro ha sido exitoso!        |")
                print("| Saldo del cajero:                 |")
                RetirarOperacion(saldo, retirar)
            else :
                print("|   Fondos insuficientes!           |")
                print("------------------------------------")
    if operacion == 3:
        while depositar <= 0:
            depositar = int(input("""  Escriba el monto a Depositar:   
                """))
            print("------------------------------------")
            DepositarOperacion(depositar, saldo)
            print("------------------------------------")
 
except :
    print("Opcion Invalida")

finally: 
    print("Gracias por usar el cajero automático")
