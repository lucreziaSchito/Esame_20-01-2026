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
        DAO.get_all_archi(self._dizionario_artisti)
        for a1 in self.lista_artisti_interesse:
            for a2 in self.lista_artisti_interesse:
                peso = 0
                if a1<a2:
                    for genere in a1.generi:
                        if genere in a2.generi:
                            peso += 1
                    if peso>0:  #aggiungo solo se c'è una connessione
                        self._graph.add_edge(a1, a2, weight=peso)
        return self._graph
