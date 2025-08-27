# Busca de Custo Uniforme
# Irá encontrar o caminho mais curto


import heapq # Fila de prioridade
import matplotlib.pyplot as plt
import networkx as nx


# Dicionário
caminhos_grafo = {
    'Goiânia': {'Anápolis': 55, 'Brasília': 210, 'Uberlândia': 325, 'Cuiabá': 900},
    'Anápolis': {'Goiânia': 55, 'Brasília': 150, 'Palmas': 780},
    'Brasília': {'Goiânia': 210, 'Anápolis': 150, 'Montes Claros': 440, 'Belo Horizonte': 740},
    'Uberlândia': {'Goiânia': 325, 'Belo Horizonte': 540, 'São Paulo': 590, 'Catalão': 120},
    'Catalão': {'Uberlândia': 120},
    'São Paulo': {'Uberlândia': 590, 'Rio de Janeiro': 430, 'Campo Grande': 1000},
    'Rio de Janeiro': {'São Paulo': 430, 'Belo Horizonte': 440},
    'Belo Horizonte': {'Brasília': 740, 'Uberlândia': 540, 'Rio de Janeiro': 440, 'Montes Claros': 420},
    'Montes Claros': {'Brasília': 440, 'Belo Horizonte': 420},
    'Campo Grande': {'São Paulo': 1000, 'Cuiabá': 710},
    'Cuiabá': {'Goiânia': 900, 'Campo Grande': 710},
    'Palmas': {'Anápolis': 780}
}

# Uniform Cost Search (UCS)
def ucs(grafo, inicio, final):
    fila = [(0, inicio, [])]
    visitados = set()

    while fila:
        custo, vertice, caminho_ucs = heapq.heappop(fila)
        
        if vertice == final:
            return caminho_ucs + [vertice], custo
        
        if vertice not in visitados:
            visitados.add(vertice)

            for vizinho, custo_front in grafo[vertice].items():
                heapq.heappush(fila, (custo + custo_front, vizinho, caminho_ucs + [vertice]))

    return None


caminho_ucs, custo_total_ucs = ucs(caminhos_grafo, 'Brasília', 'São Paulo')

if caminho_ucs is not None:
    caminho_formatado = " -> ".join(caminho_ucs)
    print(f'O caminho mais curto é {caminho_formatado}.\nO caminho tem um custo de {custo_total_ucs} km.')
else:
    print(f'Não foi possível encontrar um caminho entre o início e o final.')



# Geração do Gráfico 

# Cria a tela (Figure) e a área de desenho (Axes) de uma vez só.
fig, ax = plt.subplots(figsize=(15, 10))

# Cria um grafo vazio
G = nx.Graph()

# Adiciona as arestas e seus pesos a partir do dicionário
for cidade, vizinho in caminhos_grafo.items():
    for vizinho, distancia in vizinho.items():
        G.add_edge(cidade, vizinho, weight=distancia)

pos = nx.spring_layout(G, seed=42, k=0.8)

# Desenha as arestas antes com uma cor padrão
nx.draw(
    G,
    pos,
    ax=ax,
    with_labels=True,
    node_color='cyan',
    node_size=3000,
    edge_color='grey',
    font_size=10,
    font_weight='bold',
    font_color ='black'
)


# Adiciona os pesos nas arestas
edge_labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(
    G,
    pos,
    edge_labels=edge_labels,
    ax=ax,
    font_color='blue',
    font_size=9
)

# Destaque nas arestas
if caminho_ucs:
    arestas_do_caminho = list(zip(caminho_ucs[:-1], caminho_ucs[1:]))
    nx.draw_networkx_edges(
        G,
        pos,
        edgelist=arestas_do_caminho,
        ax=ax,
        edge_color='green',
        width=3
    )



# Define o título
ax.set_title("Visualização do Grafo", fontsize=16)

# Mostra o resultado final
plt.show()


