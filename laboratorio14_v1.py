# projeto 14 - laboratorio de ordenacao e busca
# versao 1 - algoritmos basicos
# grupo: preencher
# integrantes: preencher

K = 37

def bubble_sort(lista):
    v = lista[:]
    for i in range(len(v) - 1):
        for j in range(len(v) - 1 - i):
            if v[j] > v[j + 1]:
                v[j], v[j + 1] = v[j + 1], v[j]
    return v

def selection_sort(lista):
    v = lista[:]
    for i in range(len(v) - 1):
        menor = i
        for j in range(i + 1, len(v)):
            if v[j] < v[menor]:
                menor = j
        if menor != i:
            v[i], v[menor] = v[menor], v[i]
    return v

def insertion_sort(lista):
    v = lista[:]
    for i in range(1, len(v)):
        atual = v[i]
        j = i - 1
        while j >= 0 and v[j] > atual:
            v[j + 1] = v[j]
            j -= 1
        v[j + 1] = atual
    return v

def main():
    lista = [8, 3, 5, 1, 9, 2, 7, 4]
    print('lista original:', lista)
    print('bubble sort:', bubble_sort(lista))
    print('selection sort:', selection_sort(lista))
    print('insertion sort:', insertion_sort(lista))

if __name__ == '__main__':
    main()
