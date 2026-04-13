try:
    print("Operações possíveis: +, -, *, / e **.")

    valor_1 = float(input("Digite o primeiro valor: "))
    valor_2 = float(input("Digite o segundo valor: "))

    operacao = input("Digite a operação: ").strip()

    if operacao == '+':
        print(f'{valor_1} + {valor_2} = {valor_1 + valor_2}')
    elif operacao == '-':
        print(f'{valor_1} - {valor_2} = {valor_1 - valor_2}')
    elif operacao == '*':
        print(f'{valor_1} X {valor_2} = {valor_1 * valor_2}')
    elif operacao == '/':
        if valor_2 == 0:
            print("Não é possível dividir por zero")
        else:
            print(f'{valor_1} / {valor_2} = {valor_1 / valor_2}')
    elif operacao == '**':
        print(f'{valor_1} ** {valor_2} = {valor_1 ** valor_2}')
    else:
        print("Desculpe, mas não compreendi. Por favor, digite somente uma operação por vez.")

except ValueError:
    print("Entrada inválida! Por favor, digite somente números.")