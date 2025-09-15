from Grafo import Grafo
from GrafoPonderado import GrafoPonderado

if __name__ == '__main__':
    nao_direcionado = Grafo()
    direcionado = Grafo(direcionado=True)
    ponderado = GrafoPonderado()

    nao_direcionado.adicionarAresta('A', 'B')
    nao_direcionado.adicionarAresta('A', 'C')
    nao_direcionado.adicionarAresta('B', 'D')

    direcionado.adicionarAresta('A', 'B')
    direcionado.adicionarAresta('A', 'C')
    direcionado.adicionarAresta('B', 'D')
    direcionado.adicionarAresta('D', 'B')

    ponderado.adicionarAresta('A', 'B', 3)
    ponderado.adicionarAresta('A', 'C', 7)
    ponderado.adicionarAresta('B', 'D', 5)


    print(f'Não direcionado: {nao_direcionado.adjacencias}')
    print()
    print(f'Direcionado: {direcionado.adjacencias}')
    print()
    print(f'Ponderado: {ponderado.adjacencias}')

    print()
    print(f'[Não direcionado] Existe aresta entre A e B: {nao_direcionado.existe_aresta('A', 'B')}')
    print(f'[Não direcionado] Existe aresta entre B e C: {nao_direcionado.existe_aresta('B', 'C')}')
    print()
    print(f'[Direcionado] Existe areste entre A e b:  {direcionado.existe_aresta('A', 'B')}')
    print(f'[Direcionado] Existe areste entre B e C:  {direcionado.existe_aresta('B', 'C')}')
    print()
    print(f'[Não direcionado] Vizinhos do vertice A: {nao_direcionado.listar_vizinhos('A')}')
    print(f'[Direcionado] Vizinhos do vertice C: {direcionado.listar_vizinhos('C')}')
    print()
    print('[Não direcionado] Removendo o vertice A')
    nao_direcionado.removerVertice('A')
    print('[Direcionado] Removendo o vertice A')
    direcionado.removerVertice('A')
    print(f'Não direcionado: {nao_direcionado.adjacencias}')
    print()
    print(f'Direcionado: {direcionado.adjacencias}')
    print()
    print('[Não direcionado] Removendo a aresta BD')
    print('[Direcionado] Removendo a aresta BD')
    nao_direcionado.removerAresta('B', 'D')
    direcionado.removerAresta('B', 'D')
    print(f'Não direcionado: {nao_direcionado.adjacencias}')
    print()
    print(f'Direcionado: {direcionado.adjacencias}')