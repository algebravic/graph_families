"""
  Grid graph
"""
from itertools import product
import networkx as nx

def grid_graph(num: int, mnum: int | None = None) -> nx.Graph:
    pnum = num if mnum is None else mnum
    board = set(product(range(num), range(pnum)))
    nbrs = {(1,0), (-1,0), (0,1), (0,-1)}
    gph = nx.Graph(name=f'Grid({num},{pnum})')
    for square in board:
        for delta in nbrs:
            gph.add_edge(square, (square[0] + delta[0], square[1] + delta[1]))
    gph.remove_nodes_from([_ for _ in gph if _ not in board])
    return gph

def grid_graph_3d(num: int, mnum: int = 4, rnum: int = 4) -> nx.Graph:

    board = set(product(range(num), range(mnum), range(rnum)))
    nbrs = {(1,0,0), (-1,0,0), (0,1,0), (0,-1,0), (0,0,1), (0,0,-1)}
    gph = nx.Graph(name=f'Grid_3D({num},{mnum},{rnum}')
    for cell in board:
        for delta in nbrs:
            gph.add_edge(cell,
                         (cell[0] + delta[0], cell[1]+ delta[1], cell[2] + delta[2]))
    gph.remove_nodes_from([_ for _ in gph if _ not in board])
    return gph
