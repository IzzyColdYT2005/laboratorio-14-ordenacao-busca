# projeto 14 - laboratorio de ordenacao e busca
# versao 2 - contadores e buscas
# grupo: preencher
# integrantes: preencher

K = 37

def bubble_sort(lista):
    v = lista[:]
    comp = trocas = 0
    for i in range(len(v) - 1):
        for j in range(len(v) - 1 - i):
            comp += 1
            if v[j] > v[j + 1]:
                v[j], v[j + 1] = v[j + 1], v[j]
                trocas += 1
    return v, comp, trocas

def selection_sort(lista):
    v = lista[:]
    comp = trocas = 0
    for i in range(len(v) - 1):
        menor = i
        for j in range(i + 1, len(v)):
            comp += 1
            if v[j] < v[menor]:
                menor = j
        if menor != i:
            v[i], v[menor] = v[menor], v[i]
            trocas += 1
    return v, comp, trocas

def insertion_sort(lista):
    v = lista[:]
    comp = trocas = 0
    for i in range(1, len(v)):
        atual = v[i]
        j = i - 1
        while j >= 0:
            comp += 1
            if v[j] <= atual:
                break
            v[j + 1] = v[j]
            trocas += 1
            j -= 1
        v[j + 1] = atual
    return v, comp, trocas

def busca_linear(lista, alvo):
    comp = 0
    for i, valor in enumerate(lista):
        comp += 1
        if valor == alvo:
            return i, comp
    return -1, comp

def busca_binaria(lista, alvo):
    inicio, fim = 0, len(lista) - 1
    comp = 0
    while inicio <= fim:
        meio = (inicio + fim) // 2
        comp += 1
        if lista[meio] == alvo:
            return meio, comp
        if lista[meio] < alvo:
            inicio = meio + 1
        else:
            fim = meio - 1
    return -1, comp

def main():
    lista = [8, 3, 5, 1, 9, 2, 7, 4]
    print('lista:', lista)
    for nome, algoritmo in [('bubble sort', bubble_sort), ('selection sort', selection_sort), ('insertion sort', insertion_sort)]:
        resultado, comparacoes, trocas = algoritmo(lista)
        print(f'{nome}: {resultado} | comparacoes={comparacoes} | trocas={trocas}')
    ordenada = selection_sort(lista)[0]
    alvo = int(input('valor para buscar: '))
    print('busca linear:', busca_linear(ordenada, alvo))
    print('busca binaria:', busca_binaria(ordenada, alvo))

if __name__ == '__main__':
    main()
