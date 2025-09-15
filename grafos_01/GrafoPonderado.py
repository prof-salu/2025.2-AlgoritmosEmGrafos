class GrafoPonderado:
    def __init__(self, direcionado=False):
        self.adjacencias = {}
        self.direcionado = direcionado

    def adicionarVertice(self, vertice):
        if vertice not in self.adjacencias:
            self.adjacencias[vertice] = []

    def adicionarAresta(self, v1, v2, peso):
        self.adicionarVertice(v1)
        self.adicionarVertice(v2)
        #direcionado
        #{v1 : [(v2, 5), (v3, 3), ...]}
        #nao direcionado
        #{v1 : [v2, v3],
        # v2 : [v1, ...]}
        self.adjacencias[v1].append((v2, peso))
        #se nao for direcionado adiciona a aresta v2 ->v1
        if not self.direcionado:
            self.adjacencias[v2].append((v1, peso))

    def removerVertice(self, vertice):
        if vertice in self.adjacencias:
            for vizinhos in self.adjacencias.values():
                if vertice in vizinhos:
                    vizinhos.remove(vertice)
            del self.adjacencias[vertice]

    def removerAresta(self, v1, v2):
        #remocao para grafos direcionados
        if v1 in self.adjacencias and v2 in self.adjacencias[v1]:
            self.adjacencias[v1].remove(v2)
        # remocao para grafos NÃO direcionados
        if not self.direcionado and v2 in self.adjacencias and v1 in self.adjacencias[v2]:
            self.adjacencias[v2].remove(v1)

    def existe_aresta(self, v1, v2):
        return v1 in self.adjacencias and v2 in self.adjacencias[v1]

    def listar_vizinhos(self, vertice):
        if vertice in self.adjacencias:
            return self.adjacencias[vertice]
        else:
            return None