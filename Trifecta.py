pedido_número = input("ingrese un número entero distinto a cero: ")
número= int(pedido_número)
while número != 0:
    palabra= input("ingrese palabra o frase: ")
    caracteres= len(palabra)
    print (caracteres)
    caracteres_número = int(caracteres)
    factorial=1
    for i in range (1, caracteres_número+1):
        factorial=factorial*i
    print(factorial) 
    if factorial % 2 == 0:
        print ("número par")
    else:
        print ("número impar")
    pedido_número = input("ingrese un número entero distinto a cero: ")