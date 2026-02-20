def sortowanie_przez_wstawianie(lista):
    for i in range(1, len(lista)):
        pom = lista[i]
        j = i - 1
        while j >= 0 and lista[j] > pom:
            lista[j + 1] = lista[j]
            j -= 1
        lista[j + 1] = pom
    return lista



n = int(input("Podaj wielkość zbioru: "))
lista = []
for i in range(n):
    lista.append(int(input()))


sortowanie_przez_wstawianie(lista)

print(*lista)