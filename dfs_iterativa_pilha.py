grafo = {
    0: [1, 2],
    1: [0, 3, 4],
    2: [0, 4, 5],
    3: [1, 6],
    4: [1, 2, 7, 8],
    5: [2, 8, 9],
    6: [3, 10],
    7: [4, 10, 11],
    8: [4, 5, 11, 12],
    9: [5, 12],
    10: [6, 7, 13],
    11: [7, 8, 13, 14],
    12: [8, 9, 14, 15],
    13: [10, 11, 16],
    14: [11, 12, 16, 17],
    15: [12, 17],
    16: [13, 14, 17],
    17: [14, 15, 16],
}

origem = 3
destino = 15
pilha = [origem]
visitados = {origem}

predecessor = {origem: None}

while pilha:
    atual = pilha.pop()

    if atual == destino:
        break

    for vizinho in grafo[atual]:
        if vizinho not in visitados:

            visitados.add(vizinho)
            predecessor[vizinho] = atual
            pilha.append(vizinho)

if destino not in predecessor:
    print("SEM CAMINHO")
else:
    caminho = []
    atual = destino

    while atual is not None:
        caminho.append(atual)
        atual = predecessor[atual]

    caminho.reverse()

    print("Caminho:", " -> ".join(map(str, caminho)))
    print("Distância:", len(caminho) - 1)