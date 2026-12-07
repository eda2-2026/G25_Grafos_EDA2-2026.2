from collections import deque


def bfs_caminho_mais_curto(lista_adj, inicio, fim):
    # A fila visita os nós em camadas: o primeiro caminho até o fim é o mais curto.
    if inicio not in lista_adj or fim not in lista_adj:
        return []

    fila = deque([inicio])
    visitados = {inicio}
    anterior = {inicio: None}

    while fila:
        atual = fila.popleft()
        if atual == fim:
            break
        for vizinho in lista_adj[atual]:
            if vizinho not in visitados:
                visitados.add(vizinho)
                anterior[vizinho] = atual
                fila.append(vizinho)

    if fim not in anterior:
        return []

    caminho = []
    no = fim
    while no is not None:
        caminho.append(no)
        no = anterior[no]
    caminho.reverse()
    return caminho
