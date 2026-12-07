print("Conversor de temperatura")
print("1 - Celsius para Fahrenheit")
print("2 - Fahrenheit para Celsius")

opcao = input("Escolha uma opcao: ")

if opcao == "1":
    celsius = int(input("Digite a temperatura em Celsius: "))
    fahrenheit = celsius * 9 / 5 + 32
    print(celsius, "C =", fahrenheit, "F")
elif opcao == "2":
    fahrenheit = int(input("Digite a temperatura em Fahrenheit: "))
    celsius = (fahrenheit - 32) * 5 / 9
    print(fahrenheit, "F =", celsius, "C")
else:
    print("Opcao invalida")
