# Calculadora simples com menu de opções
# Exercício de prática - Estruturas de repetição (while)


opcao = -1

while opcao != 0:
    print("\n=== CALCULADORA ===")
    print("1: Soma")
    print("2: Subtração")
    print("3: Multiplicação")
    print("4: Divisão")
    print("0: Sair")

    opcao = int(input("\nEscolha uma opção: "))

    if opcao == 0:
        print("Encerrando a calculadora. Até mais!")

    elif opcao == 1:
        a = float(input("Digite o primeiro número: "))
        b = float(input("Digite o segundo número: "))
        print(f"Resultado: {a + b}")

    elif opcao == 2:
        a = float(input("Digite o primeiro número: "))
        b = float(input("Digite o segundo número: "))
        print(f"Resultado: {a - b}")

    elif opcao == 3:
        a = float(input("Digite o primeiro número: "))
        b = float(input("Digite o segundo número: "))
        print(f"Resultado: {a * b}")

    elif opcao == 4:
        a = float(input("Digite o primeiro número: "))
        b = float(input("Digite o segundo número: "))
        if b == 0:
            print("Erro: divisão por zero não é permitida!")
        else:
            print(f"Resultado: {a / b}")

    else:
        print("Opção inválida! Digite um número entre 0 e 4.")