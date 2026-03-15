frutas = ['Maçã', 'Banana', 'Manga', 'Uva', 'Morango', 'Abacaxi']

# remove = input('Digite o nome da fruta que deseja remover: ')
# if remove in frutas:
#    frutas.remove(remove)
#    print(f'{remove} foi removida da lista.')

frutas.remove('Banana')

del frutas[-1]

print(frutas)

