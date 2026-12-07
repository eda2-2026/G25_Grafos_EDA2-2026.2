import pygame
import networkx as nx
import matplotlib.pyplot as plt

from busca import bfs_caminho_mais_curto


def gerar_lista_adjacencias(lista):
    dicionario_adj = {}
    for i in lista:
        sublista_adjancencias = []
        for z in range(0,len(lista)):
            vizinho_horizontal = abs(i[0] -  lista[z][0]) == 100 and i[1] ==  lista[z][1]
            vizinho_vertical = abs(i[1] -  lista[z][1]) == 100 and i[0] ==  lista[z][0]
            if(vizinho_horizontal or vizinho_vertical):
                sublista_adjancencias.append(lista[z])
        dicionario_adj.setdefault(i, sublista_adjancencias)
    return dicionario_adj

def quantidade_vizinhos(no,lista_nos):
    lista_adj = gerar_lista_adjacencias(lista_nos)
    if(no in lista_adj):
        print(len(lista_adj[no]))


pygame.init()
LARGURA, ALTURA = 1000, 1000
TAMANHO_BLOCO = 100  # 1000 / 10 colunas = 100px cada bloco
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Caminho: Saída e Chegada")
relogio = pygame.time.Clock()

# mapa 10x10 (cada caractere vira um quadrado de 100x100)
mapa = [
    "##########",
    "#S..#....#",
    "###.#.##.#",
    "#...#..#.#",
    "#.####.#.#",
    "#......#.#",
    "#.######.#",
    "#........#",
    "#######.C#",
    "##########",
]

# Listas para guardar os retângulos (Rect) de cada elemento
paredes = []
saida_rect = None
chegada_rect = None
jogador = None
blocos_caminhos = [] #guarda os caminhos possíveis

# incializa a matriz uma unica vez para criar os Rects
for linha_idx, linha in enumerate(mapa):
    for col_idx, celula in enumerate(linha):
        x = col_idx * TAMANHO_BLOCO
        y = linha_idx * TAMANHO_BLOCO
        bloco = pygame.Rect(x, y, TAMANHO_BLOCO, TAMANHO_BLOCO)
        bloco_tupla_coordenada = (x, y, TAMANHO_BLOCO, TAMANHO_BLOCO)

        if celula == "#":
            paredes.append(bloco)
        elif celula == "S":
            saida_rect = bloco
            # jogador um pouco menor (60x60) centralizado na Saída
            jogador = pygame.Rect(x + 20, y + 20, 60, 60)
            blocos_caminhos.append(bloco_tupla_coordenada)
        elif celula == "C":
            chegada_rect = bloco
            blocos_caminhos.append(bloco_tupla_coordenada)
        elif celula == ".":
            blocos_caminhos.append(bloco_tupla_coordenada)    

velocidade = 6
venceu = False

lista_adj = gerar_lista_adjacencias(blocos_caminhos)
inicio = (saida_rect.x, saida_rect.y, TAMANHO_BLOCO, TAMANHO_BLOCO)
fim = (chegada_rect.x, chegada_rect.y, TAMANHO_BLOCO, TAMANHO_BLOCO)
caminho_curto = bfs_caminho_mais_curto(lista_adj, inicio, fim)

COR_CAMINHO = (176, 86, 214)
INTERVALO_PINTURA_MS = 220
celulas_pintadas = 0
instante_ultima_pintura = pygame.time.get_ticks()


rodando = True
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    if not venceu:
        teclas = pygame.key.get_pressed()
        
        # Movimento horizontal e colisão com Paredes
        dx = 0
        if teclas[pygame.K_LEFT]:  dx = -velocidade
        if teclas[pygame.K_RIGHT]: dx = velocidade
        jogador.x += dx
        for parede in paredes:
            if jogador.colliderect(parede):
                if dx > 0: jogador.right = parede.left
                if dx < 0: jogador.left = parede.right

        # Movimento vertical e colisão com Paredes
        dy = 0
        if teclas[pygame.K_UP]:   dy = -velocidade
        if teclas[pygame.K_DOWN]: dy = velocidade
        jogador.y += dy
        for parede in paredes:
            if jogador.colliderect(parede):
                if dy > 0: jogador.bottom = parede.top
                if dy < 0: jogador.top = parede.bottom
        
        
        
        
        # Verifica se encostou na Chegada
        if jogador.colliderect(chegada_rect):
            venceu = True

    agora = pygame.time.get_ticks()
    if celulas_pintadas < len(caminho_curto) and agora - instante_ultima_pintura >= INTERVALO_PINTURA_MS:
        celulas_pintadas += 1
        instante_ultima_pintura = agora

    # --- DESENHO ---
    tela.fill((230, 230, 235))  # Cor do caminho livre (chão claro)

    for celula in caminho_curto[:celulas_pintadas]:
        pygame.draw.rect(tela, COR_CAMINHO, celula)

    # 1. Desenha Saída (Verde) e Chegada (Dourado/Vermelho)
    pygame.draw.rect(tela, (80, 200, 120), saida_rect)
    pygame.draw.rect(tela, (240, 180, 40), chegada_rect)

    # 2. Desenha todas as paredes (Cinza escuro)
    for parede in paredes:
        pygame.draw.rect(tela, (40, 44, 52), parede)

    # 3. Desenha o Jogador (Azul)
    pygame.draw.rect(tela, (65, 130, 230), jogador)

    pygame.display.flip()
    relogio.tick(60)

pygame.quit()