#Crie uma lista de frutas que inclui "maçã" três ezes e outras frutas de sua escolha. Use um loop for para contar quantas vezes "maçâ" aparece na lista e imprima o resultado. 

frutas = ["maçã", "banana", "laranja", "maçã", "uva", "maçã"]
contador = 0
for fruta in frutas:
    if fruta == "maçã":
        contador += 1
print("A palavra 'maçã' aparece", contador, "vezes na lista.")
