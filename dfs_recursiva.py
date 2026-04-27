grafo = {
    0: [1, 2, 3],
    1: [0, 4, 5],
    2: [0, 5, 6],
    3: [0, 6, 7],
    4: [1, 8],
    5: [1, 2, 9],
    6: [2, 3, 9, 10],
    7: [3, 10],
    8: [4, 11],
    9: [5, 6, 11, 12],
    10: [6, 7, 12, 13],
    11: [8, 9, 14],
    12: [9, 10, 14],
    13: [10, 14],
    14: [11, 12, 13],
}

def dfs(atual, destino, visitados, caminho):
    visitados.add(atual)

    caminho.append(atual)


    if atual == destino:
        return True

    for vizinho in grafo[atual]:
        if vizinho not in visitados:
            # recursao
            if dfs(vizinho, destino, visitados, caminho):
                return True


    caminho.pop()
    return False

# main
origem = 0
destino = 14

visitados = set()
caminho = []

if dfs(origem, destino, visitados, caminho):
    print("Caminho:", " -> ".join(map(str, caminho)))
    print("Distância:", len(caminho) - 1)
else:
    print("SEM CAMINHO")