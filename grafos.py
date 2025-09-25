import networkx as nx
import pandas as pd
import numpy as np
from community import community_louvain
import matplotlib.pyplot as plt
# Crear grafo con 4 comunidades bien diferenciadas
def crear_grafo_4_comunidades():
    G = nx.Graph()
    
    # Comunidad 1 (nodos 0-9)
    for i in range(10):
        for j in range(i+1, 10):
            if np.random.random() < 0.8:
                G.add_edge(i, j)
    
    # Comunidad 2 (nodos 10-19)
    for i in range(10, 20):
        for j in range(i+1, 20):
            if np.random.random() < 0.8:
                G.add_edge(i, j)
    
    # Comunidad 3 (nodos 20-29)
    for i in range(20, 30):
        for j in range(i+1, 30):
            if np.random.random() < 0.8:
                G.add_edge(i, j)
    
    # Comunidad 4 (nodos 30-39)
    for i in range(30, 40):
        for j in range(i+1, 40):
            if np.random.random() < 0.8:
                G.add_edge(i, j)
    
    # Pocas conexiones entre comunidades
    for _ in range(12):
        com1 = np.random.randint(0, 4)
        com2 = np.random.randint(0, 4)
        while com2 == com1:
            com2 = np.random.randint(0, 4)
        
        node1 = np.random.randint(com1*10, com1*10+10)
        node2 = np.random.randint(com2*10, com2*10+10)
        G.add_edge(node1, node2)
    
    return G

# Crear grafo
grafo = crear_grafo_4_comunidades()

# Detectar comunidades con Louvain
partition = community_louvain.best_partition(grafo)

# Calcular posiciones para los nodos
pos = nx.spring_layout(grafo, seed=42)

# Crear DataFrame para nodos
nodos_data = []
for node in grafo.nodes():
    nodos_data.append({
        'id': node,
        'tipo': 'nodo',
        'comunidad': partition[node],
        'x': pos[node][0],
        'y': pos[node][1],
        'source': None,
        'target': None
    })

# Crear DataFrame para aristas
aristas_data = []
for edge in grafo.edges():
    aristas_data.append({
        'id': f"{edge[0]}-{edge[1]}",
        'tipo': 'arista',
        'comunidad': None,
        'x': None,
        'y': None,
        'source': edge[0],
        'target': edge[1]
    })

# Combinar en un solo DataFrame
df_completo = pd.DataFrame(nodos_data + aristas_data)

# Guardar como CSV para Power BI
df_completo.to_excel(r'./resultados/grafo_comunidades.xlsx')

# Mostrar información
print(f"DataFrame creado con {len(df_completo)} registros")
print(f"Nodos: {len(nodos_data)}, Aristas: {len(aristas_data)}")
print(f"Comunidades detectadas: {max(partition.values()) + 1}")
print("\nPrimeras filas del DataFrame:")
print(df_completo.head(10))

# Mostrar estructura del DataFrame
print("\nEstructura del DataFrame:")
print(df_completo)


# Visualización
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

# Dibujar grafo sin comunidades
pos1 = nx.spring_layout(grafo, seed=42)
nx.draw_networkx_nodes(grafo, pos1,  ax=ax1)
nx.draw_networkx_edges(grafo, pos1, alpha=0.5, ax=ax1)
nx.draw_networkx_labels(grafo, pos1, ax=ax1)



# Dibujar grafo con comunidades
nx.draw_networkx_nodes(grafo, pos1, 
                       node_color=list(partition.values()),
                       cmap=plt.cm.Set3, ax=ax2)
nx.draw_networkx_edges(grafo, pos1, alpha=0.5, ax=ax2)
nx.draw_networkx_labels(grafo, pos1, ax=ax2)
plt.show()