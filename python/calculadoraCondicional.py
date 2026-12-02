print("=======================")
print("     Mi Calculadora    ")
print("=======================")

while True:
 print("")
 print("¿Qué operación deseas realizar?")
 print("1. Multiplicación")
 print("2. División")
 print("3. Salir")
 print("--------------------------------")

 opcion = input("Elige una opción: ")

if opcion == "1":
    num1 = input("Ingresa el primer número: ")
    num1 = int(num1)
    num2 = input("Ingresa el segundo número: ")
    num2 = int(num2)
    print("El resultado de la multiplicación es :",num1 * num2)

elif opcion == "2":
    num1 = input("Ingresa el primer número: ")
    num1 = int(num1)
    num2 = input("Ingresa el segundo número: ")
    num2 = int(num2)
    print("El resultado de la división es :",num1/num2)

elif opcion == "3":
    print("gracias por usar la calculadora")
    break
else:

    print("Opción incorreta.Intentalo de nuevo")

    print("====================================")
    print("    HASTA PRONTO")
    print("====================================")