'''
No BFS, utilizamos uma fila para visitar os vizinhos.

No Dijkstra, utilizamos um dicionário de distâncias e uma lista de cidades 
visitadas para escolher sempre a menor distância acumulada.
'''
from pathlib import Path


class Nodo:
    def __init__(self, cidade):
        self.cidade = cidade
        self.vizinhos = []

    def adicionar_vizinho(self, nodo, distancia):
        self.vizinhos.append((nodo, distancia))

class Grafo:
    def __init__(self):
        self.nodos = {}

    def adicionar_cidade(self, cidade):
        if cidade not in self.nodos:
            self.nodos[cidade] = Nodo(cidade)

    def conectar(self, origem, destino, distancia):
        self.adicionar_cidade(origem)
        self.adicionar_cidade(destino)
        self.nodos[origem].adicionar_vizinho(self.nodos[destino], distancia)
        self.nodos[destino].adicionar_vizinho(self.nodos[origem], distancia)

    def dijkstra(self, origem, destino):

        # validar se as cidades existem no grafo
        if origem not in self.nodos or destino not in self.nodos:
            return float("inf"), []
        
        distancias = {}
        anteriores = {}
        visitados = []

        # Inicializa as distâncias
        for cidade in self.nodos:
            distancias[cidade] = float('inf')
            anteriores[cidade] = None

        distancias[origem] = 0

        # Enquanto existirem cidades para visitar
        while len(visitados) < len(self.nodos):

            atual = None
            menor_distancia = float('inf')

            # Procura a cidade não visitada mais próxima
            for cidade in self.nodos:
                if cidade not in visitados and distancias[cidade] < menor_distancia:
                    menor_distancia = distancias[cidade]
                    atual = cidade

            # Não existem mais caminhos possíveis
            if atual is None or menor_distancia == float("inf"):
                break

            visitados.append(atual)

            # Chegou ao destino
            if atual == destino:
                break

            # Analisa os vizinhos da cidade atual
            for vizinho, distancia in self.nodos[atual].vizinhos:

                if vizinho.cidade not in visitados:
                    nova_distancia = distancias[atual] + distancia

                    # Atualiza a distância se for menor
                    if nova_distancia < distancias[vizinho.cidade]:
                        distancias[vizinho.cidade] = nova_distancia
                        anteriores[vizinho.cidade] = atual

        if distancias[destino] == float("inf"):
                    return float("inf"), []

        # Monta o caminho de trás para frente
        caminho = []
        atual = destino

        while atual is not None:
                caminho.insert(0, atual)
                atual = anteriores[atual]
        
        return distancias[destino], caminho

def carregar_grafo(nome_arquivo):
    grafo = Grafo()

    with open(nome_arquivo, "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            linha = linha.strip()
            if not linha:
                continue

            partes = linha.split(";")
            if len(partes) == 3:
                origem = partes[0].strip()
                destino = partes[1].strip()
                try:
                    distancia = float(partes[2].strip())
                except ValueError:
                    continue

                grafo.conectar(origem, destino, distancia)

    return grafo

def formatar_distancia(distancia):
    return int(distancia) if float(distancia).is_integer() else distancia


if __name__ == "__main__":
    BASE_DIR = Path(__file__).resolve().parent
    grafo = carregar_grafo(BASE_DIR / "rotas.txt")

    origem = input("Digite a cidade de origem: ").strip()
    destino = input("Digite a cidade de destino: ").strip()

    distancia, caminho = grafo.dijkstra(origem, destino)

    print("\n--- SISTEMA DE ROTAS ACME-LTDA ---")

    if caminho:
        print(f"Distância Percorrida: {formatar_distancia(distancia)} km\n")
        print("Caminho:")
        print(f"  {caminho[0]}")
        for cidade in caminho[1:]:
            print(f"- {cidade}")
    else:
        print("Não existe caminho entre essas cidades.")