import flet as ft
from UI.view import View
from model.model import Model

class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def handle_create_graph(self, e):
        if self._view.txtNumAlbumMin.value == "" :
            self._view.show_alert("Inserire un numero di album adeguato (intero maggiore di zero)")
        grafo = self._model.build_graph(self._view.txtNumAlbumMin.value)
        n_nodi = len(grafo.nodes)
        n_archi = len(grafo.edges)
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text(f"Grafo creato: {n_nodi} nodi (artisti), {n_archi} archi"))
        self._view.ddArtist.disabled = False
        self._fill_dropdown(self._view.txtNumAlbumMin.value)
        self._view.btnArtistsConnected.disabled = False
        self._view.txtMaxArtists.disabled = False
        self._view.txtMinDuration.disabled = False
        self._view.btnSearchArtists.disabled = False
        self._view.update_page()

    def _fill_dropdown(self, valore):
        """Popola il dropdown """
        self._view.ddArtist.options.clear()

        nodes = self._model.load_artists_with_min_albums(valore)
        if nodes is not None:
            for a in nodes:
                # key = id , text = nome mostrato
                self._view.ddArtist.options.append(ft.dropdown.Option(key=str(a.id), text=a.name))

        self._view.ddArtist.update()

    def handle_connected_artists(self, e):
        valore = self._view.ddArtist.value
        if valore is None:
            self._view.show_alert("Selezionare un artista prima di proseguire")
        artista = self._model._dizionario_artisti[int(valore)]
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text(f"Artisti direttamente collegati all'artista {artista}"))
        for vicino in self._model._graph.neighbors(artista) :
            peso = self._model._graph[artista][vicino]["weight"]
            self._view.txt_result.controls.append(ft.Text(f"{vicino} - Numero di generi in comune: {peso}"))

        # manca l'ordinamento
