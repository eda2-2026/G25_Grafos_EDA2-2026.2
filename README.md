# G25_Grafos_EDA2-2026.2

## Visualizador de Caminhos em Labirinto com Pygame e BFS

## Integrantes

| Matrícula | Nome |
| :--- | :--- |
| 232025730 | Edson Pereira |
| 232002664 | Giovanni Ferreira |

---

## Vídeo de Apresentação

[Vídeo do código explicado e rodando](https://youtu.be/7vU7opDfm0g)

---

## Sobre o Projeto

O objetivo do projeto é representar visualmente um labirinto em grade utilizando **Pygame**, modelar seus caminhos válidos como um **grafo não direcionado (lista de adjacências)** e aplicar o algoritmo de **Busca em Largura (BFS — *Breadth-First Search*)** para encontrar e exibir o menor caminho entre o ponto de saída (`S`) e a chegada (`C`).

O sistema também permite a movimentação interativa de um agente pelo cenário com detecção de colisão nas paredes.

### Principais Funcionalidades:
1. **Renderização do Labirinto em Grade**: Converte uma matriz de caracteres (`#`, `.`, `S`, `C`) em blocos gráficos (`pygame.Rect`) na janela.
2. **Controle e Colisão**: Permite mover o jogador pelas teclas direcionais com verificação independente nos eixos X e Y para impedir atravessar paredes.
3. **Modelagem em Grafo**: Constrói dinamicamente uma lista de adjacências (`dict`) conectando blocos vizinhos na horizontal e na vertical.
4. **Busca em Largura (BFS)**: Percorre o grafo a partir da saída (`S`) para determinar a menor rota até a chegada (`C`).

---

## Como Executar o Projeto

### Pré-requisitos
- Python 3.8+ instalado (compatível com Python 3.14 via `pygame-ce`)
- Gerenciador de pacotes `pip`

### 1. Clonar o repositório
```bash
git clone [https://github.com/eda2-2026/G25_Grafos_EDA2-2026.2.git]
cd G25_Grafos_EDA2-2026.2