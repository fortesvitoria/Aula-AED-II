'''
BFS (Breadth-First Search) encontra o menor caminho
em quantidade de passos (arestas), não de distâncias.

Dijkstra encontra o menor caminho considerando o custo
(peso) das arestas.
'''

# Representa cada cidade (nodo) dentro do grafo
class Nodo:
    def __init__(self, cidade):
        self.cidade = cidade
        self.vizinhos = [] # Nodos conectados a esta cidade

    def adicionar_vizinho(self, nodo):
        self.vizinhos.append(nodo)

class Fila:
    def __init__(self):
        self.itens = [] # Armazena os elementos da fila

    # Adiciona um elemento ao final da fila
    def enfileirar(self, item):
        self.itens.append(item)
    # Remove e retorna o primeiro elemento da fila
    def desenfileirar(self):
        if not self.esta_vazia():
            return self.itens.pop(0)
        
    def esta_vazia(self):
        return len(self.itens) == 0

# Representa o grafo e gerencia seus nodos e conexões
class Grafo:
    def __init__(self):
        self.nodos = {} # Dicionário que armazena as cidades

    # Cria um novo nodo e adiciona ao dicionário do grafo
    def adicionar_cidade(self, cidade):
        self.nodos[cidade] = Nodo(cidade)

    # Cria uma conexão entre duas cidades
    def conectar(self, origem, destino):

        # Adiciona o destino como vizinho da origem
        self.nodos[origem].adicionar_vizinho(self.nodos[destino])

        # Adiciona a origem como vizinha do destino
        # Isso torna a conexão BIDIRECIONAL (grafo não direcionado)
        self.nodos[destino].adicionar_vizinho(self.nodos[origem])

    # Implementa a Busca em Largura (Breadth-First Search)
    def bfs(self, cidade_inicial):
        visitados = []
        fila = Fila()
        fila.enfileirar(self.nodos[cidade_inicial])

        # Marca a cidade inicial como visitada
        visitados.append(cidade_inicial)

        while not fila.esta_vazia():
            
            atual = fila.desenfileirar()
            if atual.cidade not in visitados:
                print(atual.cidade)
                visitados.append(atual.cidade)
                
            for vizinho in atual.vizinhos:
                if vizinho.cidade not in visitados:
                    fila.enfileirar(vizinho)

grafo = Grafo()

grafo.adicionar_cidade("Porto Alegre")
grafo.adicionar_cidade("Canoas")
grafo.adicionar_cidade("Alvorada")
grafo.adicionar_cidade("Viamão")
grafo.adicionar_cidade("São Leopoldo")

grafo.conectar("Porto Alegre", "Viamão")
grafo.conectar("Viamão", "Alvorada")
grafo.conectar("Porto Alegre", "Canoas")
grafo.conectar("Canoas", "São Leopoldo")

grafo.bfs("Porto Alegre")

'''
Saída esperada:
        Porto Alegre
           _|_
    Viamão     Canoas
  Alvorada     São Leopoldo

Visita cada nivel antes de descer para o próximo nível, garantindo que o caminho encontrado seja o menor em termos de quantidade de passos (arestas).
'''
