#Pedir ao usuário que digite dois números

num1 = float(input('Digite o primeiro número: ')) #float
num2 = float(input('Digite o segundo número: ')) #float

#Realizar os calculos matematicos

soma = num1 + num2
subtracao = num1 - num2
multiplicacao = num1 * num2 
exponenciacao = num1 ** num2
divisao = num1 / num2   

#Exibir os resultados

print(f'A soma de {num1} e {num2} é: {soma:.2f}')
print(f'A subtração de {num1} e {num2} é: {subtracao:.2f}')
print(f'A multiplicação de {num1} e {num2} é: {multiplicacao:.2f}')
print(f'A exponenciação de {num1} e {num2} é: {exponenciacao:.2f}')
print(f'A divisão de {num1} e {num2} é: {divisao:.2f}')

