# projeto 14 - laboratorio de ordenacao e busca
# grupo: preencher
# integrantes: preencher
# matriculas: preencher
# valor de k: 37 (confirmar com o grupo)

import random

K = 37
TAMANHOS = (10, 100, 500)


def ler_inteiro(mensagem, minimo, maximo):
    """recebe um inteiro dentro do intervalo permitido"""
    while True:
        try:
            valor = int(input(mensagem))
            if minimo <= valor <= maximo:
                return valor
        except ValueError:
            pass
        print(f"entrada invalida, digite um inteiro entre {minimo} e {maximo}")


def ler_matricula(i):
    """recebe a matricula e retorna seus dois ultimos digitos"""
    while True:
        matricula = input(f"matricula do integrante {i} (somente digitos): ").strip()
        if matricula.isdigit() and len(matricula) >= 2:
            return int(matricula[-2:])
        print("entrada invalida, use apenas digitos e informe pelo menos dois")


def montar_lista_inicial():
    """monta a lista com matriculas e dias de nascimento do grupo"""
    matriculas = [ler_matricula(i) for i in range(1, 5)]
    dias = [ler_inteiro(f"dia de nascimento do integrante {i} (1 a 31): ", 1, 31)
            for i in range(1, 5)]
    lista = matriculas + dias
    print(f"lista inicial: {lista}")
    return lista



def bubble_sort(lista, mostrar_passagens=False):
    """ordena por bolha e retorna lista, comparacoes e trocas"""
    # [ia] controle das passagens e contagem para conferir o teste de mesa
    v = lista[:]
    comp = trocas = 0
    n = len(v)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            comp += 1
            if v[j] > v[j + 1]:
                v[j], v[j + 1] = v[j + 1], v[j]
                trocas += 1
        if mostrar_passagens:
            print(f"  passagem {i + 1}: {v}")
    return v, comp, trocas



def selection_sort(lista):
    """ordena por selecao e retorna lista, comparacoes e trocas"""
    v = lista[:]
    comp = trocas = 0
    n = len(v)
    for i in range(n - 1):
        menor = i
        for j in range(i + 1, n):
            comp += 1
            if v[j] < v[menor]:
                menor = j
        if menor != i:
            v[i], v[menor] = v[menor], v[i]
            trocas += 1
    return v, comp, trocas



def insertion_sort(lista):
    """ordena por insercao e conta deslocamentos como trocas"""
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



ALGORITMOS = {
    "Bubble Sort": bubble_sort,
    "Selection Sort": selection_sort,
    "Insertion Sort": insertion_sort
}



def esta_ordenada(lista):
    """verifica se os elementos estao em ordem crescente"""
    for i in range(len(lista) - 1):
        if lista[i] > lista[i + 1]:
            return False
    return True



def gerar_casos(tamanho):
    """cria casos aleatorio, ordenado e inverso sem sort ou sorted"""
    aleatoria = [random.randint(0, 999) for _ in range(tamanho)]
    ordenada = selection_sort(aleatoria)[0]
    inversa = ordenada[::-1]
    return {"Aleatoria": aleatoria, "Ordenada": ordenada, "Inversa": inversa}



def tabela_comparativa():
    """executa os algoritmos em tres tamanhos e mostra uma tabela"""
    random.seed(K)
    formato = "{:<15}{:>9}  {:<11}{:>14}{:>10}  {:<8}"
    print(formato.format("algoritmo", "tamanho", "caso", "comparacoes", "trocas", "correto"))
    print("-" * 71)
    for tamanho in TAMANHOS:
        for caso, lista in gerar_casos(tamanho).items():
            for nome, algoritmo in ALGORITMOS.items():
                resultado, comp, trocas = algoritmo(lista)
                correto = "sim" if esta_ordenada(resultado) else "nao"
                print(formato.format(nome, tamanho, caso, comp, trocas, correto))



def ordenar_lista_inicial(lista):
    """mostra passagens do bubble e resultados dos tres algoritmos"""
    print(f"\nlista inicial: {lista}")
    print("passagens do bubble sort:")
    bubble_sort(lista, mostrar_passagens=True)
    for nome, algoritmo in ALGORITMOS.items():
        resultado, comp, trocas = algoritmo(lista)
        print(f"{nome:<15} comparacoes={comp:>3}  trocas={trocas:>3}  -> {resultado}")



def busca_linear(lista, alvo):
    """procura um valor percorrendo a lista e conta comparacoes"""
    comp = 0
    for i, valor in enumerate(lista):
        comp += 1
        if valor == alvo:
            return i, comp
    return -1, comp



def busca_binaria(lista, alvo):
    """procura em lista ordenada e retorna posicao e comparacoes"""
    # [ia] reduz a faixa de busca pela metade a cada comparacao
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



def buscar_na_lista(lista):
    """ordena a lista inicial e compara busca linear e binaria"""
    alvo = ler_inteiro("valor a buscar (0 a 999): ", 0, 999)
    ordenada = selection_sort(lista)[0]
    pos_lin, comp_lin = busca_linear(ordenada, alvo)
    pos_bin, comp_bin = busca_binaria(ordenada, alvo)
    print(f"lista ordenada: {ordenada}")
    print(f"busca linear:  posicao={pos_lin:>3}  comparacoes={comp_lin}")
    print(f"busca binaria: posicao={pos_bin:>3}  comparacoes={comp_bin}")



def casos_de_borda():
    """confere casos obrigatorios e exibe passou ou falhou"""
    oito = [8, 3, 5, 1, 9, 2, 7, 4]
    ordenada = [2, 5, 9, 14, 20, 33]
    casos = [
        ("lista vazia", [], []),
        ("um elemento", [7], [7]),
        ("todos iguais", [5, 5, 5], [5, 5, 5]),
        ("bubble comparacoes 8 elementos", bubble_sort(oito)[1], 28),
        ("busca binaria primeiro", busca_binaria(ordenada, 2)[0], 0),
        ("busca binaria ultimo", busca_binaria(ordenada, 33)[0], 5),
        ("busca binaria inexistente", busca_binaria(ordenada, 10)[0], -1),
        ("busca binaria lista vazia", busca_binaria([], 5)[0], -1),
    ]
    for descricao, obtido, esperado in casos:
        status = "passou" if obtido == esperado else "falhou"
        print(f"{descricao:<35} esperado={str(esperado):<18} obtido={str(obtido):<18} {status}")
    for nome, algoritmo in ALGORITMOS.items():
        for descricao, lista, esperado in casos[:3]:
            obtido = algoritmo(lista)[0]
            status = "passou" if obtido == esperado else "falhou"
            print(f"{nome} - {descricao}: {status}")



def main():
    """controla o menu ate o usuario escolher sair"""
    lista_inicial = None
    while True:
        print(f"\n=== laboratorio de ordenacao e busca (k = {K}) ===")
        print("1 - informar matriculas e dias de nascimento")
        print("2 - ordenar a lista inicial")
        print("3 - tabela comparativa (10, 100 e 500)")
        print("4 - buscar valor na lista inicial")
        print("5 - casos de borda")
        print("0 - sair")
        opcao = ler_inteiro("escolha uma opcao: ", 0, 5)
        if opcao == 0:
            print("programa encerrado")
            break
        if opcao == 1:
            lista_inicial = montar_lista_inicial()
        elif opcao == 3:
            tabela_comparativa()
        elif opcao == 5:
            casos_de_borda()
        elif lista_inicial is None:
            print("defina a lista inicial primeiro usando a opcao 1")
        elif opcao == 2:
            ordenar_lista_inicial(lista_inicial)
        else:
            buscar_na_lista(lista_inicial)


if __name__ == "__main__":
    main()
