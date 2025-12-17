def operarNumeros():
    try:
        a = int(input('1º Número: '))
        b = int(input('2º Número: '))
        op = input('Digite a operação (+, -, *, /): ')
        match op:
            case '+':
                resultado = a + b
            case '-':
                resultado = a - b
            case '*':
                resultado = a * b
            case '/':
                resultado = a / b
            case _:
                print('opção inválida!')

    except ZeroDivisionError:
        print('Erro: Divisão por zero!')
    else:
        print(f'Resultado: {resultado:.2f}')
    finally:
        print('Operação Finalizada')
operarNumeros()

