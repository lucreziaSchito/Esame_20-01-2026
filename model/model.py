import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        self._graph = nx.Graph()
        self._artists_list = []
        self._dizionario_artisti = {}
        self.load_all_artists()
        #self._lista_albums = []
        #self._dizionario_album = {}

    '''def get_album(self):
        self._lista_albums = DAO.get_all_albums(self._dizionario_artisti)
        for album in self._lista_albums:
            self._dizionario_album[album.id] = album'''

    def load_all_artists(self):
        self._artists_list = DAO.get_all_artists()
        for artista in self._artists_list:
            self._dizionario_artisti[artista.id] = artista

    def load_artists_with_min_albums(self, min_albums):
        self.lista_artisti_interesse = []
        for artista in self._artists_list:
            if int(artista.counter) >= int(min_albums):
                self.lista_artisti_interesse.append(artista)
        return self.lista_artisti_interesse


    def build_graph(self, valore):
        self._graph.clear() #IMPORTANTISSIMO !!
        self._graph.add_nodes_from(self.load_artists_with_min_albums(min_albums=valore))
        generi_per_artista = DAO.get_all_archi()
        for a in generi_per_artista:
            if a not in self.lista_artisti_interesse:
                generi_per_artista[a] = []
        for artista1 in generi_per_artista:
            for artista2 in generi_per_artista:
                peso = 0
                for genere in generi_per_artista[artista1]:
                    if genere in generi_per_artista[artista2] and artista1<artista2 :
                        peso += 1
                self._graph.add_edge(artista1, artista2, weight=peso)

        return self._graph
