def calculadora():
    print('===CALCULADORA SIMPLES===')
    print('Opções disponiveis: + - * /')

    num1 = float(input('Digite um número: '))
    num2 = float(input('Digite um número: '))
    operador = input('Digite o operador (+  -  * / ) ')
    
    if operador == '+':
        resultado = num1 + num2
    elif operador == '-':
        resultado = num1 - num2
    elif operador == '*':
        resultado = num1 * num2
    elif operador == '/':
        if num2 != 0 :
            resultado = num1 / num2
        else:
            return "ERROR: divisão por zero"
    else:
        return "Operação Inválida"
    return f"Resultado {resultado}"

print(calculadora())