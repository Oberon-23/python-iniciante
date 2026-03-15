#Criar um loop que imprima os númerosde 1 a 10, mas pare de imprimir assim que chegar a 5 usando o comando "break".
#Em seguida, crie um loop que imprima os números de 1 a 10, mas pule o número 5 usando o comando "continue".

# i = 1

# while i <=10:
#     print(i)
#     if i == 5:
#         break
#     i += 1

# ============================

#     i = 1

    # while i <=10:
    #     i+=1
    #     if i == 5:
    #         continue
    #     print(i)

# ==========================

# print('Loop com break:')
# for numero in range(1, 11):
#     if numero > 5:
#         break
#     print(numero)

print('Loop com continue:')
for numero in range(1, 11):
    if numero == 5:
        continue
    print(numero)



